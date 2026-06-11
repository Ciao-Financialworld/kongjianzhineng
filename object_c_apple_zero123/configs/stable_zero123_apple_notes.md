# Stable Zero123 Apple Notes

## Input

- Raw photo: `inputs/raw/苹果.jpg`
- GPT Image clean input: `inputs/manual/apple_gpt_image.png`
- Processed Zero123 input: `inputs/processed/apple_rgba.png`
- Optional manual cutout: `inputs/manual/apple_manual_rgba.png`
- Preview: `inputs/processed/apple_preview.jpg`
- Metadata: `inputs/processed/preprocess_metadata.json`

`苹果.jpg` 是原始拍摄照片，背景是木纹板；不要直接把这张 JPEG 输入 Zero123。作业要求里明确写到物体 C 需要先去背景，获得纯净前景物体，所以服务器训练应使用 `apple_rgba.png`。

如果手工去背景，推荐把透明 PNG 保存到 `inputs/manual/apple_manual_rgba.png`，再用 `scripts/preprocess_apple.py --manual-rgba ...` 统一生成 `inputs/processed/apple_rgba.png`。

当前 `inputs/processed/apple_rgba.png` 来自 `inputs/manual/apple_gpt_image.png`。这张 GPT Image 文件本身是 RGB 棋盘格背景，不含 alpha 通道，所以仍然经过 `rembg` 转换成真正透明背景。

## Recommended Server

- OS: Ubuntu/Linux
- GPU: RTX 4090 24GB
- CUDA PyTorch: CUDA 12.1 wheel is the default command in `server_commands.md`
- Framework: `threestudio`
- Method: Stable Zero123
- Config: `configs/stable-zero123.yaml`
- Input size: 512 x 512 RGBA PNG
- Default training steps: 10000
- Export format: textured mesh, usually OBJ + MTL + texture PNG

## What To Record In The Report

1. 原始输入：手机拍摄苹果单图，背景较复杂，主体位于画面下半部分。
2. 预处理：使用 GPT Image 辅助获得干净苹果图，再用 `rembg` 将棋盘格背景转成真正 alpha 通道，并把苹果居中裁成 512 x 512 RGBA PNG。
3. 生成方法：使用 Stable Zero123 的单图多视角先验，通过 SDS 优化得到 3D 表达。
4. 输出形式：训练后用 threestudio mesh exporter 导出带纹理 Mesh，方便后续进 Blender 与 3DGS 场景融合。
5. 局限：单图无法真实观察苹果背面，因此背面纹理和几何主要来自生成先验，可能出现纹理重复、凹陷不准确、底部接触区域模糊等问题。

## Useful References

- threestudio official repository: https://github.com/threestudio-project/threestudio
- Stable Zero123 model page: https://huggingface.co/stabilityai/stable-zero123
- Zero-1-to-3 project page: https://zero123.cs.columbia.edu/
