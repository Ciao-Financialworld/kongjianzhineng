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

if [[ $# -ge 1 ]]; then
  TRIAL_DIR="$1"
else
  TRIAL_DIR="$(find "$THREESTUDIO_DIR/outputs/object_b_cactus" -mindepth 1 -maxdepth 2 -type d -name 'dreamfusion_sds_cactus@*' | sort | tail -n 1)"
fi

if [[ -z "${TRIAL_DIR:-}" || ! -d "$TRIAL_DIR" ]]; then
  echo "Could not find a trial directory. Pass it explicitly:" >&2
  echo "bash commands/export_mesh.sh /path/to/threestudio/outputs/object_b_cactus/dreamfusion_sds_cactus@xxxx" >&2
  exit 2
fi

cd "$THREESTUDIO_DIR"
python launch.py \
  --config "$TRIAL_DIR/configs/parsed.yaml" \
  --test \
  --gpu 0 \
  "resume=$TRIAL_DIR/ckpts/last.ckpt"

python launch.py \
  --config "$TRIAL_DIR/configs/parsed.yaml" \
  --export \
  --gpu 0 \
  "resume=$TRIAL_DIR/ckpts/last.ckpt" \
  system.exporter_type=mesh-exporter \
  system.geometry.isosurface_method=mc-cpu \
  "system.geometry.isosurface_resolution=${ISOSURFACE_RESOLUTION:-256}"

cd "$PROJECT_DIR"
python scripts/check_outputs.py \
  --exp-dir "$TRIAL_DIR" \
  --summary outputs/object_b_result_summary.md \
  --json outputs/object_b_result_summary.json
