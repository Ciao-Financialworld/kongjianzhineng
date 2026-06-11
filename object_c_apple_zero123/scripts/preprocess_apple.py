#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prepare the apple photo as a clean RGBA input for Stable Zero123.

The preferred path uses rembg when it is installed. If rembg is unavailable,
the script falls back to an OpenCV GrabCut pipeline tuned for the current apple
photo: a foreground object in the lower middle area on a low-saturation wooden
background.
"""

from __future__ import annotations

import argparse
import datetime as dt
import io
import json
import sys
from pathlib import Path
from typing import Any

import cv2
import numpy as np
from PIL import Image, ImageOps


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Remove background, center the apple, and export Zero123-ready RGBA input."
    )
    parser.add_argument("--input", required=True, help="Path to the original apple photo.")
    parser.add_argument(
        "--manual-rgba",
        default=None,
        help=(
            "Optional manually cut out RGBA PNG. When provided, the script keeps its alpha "
            "channel and only centers/resizes it for Zero123."
        ),
    )
    parser.add_argument(
        "--out-dir",
        required=True,
        help="Directory for apple_rgba.png, apple_preview.jpg, and preprocess_metadata.json.",
    )
    parser.add_argument("--size", type=int, default=512, help="Square output size. Default: 512.")
    parser.add_argument(
        "--padding",
        type=float,
        default=0.14,
        help="Padding ratio around the object before resizing. Default: 0.14.",
    )
    parser.add_argument(
        "--method",
        choices=["auto", "rembg", "grabcut"],
        default="auto",
        help="Background removal method. Default: auto.",
    )
    parser.add_argument(
        "--grabcut-iters",
        type=int,
        default=8,
        help="GrabCut iterations used by the fallback method. Default: 8.",
    )
    return parser.parse_args()


def load_rgb(path: Path) -> Image.Image:
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert("RGB")


def load_rgba(path: Path) -> Image.Image:
    with Image.open(path) as image:
        return ImageOps.exif_transpose(image).convert("RGBA")


def alpha_bbox(rgba: Image.Image, threshold: int = 8) -> tuple[int, int, int, int]:
    alpha = np.asarray(rgba.getchannel("A"))
    ys, xs = np.where(alpha > threshold)
    if len(xs) == 0 or len(ys) == 0:
        raise ValueError("No foreground pixels were found in the alpha channel.")
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def try_rembg(rgb: Image.Image) -> tuple[Image.Image | None, str]:
    try:
        from rembg import remove  # type: ignore
    except Exception as exc:  # pragma: no cover - depends on optional package.
        return None, f"rembg is unavailable: {exc}"

    try:
        result = remove(rgb)
        if isinstance(result, Image.Image):
            rgba = result.convert("RGBA")
        elif isinstance(result, bytes):
            rgba = Image.open(io.BytesIO(result)).convert("RGBA")
        else:
            return None, f"rembg returned unsupported type: {type(result)!r}"
        alpha_bbox(rgba)
        return rgba, "rembg"
    except Exception as exc:  # pragma: no cover - depends on optional package/model.
        return None, f"rembg failed: {exc}"


def largest_component(mask: np.ndarray) -> np.ndarray:
    mask_uint8 = mask.astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask_uint8, 8)
    if count <= 1:
        return mask.astype(bool)
    areas = stats[1:, cv2.CC_STAT_AREA]
    largest_label = int(np.argmax(areas)) + 1
    return labels == largest_label


def clamp_box(
    x1: int, y1: int, x2: int, y2: int, width: int, height: int
) -> tuple[int, int, int, int]:
    return max(0, x1), max(0, y1), min(width, x2), min(height, y2)


def apple_hint_mask(rgb_np: np.ndarray) -> np.ndarray:
    height, width = rgb_np.shape[:2]
    hsv = cv2.cvtColor(rgb_np, cv2.COLOR_RGB2HSV)
    lab = cv2.cvtColor(rgb_np, cv2.COLOR_RGB2LAB)
    saturation = hsv[:, :, 1]

    yy, xx = np.mgrid[0:height, 0:width]

    central_lower = (
        (xx > 0.08 * width)
        & (xx < 0.92 * width)
        & (yy > 0.24 * height)
        & (yy < 0.93 * height)
    )
    lab_red_axis = lab[:, :, 1] > 142
    return central_lower & lab_red_axis & (saturation > 20)


def initial_apple_box(rgb_np: np.ndarray) -> tuple[int, int, int, int]:
    height, width = rgb_np.shape[:2]
    mask = apple_hint_mask(rgb_np)
    mask = cv2.morphologyEx(
        mask.astype(np.uint8),
        cv2.MORPH_CLOSE,
        np.ones((21, 21), np.uint8),
        iterations=2,
    ).astype(bool)

    if int(mask.sum()) < max(200, int(width * height * 0.002)):
        return (
            int(width * 0.16),
            int(height * 0.30),
            int(width * 0.84),
            int(height * 0.90),
        )

    mask = largest_component(mask)
    ys, xs = np.where(mask)
    x1, y1, x2, y2 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
    box_width = x2 - x1
    box_height = y2 - y1
    pad = int(max(box_width, box_height) * 0.22)
    return clamp_box(x1 - pad, y1 - pad, x2 + pad, y2 + pad, width, height)


def remove_with_grabcut(rgb: Image.Image, iterations: int) -> tuple[Image.Image, str]:
    rgb_np = np.asarray(rgb)
    height, width = rgb_np.shape[:2]
    x1, y1, x2, y2 = initial_apple_box(rgb_np)

    mask = np.full((height, width), cv2.GC_PR_BGD, np.uint8)
    mask[y1:y2, x1:x2] = cv2.GC_PR_FGD

    hint = apple_hint_mask(rgb_np)
    hsv = cv2.cvtColor(rgb_np, cv2.COLOR_RGB2HSV)
    saturation = hsv[:, :, 1]
    red = rgb_np[:, :, 0].astype(np.int16)
    blue = rgb_np[:, :, 2].astype(np.int16)
    sure_fg = np.zeros((height, width), dtype=bool)
    sure_fg[y1:y2, x1:x2] = hint[y1:y2, x1:x2] | (
        (saturation[y1:y2, x1:x2] > 55)
        & (red[y1:y2, x1:x2] > blue[y1:y2, x1:x2] + 12)
    )
    sure_fg = cv2.erode(sure_fg.astype(np.uint8), np.ones((9, 9), np.uint8), iterations=1).astype(
        bool
    )
    mask[sure_fg] = cv2.GC_FGD

    border = max(8, min(width, height) // 80)
    mask[:border, :] = cv2.GC_BGD
    mask[-border:, :] = cv2.GC_BGD
    mask[:, :border] = cv2.GC_BGD
    mask[:, -border:] = cv2.GC_BGD

    bgr_np = cv2.cvtColor(rgb_np, cv2.COLOR_RGB2BGR)
    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    cv2.grabCut(
        bgr_np,
        mask,
        None,
        bgd_model,
        fgd_model,
        max(1, iterations),
        cv2.GC_INIT_WITH_MASK,
    )

    fg = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 1, 0).astype(np.uint8)
    hint_region = cv2.dilate(hint.astype(np.uint8), np.ones((81, 81), np.uint8), iterations=2)
    constrained_fg = fg & hint_region
    if int(constrained_fg.sum()) > max(200, int(width * height * 0.004)):
        fg = constrained_fg
    fg = cv2.morphologyEx(fg, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8), iterations=1)
    fg = cv2.morphologyEx(fg, cv2.MORPH_CLOSE, np.ones((17, 17), np.uint8), iterations=2)
    fg = largest_component(fg.astype(bool)).astype(np.uint8)

    alpha = (fg * 255).astype(np.uint8)
    alpha = cv2.GaussianBlur(alpha, (0, 0), 1.2)
    rgba_np = np.dstack([rgb_np, alpha])
    rgba = Image.fromarray(rgba_np, mode="RGBA")
    alpha_bbox(rgba)
    return rgba, "opencv_grabcut"


def center_on_square(rgba: Image.Image, size: int, padding_ratio: float) -> tuple[Image.Image, dict[str, int]]:
    x1, y1, x2, y2 = alpha_bbox(rgba)
    crop = rgba.crop((x1, y1, x2, y2))
    crop_width, crop_height = crop.size
    max_side = max(crop_width, crop_height)
    pad = max(8, int(max_side * padding_ratio))
    canvas_side = max_side + 2 * pad
    canvas = Image.new("RGBA", (canvas_side, canvas_side), (0, 0, 0, 0))
    paste_x = (canvas_side - crop_width) // 2
    paste_y = (canvas_side - crop_height) // 2
    canvas.paste(crop, (paste_x, paste_y))
    resample = getattr(Image, "Resampling", Image).LANCZOS
    return canvas.resize((size, size), resample), {
        "bbox_x1": x1,
        "bbox_y1": y1,
        "bbox_x2": x2,
        "bbox_y2": y2,
        "crop_width": crop_width,
        "crop_height": crop_height,
        "canvas_side_before_resize": canvas_side,
    }


def save_preview(rgba: Image.Image, path: Path) -> None:
    white = Image.new("RGB", rgba.size, (255, 255, 255))
    white.paste(rgba, mask=rgba.getchannel("A"))
    white.save(path, quality=95)


def alpha_stats(rgba: Image.Image) -> dict[str, float]:
    alpha = np.asarray(rgba.getchannel("A"), dtype=np.float32)
    return {
        "alpha_nonzero_ratio": round(float((alpha > 8).mean()), 6),
        "alpha_mean": round(float(alpha.mean()), 6),
        "alpha_min": round(float(alpha.min()), 6),
        "alpha_max": round(float(alpha.max()), 6),
    }


def build_metadata(
    input_path: Path,
    original: Image.Image,
    output: Image.Image,
    method: str,
    method_notes: list[str],
    box_info: dict[str, int],
    args: argparse.Namespace,
) -> dict[str, Any]:
    return {
        "created_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source_image": str(input_path),
        "source_image_name": input_path.name,
        "original_width": original.width,
        "original_height": original.height,
        "output_width": output.width,
        "output_height": output.height,
        "output_format": "RGBA PNG",
        "background_removal_method": method,
        "method_notes": method_notes,
        "padding_ratio": args.padding,
        "target_size": args.size,
        **box_info,
        **alpha_stats(output),
        "assignment_note": "物体C：单张真实苹果照片 -> 去背景透明PNG -> Stable Zero123 / threestudio 生成3D模型。",
    }


def main() -> int:
    args = parse_args()
    input_path = Path(args.input).expanduser().resolve()
    manual_path = Path(args.manual_rgba).expanduser().resolve() if args.manual_rgba else None
    out_dir = Path(args.out_dir).expanduser().resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    if not input_path.exists():
        print(f"Input image does not exist: {input_path}", file=sys.stderr)
        return 2
    if manual_path is not None and not manual_path.exists():
        print(f"Manual RGBA image does not exist: {manual_path}", file=sys.stderr)
        return 2

    original = load_rgb(input_path)
    notes: list[str] = []
    rgba: Image.Image | None = None
    method = ""

    if manual_path is not None:
        rgba = load_rgba(manual_path)
        alpha_bbox(rgba)
        method = "manual_rgba"
        notes.append(
            "Used a manually cut out RGBA PNG. No automatic background removal was applied."
        )
    elif args.method in {"auto", "rembg"}:
        rgba, rembg_note = try_rembg(original)
        notes.append(rembg_note)
        if rgba is not None:
            method = "rembg"
        elif args.method == "rembg":
            print(rembg_note, file=sys.stderr)
            return 3

    if rgba is None:
        rgba, method = remove_with_grabcut(original, args.grabcut_iters)
        notes.append("Used OpenCV GrabCut fallback because rembg was not used successfully.")

    output, box_info = center_on_square(rgba, args.size, args.padding)

    rgba_path = out_dir / "apple_rgba.png"
    preview_path = out_dir / "apple_preview.jpg"
    metadata_path = out_dir / "preprocess_metadata.json"
    output.save(rgba_path)
    save_preview(output, preview_path)

    metadata = build_metadata(input_path, original, output, method, notes, box_info, args)
    if manual_path is not None:
        metadata["manual_rgba_image"] = str(manual_path)
    metadata_path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Saved RGBA input: {rgba_path.name}")
    print(f"Saved preview: {preview_path.name}")
    print(f"Saved metadata: {metadata_path.name}")
    print(f"Background removal method: {method}")
    print(f"Alpha nonzero ratio: {metadata['alpha_nonzero_ratio']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
