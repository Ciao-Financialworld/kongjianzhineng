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

PROMPT_FILE="$PROJECT_DIR/prompts/cactus_prompt.txt"
if [[ -z "${PROMPT:-}" ]]; then
  PROMPT="$(sed -n '1p' "$PROMPT_FILE")"
fi
NEGATIVE_PROMPT="${NEGATIVE_PROMPT:-blurry, low quality, text, watermark, cropped, multiple objects, deformed, broken mesh, bare roots, root ball, floating cactus, no pot, missing pot, dirt clump, rock base, irregular bottom, melted base}"
MAX_STEPS="${MAX_STEPS:-10000}"
LOCAL_SD21_MODEL="$THREESTUDIO_DIR/load/models/stable-diffusion-2-1-base-mirror"
if [[ -z "${MODEL_NAME:-}" ]]; then
  if [[ -d "$LOCAL_SD21_MODEL" ]]; then
    MODEL_NAME="$LOCAL_SD21_MODEL"
  else
    MODEL_NAME="runwayml/stable-diffusion-v1-5"
  fi
fi
export HF_ENDPOINT="${HF_ENDPOINT:-https://hf-mirror.com}"

cd "$THREESTUDIO_DIR"
CUDA_VISIBLE_DEVICES="${CUDA_VISIBLE_DEVICES:-0}" python launch.py \
  --config configs/dreamfusion-sd.yaml \
  --train \
  --gpu 0 \
  "system.prompt_processor.prompt=$PROMPT" \
  "system.prompt_processor.negative_prompt=$NEGATIVE_PROMPT" \
  "system.prompt_processor.pretrained_model_name_or_path=$MODEL_NAME" \
  "system.guidance.pretrained_model_name_or_path=$MODEL_NAME" \
  name=object_b_cactus \
  tag=dreamfusion_sds_cactus \
  "trainer.max_steps=$MAX_STEPS"
