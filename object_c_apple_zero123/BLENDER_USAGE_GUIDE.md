# 物体 C 苹果模型在 Blender 中的使用指南

这份指南对应当前已经导出的物体 C 数据，也就是 Stable Zero123 生成的苹果 textured mesh。Blender 中主要使用导出的 OBJ 模型、MTL 材质文件和 JPG 纹理贴图；训练视频和 checkpoint 只用于检查过程，不需要导入 Blender。

## 1. 要使用哪些文件

从项目根目录看，Blender 需要这一组文件：

```text
threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623/save/it10000-export/
  model.obj
  model_blender.obj
  model.mtl
  texture_kd.jpg
```

其中：

- `model.obj` 是苹果的网格模型，约 43 MB，约 21.35 万顶点、42.70 万面。
- `model_blender.obj` 是给 Blender 修正过面索引格式的 OBJ，推荐优先导入这个文件。
- `model.mtl` 是材质引用文件，里面指定了默认材质和贴图路径。
- `texture_kd.jpg` 是苹果表面的颜色贴图。

OBJ、MTL 和贴图必须保持在同一个文件夹里。不要只复制 OBJ，否则 Blender 可能找不到材质贴图。

可以先用视频预览模型效果：

```text
threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623/save/it10000-test.mp4
threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623/save/it10000-val.mp4
```

## 2. 在 Blender 中导入 OBJ

1. 打开 Blender，新建一个空场景。
2. 删除默认立方体：选中 Cube，按 `X`，选择 `Delete`。
3. 选择菜单：

```text
File > Import > Wavefront (.obj)
```

4. 找到并选择：

```text
threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623/save/it10000-export/model_blender.obj
```

5. 导入选项建议先保持默认：

```text
Forward: -Z Forward
Up: Y Up
Split By Object: on
Split By Group: on
Validate Meshes: on
```

6. 点击 `Import OBJ`。

导入后，如果模型太大、太小或不在视野中，按 `A` 全选，再按小键盘 `.` 聚焦选中物体。没有小键盘时，可以用菜单：

```text
View > Frame Selected
```

## 3. 检查贴图是否正确加载

导入后切到右上角的 `Material Preview` 模式。如果苹果表面能看到红色/黄色纹理，说明 `model.mtl` 和 `texture_kd.jpg` 已经自动加载成功。

如果模型是灰色或没有贴图，手动修复：

1. 选中苹果模型。
2. 打开右侧 `Material Properties`。
3. 找到或新建一个材质，例如 `default`。
4. 打开 `Shader Editor`。
5. 添加图片纹理：

```text
Add > Texture > Image Texture
```

6. 在 Image Texture 节点中打开：

```text
texture_kd.jpg
```

7. 将 `Image Texture` 的 `Color` 连接到 `Principled BSDF` 的 `Base Color`。

当前 `model.mtl` 只记录了颜色贴图：

```text
map_Kd texture_kd.jpg
```

所以在 Blender 中不需要找法线贴图、粗糙度贴图或金属度贴图；这些本来就没有导出。

## 4. 调整位置、比例和朝向

当前模型坐标范围大约是：

```text
X: -0.614 到 0.639
Y: -0.500 到 0.490
Z: -0.424 到 0.441
```

模型中心已经接近原点，整体尺寸约为 `1.25 x 0.99 x 0.86`。导入后通常不需要大幅移动。

推荐先做这几步：

1. 选中苹果模型。
2. 设置原点：

```text
Object > Set Origin > Origin to Geometry
```

3. 应用变换：

```text
Ctrl + A > Rotation & Scale
```

4. 如果要放到桌面、场景或 3DGS 背景中，将苹果移动到地面或目标平面上方。

如果苹果倒了或横着：

- 尝试绕 `X` 轴旋转 `90` 或 `-90` 度。
- 尝试绕 `Z` 轴旋转，让正面朝向相机。
- 调整正确后再次执行 `Ctrl + A > Rotation & Scale`。

## 5. 让模型显示更平滑

这个 OBJ 面数较多，但仍可能看到三角面或局部折痕。可以这样处理：

1. 选中模型。
2. 右键选择：

```text
Shade Smooth
```

3. 打开 `Object Data Properties`，在 `Normals` 或 `Geometry Data` 相关区域启用自动平滑/法线平滑选项。不同 Blender 版本界面名称略有差异。

如果局部出现奇怪黑斑，可以先不要开太强的平滑，或者尝试：

```text
Mesh > Normals > Recalculate Outside
```

快捷键路径：

```text
Edit Mode > A > Shift + N
```

## 6. 简化模型，避免 Blender 卡顿

当前模型约 42.7 万面，日常查看没问题，但如果要和背景、灯光、相机、其他资产一起渲染，建议复制一份后做简化。

推荐做法：

1. 选中苹果。
2. 按 `Shift + D` 复制一份，保留原始模型作为备份。
3. 给复制后的模型添加修改器：

```text
Modifier Properties > Add Modifier > Decimate
```

4. 选择 `Collapse` 模式。
5. 设置 `Ratio`：

```text
0.5   约保留一半面数，质量通常比较稳
0.25  更轻，适合实时预览
0.1   很轻，但可能损失苹果轮廓
```

6. 确认效果后点击 `Apply`。

如果用于最终近景渲染，建议保留 `0.5` 或原始模型；如果只是放在背景里作为小物体，`0.25` 通常够用。

## 7. 和 3DGS 背景或其他场景融合

如果后续要把物体 C 放进背景场景中，建议流程如下：

1. 先导入背景或 3DGS 转换出的场景资产。
2. 再导入苹果 OBJ。
3. 用背景中的桌面、地面或参照物确定苹果大小。
4. 调整苹果位置，让底部接触目标平面。
5. 添加一盏主光和一盏弱补光，避免苹果贴图显得太暗。
6. 放置相机，使用 `Material Preview` 或 `Rendered` 模式检查融合效果。

苹果模型来自单图生成，背面纹理是模型根据先验补全的，不等同于真实拍摄到的背面。做报告或展示时，建议选择一个能体现正面质量的角度，同时可以用旋转视频说明它是生成结果。

## 8. 推荐渲染设置

用于报告截图时，可以用这些简单设置：

```text
Render Engine: Cycles 或 Eevee
Resolution: 1920 x 1080
Camera: Orthographic
Color Management > View Transform: Filmic 或 AgX
Color Management > Look: Medium High Contrast
```

如果只是快速出图，Eevee 更快；如果要更自然的阴影，Cycles 更稳。

建议添加：

- 一个大面积平面作为地面或桌面。
- 一个 Area Light 作为柔和主光。
- 一个弱一点的补光，避免苹果暗面完全黑掉。
- 一个相机正对苹果稍微偏上的角度，突出苹果顶部和整体轮廓。

## 9. 保存和打包

如果要把 Blender 文件发给别人，保存前建议打包外部资源：

```text
File > External Data > Pack Resources
```

这样 `texture_kd.jpg` 会被打进 `.blend` 文件里，不容易丢贴图。

如果不打包，至少保持这个结构不变：

```text
model.obj
model.mtl
texture_kd.jpg
your_scene.blend
```

并在移动文件夹时整体移动。

## 10. 常见问题

### 导入后是灰色的

通常是贴图没有找到。确认 `model_blender.obj`、`model.mtl`、`texture_kd.jpg` 在同一个目录，然后重新导入。也可以按第 3 节手动接入 `texture_kd.jpg`。

### 模型看起来很黑

可能是灯光不足或视图模式问题。切到 `Material Preview`，或者在场景里添加 Area Light。也可以在材质里稍微提高 `Roughness`，让表面不要反光过硬。

### 模型太卡

使用第 6 节的 `Decimate` 修改器做一份简化版。原始模型保留用于最终近景，简化模型用于布景和预览。

### 苹果背面不够真实

这是单图到 3D 的正常局限。因为原始输入只有一张苹果正面图，背面纹理和形状由 Zero123/threestudio 的先验补全。展示时尽量说明这是单图生成资产。

### 贴图路径丢失

打开 `.blend` 后使用：

```text
File > External Data > Find Missing Files
```

选择包含 `texture_kd.jpg` 的文件夹：

```text
threestudio/outputs/object_c_apple/stable_zero123_apple@20260608-233623/save/it10000-export/
```

## 11. 最短可执行流程

如果只想最快把物体 C 放进 Blender：

1. 打开 Blender，删除默认 Cube。
2. `File > Import > Wavefront (.obj)`。
3. 选择 `model_blender.obj`。
4. 切到 `Material Preview` 检查贴图。
5. `Object > Set Origin > Origin to Geometry`。
6. `Ctrl + A > Rotation & Scale`。
7. 右键 `Shade Smooth`。
8. 根据场景缩放、移动、摆放。
9. `File > External Data > Pack Resources`。
10. 保存 `.blend`。
