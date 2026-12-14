# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Batch Crop From Mask](#node-141) | `BatchCropFromMask` | 4 / 0 | `IMAGE` · `BBOX` · `INT` |
| [Batch Crop From Mask Advanced](#node-142) | `BatchCropFromMaskAdvanced` | 4 / 0 | `IMAGE` · `MASK` · `BBOX` … |
| [Batch Uncrop](#node-143) | `BatchUncrop` | 9 / 0 | `IMAGE` |
| [Batch Uncrop Advanced](#node-144) | `BatchUncropAdvanced` | 9 / 1 | `IMAGE` |
| [Bbox To Int](#node-145) | `BboxToInt` | 2 / 0 | `INT` |
| [Bbox Visualize](#node-146) | `BboxVisualize` | 4 / 0 | `IMAGE` |
| [Blockify Mask](#node-147) | `BlockifyMask` | 2 / 1 | `MASK` |
| [Color To Mask](#node-148) | `ColorToMask` | 7 / 0 | `MASK` |
| [Consolidate Masks](#node-149) | `ConsolidateMasksKJ` | 4 / 0 | `MASK` |
| [Draw Mask On Image](#node-150) | `DrawMaskOnImage` | 3 / 1 | `IMAGE` |

<a name="node-141"></a>

### Batch Crop From Mask

工作流标识 `BatchCropFromMask`　·　菜单 `KJNodes/masking`

![Batch Crop From Mask · 接线图](art/node-141.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `crop_size_mult` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `bbox_smooth_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `original_images` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped_images` | `IMAGE` | 图像批次 |
| 输出 3 | `bboxes` | `BBOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-142"></a>

### Batch Crop From Mask Advanced

工作流标识 `BatchCropFromMaskAdvanced`　·　菜单 `KJNodes/masking`

![Batch Crop From Mask Advanced · 接线图](art/node-142.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `crop_size_mult` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `bbox_smooth_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `original_images` | `IMAGE` | 图像批次 |
| 输出 2 | `cropped_images` | `IMAGE` | 图像批次 |
| 输出 3 | `cropped_masks` | `MASK` | 遮罩 |
| 输出 4 | `combined_crop_image` | `IMAGE` | 图像批次 |
| 输出 5 | `combined_crop_masks` | `MASK` | 遮罩 |
| 输出 6 | `bboxes` | `BBOX` | — |
| 输出 7 | `combined_bounding_box` | `BBOX` | — |
| 输出 8 | `bbox_width` | `INT` | 整数 |
| 输出 9 | `bbox_height` | `INT` | 整数 |

<a name="node-143"></a>

### Batch Uncrop

工作流标识 `BatchUncrop`　·　菜单 `KJNodes/masking`

![Batch Uncrop · 接线图](art/node-143.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `cropped_images` | `IMAGE` | 图像批次 |
| 必填 | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| 必填 | `border_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_rescale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `border_top` | `BOOLEAN` | 布尔值 |
| 必填 | `border_bottom` | `BOOLEAN` | 布尔值 |
| 必填 | `border_left` | `BOOLEAN` | 布尔值 |
| 必填 | `border_right` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-144"></a>

### Batch Uncrop Advanced

工作流标识 `BatchUncropAdvanced`　·　菜单 `KJNodes/masking`

![Batch Uncrop Advanced · 接线图](art/node-144.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `cropped_images` | `IMAGE` | 图像批次 |
| 必填 | `cropped_masks` | `MASK` | 遮罩 |
| 必填 | `combined_crop_mask` | `MASK` | 遮罩 |
| 必填 | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| 必填 | `border_blending` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `crop_rescale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `use_combined_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `use_square_mask` | `BOOLEAN` | 布尔值 |
| 可选 | `combined_bounding_box` | `BBOX,BOUNDING_BOX` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-145"></a>

### Bbox To Int

工作流标识 `BboxToInt`　·　菜单 `KJNodes/masking`

![Bbox To Int · 接线图](art/node-145.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| 必填 | `index` | `INT` | 0 ～ 99999999 |
| 输出 1 | `x_min` | `INT` | 整数 |
| 输出 2 | `y_min` | `INT` | 整数 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `center_x` | `INT` | 整数 |
| 输出 6 | `center_y` | `INT` | 整数 |

<a name="node-146"></a>

### Bbox Visualize

工作流标识 `BboxVisualize`　·　菜单 `KJNodes/masking`

![Bbox Visualize · 接线图](art/node-146.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| 必填 | `line_width` | `INT` | 1 ～ 10 |
| 必填 | `bbox_format` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-147"></a>

### Blockify Mask

工作流标识 `BlockifyMask`　·　菜单 `KJNodes/masking`

![Blockify Mask · 接线图](art/node-147.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `block_size` | `INT` | 8 ～ 512 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-148"></a>

### Color To Mask

工作流标识 `ColorToMask`　·　菜单 `KJNodes/masking`

![Color To Mask · 接线图](art/node-148.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `red` | `INT` | 0 ～ 255 |
| 必填 | `green` | `INT` | 0 ～ 255 |
| 必填 | `blue` | `INT` | 0 ～ 255 |
| 必填 | `threshold` | `INT` | 0 ～ 255 |
| 必填 | `per_batch` | `INT` | 1 ～ 4096 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-149"></a>

### Consolidate Masks

工作流标识 `ConsolidateMasksKJ`　·　菜单 `KJNodes/masking`

![Consolidate Masks · 接线图](art/node-149.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `width` | `INT` | 0 ～ 4096 |
| 必填 | `height` | `INT` | 0 ～ 4096 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-150"></a>

### Draw Mask On Image

工作流标识 `DrawMaskOnImage`　·　菜单 `KJNodes/masking`

![Draw Mask On Image · 接线图](art/node-150.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
