# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Save Image With Alpha](#node-111) | `SaveImageWithAlpha` | 3 / 0 | 执行终点 |
| [Screencap mss](#node-112) | `Screencap_mss` | 6 / 0 | `IMAGE` |
| [Screencap Stream](#node-113) | `ScreencapStream` | 3 / 0 | `IMAGE` |
| [Shuffle Image Batch](#node-114) | `ShuffleImageBatch` | 2 / 0 | `IMAGE` |
| [Split Image Channels (KJ)](#node-115) | `KJSplitImageChannels` | 1 / 0 | `IMAGE` · `MASK` |
| [Transition Images In Batch](#node-116) | `TransitionImagesInBatch` | 7 / 0 | `IMAGE` |
| [Transition Images Multi](#node-117) | `TransitionImagesMulti` | 8 / 1 | `IMAGE` |
| [Empty Latent Image Custom Presets](#node-118) | `EmptyLatentImageCustomPresets` | 3 / 0 | `LATENT` · `INT` |
| [Empty Latent Image Presets](#node-119) | `EmptyLatentImagePresets` | 3 / 0 | `LATENT` · `INT` |
| [Get Latent Range From Batch](#node-120) | `GetLatentRangeFromBatch` | 3 / 0 | `LATENT` |

<a name="node-111"></a>

### Save Image With Alpha

工作流标识 `SaveImageWithAlpha`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Save Image With Alpha"]
    A["images · IMAGE<br/>mask · MASK<br/>filename_prefix · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `filename_prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-112"></a>

### Screencap mss

工作流标识 `Screencap_mss`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Screencap mss"]
    A["x · INT<br/>y · INT<br/>width · INT<br/>height · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `x` | `INT` | 0 ～ 10000 |
| 必填 | `y` | `INT` | 0 ～ 10000 |
| 必填 | `width` | `INT` | 0 ～ 10000 |
| 必填 | `height` | `INT` | 0 ～ 10000 |
| 必填 | `num_frames` | `INT` | 1 ～ 255 |
| 必填 | `delay` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-113"></a>

### Screencap Stream

工作流标识 `ScreencapStream`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Screencap Stream"]
    A["frame_data · STRING<br/>crop_width · INT<br/>crop_height · INT"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_data` | `STRING` | 文本 |
| 必填 | `crop_width` | `INT` | 1 ～ 16384 |
| 必填 | `crop_height` | `INT` | 1 ～ 16384 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-114"></a>

### Shuffle Image Batch

工作流标识 `ShuffleImageBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Shuffle Image Batch"]
    A["images · IMAGE<br/>seed · INT"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-115"></a>

### Split Image Channels (KJ)

工作流标识 `KJSplitImageChannels`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Split Image Channels (KJ)"]
    A["image · IMAGE"] -->|必填| N
    N -->|输出| Z["red · IMAGE<br/>green · IMAGE<br/>blue · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `red` | `IMAGE` | 图像批次 |
| 输出 2 | `green` | `IMAGE` | 图像批次 |
| 输出 3 | `blue` | `IMAGE` | 图像批次 |
| 输出 4 | `mask` | `MASK` | 遮罩 |

<a name="node-116"></a>

### Transition Images In Batch

工作流标识 `TransitionImagesInBatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Transition Images In Batch"]
    A["images · IMAGE<br/>interpolation · COMBO<br/>transition_type · COMBO<br/>transitioning_frames · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| 必填 | `transition_type` | `COMBO` | 下拉选项 |
| 必填 | `transitioning_frames` | `INT` | 0 ～ 4096 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `CPU` / `GPU` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-117"></a>

### Transition Images Multi

工作流标识 `TransitionImagesMulti`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Transition Images Multi"]
    A["inputcount · INT<br/>image_1 · IMAGE<br/>interpolation · COMBO<br/>transition_type · COMBO<br/>另有 4 项"] -->|必填| N
    B["image_2 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| 必填 | `transition_type` | `COMBO` | 下拉选项 |
| 必填 | `transitioning_frames` | `INT` | 2 ～ 4096 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `reverse` | `BOOLEAN` | 布尔值 |
| 必填 | `device` | `COMBO` | `CPU` / `GPU` |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-118"></a>

### Empty Latent Image Custom Presets

工作流标识 `EmptyLatentImageCustomPresets`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["Empty Latent Image Custom Presets"]
    A["dimensions · COMBO<br/>invert · BOOLEAN<br/>batch_size · INT"] -->|必填| N
    N -->|输出| Z["Latent · LATENT<br/>Width · INT<br/>Height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dimensions` | `COMBO` | 下拉选项 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 输出 1 | `Latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `Width` | `INT` | 整数 |
| 输出 3 | `Height` | `INT` | 整数 |

<a name="node-119"></a>

### Empty Latent Image Presets

工作流标识 `EmptyLatentImagePresets`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["Empty Latent Image Presets"]
    A["dimensions · COMBO<br/>invert · BOOLEAN<br/>batch_size · INT"] -->|必填| N
    N -->|输出| Z["Latent · LATENT<br/>Width · INT<br/>Height · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `dimensions` | `COMBO` | 下拉选项 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 输出 1 | `Latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `Width` | `INT` | 整数 |
| 输出 3 | `Height` | `INT` | 整数 |

<a name="node-120"></a>

### Get Latent Range From Batch

工作流标识 `GetLatentRangeFromBatch`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["Get Latent Range From Batch"]
    A["latents · LATENT<br/>start_index · INT<br/>num_frames · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 必填 | `start_index` | `INT` | -1 ～ 4096 |
| 必填 | `num_frames` | `INT` | -1 ～ 4096 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-11.md)　·　[下一页](ports-13.md)
