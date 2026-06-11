#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
if [[ -z "${THREESTUDIO_DIR:-}" ]]; then
  if [[ -d "$PROJECT_DIR/../threestudio" ]]; then
    THREESTUDIO_DIR="$(cd "$PROJECT_DIR/../threestudio" && pwd)"
  else
    THREESTUDIO_DIR="$HOME/threestudio"
  fi
fi

if [[ ! -d "$THREESTUDIO_DIR" ]]; then
  echo "THREESTUDIO_DIR does not exist: $THREESTUDIO_DIR" >&2
  echo "Install threestudio first, or set THREESTUDIO_DIR=/path/to/threestudio." >&2
  exit 2
fi

mkdir -p "$THREESTUDIO_DIR/load/images" "$THREESTUDIO_DIR/load/zero123"
cp "$PROJECT_DIR/inputs/processed/apple_rgba.png" "$THREESTUDIO_DIR/load/images/apple_rgba.png"

CKPT_PATH="$THREESTUDIO_DIR/load/zero123/stable_zero123.ckpt"
if [[ ! -f "$CKPT_PATH" ]]; then
  echo "stable_zero123.ckpt is missing. Downloading from Hugging Face..."
  export HF_ENDPOINT="${HF_ENDPOINT:-https://hf-mirror.com}"
  if command -v hf >/dev/null 2>&1; then
    hf download stabilityai/stable-zero123 stable_zero123.ckpt --local-dir "$THREESTUDIO_DIR/load/zero123"
  elif command -v huggingface-cli >/dev/null 2>&1; then
    huggingface-cli download stabilityai/stable-zero123 stable_zero123.ckpt --local-dir "$THREESTUDIO_DIR/load/zero123"
  else
    python -c "from huggingface_hub import hf_hub_download; hf_hub_download('stabilityai/stable-zero123', filename='stable_zero123.ckpt', local_dir='$THREESTUDIO_DIR/load/zero123')"
  fi
  if [[ -f "$THREESTUDIO_DIR/load/zero123/stable-zero123.ckpt" && ! -f "$CKPT_PATH" ]]; then
    mv "$THREESTUDIO_DIR/load/zero123/stable-zero123.ckpt" "$CKPT_PATH"
  fi
fi

cd "$THREESTUDIO_DIR"
CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES:-0}" python launch.py \
  --config configs/stable-zero123.yaml \
  --train \
  --gpu 0 \
  data.image_path=./load/images/apple_rgba.png \
  name=object_c_apple \
  tag=stable_zero123_apple \
  trainer.max_steps="${MAX_STEPS:-10000}"
