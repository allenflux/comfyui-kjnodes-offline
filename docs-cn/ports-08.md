# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [HDR Preview KJ](#node-71) | `HDRPreviewKJ` | 3 / 2 | `IMAGE` |
| [Image Add Multi](#node-72) | `ImageAddMulti` | 5 / 0 | `IMAGE` |
| [Image Batch Extend With Overlap](#node-73) | `ImageBatchExtendWithOverlap` | 4 / 1 | `IMAGE` |
| [Image Batch Filter](#node-74) | `ImageBatchFilter` | 3 / 1 | `IMAGE` · `STRING` |
| [Image Batch Join With Transition](#node-75) | `ImageBatchJoinWithTransition` | 9 / 0 | `IMAGE` |
| [Image Batch Multi](#node-76) | `ImageBatchMulti` | 2 / 1 | `IMAGE` |
| [Image Concatenate From Batch](#node-77) | `ImageConcatFromBatch` | 4 / 0 | `IMAGE` |
| [Image Concatenate Multi](#node-78) | `ImageConcatMulti` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Image Crop By Mask](#node-79) | `ImageCropByMask` | 2 / 0 | `IMAGE` |
| [Image Crop By Mask And Resize](#node-80) | `ImageCropByMaskAndResize` | 6 / 0 | `IMAGE` · `MASK` · `BBOX` |

<a name="node-71"></a>

### HDR Preview KJ

工作流标识 `HDRPreviewKJ`　·　菜单 `KJNodes/image`

![HDR Preview KJ · 接线图](art/node-071.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `exposure` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `saturation` | `FLOAT` | 0.0 ～ 2.0 |
| 可选 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 可选 | `input_space` | `COMBO` | 下拉选项 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

可作为工作流执行终点。

<a name="node-72"></a>

### Image Add Multi

工作流标识 `ImageAddMulti`　·　菜单 `KJNodes/image`

![Image Add Multi · 接线图](art/node-072.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `image_2` | `IMAGE` | 图像批次 |
| 必填 | `blending` | `COMBO` | 下拉选项 |
| 必填 | `blend_amount` | `FLOAT` | 0 ～ 1 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-73"></a>

### Image Batch Extend With Overlap

工作流标识 `ImageBatchExtendWithOverlap`　·　菜单 `KJNodes/image`

![Image Batch Extend With Overlap · 接线图](art/node-073.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source_images` | `IMAGE` | 图像批次 |
| 必填 | `overlap` | `INT` | 1 ～ 4096 |
| 必填 | `overlap_side` | `COMBO` | 下拉选项 |
| 必填 | `overlap_mode` | `COMBO` | 下拉选项 |
| 可选 | `new_images` | `IMAGE` | 图像批次 |
| 输出 1 | `source_images` | `IMAGE` | 图像批次 |
| 输出 2 | `start_images` | `IMAGE` | 图像批次 |
| 输出 3 | `extended_images` | `IMAGE` | 图像批次 |

<a name="node-74"></a>

### Image Batch Filter

工作流标识 `ImageBatchFilter`　·　菜单 `KJNodes/image`

![Image Batch Filter · 接线图](art/node-074.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `empty_color` | `STRING` | 文本 |
| 必填 | `empty_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `replacement_image` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `removed_indices` | `STRING` | 文本 |

<a name="node-75"></a>

### Image Batch Join With Transition

工作流标识 `ImageBatchJoinWithTransition`　·　菜单 `KJNodes/image`

![Image Batch Join With Transition · 接线图](art/node-075.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_1` | `IMAGE` | 图像批次 |
| 必填 | `images_2` | `IMAGE` | 图像批次 |
| 必填 | `start_index` | `INT` | -10000 ～ 10000 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| 必填 | `transition_type` | `COMBO` | 下拉选项 |
| 必填 | `transitioning_frames` | `INT` | 1 ～ 4096 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `CPU` / `GPU` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-76"></a>

### Image Batch Multi

工作流标识 `ImageBatchMulti`　·　菜单 `KJNodes/image`

![Image Batch Multi · 接线图](art/node-076.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-77"></a>

### Image Concatenate From Batch

工作流标识 `ImageConcatFromBatch`　·　菜单 `KJNodes/image`

![Image Concatenate From Batch · 接线图](art/node-077.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `num_columns` | `INT` | 1 ～ 255 |
| 必填 | `match_image_size` | `BOOLEAN` | 布尔值 |
| 必填 | `max_resolution` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-78"></a>

### Image Concatenate Multi

工作流标识 `ImageConcatMulti`　·　菜单 `KJNodes/image`

![Image Concatenate Multi · 接线图](art/node-078.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `direction` | `COMBO` | 下拉选项 |
| 必填 | `match_image_size` | `BOOLEAN` | 布尔值 |
| 可选 | `image_2` | `IMAGE,MASK` | — |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-79"></a>

### Image Crop By Mask

工作流标识 `ImageCropByMask`　·　菜单 `KJNodes/image`

![Image Crop By Mask · 接线图](art/node-079.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-80"></a>

### Image Crop By Mask And Resize

工作流标识 `ImageCropByMaskAndResize`　·　菜单 `KJNodes/image`

![Image Crop By Mask And Resize · 接线图](art/node-080.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `base_resolution` | `INT` | 0 ～ 16384 |
| 必填 | `padding` | `INT` | 0 ～ 16384 |
| 必填 | `min_crop_resolution` | `INT` | 0 ～ 16384 |
| 必填 | `max_crop_resolution` | `INT` | 0 ～ 16384 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |
| 输出 3 | `bbox` | `BBOX` | — |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-07.md)　·　[下一页](ports-09.md)
