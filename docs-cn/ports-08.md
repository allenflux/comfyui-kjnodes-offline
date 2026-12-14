# ComfyUI-KJNodes · 接线图册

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

```mermaid
flowchart LR
    N["HDR Preview KJ"]
    A["image · IMAGE<br/>exposure · FLOAT<br/>saturation · FLOAT"] -->|必填| N
    B["fps · FLOAT<br/>input_space · COMBO"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Add Multi"]
    A["inputcount · INT<br/>image_1 · IMAGE<br/>image_2 · IMAGE<br/>blending · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Batch Extend With Overlap"]
    A["source_images · IMAGE<br/>overlap · INT<br/>overlap_side · COMBO<br/>overlap_mode · COMBO"] -->|必填| N
    B["new_images · IMAGE"] -->|可选| N
    N -->|输出| Z["source_images · IMAGE<br/>start_images · IMAGE<br/>extended_images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Batch Filter"]
    A["images · IMAGE<br/>empty_color · STRING<br/>empty_threshold · FLOAT"] -->|必填| N
    B["replacement_image · IMAGE"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>removed_indices · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Batch Join With Transition"]
    A["images_1 · IMAGE<br/>images_2 · IMAGE<br/>start_index · INT<br/>interpolation · COMBO<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Batch Multi"]
    A["inputcount · INT<br/>image_1 · IMAGE"] -->|必填| N
    B["image_2 · IMAGE"] -->|可选| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-77"></a>

### Image Concatenate From Batch

工作流标识 `ImageConcatFromBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Concatenate From Batch"]
    A["images · IMAGE<br/>num_columns · INT<br/>match_image_size · BOOLEAN<br/>max_resolution · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Concatenate Multi"]
    A["inputcount · INT<br/>image_1 · COMFY_MATCHTYPE_V3<br/>direction · COMBO<br/>match_image_size · BOOLEAN"] -->|必填| N
    B["image_2 · IMAGE MASK"] -->|可选| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Image Crop By Mask"]
    A["image · IMAGE<br/>mask · MASK"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-80"></a>

### Image Crop By Mask And Resize

工作流标识 `ImageCropByMaskAndResize`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Crop By Mask And Resize"]
    A["image · IMAGE<br/>mask · MASK<br/>base_resolution · INT<br/>padding · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK<br/>bbox · BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
