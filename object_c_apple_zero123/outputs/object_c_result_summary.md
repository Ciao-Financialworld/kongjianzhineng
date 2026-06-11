# Object C Apple Zero123 Result Summary

- Experiment directory: `/home3/yaocb/kongjianzhineng/threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623`
- Checked at: `2026-06-09T10:36:53`
- Mesh found: `yes`
- Material file found: `yes`
- Texture/image found: `yes`
- Video found: `yes`
- Checkpoint found: `yes`

## Suggested Report Wording

本实验将单张苹果照片先处理为透明背景 RGBA 输入图，再使用 threestudio 中的 Stable Zero123 配置进行单图到 3D 生成。训练完成后导出 textured mesh，后续可在 Blender 中与 3DGS 背景场景统一渲染。

## mesh

| path | size_mb | modified_at |
| --- | ---: | --- |
| `save/it10000-export/model.obj` | 43.359 | `2026-06-09T10:36:52` |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |

## material

| path | size_mb | modified_at |
| --- | ---: | --- |
| `save/it10000-export/model.mtl` | 0.0 | `2026-06-09T10:36:49` |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |

## texture_or_image

| path | size_mb | modified_at |
| --- | ---: | --- |
| `save/it10000-export/texture_kd.jpg` | 0.62 | `2026-06-09T10:36:49` |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |
| `save/all_training_images.png` | 0.015 | `2026-06-08T23:36:39` |
| `code/extern/ldm_zero123/modules/image_degradation/utils/test.png` | 0.421 | `2026-06-08T23:36:23` |
| `code/load/images/apple_rgba.png` | 0.251 | `2026-06-08T23:36:23` |

## video

| path | size_mb | modified_at |
| --- | ---: | --- |
| `save/it10000-test.mp4` | 0.648 | `2026-06-09T10:34:05` |
| `save/it10000-val.mp4` | 0.251 | `2026-06-09T01:38:21` |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |
| `save/it9900-val.mp4` | 0.24 | `2026-06-09T01:37:09` |
| `save/it9800-val.mp4` | 0.252 | `2026-06-09T01:35:57` |
| `save/it9700-val.mp4` | 0.247 | `2026-06-09T01:34:45` |
| `save/it9600-val.mp4` | 0.244 | `2026-06-09T01:33:33` |
| `save/it9500-val.mp4` | 0.251 | `2026-06-09T01:32:21` |
| `save/it9400-val.mp4` | 0.249 | `2026-06-09T01:31:09` |
| `save/it9300-val.mp4` | 0.258 | `2026-06-09T01:29:57` |
| `save/it9200-val.mp4` | 0.244 | `2026-06-09T01:28:44` |
| `save/it9100-val.mp4` | 0.247 | `2026-06-09T01:27:32` |
| `save/it9000-val.mp4` | 0.252 | `2026-06-09T01:26:18` |
| `save/it8900-val.mp4` | 0.257 | `2026-06-09T01:25:05` |
| `save/it8800-val.mp4` | 0.249 | `2026-06-09T01:23:53` |
| `save/it8700-val.mp4` | 0.247 | `2026-06-09T01:22:41` |
| `save/it8600-val.mp4` | 0.254 | `2026-06-09T01:21:28` |
| `save/it8500-val.mp4` | 0.243 | `2026-06-09T01:20:16` |
| `save/it8400-val.mp4` | 0.246 | `2026-06-09T01:19:03` |
| `save/it8300-val.mp4` | 0.25 | `2026-06-09T01:17:50` |
| `save/it8200-val.mp4` | 0.245 | `2026-06-09T01:16:38` |
| `save/it8100-val.mp4` | 0.243 | `2026-06-09T01:15:25` |
| `save/it8000-val.mp4` | 0.251 | `2026-06-09T01:14:13` |
| `save/it7900-val.mp4` | 0.25 | `2026-06-09T01:13:01` |
| `save/it7800-val.mp4` | 0.248 | `2026-06-09T01:11:49` |
| `save/it7700-val.mp4` | 0.255 | `2026-06-09T01:10:37` |
| `save/it7600-val.mp4` | 0.255 | `2026-06-09T01:09:25` |
| `save/it7500-val.mp4` | 0.242 | `2026-06-09T01:08:13` |
| `save/it7400-val.mp4` | 0.249 | `2026-06-09T01:07:01` |
| `save/it7300-val.mp4` | 0.243 | `2026-06-09T01:05:49` |

## checkpoint

| path | size_mb | modified_at |
| --- | ---: | --- |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |
| `ckpts/last.ckpt` | 144.528 | `2026-06-09T01:38:17` |
| `ckpts/epoch=0-step=10000.ckpt` | 144.528 | `2026-06-09T01:38:17` |
| `ckpts/epoch=0-step=9900.ckpt` | 144.528 | `2026-06-09T01:37:05` |
| `ckpts/epoch=0-step=9800.ckpt` | 144.528 | `2026-06-09T01:35:53` |
| `ckpts/epoch=0-step=9700.ckpt` | 144.528 | `2026-06-09T01:34:41` |
| `ckpts/epoch=0-step=9600.ckpt` | 144.528 | `2026-06-09T01:33:29` |
| `ckpts/epoch=0-step=9500.ckpt` | 144.528 | `2026-06-09T01:32:16` |
| `ckpts/epoch=0-step=9400.ckpt` | 144.528 | `2026-06-09T01:31:04` |
| `ckpts/epoch=0-step=9300.ckpt` | 144.528 | `2026-06-09T01:29:52` |
| `ckpts/epoch=0-step=9200.ckpt` | 144.528 | `2026-06-09T01:28:40` |
| `ckpts/epoch=0-step=9100.ckpt` | 144.528 | `2026-06-09T01:27:27` |
| `ckpts/epoch=0-step=9000.ckpt` | 144.528 | `2026-06-09T01:26:14` |
| `ckpts/epoch=0-step=8900.ckpt` | 144.528 | `2026-06-09T01:25:01` |
| `ckpts/epoch=0-step=8800.ckpt` | 144.528 | `2026-06-09T01:23:49` |
| `ckpts/epoch=0-step=8700.ckpt` | 144.528 | `2026-06-09T01:22:36` |
| `ckpts/epoch=0-step=8600.ckpt` | 144.528 | `2026-06-09T01:21:23` |
| `ckpts/epoch=0-step=8500.ckpt` | 144.528 | `2026-06-09T01:20:11` |
| `ckpts/epoch=0-step=8400.ckpt` | 144.528 | `2026-06-09T01:18:58` |
| `ckpts/epoch=0-step=8300.ckpt` | 144.528 | `2026-06-09T01:17:46` |
| `ckpts/epoch=0-step=8200.ckpt` | 144.528 | `2026-06-09T01:16:33` |
| `ckpts/epoch=0-step=8100.ckpt` | 144.528 | `2026-06-09T01:15:21` |
| `ckpts/epoch=0-step=8000.ckpt` | 144.528 | `2026-06-09T01:14:08` |
| `ckpts/epoch=0-step=7900.ckpt` | 144.528 | `2026-06-09T01:12:56` |
| `ckpts/epoch=0-step=7800.ckpt` | 144.528 | `2026-06-09T01:11:44` |
| `ckpts/epoch=0-step=7700.ckpt` | 144.528 | `2026-06-09T01:10:32` |
| `ckpts/epoch=0-step=7600.ckpt` | 144.528 | `2026-06-09T01:09:21` |
| `ckpts/epoch=0-step=7500.ckpt` | 144.528 | `2026-06-09T01:08:09` |
| `ckpts/epoch=0-step=7400.ckpt` | 144.528 | `2026-06-09T01:06:56` |
| `ckpts/epoch=0-step=7300.ckpt` | 144.528 | `2026-06-09T01:05:44` |

## log_or_config

| path | size_mb | modified_at |
| --- | ---: | --- |
| `tb_logs/version_0/events.out.tfevents.1780932983.user-MS03-CE0-000.396613.0` | 24.266 | `2026-06-09T01:38:18` |
| `tb_logs/version_0/hparams.yaml` | 0.0 | `2026-06-08T23:36:39` |
| `configs/raw.yaml` | 0.004 | `2026-06-08T23:36:23` |
| `configs/parsed.yaml` | 0.004 | `2026-06-08T23:36:23` |
| `code/requirements-dev.txt` | 0.0 | `2026-06-08T23:36:23` |
| `code/docker/compose.yaml` | 0.001 | `2026-06-08T23:36:23` |
| `code/configs/latentnerf.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/instructnerf2nerf.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/experimental/unified-guidance/prolificdreamer.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/prolificdreamer.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/prolificdreamer-geometry.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/latentnerf-refine.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/experimental/imagecondition_zero123nerf.yaml` | 0.004 | `2026-06-08T23:36:23` |
| `code/configs/debugging/stablediffusion.yaml` | 0.001 | `2026-06-08T23:36:23` |
| `code/configs/debugging/instructpix2pix.yaml` | 0.0 | `2026-06-08T23:36:23` |
| `code/configs/sjc.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/gradio/sjc.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/fantasia3d.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/experimental/prolificdreamer-importance.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/dreamfusion-sd.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/dreamfusion-sd-eff.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/control4d-static.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/zero123.yaml` | 0.004 | `2026-06-08T23:36:23` |
| `code/configs/zero123-geometry.yaml` | 0.004 | `2026-06-08T23:36:23` |
| `code/configs/sketchshape.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/prolificdreamer-scene-hifa.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/magic3d-refine-sd.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/magic3d-coarse-if.yaml` | 0.002 | `2026-06-08T23:36:23` |
| `code/configs/magic123-hifa-refine-sd.yaml` | 0.003 | `2026-06-08T23:36:23` |
| `code/configs/gradio/textmesh-if.yaml` | 0.002 | `2026-06-08T23:36:23` |
