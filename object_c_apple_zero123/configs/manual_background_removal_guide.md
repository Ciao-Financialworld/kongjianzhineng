# 手工去背景建议

这张苹果照片的背景是木纹板，颜色和苹果顶部浅黄色区域比较接近。自动抠图虽然能得到可用版本，但如果你希望服务器训练更稳，建议手工去背景。

当前项目中已经有一张 GPT Image 清洁图：

```text
inputs/manual/apple_gpt_image.png
```

它视觉上是棋盘格背景，但文件实际是 RGB，不含透明 alpha。项目已经将它转换成真正透明的 `inputs/processed/apple_rgba.png`。

## 最推荐的手工标准

- 只保留苹果主体。
- 顶部浅黄色凹陷要保留，不要误删。
- 底部接触阴影和木纹桌面要删除。
- 边缘可以稍微柔和，但不要有大块木纹残留。
- 输出为透明 PNG，不要导出成白底 JPG。

## 可用工具

- Photoshop：选择主体后，用“选择并遮住”修边，导出 PNG。
- remove.bg / Canva / Photopea：自动去背景后手工擦除残留木纹。
- PowerPoint：删除背景后另存为 PNG，适合快速版本，但边缘可能粗糙。

## 放置位置

把手工结果放到：

```text
inputs/manual/apple_manual_rgba.png
```

然后运行：

```powershell
conda run -n myenv python scripts/preprocess_apple.py --input inputs/raw/苹果.jpg --manual-rgba inputs/manual/apple_manual_rgba.png --out-dir inputs/processed --size 512
```

脚本会把手工 PNG 统一转成服务器训练使用的：

```text
inputs/processed/apple_rgba.png
```

服务器命令仍然不需要改，因为服务器只读取 `inputs/processed/apple_rgba.png`。
