# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Uncrop By Mask](#node-91) | `ImageUncropByMask` | 4 / 0 | `IMAGE` |
| [Image Upscale With Model Batched](#node-92) | `ImageUpscaleWithModelBatched` | 3 / 3 | `IMAGE` |
| [ImageBatchRepeatInterleaving](#node-93) | `ImageBatchRepeatInterleaving` | 2 / 1 | `IMAGE` · `MASK` |
| [ImageConcanate](#node-94) | `ImageConcanate` | 4 / 0 | `COMFY_MATCHTYPE_V3` |
| [ImagePad KJ](#node-95) | `ImagePadKJ` | 8 / 3 | `IMAGE` · `MASK` |
| [ImagePass](#node-96) | `ImagePass` | 0 / 1 | `IMAGE` |
| [Insert Image Batch By Indexes](#node-97) | `InsertImageBatchByIndexes` | 3 / 0 | `IMAGE` |
| [Insert Images To Batch Indexed](#node-98) | `InsertImagesToBatchIndexed` | 3 / 1 | `IMAGE` |
| [Load &amp; Resize Image](#node-99) | `LoadAndResizeImage` | 9 / 0 | `IMAGE` · `MASK` · `INT` … |
| [Load Images From Folder (KJ)](#node-100) | `LoadImagesFromFolderKJ` | 4 / 3 | `IMAGE` · `MASK` · `INT` … |

<a name="node-91"></a>

### Image Uncrop By Mask

工作流标识 `ImageUncropByMask`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Uncrop By Mask"]
    A["destination · IMAGE<br/>source · IMAGE<br/>mask · MASK<br/>bbox · BBOX BOUNDING_BOX"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `destination` | `IMAGE` | 图像批次 |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `bbox` | `BBOX,BOUNDING_BOX` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-92"></a>

### Image Upscale With Model Batched

工作流标识 `ImageUpscaleWithModelBatched`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Image Upscale With Model Batched"]
    A["upscale_model · UPSCALE_MODEL<br/>images · IMAGE<br/>per_batch · INT"] -->|必填| N
    B["downscale_ratio · FLOAT<br/>downscale_method · COMBO<br/>precision · COMBO"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model` | `UPSCALE_MODEL` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `per_batch` | `INT` | 1 ～ 4096 |
| 可选 | `downscale_ratio` | `FLOAT` | 0.01 ～ 1.0 |
| 可选 | `downscale_method` | `COMBO` | 下拉选项 |
| 可选 | `precision` | `COMBO` | `float32` / `float16` / `bfloat16` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-93"></a>

### ImageBatchRepeatInterleaving

工作流标识 `ImageBatchRepeatInterleaving`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["ImageBatchRepeatInterleaving"]
    A["images · IMAGE<br/>repeats · INT"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `repeats` | `INT` | 1 ～ 4096 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-94"></a>

### ImageConcanate

工作流标识 `ImageConcanate`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["ImageConcanate"]
    A["image1 · COMFY_MATCHTYPE_V3<br/>image2 · IMAGE MASK<br/>direction · COMBO<br/>match_image_size · BOOLEAN"] -->|必填| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `image2` | `IMAGE,MASK` | — |
| 必填 | `direction` | `COMBO` | 下拉选项 |
| 必填 | `match_image_size` | `BOOLEAN` | 布尔值 |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-95"></a>

### ImagePad KJ

工作流标识 `ImagePadKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["ImagePad KJ"]
    A["image · IMAGE<br/>left · INT<br/>right · INT<br/>top · INT<br/>另有 4 项"] -->|必填| N
    B["mask · MASK<br/>target_width · INT<br/>target_height · INT"] -->|可选| N
    N -->|输出| Z["images · IMAGE<br/>masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `left` | `INT` | 0 ～ 16384 |
| 必填 | `right` | `INT` | 0 ～ 16384 |
| 必填 | `top` | `INT` | 0 ～ 16384 |
| 必填 | `bottom` | `INT` | 0 ～ 16384 |
| 必填 | `extra_padding` | `INT` | 0 ～ 16384 |
| 必填 | `pad_mode` | `COMBO` | 下拉选项 |
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `target_width` | `INT` | 接线输入 |
| 可选 | `target_height` | `INT` | 接线输入 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-96"></a>

### ImagePass

工作流标识 `ImagePass`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["ImagePass"]
    B["image · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-97"></a>

### Insert Image Batch By Indexes

工作流标识 `InsertImageBatchByIndexes`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Insert Image Batch By Indexes"]
    A["images · IMAGE<br/>images_to_insert · IMAGE<br/>insert_indexes · INDEXES"] -->|必填| N
    N -->|输出| Z["images_after_insert · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `images_to_insert` | `IMAGE` | 图像批次 |
| 必填 | `insert_indexes` | `INDEXES` | — |
| 输出 1 | `images_after_insert` | `IMAGE` | 图像批次 |

<a name="node-98"></a>

### Insert Images To Batch Indexed

工作流标识 `InsertImagesToBatchIndexed`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Insert Images To Batch Indexed"]
    A["original_images · IMAGE<br/>images_to_insert · IMAGE<br/>indexes · STRING"] -->|必填| N
    B["mode · COMBO"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `images_to_insert` | `IMAGE` | 图像批次 |
| 必填 | `indexes` | `STRING` | 文本 |
| 可选 | `mode` | `COMBO` | `replace` / `insert` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-99"></a>

### Load &amp; Resize Image

工作流标识 `LoadAndResizeImage`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Load   Resize Image"]
    A["image · COMBO<br/>resize · BOOLEAN<br/>width · INT<br/>height · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>width · INT<br/>height · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `resize` | `BOOLEAN` | 布尔值 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `repeat` | `INT` | 1 ～ 4096 |
| 必填 | `keep_proportion` | `BOOLEAN` | 布尔值 |
| 必填 | `divisible_by` | `INT` | 0 ～ 512 |
| 必填 | `mask_channel` | `COMBO` | 下拉选项 |
| 必填 | `background_color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `image_path` | `STRING` | 文本 |

<a name="node-100"></a>

### Load Images From Folder (KJ)

工作流标识 `LoadImagesFromFolderKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Load Images From Folder (KJ)"]
    A["folder · STRING<br/>width · INT<br/>height · INT<br/>keep_aspect_ratio · COMBO"] -->|必填| N
    B["image_load_cap · INT<br/>start_index · INT<br/>include_subfolders · BOOLEAN"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>count · INT<br/>image_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `folder` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `keep_aspect_ratio` | `COMBO` | 下拉选项 |
| 可选 | `image_load_cap` | `INT` | 整数 |
| 可选 | `start_index` | `INT` | 整数 |
| 可选 | `include_subfolders` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `count` | `INT` | 整数 |
| 输出 4 | `image_path` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
