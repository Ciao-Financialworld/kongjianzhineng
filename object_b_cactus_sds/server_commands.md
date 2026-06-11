# 服务器运行命令：物体 B 仙人掌 DreamFusion SDS

下面命令默认你已经把整个 `object_b_cactus_sds/` 文件夹上传到服务器，并且服务器是 Linux + RTX 4090 24GB。每条命令单独复制运行即可。

## 0. 进入项目目录

`cd ~/object_b_cactus_sds`：进入你上传后的项目目录；如果你放在别的位置，只改这一行。

`export PROJECT_DIR=$(pwd)`：记录本项目目录，后面保存检查结果会用到。

`export THREESTUDIO_DIR=$HOME/threestudio`：设置 threestudio 安装目录；如果你已经安装过 threestudio，把这里改成已有路径。

## 1. 创建 Python 环境

`conda create -n zero123 python=3.10 -y`：创建服务器端实验环境。名字沿用物体 C 的 `zero123` 也可以，不影响 DreamFusion。

`conda activate zero123`：进入刚创建的环境。

`python -m pip install --upgrade pip setuptools wheel`：升级基础安装工具，减少安装 CUDA 扩展时的报错。

`python -m pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121`：安装 CUDA 12.1 版本 PyTorch，适合常见 RTX 4090 服务器。

## 2. 安装 threestudio

`git clone https://github.com/threestudio-project/threestudio.git "$THREESTUDIO_DIR"`：下载 threestudio 官方仓库。如果目录已经存在，可以跳过这条。

`cd "$THREESTUDIO_DIR"`：进入 threestudio 目录。

`python -m pip install -r requirements.txt`：安装 threestudio 的 Python 依赖。

`python -m pip install ninja huggingface_hub`：安装编译工具和 Hugging Face 下载工具。

`TCNN_CUDA_ARCHITECTURES=89 python -m pip install git+https://github.com/NVlabs/tiny-cuda-nn/#subdirectory=bindings/torch`：为 RTX 4090 编译 tiny-cuda-nn；4090 的 Ada 架构通常使用 89。

如果 Stable Diffusion 权重下载失败，先运行 `hf auth login` 登录 Hugging Face。

## 3. 检查 Prompt

`cd "$PROJECT_DIR"`：回到物体 B 项目目录。

`cat prompts/cactus_prompt.txt`：查看默认仙人掌 Prompt。

`export MODEL_NAME=/home/yaocb/kongjianzhineng/threestudio/load/models/stable-diffusion-2-1-base-mirror`：使用已经通过 Hugging Face 镜像下载好的本地 Stable Diffusion 2.1 base diffusers 权重作为 SDS 的 2D 扩散先验。

`export HF_ENDPOINT=https://hf-mirror.com`：使用 Hugging Face 镜像下载权重，适合国内网络环境。

可选替换 Prompt：

`export PROMPT="a single potted cactus, green ribbed cactus with short white spines growing from the center of a complete terracotta flower pot, wide circular pot rim, visible dark soil, tapered clay pot body, flat pot bottom touching ground, pot wider than cactus base, upright centered 3D asset, clean geometry, high quality texture"`：手动指定更强调完整花盆的 Prompt。注意不要写得过长，Stable Diffusion 的 CLIP 文本长度限制通常是 77 tokens。

## 4. 训练仙人掌 3D 模型

`cd "$PROJECT_DIR"`：回到物体 B 项目目录。

`bash commands/run_dreamfusion_sds.sh`：使用 `configs/dreamfusion-sd.yaml` 和 SDS Loss 训练仙人掌。

`export TRIAL_DIR=$(find "$THREESTUDIO_DIR/outputs/object_b_cactus" -mindepth 1 -maxdepth 2 -type d -name 'dreamfusion_sds_cactus@*' | sort | tail -n 1)`：自动找到最新的仙人掌训练输出目录。

`echo "$TRIAL_DIR"`：显示训练目录，后续测试、导出、检查都用它。

## 5. 测试渲染与导出 Mesh

`cd "$PROJECT_DIR"`：回到物体 B 项目目录。

`bash commands/export_mesh.sh "$TRIAL_DIR"`：根据最终 checkpoint 生成测试视角、导出 OBJ/MTL/纹理，并生成检查摘要。

如果导出的 mesh 太粗，可以提高分辨率后重新导出：

`ISOSURFACE_RESOLUTION=384 bash commands/export_mesh.sh "$TRIAL_DIR"`：以更高等值面分辨率重新导出，速度会更慢、显存/内存占用更高。

## 6. 复制和打包结果

`mkdir -p "$PROJECT_DIR/outputs" && cp -r "$TRIAL_DIR" "$PROJECT_DIR/outputs/threestudio_trial"`：把 threestudio 训练目录复制回本项目的 `outputs/` 中，方便统一打包。

`tar -czf "$PROJECT_DIR/outputs/object_b_cactus_sds_results.tar.gz" -C "$PROJECT_DIR/outputs" threestudio_trial object_b_result_summary.md object_b_result_summary.json`：打包物体 B 的训练结果、导出资产和检查摘要。

## 7. 常见问题

- 如果 `stabilityai/stable-diffusion-2-1-base` 下载失败，先运行 `hf auth login`。
- 如果 tiny-cuda-nn 编译失败，确认 `nvcc --version` 可用，并且服务器 CUDA 版本与 PyTorch CUDA 版本不要差太远。
- 如果底部仍然像根团或土块，可以保留 Prompt 中 `complete terracotta flower pot`、`wide circular pot rim`、`flat pot bottom touching ground`，并在 Negative Prompt 中保留 `bare roots, root ball, dirt clump, irregular bottom, missing pot`。
- 如果 mesh 导出失败，先确认 `$TRIAL_DIR/ckpts/last.ckpt` 存在，再降低 `ISOSURFACE_RESOLUTION=128` 试一次。
