# DreamFusion SDS 仙人掌实验记录

## 方法定位

- 作业对象：物体 B（文本到 3D 生成）
- 技术路径：threestudio / DreamFusion / Stable Diffusion SDS
- 基础配置：`threestudio/configs/dreamfusion-sd.yaml`
- 2D 先验：本地 Stable Diffusion 2.1 base diffusers 权重，路径为 `/home/yaocb/kongjianzhineng/threestudio/load/models/stable-diffusion-2-1-base-mirror`
- 优化目标：`lambda_sds=1.0`，`weighting_strategy=sds`
- 默认步数：`10000`

## 默认 Prompt

```text
a single potted cactus, green ribbed cactus with short white spines growing from the center of a complete terracotta flower pot, wide circular pot rim, visible dark soil, tapered clay pot body, flat pot bottom touching ground, pot wider than cactus base, upright centered 3D asset, clean geometry, high quality texture
```

## 默认 Negative Prompt

```text
blurry, low quality, text, watermark, cropped, multiple objects, deformed, broken mesh, bare roots, root ball, floating cactus, no pot, missing pot, dirt clump, rock base, irregular bottom, melted base
```

## 建议记录的实验信息

| 项目 | 建议填写 |
| --- | --- |
| GPU | RTX 4090 24GB 或实际服务器型号 |
| Framework | threestudio |
| Config | `configs/dreamfusion-sd.yaml` |
| Base model | Stable Diffusion 2.1 base local mirror |
| Optimizer | Adam |
| Learning rate | geometry 0.01, background 0.001 |
| Max steps | 10000 |
| Render resolution | 64 x 64 training, export isosurface 256 |
| Loss | SDS Loss + orient/sparsity regularization |
| Output format | OBJ/MTL/texture mesh |

## 报告分析角度

1. 几何准确度：新版 Prompt 在 77 token 限制内强调完整陶土花盆、圆形盆沿、土面、锥形盆身、平底和花盆比仙人掌底部更宽；细刺、棱线和局部凹凸仍可能较粗糙。
2. 纹理细节：绿色主体和陶土盆颜色容易学到，白色刺可能更像纹理噪声而非独立几何。
3. 计算耗时：SDS 优化通常比单图 Zero123 更依赖迭代步数，需记录总训练时间和导出时间。
4. 融合方式：导出 textured mesh 后在 Blender 中与 3DGS 背景统一坐标、尺度和光照，再进行漫游渲染。
