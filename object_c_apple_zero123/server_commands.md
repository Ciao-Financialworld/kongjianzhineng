# 服务器运行命令：物体 C 苹果 Stable Zero123

下面命令默认你已经把整个 `object_c_apple_zero123/` 文件夹上传到服务器，并且服务器是 Linux + RTX 4090 24GB。每条命令单独复制运行即可。

## 0. 进入项目目录

`cd ~/object_c_apple_zero123`：进入你上传后的项目目录；如果你放在别的位置，只改这一行。

`export PROJECT_DIR=$(pwd)`：记录本项目目录，后面复制输入图和保存检查结果会用到。

`export THREESTUDIO_DIR=$HOME/threestudio`：设置 threestudio 安装目录；如果你已经安装过 threestudio，把这里改成已有路径。

## 1. 创建 Python 环境

`conda create -n zero123 python=3.10 -y`：创建服务器端 Zero123 环境。

`conda activate zero123`：进入刚创建的环境。

`python -m pip install --upgrade pip setuptools wheel`：升级基础安装工具，减少安装 CUDA 扩展时的报错。

`python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121`：安装 CUDA 12.1 版本 PyTorch，适合常见 RTX 4090 服务器。

## 2. 安装 threestudio

`git clone https://github.com/threestudio-project/threestudio.git "$THREESTUDIO_DIR"`：下载 threestudio 官方仓库。

`cd "$THREESTUDIO_DIR"`：进入 threestudio 目录。

`python -m pip install -r requirements.txt`：安装 threestudio 的 Python 依赖。

`python -m pip install ninja`：安装编译 CUDA 扩展常用的构建工具。

`TCNN_CUDA_ARCHITECTURES=89 python -m pip install git+https://github.com/NVlabs/tiny-cuda-nn/#subdirectory=bindings/torch`：为 RTX 4090 编译 tiny-cuda-nn；4090 的 Ada 架构通常使用 89。

## 3. 准备 Stable Zero123 权重和苹果输入图

`mkdir -p "$THREESTUDIO_DIR/load/images" "$THREESTUDIO_DIR/load/zero123"`：创建 threestudio 需要的输入图和权重目录。

`cp "$PROJECT_DIR/inputs/processed/apple_rgba.png" "$THREESTUDIO_DIR/load/images/apple_rgba.png"`：把已经去背景的苹果透明图复制到 threestudio 输入目录。

如果你后来手工替换了 `inputs/manual/apple_manual_rgba.png`，需要先在本地重新运行预处理命令生成新的 `inputs/processed/apple_rgba.png`，服务器命令仍然不需要改。

当前 `inputs/processed/apple_rgba.png` 已经由 `inputs/manual/apple_gpt_image.png` 转换生成，可以直接用于服务器训练。

`python -m pip install huggingface_hub`：安装 Hugging Face 下载工具。

`hf download stabilityai/stable-zero123 stable-zero123.ckpt --local-dir "$THREESTUDIO_DIR/load/zero123"`：下载 Stable Zero123 权重到 `load/zero123`。

## 4. 训练苹果 3D 模型

`cd "$THREESTUDIO_DIR"`：回到 threestudio 根目录。

`CUDA_VISIBLE_DEVICES=0 python launch.py --config configs/stable-zero123.yaml --train --gpu 0 data.image_path=./load/images/apple_rgba.png name=object_c_apple tag=stable_zero123_apple trainer.max_steps=10000`：用 Stable Zero123 对苹果单图进行 3D 优化训练。

`export TRIAL_DIR=$(find "$THREESTUDIO_DIR/outputs/object_c_apple" -mindepth 1 -maxdepth 2 -type d -name 'stable_zero123_apple@*' | sort | tail -n 1)`：自动找到最新的苹果训练输出目录。

`echo "$TRIAL_DIR"`：显示训练目录，后续测试、导出、检查都用它。

## 5. 测试渲染与导出 Mesh

`python launch.py --config "$TRIAL_DIR/configs/parsed.yaml" --test --gpu 0 resume="$TRIAL_DIR/ckpts/last.ckpt"`：根据最终 checkpoint 生成测试视角和视频。

`python launch.py --config "$TRIAL_DIR/configs/parsed.yaml" --export --gpu 0 resume="$TRIAL_DIR/ckpts/last.ckpt" system.exporter_type=mesh-exporter system.geometry.isosurface_method=mc-cpu system.geometry.isosurface_resolution=256`：导出 OBJ/MTL/纹理等 textured mesh 资产。

## 6. 检查和打包结果

`cd "$PROJECT_DIR"`：回到物体 C 项目目录。

`python scripts/check_outputs.py --exp-dir "$TRIAL_DIR" --summary outputs/object_c_result_summary.md --json outputs/object_c_result_summary.json`：检查训练目录里是否有 mesh、纹理、视频、checkpoint 和日志，并生成摘要。

`mkdir -p "$PROJECT_DIR/outputs" && cp -r "$TRIAL_DIR" "$PROJECT_DIR/outputs/threestudio_trial"`：把 threestudio 训练目录复制回本项目的 `outputs/` 中，方便统一打包。

`tar -czf "$PROJECT_DIR/outputs/object_c_apple_zero123_results.tar.gz" -C "$PROJECT_DIR/outputs" threestudio_trial object_c_result_summary.md object_c_result_summary.json`：打包物体 C 的训练结果、导出资产和检查摘要。

## 7. 常见问题

- 如果 `hf download` 提示权限或网络问题，先运行 `hf auth login` 登录 Hugging Face，再重新下载。
- 如果 tiny-cuda-nn 编译失败，确认 `nvcc --version` 可用，并且服务器 CUDA 版本与 PyTorch CUDA 版本不要差太远。
- 如果导出的苹果残缺，优先重跑 export 并尝试降低阈值：在导出命令末尾追加 `system.geometry.isosurface_threshold=10.`。
- 如果模型背面纹理不稳定，这是单图生成的正常局限，报告中可以写成“背面由生成先验补全，真实性弱于正面观测区域”。
