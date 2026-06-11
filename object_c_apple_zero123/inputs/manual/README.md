# 手工去背景图片放这里

如果你手工去背景，请把结果保存为：

```text
inputs/manual/apple_manual_rgba.png
```

要求：

- 文件必须是 PNG。
- 背景必须透明，也就是图像需要有 alpha 通道。
- 尽量只保留苹果主体，不保留木板、桌面、阴影或白底。
- 苹果不要贴着图片边缘，留一点透明边距即可。

保存好以后，在项目根目录运行：

```powershell
conda run -n myenv python scripts/preprocess_apple.py --input inputs/raw/苹果.jpg --manual-rgba inputs/manual/apple_manual_rgba.png --out-dir inputs/processed --size 512
```

如果 `conda run` 因中文路径编码报错，可以直接用：

```powershell
& "C:\Users\yaoch\miniconda3\envs\myenv\python.exe" scripts/preprocess_apple.py --input inputs/raw/苹果.jpg --manual-rgba inputs/manual/apple_manual_rgba.png --out-dir inputs/processed --size 512
```
