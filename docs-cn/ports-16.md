# ComfyUI-KJNodes · 接线图册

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

```mermaid
flowchart LR
    N["FilterZeroMasksAndCorrespondingImages"]
    A["masks · MASK"] -->|必填| N
    B["original_images · IMAGE"] -->|可选| N
    N -->|输出| Z["non_zero_masks_out · MASK<br/>non_zero_mask_images_out · IMAGE<br/>zero_mask_images_out · IMAGE<br/>zero_mask_images_out_indexes · INDEXES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Get Mask Size   Count"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>width · INT<br/>height · INT<br/>count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Grow Mask With Blur"]
    A["mask · MASK<br/>expand · INT<br/>incremental_expandrate · FLOAT<br/>tapered_corners · BOOLEAN<br/>另有 4 项"] -->|必填| N
    B["fill_holes · BOOLEAN"] -->|可选| N
    N -->|输出| Z["mask · MASK<br/>mask_inverted · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["ImageAndMaskPreview"]
    A["mask_opacity · FLOAT<br/>mask_color · STRING<br/>pass_through · BOOLEAN"] -->|必填| N
    B["image · IMAGE<br/>mask · MASK"] -->|可选| N
    N -->|输出| Z["composite · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Mask Batch Multi"]
    A["inputcount · INT<br/>mask_1 · MASK<br/>mask_2 · MASK"] -->|必填| N
    N -->|输出| Z["masks · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 输出 1 | `masks` | `MASK` | 遮罩 |

<a name="node-156"></a>

### Offset Mask

工作流标识 `OffsetMask`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Offset Mask"]
    A["mask · MASK<br/>x · INT<br/>y · INT<br/>angle · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Remap Mask Range"]
    A["mask · MASK<br/>min · FLOAT<br/>max · FLOAT"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `min` | `FLOAT` | -10.0 ～ 1.0 |
| 必填 | `max` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-158"></a>

### Resize Mask

工作流标识 `ResizeMask`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Resize Mask"]
    A["mask · MASK<br/>width · INT<br/>height · INT<br/>keep_proportions · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>width · INT<br/>height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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

```mermaid
flowchart LR
    N["Round Mask"]
    A["mask · MASK"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-160"></a>

### Separate Masks

工作流标识 `SeparateMasks`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Separate Masks"]
    A["mask · MASK<br/>size_threshold_width · INT<br/>size_threshold_height · INT<br/>mode · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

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
