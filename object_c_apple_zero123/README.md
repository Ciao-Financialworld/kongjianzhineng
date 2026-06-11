# 物体 C：苹果单图到 3D 生成项目

这个目录是任务一中“物体 C（单图到 3D 生成）”的独立实验包。它把当前的 `苹果.jpg` 处理成 Stable Zero123 需要的透明背景输入图，然后在服务器上使用 threestudio / Stable Zero123 训练并导出 textured mesh。

## 目录结构

```text
object_c_apple_zero123/
  inputs/
    raw/苹果.jpg                         原始手机照片，保留不改
    manual/apple_gpt_image.png            GPT Image 清洁后的苹果图
    manual/apple_manual_rgba.png          可选：你手工去背景后的透明 PNG
    processed/apple_rgba.png             Zero123 使用的透明背景输入图
    processed/apple_preview.jpg          白底预览图，检查苹果是否被裁坏
    processed/preprocess_metadata.json   预处理参数和 alpha 统计
  scripts/
    preprocess_apple.py                  本地去背景、居中裁切脚本
    check_outputs.py                     服务器训练后检查输出文件
  commands/
    run_stable_zero123.sh                服务器端训练辅助脚本
    export_mesh.sh                       服务器端测试、导出、检查辅助脚本
  configs/
    stable_zero123_apple_notes.md        实验记录要点
  BLENDER_USAGE_GUIDE.md                 在 Blender 中导入、检查、简化和渲染模型的指南
  outputs/                               服务器训练结果可复制到这里
  requirements_preprocess.txt            本地预处理依赖
  server_commands.md                     服务器逐行运行命令
```

## 本地预处理

本地只负责准备输入图，不做完整 3D 训练。推荐使用 `myenv`：

```powershell
conda run -n myenv python scripts/preprocess_apple.py --input inputs/raw/苹果.jpg --out-dir inputs/processed --size 512
```

脚本会优先使用 `rembg`。如果环境里没有 `rembg`，会自动退回 OpenCV GrabCut。当前本机 `myenv` 已有 `PIL/cv2/numpy`，所以即使不安装 `rembg` 也可以得到一个可用的预处理结果。

如果你已经手工去背景，请把透明 PNG 保存为 `inputs/manual/apple_manual_rgba.png`，然后运行：

```powershell
conda run -n myenv python scripts/preprocess_apple.py --input inputs/raw/苹果.jpg --manual-rgba inputs/manual/apple_manual_rgba.png --out-dir inputs/processed --size 512
```

这条命令不会重新抠图，只会读取手工 PNG 的 alpha 通道，并统一居中裁切成服务器训练用的 `inputs/processed/apple_rgba.png`。

当前项目里已经放入了 `inputs/manual/apple_gpt_image.png`。这张图由 GPT Image 清洁生成，原文件是 RGB 棋盘格背景，不是真透明 PNG；我已经用 `rembg` 将它转成真正的 `inputs/processed/apple_rgba.png`。

如需安装更强的自动抠图依赖：

```powershell
conda run -n myenv python -m pip install -r requirements_preprocess.txt
```

## 服务器训练

服务器建议使用 RTX 4090 24GB。上传整个 `object_c_apple_zero123/` 文件夹后，按 `server_commands.md` 一行一行运行即可。

如果已经装好 threestudio，也可以直接使用辅助脚本：

```bash
cd ~/object_c_apple_zero123
conda activate zero123
export THREESTUDIO_DIR=$HOME/threestudio
bash commands/run_stable_zero123.sh
bash commands/export_mesh.sh
```

## 输出解释

- `apple_rgba.png`：真正输入 Stable Zero123 的图，必须是 4 通道 RGBA。
- `apple_preview.jpg`：白底预览，只用于人工检查，不参与训练。
- `threestudio_trial/`：训练目录，包含 checkpoint、测试渲染、日志和导出资产。
- `object_c_result_summary.md`：训练后文件检查摘要，可直接作为实验记录素材。
- `.obj + .mtl + texture png`：推荐交给 Blender 的 textured mesh 资产。

Blender 导入和渲染步骤见 `BLENDER_USAGE_GUIDE.md`。

## 报告中可以这样描述

物体 C 采用单张真实苹果照片作为原始输入。首先使用 GPT Image 辅助生成更干净的苹果前景图，再将棋盘格背景转换为真正透明的 alpha 通道，并居中裁切为 512 x 512 的 RGBA PNG。该透明图作为 Stable Zero123 的输入，在 threestudio 框架中通过单图多视角生成先验和 SDS 优化得到 3D 表达。训练完成后，将结果导出为带纹理的 Mesh，后续可在 Blender 中与 3DGS 背景场景统一融合渲染。

## 需要注意的问题

- 不要把 `inputs/raw/苹果.jpg` 直接传给 Zero123；它有木纹背景，不符合物体 C 的“纯净前景”要求。
- 如果有时间，手工去背景通常比自动去背景更适合这张图，因为木纹背景容易干扰苹果顶部浅色凹陷和底部边缘。
- 如果 GPT Image 是完全重新生成的苹果，而不是基于原始 `苹果.jpg` 做去背景/清洁，报告里需要谨慎说明；题目更希望物体 C 从真实照片出发。
- 单图生成无法真实看到苹果背面，所以背面纹理是模型先验补全，报告里要把这个局限写清楚。
- 如果苹果模型导出后底部残缺，可以在服务器上重跑导出并降低 `system.geometry.isosurface_threshold`。
- 如果最终要与 3DGS 背景融合，建议优先把本项目导出的 OBJ/MTL/纹理导入 Blender，再和其他资产统一缩放、摆放和渲染。

## 参考

- threestudio: https://github.com/threestudio-project/threestudio
- Stable Zero123: https://huggingface.co/stabilityai/stable-zero123
- Zero-1-to-3: https://zero123.cs.columbia.edu/
