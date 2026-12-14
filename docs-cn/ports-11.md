# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Merge Image Channels](#node-101) | `MergeImageChannels` | 3 / 1 | `IMAGE` |
| [Pad Image Batch Interleaved](#node-102) | `PadImageBatchInterleaved` | 4 / 0 | `IMAGE` · `MASK` |
| [Preview Animation](#node-103) | `PreviewAnimation` | 1 / 2 | 执行终点 |
| [Random Image From Batch](#node-104) | `RandomImageFromBatch` | 8 / 0 | `COMFY_MATCHTYPE_V3` |
| [Remap Image Range](#node-105) | `RemapImageRange` | 4 / 0 | `IMAGE` |
| [Replace Images In Batch](#node-106) | `ReplaceImagesInBatch` | 1 / 4 | `IMAGE` · `MASK` |
| [Resize Image (deprecated)](#node-107) | `ImageResizeKJ` | 6 / 2 | `IMAGE` · `INT` |
| [Resize Image v2](#node-108) | `ImageResizeKJv2` | 8 / 2 | `IMAGE` · `INT` · `MASK` |
| [Reverse Image Batch](#node-109) | `ReverseImageBatch` | 1 / 0 | `IMAGE` |
| [Save Image KJ](#node-110) | `SaveImageKJ` | 3 / 2 | `STRING` |

<a name="node-101"></a>

### Merge Image Channels

工作流标识 `MergeImageChannels`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Merge Image Channels"]
    A["red · IMAGE<br/>green · IMAGE<br/>blue · IMAGE"] -->|必填| N
    B["alpha · MASK"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `red` | `IMAGE` | 图像批次 |
| 必填 | `green` | `IMAGE` | 图像批次 |
| 必填 | `blue` | `IMAGE` | 图像批次 |
| 可选 | `alpha` | `MASK` | 遮罩 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-102"></a>

### Pad Image Batch Interleaved

工作流标识 `PadImageBatchInterleaved`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Pad Image Batch Interleaved"]
    A["images · IMAGE<br/>empty_frames_per_image · INT<br/>pad_frame_value · FLOAT<br/>add_after_last · BOOLEAN"] -->|必填| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `empty_frames_per_image` | `INT` | 0 ～ 4096 |
| 必填 | `pad_frame_value` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `add_after_last` | `BOOLEAN` | 布尔值 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-103"></a>

### Preview Animation

工作流标识 `PreviewAnimation`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Preview Animation"]
    A["fps · FLOAT"] -->|必填| N
    B["images · IMAGE<br/>masks · MASK"] -->|可选| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `fps` | `FLOAT` | 0.01 ～ 1000.0 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `masks` | `MASK` | 遮罩 |

可作为工作流执行终点。

<a name="node-104"></a>

### Random Image From Batch

工作流标识 `RandomImageFromBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Random Image From Batch"]
    A["input · COMFY_MATCHTYPE_V3<br/>start_index · INT<br/>end_index · INT<br/>num_frames · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `start_index` | `INT` | -4096 ～ 4096 |
| 必填 | `end_index` | `INT` | -4096 ～ 4096 |
| 必填 | `num_frames` | `INT` | 1 ～ 4096 |
| 必填 | `randomness` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `min_distance` | `INT` | 0 ～ 4096 |
| 必填 | `max_distance` | `INT` | 0 ～ 4096 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-105"></a>

### Remap Image Range

工作流标识 `RemapImageRange`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Remap Image Range"]
    A["image · IMAGE<br/>min · FLOAT<br/>max · FLOAT<br/>clamp · BOOLEAN"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `min` | `FLOAT` | -10.0 ～ 1.0 |
| 必填 | `max` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `clamp` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-106"></a>

### Replace Images In Batch

工作流标识 `ReplaceImagesInBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Replace Images In Batch"]
    A["start_index · INT"] -->|必填| N
    B["original_images · IMAGE<br/>replacement_images · IMAGE<br/>original_masks · MASK<br/>replacement_masks · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_index` | `INT` | 0 ～ 4096 |
| 可选 | `original_images` | `IMAGE` | 图像批次 |
| 可选 | `replacement_images` | `IMAGE` | 图像批次 |
| 可选 | `original_masks` | `MASK` | 遮罩 |
| 可选 | `replacement_masks` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-107"></a>

### Resize Image (deprecated)

工作流标识 `ImageResizeKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Resize Image (deprecated)"]
    A["image · IMAGE<br/>width · INT<br/>height · INT<br/>upscale_method · COMBO<br/>另有 2 项"] -->|必填| N
    B["get_image_size · IMAGE<br/>crop · COMBO"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 必填 | `keep_proportion` | `BOOLEAN` | 布尔值 |
| 必填 | `divisible_by` | `INT` | 0 ～ 512 |
| 可选 | `get_image_size` | `IMAGE` | 图像批次 |
| 可选 | `crop` | `COMBO` | 下拉选项 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |

<a name="node-108"></a>

### Resize Image v2

工作流标识 `ImageResizeKJv2`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Resize Image v2"]
    A["image · IMAGE<br/>width · INT<br/>height · INT<br/>upscale_method · COMBO<br/>另有 4 项"] -->|必填| N
    B["mask · MASK<br/>device · COMBO"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>width · INT<br/>height · INT<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` / `nvidia_rtx_vsr` |
| 必填 | `keep_proportion` | `COMBO` | 下拉选项 |
| 必填 | `pad_color` | `STRING` | 文本 |
| 必填 | `crop_position` | `COMBO` | 下拉选项 |
| 必填 | `divisible_by` | `INT` | 0 ～ 512 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `device` | `COMBO` | `cpu` / `gpu` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `mask` | `MASK` | 遮罩 |

<a name="node-109"></a>

### Reverse Image Batch

工作流标识 `ReverseImageBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Reverse Image Batch"]
    A["images · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-110"></a>

### Save Image KJ

工作流标识 `SaveImageKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Save Image KJ"]
    A["images · IMAGE<br/>filename_prefix · STRING<br/>output_folder · STRING"] -->|必填| N
    B["caption_file_extension · STRING<br/>caption · STRING"] -->|可选| N
    N -->|输出| Z["filename · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `output_folder` | `STRING` | 文本 |
| 可选 | `caption_file_extension` | `STRING` | 文本 |
| 可选 | `caption` | `STRING` | 接线输入 |
| 输出 1 | `filename` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
