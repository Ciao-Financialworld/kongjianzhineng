# 空间智能 3D 物体生成实验

这个仓库整理了空间智能作业中的两个 3D 物体生成实验：

- `object_b_cactus_sds/`：基于文本 Prompt 的仙人掌 Text-to-3D 生成实验，使用 threestudio / DreamFusion SDS 路线。
- `object_c_apple_zero123/`：基于单张苹果图片的 Image-to-3D 生成实验，使用 Stable Zero123 路线。

仓库只保留可公开的代码、配置、命令脚本、输入小图和结果摘要。训练 checkpoint、扩散模型权重、完整训练输出目录和大型 mesh 资产没有提交到 GitHub。

## 目录

```text
.
├── object_b_cactus_sds/
│   ├── commands/
│   ├── configs/
│   ├── prompts/
│   ├── scripts/
│   └── outputs/
├── object_c_apple_zero123/
│   ├── commands/
│   ├── configs/
│   ├── inputs/
│   ├── scripts/
│   └── outputs/
└── patches/
    └── threestudio-ops-pyigl-compat.patch
```

## 依赖

实验基于 threestudio：

```bash
git clone https://github.com/threestudio-project/threestudio.git
```

物体 B 需要 Stable Diffusion 2.1 base 权重；物体 C 需要 Stable Zero123 权重。模型权重请按各自许可证自行下载，不应直接提交到本仓库。

如果本地 `pyigl` 版本没有 `read_obj` 或 `fast_winding_number_for_meshes`，可以参考：

```text
patches/threestudio-ops-pyigl-compat.patch
```

## 运行

每个子目录都包含独立 README 和服务器命令：

- `object_b_cactus_sds/README.md`
- `object_b_cactus_sds/server_commands.md`
- `object_c_apple_zero123/README.md`
- `object_c_apple_zero123/server_commands.md`

典型流程是在服务器准备好 threestudio 和模型权重后，设置 `THREESTUDIO_DIR`，再运行对应 `commands/` 下的脚本。

## 公开仓库说明

为了让仓库保持轻量，以下内容被排除：

- `*.ckpt`, `*.safetensors`, `*.pt`, `*.pth`
- `threestudio/outputs/`
- `threestudio/load/models/`
- `threestudio/load/zero123/`
- 本地安装日志和缓存目录

大型训练结果如需归档，建议放到 Hugging Face、GitHub Releases 或网盘，并在 README 中添加下载链接。
