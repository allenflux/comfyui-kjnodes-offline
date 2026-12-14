# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [FilterZeroMasksAndCorrespondingImages](#node-151) | `FilterZeroMasksAndCorrespondingImages` | 1 / 1 | `MASK` · `IMAGE` · `INDEXES` |
| [Get Mask Size &amp; Count](#node-152) | `GetMaskSizeAndCount` | 1 / 0 | `MASK` · `INT` |
| [Grow Mask With Blur](#node-153) | `GrowMaskWithBlur` | 8 / 1 | `MASK` |
| [ImageAndMaskPreview](#node-154) | `ImageAndMaskPreview` | 3 / 2 | `IMAGE` |
| [Mask Batch Multi](#node-155) | `MaskBatchMulti` | 3 / 0 | `MASK` |
| [Offset Mask](#node-156) | `OffsetMask` | 8 / 0 | `MASK` |
| [Remap Mask Range](#node-157) | `RemapMaskRange` | 3 / 0 | `MASK` |
| [Resize Mask](#node-158) | `ResizeMask` | 6 / 0 | `MASK` · `INT` |
| [Round Mask](#node-159) | `RoundMask` | 1 / 0 | `MASK` |
| [Separate Masks](#node-160) | `SeparateMasks` | 5 / 0 | `MASK` |

<a name="node-151"></a>

### FilterZeroMasksAndCorrespondingImages

工作流标识 `FilterZeroMasksAndCorrespondingImages`　·　菜单 `KJNodes/masking`

![FilterZeroMasksAndCorrespondingImages · 接线图](art/node-151.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 可选 | `original_images` | `IMAGE` | 图像批次 |
| 输出 1 | `non_zero_masks_out` | `MASK` | 遮罩 |
| 输出 2 | `non_zero_mask_images_out` | `IMAGE` | 图像批次 |
| 输出 3 | `zero_mask_images_out` | `IMAGE` | 图像批次 |
| 输出 4 | `zero_mask_images_out_indexes` | `INDEXES` | — |

<a name="node-152"></a>

### Get Mask Size &amp; Count

工作流标识 `GetMaskSizeAndCount`　·　菜单 `KJNodes/masking`

![Get Mask Size & Count · 接线图](art/node-152.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `count` | `INT` | 整数 |

<a name="node-153"></a>

### Grow Mask With Blur

工作流标识 `GrowMaskWithBlur`　·　菜单 `KJNodes/masking`

![Grow Mask With Blur · 接线图](art/node-153.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `expand` | `INT` | -16384 ～ 16384 |
| 必填 | `incremental_expandrate` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `tapered_corners` | `BOOLEAN` | 布尔值 |
| 必填 | `flip_input` | `BOOLEAN` | 布尔值 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `lerp_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `decay_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `fill_holes` | `BOOLEAN` | 布尔值 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_inverted` | `MASK` | 遮罩 |

<a name="node-154"></a>

### ImageAndMaskPreview

工作流标识 `ImageAndMaskPreview`　·　菜单 `KJNodes/masking`

![ImageAndMaskPreview · 接线图](art/node-154.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask_opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `mask_color` | `STRING` | 文本 |
| 必填 | `pass_through` | `BOOLEAN` | 布尔值 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `composite` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-155"></a>

### Mask Batch Multi

工作流标识 `MaskBatchMulti`　·　菜单 `KJNodes/masking`

![Mask Batch Multi · 接线图](art/node-155.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-156"></a>

### Offset Mask

工作流标识 `OffsetMask`　·　菜单 `KJNodes/masking`

![Offset Mask · 接线图](art/node-156.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `x` | `INT` | -4096 ～ 16384 |
| 必填 | `y` | `INT` | -4096 ～ 16384 |
| 必填 | `angle` | `INT` | -360 ～ 360 |
| 必填 | `duplication_factor` | `INT` | 1 ～ 1000 |
| 必填 | `roll` | `BOOLEAN` | 布尔值 |
| 必填 | `incremental` | `BOOLEAN` | 布尔值 |
| 必填 | `padding_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-157"></a>

### Remap Mask Range

工作流标识 `RemapMaskRange`　·　菜单 `KJNodes/masking`

![Remap Mask Range · 接线图](art/node-157.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `min` | `FLOAT` | -10.0 ～ 1.0 |
| 必填 | `max` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-158"></a>

### Resize Mask

工作流标识 `ResizeMask`　·　菜单 `KJNodes/masking`

![Resize Mask · 接线图](art/node-158.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `keep_proportions` | `BOOLEAN` | 布尔值 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 必填 | `crop` | `COMBO` | 下拉选项 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

<a name="node-159"></a>

### Round Mask

工作流标识 `RoundMask`　·　菜单 `KJNodes/masking`

![Round Mask · 接线图](art/node-159.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-160"></a>

### Separate Masks

工作流标识 `SeparateMasks`　·　菜单 `KJNodes/masking`

![Separate Masks · 接线图](art/node-160.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `size_threshold_width` | `INT` | 0.0 ～ 4096 |
| 必填 | `size_threshold_height` | `INT` | 0.0 ～ 4096 |
| 必填 | `mode` | `COMBO` | `convex_polygons` / `area` / `box` |
| 必填 | `max_poly_points` | `INT` | 3 ～ 32 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-15.md)　·　[下一页](ports-17.md)
