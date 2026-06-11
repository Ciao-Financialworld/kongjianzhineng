# 物体 B：仙人掌文本到 3D 生成项目

这个目录是任务一中“物体 B（文本到 3D 生成）”的独立实验包。它使用 `threestudio` 的 DreamFusion / SDS 路线，仅根据文本 Prompt 生成一个仙人掌 3D 虚拟物体，并导出 textured mesh 供后续在 Blender 或其他渲染流程中与 3DGS 背景场景融合。

## 目录结构

```text
object_b_cactus_sds/
  prompts/cactus_prompt.txt              仙人掌文本 Prompt
  scripts/check_outputs.py               服务器训练后检查输出文件
  commands/run_dreamfusion_sds.sh        服务器端 SDS 训练辅助脚本
  commands/export_mesh.sh                服务器端测试、导出、检查辅助脚本
  configs/dreamfusion_cactus_notes.md    实验记录、参数和报告要点
  outputs/                               服务器训练结果可复制到这里
  server_commands.md                     服务器逐行运行命令
```

## Prompt

默认 Prompt 保存在 `prompts/cactus_prompt.txt`：

```text
a single potted cactus, green ribbed cactus with short white spines growing from the center of a complete terracotta flower pot, wide circular pot rim, visible dark soil, tapered clay pot body, flat pot bottom touching ground, pot wider than cactus base, upright centered 3D asset, clean geometry, high quality texture
```

这个 Prompt 既强调仙人掌主体，也明确要求仙人掌从完整陶土花盆中心生长，并约束花盆应有圆形盆沿、可见土面、锥形盆身和平底。Prompt 已控制在 CLIP 77 token 限制内，减少 threestudio 生成文本 embedding 时报错的概率。如果只想生成无花盆仙人掌，可以在服务器训练前设置环境变量：

```bash
export PROMPT="a single ribbed green cactus with short white spines, stylized realistic 3D asset, centered object, clean geometry, high quality texture"
```

## 服务器训练

服务器建议使用 RTX 4090 24GB。上传整个 `object_b_cactus_sds/` 文件夹后，按 `server_commands.md` 一行一行运行即可。

如果已经装好 threestudio，也可以直接运行辅助脚本：

```bash
cd ~/object_b_cactus_sds
conda activate zero123
export THREESTUDIO_DIR=$HOME/threestudio
export MODEL_NAME=/home/yaocb/kongjianzhineng/threestudio/load/models/stable-diffusion-2-1-base-mirror
bash commands/run_dreamfusion_sds.sh
bash commands/export_mesh.sh
```

## 输出解释

- `threestudio_trial/`：训练目录，包含 checkpoint、测试渲染、日志和导出资产。
- `object_b_result_summary.md`：训练后文件检查摘要，可直接作为实验记录素材。
- `.obj + .mtl + texture png/jpg`：推荐交给 Blender 的 textured mesh 资产。

物体 B 在 Blender 中优先导入原始导出文件：

```text
threestudio/outputs/object_b_cactus/dreamfusion_sds_cactus@20260609-191500/save/it10000-export/model.obj
```

导入时保持 `model.obj`、`model.mtl` 和 `texture_kd.jpg` 在同一个文件夹。

## 报告中可以这样描述

物体 B 采用文本到 3D 生成路线。实验使用 threestudio 中的 DreamFusion 配置，以本地镜像下载的 Stable Diffusion 2.1 base diffusers 权重作为预训练 2D 扩散先验，通过 SDS Loss 对隐式体渲染场进行优化。Prompt 描述为从完整陶土花盆中心生长的绿色仙人掌，并加入 “wide circular pot rim, visible dark soil, tapered clay pot body, flat pot bottom, pot wider than cactus base” 等约束以提高导出 mesh 的可用性。训练完成后将隐式表示导出为 textured mesh，后续在 Blender 中与物体 A、物体 C 以及 3DGS 背景统一缩放、摆放和渲染。

## 需要注意的问题

- 文本到 3D 不使用真实输入图，因此几何和纹理主要来自 2D 扩散模型先验，真实性通常弱于多视角重建。
- 仙人掌的细刺容易变成噪声或粘连纹理，报告中可以把它作为文本生成路线的细节局限来分析。
- 如果导出 mesh 表面破碎，可以在导出时降低或提高 `system.geometry.isosurface_threshold`，并对比几次结果。
- 如果模型过于扁平或只生成花盆，建议增强 Prompt 中 “green ribbed cactus”、“cactus emerging from the center of the pot” 和 “short white spines” 的权重描述。

## 参考

- threestudio: https://github.com/threestudio-project/threestudio
- DreamFusion: https://dreamfusion3d.github.io/
- Stable Diffusion 2.1 base mirror source: https://huggingface.co/Manojb/stable-diffusion-2-1-base
