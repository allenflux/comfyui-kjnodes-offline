# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Crop By Mask Batch](#node-81) | `ImageCropByMaskBatch` | 7 / 0 | `IMAGE` · `MASK` |
| [Image Grab PIL](#node-82) | `ImageGrabPIL` | 6 / 0 | `IMAGE` |
| [Image Grid Composite 2x2](#node-83) | `ImageGridComposite2x2` | 4 / 0 | `IMAGE` |
| [Image Grid Composite 3x3](#node-84) | `ImageGridComposite3x3` | 9 / 0 | `IMAGE` |
| [Image Grid To Batch](#node-85) | `ImageGridtoBatch` | 3 / 0 | `IMAGE` |
| [Image Noise Augmentation](#node-86) | `ImageNoiseAugmentation` | 3 / 0 | `IMAGE` |
| [Image Normalize -1 to 1](#node-87) | `ImageNormalize_Neg1_To_1` | 1 / 0 | `IMAGE` |
| [Image Sharpen KJ](#node-88) | `ImageSharpenKJ` | 2 / 0 | `COMFY_MATCHTYPE_V3` |
| [Image Tensor List](#node-89) | `ImageTensorList` | 2 / 0 | `IMAGE` |
| [Image Transform KJ](#node-90) | `ImageTransformKJ` | 9 / 1 | `COMFY_MATCHTYPE_V3` · `MASK` · `BBOX` … |

<a name="node-81"></a>

### Image Crop By Mask Batch

工作流标识 `ImageCropByMaskBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Crop By Mask Batch"]
    A["image · IMAGE<br/>masks · MASK<br/>width · INT<br/>height · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `masks` | `MASK` | 遮罩 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `padding` | `INT` | 0 ～ 4096 |
| 必填 | `preserve_size` | `BOOLEAN` | 布尔值 |
| 必填 | `bg_color` | `STRING` | 文本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-82"></a>

### Image Grab PIL

工作流标识 `ImageGrabPIL`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Grab PIL"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 4096 |
| 必填 | `y` | `INT` | 0 ～ 4096 |
| 必填 | `width` | `INT` | 0 ～ 4096 |
| 必填 | `height` | `INT` | 0 ～ 4096 |
| 必填 | `num_frames` | `INT` | 1 ～ 255 |
| 必填 | `delay` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-83"></a>

### Image Grid Composite 2x2

工作流标识 `ImageGridComposite2x2`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Grid Composite 2x2"]
    A["image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>image4 · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 必填 | `image3` | `IMAGE` | 图像批次 |
| 必填 | `image4` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-84"></a>

### Image Grid Composite 3x3

工作流标识 `ImageGridComposite3x3`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Grid Composite 3x3"]
    A["image1 · IMAGE<br/>image2 · IMAGE<br/>image3 · IMAGE<br/>image4 · IMAGE<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 必填 | `image3` | `IMAGE` | 图像批次 |
| 必填 | `image4` | `IMAGE` | 图像批次 |
| 必填 | `image5` | `IMAGE` | 图像批次 |
| 必填 | `image6` | `IMAGE` | 图像批次 |
| 必填 | `image7` | `IMAGE` | 图像批次 |
| 必填 | `image8` | `IMAGE` | 图像批次 |
| 必填 | `image9` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-85"></a>

### Image Grid To Batch

工作流标识 `ImageGridtoBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Grid To Batch"]
    A["image · IMAGE<br/>columns · INT<br/>rows · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `columns` | `INT` | 1 ～ 8 |
| 必填 | `rows` | `INT` | 1 ～ 8 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-86"></a>

### Image Noise Augmentation

工作流标识 `ImageNoiseAugmentation`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Noise Augmentation"]
    A["image · IMAGE<br/>noise_aug_strength · FLOAT<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `noise_aug_strength` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-87"></a>

### Image Normalize -1 to 1

工作流标识 `ImageNormalize_Neg1_To_1`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Normalize -1 to 1"]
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

<a name="node-88"></a>

### Image Sharpen KJ

工作流标识 `ImageSharpenKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Sharpen KJ"]
    A["image · COMFY_MATCHTYPE_V3<br/>method · COMFY_DYNAMICCOMBO_V3"] -->|必填| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `method` | `COMFY_DYNAMICCOMBO_V3` | — |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-89"></a>

### Image Tensor List

工作流标识 `ImageTensorList`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Tensor List"]
    A["image1 · IMAGE<br/>image2 · IMAGE"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `IMAGE` | 图像批次 |
| 必填 | `image2` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-90"></a>

### Image Transform KJ

工作流标识 `ImageTransformKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Transform KJ"]
    A["image · COMFY_MATCHTYPE_V3<br/>target_width · INT<br/>target_height · INT<br/>upscale_method · COMBO<br/>另有 5 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3<br/>output_mask · MASK<br/>bbox · BBOX<br/>bbox_mask · MASK<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `target_width` | `INT` | 0 ～ 16384 |
| 必填 | `target_height` | `INT` | 0 ～ 16384 |
| 必填 | `upscale_method` | `COMBO` | 下拉选项 |
| 必填 | `keep_proportion` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `divisible_by` | `INT` | 0 ～ 512 |
| 必填 | `extra_padding` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `invert_crop` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `bboxes` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | 列表 |
| 输出 2 | `output_mask` | `MASK` | 列表 |
| 输出 3 | `bbox` | `BBOX` | 列表 |
| 输出 4 | `bbox_mask` | `MASK` | 列表 |
| 输出 5 | `width` | `INT` | 整数 |
| 输出 6 | `height` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
