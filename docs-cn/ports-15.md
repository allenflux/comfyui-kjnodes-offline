# ComfyUI-KJNodes · 接线图册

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

```mermaid
flowchart LR
    N["Batch Crop From Mask"]
    A["original_images · IMAGE<br/>masks · MASK<br/>crop_size_mult · FLOAT<br/>bbox_smooth_alpha · FLOAT"] -->|必填| N
    N -->|输出| Z["original_images · IMAGE<br/>cropped_images · IMAGE<br/>bboxes · BBOX<br/>width · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Batch Crop From Mask Advanced"]
    A["original_images · IMAGE<br/>masks · MASK<br/>crop_size_mult · FLOAT<br/>bbox_smooth_alpha · FLOAT"] -->|必填| N
    N -->|输出| Z["original_images · IMAGE<br/>cropped_images · IMAGE<br/>cropped_masks · MASK<br/>combined_crop_image · IMAGE<br/>另有 5 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Batch Uncrop"]
    A["original_images · IMAGE<br/>cropped_images · IMAGE<br/>bboxes · BBOX BOUNDING_BOX<br/>border_blending · FLOAT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Batch Uncrop Advanced"]
    A["original_images · IMAGE<br/>cropped_images · IMAGE<br/>cropped_masks · MASK<br/>combined_crop_mask · MASK<br/>另有 5 项"] -->|必填| N
    B["combined_bounding_box · BBOX BOUNDING_BOX"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Bbox To Int"]
    A["bboxes · BBOX BOUNDING_BOX<br/>index · INT"] -->|必填| N
    N -->|输出| Z["x_min · INT<br/>y_min · INT<br/>width · INT<br/>height · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Bbox Visualize"]
    A["images · IMAGE<br/>bboxes · BBOX BOUNDING_BOX<br/>line_width · INT<br/>bbox_format · COMBO"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Blockify Mask"]
    A["masks · MASK<br/>block_size · INT"] -->|必填| N
    B["device · COMBO"] -->|可选| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `block_size` | `INT` | 8 ～ 512 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-148"></a>

### Color To Mask

工作流标识 `ColorToMask`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Color To Mask"]
    A["images · IMAGE<br/>invert · BOOLEAN<br/>red · INT<br/>green · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Consolidate Masks"]
    A["masks · MASK<br/>width · INT<br/>height · INT<br/>padding · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Draw Mask On Image"]
    A["image · IMAGE<br/>mask · MASK<br/>color · STRING"] -->|必填| N
    B["device · COMBO"] -->|可选| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-14.md)　·　[下一页](ports-16.md)
