#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Check a threestudio DreamFusion SDS trial directory after server training."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Iterable


GROUPS = {
    "mesh": {".obj", ".ply", ".glb", ".gltf"},
    "material": {".mtl"},
    "texture_or_image": {".png", ".jpg", ".jpeg", ".tga", ".exr"},
    "video": {".mp4", ".mov", ".gif"},
    "checkpoint": {".ckpt", ".pt", ".pth"},
    "metric_or_log": {".csv", ".log", ".yaml", ".yml", ".json", ".txt"},
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize exported DreamFusion SDS assets.")
    parser.add_argument("--exp-dir", required=True, help="threestudio trial directory.")
    parser.add_argument(
        "--summary",
        default="outputs/object_b_result_summary.md",
        help="Markdown summary path. Default: outputs/object_b_result_summary.md",
    )
    parser.add_argument(
        "--json",
        default="outputs/object_b_result_summary.json",
        help="JSON summary path. Default: outputs/object_b_result_summary.json",
    )
    parser.add_argument("--max-items", type=int, default=30, help="Max files listed per group.")
    return parser.parse_args()


def file_size_mb(path: Path) -> float:
    return round(path.stat().st_size / (1024 * 1024), 3)


def relative(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def collect_files(root: Path) -> dict[str, list[Path]]:
    all_files = [p for p in root.rglob("*") if p.is_file()]
    result: dict[str, list[Path]] = {name: [] for name in GROUPS}
    for path in all_files:
        suffix = path.suffix.lower()
        for group, suffixes in GROUPS.items():
            if suffix in suffixes:
                result[group].append(path)
        if path.name.startswith("events.out.tfevents"):
            result["metric_or_log"].append(path)
    for files in result.values():
        files.sort(key=lambda p: (p.stat().st_mtime, str(p)), reverse=True)
    return result


def compact(files: Iterable[Path], root: Path, max_items: int) -> list[dict[str, object]]:
    rows = []
    for path in list(files)[:max_items]:
        rows.append(
            {
                "path": relative(path, root),
                "size_mb": file_size_mb(path),
                "modified_at": dt.datetime.fromtimestamp(path.stat().st_mtime).isoformat(
                    timespec="seconds"
                ),
            }
        )
    return rows


def build_markdown(root: Path, grouped: dict[str, list[dict[str, object]]], status: dict[str, bool]) -> str:
    lines = [
        "# Object B Cactus SDS Result Summary",
        "",
        f"- Experiment directory: `{root}`",
        f"- Checked at: `{dt.datetime.now().isoformat(timespec='seconds')}`",
        f"- Mesh found: `{'yes' if status['has_mesh'] else 'no'}`",
        f"- Material file found: `{'yes' if status['has_material'] else 'no'}`",
        f"- Texture/image found: `{'yes' if status['has_texture'] else 'no'}`",
        f"- Video found: `{'yes' if status['has_video'] else 'no'}`",
        f"- Checkpoint found: `{'yes' if status['has_checkpoint'] else 'no'}`",
        "",
        "## Suggested Report Wording",
        "",
        "本实验使用文本 Prompt 描述仙人掌，并在 threestudio 中通过 DreamFusion / Stable Diffusion SDS 对隐式体渲染场进行优化。训练结束后导出 textured mesh，后续可在 Blender 中与 3DGS 背景和其他物体统一融合渲染。",
        "",
    ]

    for group, rows in grouped.items():
        lines.append(f"## {group}")
        if not rows:
            lines.append("")
            lines.append("- No files found.")
            lines.append("")
            continue
        lines.append("")
        lines.append("| path | size_mb | modified_at |")
        lines.append("| --- | ---: | --- |")
        for row in rows:
            lines.append(f"| `{row['path']}` | {row['size_mb']} | `{row['modified_at']}` |")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    exp_dir = Path(args.exp_dir).expanduser().resolve()
    if not exp_dir.exists() or not exp_dir.is_dir():
        print(f"Experiment directory does not exist: {exp_dir}")
        return 2

    grouped_paths = collect_files(exp_dir)
    grouped = {
        group: compact(paths, exp_dir, args.max_items) for group, paths in grouped_paths.items()
    }
    status = {
        "has_mesh": bool(grouped_paths["mesh"]),
        "has_material": bool(grouped_paths["material"]),
        "has_texture": bool(grouped_paths["texture_or_image"]),
        "has_video": bool(grouped_paths["video"]),
        "has_checkpoint": bool(grouped_paths["checkpoint"]),
    }
    summary = {
        "checked_at": dt.datetime.now().isoformat(timespec="seconds"),
        "experiment_directory": str(exp_dir),
        "status": status,
        "files": grouped,
    }

    summary_path = Path(args.summary).expanduser().resolve()
    json_path = Path(args.json).expanduser().resolve()
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    json_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(build_markdown(exp_dir, grouped, status), encoding="utf-8")
    json_path.write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Wrote markdown summary: {summary_path}")
    print(f"Wrote JSON summary: {json_path}")
    if not status["has_mesh"]:
        print("Warning: no mesh file was found. Run threestudio export before final submission.")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
