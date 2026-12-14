# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Webcam Capture CV2](#node-51) | `WebcamCaptureCV2` | 6 / 0 | `IMAGE` |
| [Apply RifleXRoPE HunuyanVideo](#node-52) | `ApplyRifleXRoPE_HunuyanVideo` | 3 / 0 | `MODEL` |
| [Hunyuan Video Block Lora Select](#node-53) | `HunyuanVideoBlockLoraSelect` | 60 / 0 | `SELECTEDDITBLOCKS` |
| [HunyuanVideo Encode Keyframes To Cond](#node-54) | `HunyuanVideoEncodeKeyframesToCond` | 10 / 1 | `MODEL` · `CONDITIONING` · `LATENT` |
| [Leapfusion Hunyuan I2V Patcher](#node-55) | `LeapfusionHunyuanI2VPatcher` | 6 / 0 | `MODEL` |
| [BBOX to Bounding Box KJ](#node-56) | `BBOXToBoundingBoxKJ` | 3 / 0 | `BOUNDING_BOX` |
| [Color Match](#node-57) | `ColorMatch` | 3 / 2 | `IMAGE` |
| [ColorMatchV2](#node-58) | `ColorMatchV2` | 5 / 0 | `IMAGE` |
| [Create Gradient From Coords](#node-59) | `CreateGradientFromCoords` | 6 / 0 | `IMAGE` |
| [Create Shape Image On Path](#node-60) | `CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |

<a name="node-51"></a>

### Webcam Capture CV2

工作流标识 `WebcamCaptureCV2`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Webcam Capture CV2"]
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
| 必填 | `cam_index` | `INT` | 0 ～ 255 |
| 必填 | `release` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-52"></a>

### Apply RifleXRoPE HunuyanVideo

工作流标识 `ApplyRifleXRoPE_HunuyanVideo`　·　菜单 `KJNodes/hunyuanvideo`

```mermaid
flowchart LR
    N["Apply RifleXRoPE HunuyanVideo"]
    A["model · MODEL<br/>latent · LATENT<br/>k · INT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `k` | `INT` | 1 ～ 100 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-53"></a>

### Hunyuan Video Block Lora Select

工作流标识 `HunyuanVideoBlockLoraSelect`　·　菜单 `KJNodes/hunyuanvideo`

```mermaid
flowchart LR
    N["Hunyuan Video Block Lora Select"]
    A["double_blocks.0. · FLOAT<br/>double_blocks.1. · FLOAT<br/>double_blocks.2. · FLOAT<br/>double_blocks.3. · FLOAT<br/>另有 56 项"] -->|必填| N
    N -->|输出| Z["blocks · SELECTEDDITBLOCKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `double_blocks.0.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.1.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.2.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.3.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.4.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.5.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.6.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.7.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.8.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.9.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.10.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.11.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.12.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.13.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.14.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.15.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.16.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.17.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.18.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `double_blocks.19.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.0.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.1.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.2.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.3.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.4.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.5.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.6.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.7.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.8.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.9.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.10.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.11.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.12.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.13.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.14.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.15.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.16.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.17.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.18.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.19.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.20.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.21.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.22.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.23.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.24.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.25.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.26.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.27.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.28.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.29.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.30.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.31.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.32.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.33.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.34.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.35.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.36.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.37.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.38.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `single_blocks.39.` | `FLOAT` | 0.0 ～ 1000.0 |
| 输出 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-54"></a>

### HunyuanVideo Encode Keyframes To Cond

工作流标识 `HunyuanVideoEncodeKeyframesToCond`　·　菜单 `KJNodes/hunyuanvideo`

```mermaid
flowchart LR
    N["HunyuanVideo Encode Keyframes To Cond"]
    A["model · MODEL<br/>positive · CONDITIONING<br/>vae · VAE<br/>start_frame · IMAGE<br/>另有 6 项"] -->|必填| N
    B["negative · CONDITIONING"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `start_frame` | `IMAGE` | 图像批次 |
| 必填 | `end_frame` | `IMAGE` | 图像批次 |
| 必填 | `num_frames` | `INT` | 2 ～ 4096 |
| 必填 | `tile_size` | `INT` | 64 ～ 4096 |
| 必填 | `overlap` | `INT` | 0 ～ 4096 |
| 必填 | `temporal_size` | `INT` | 8 ～ 4096 |
| 必填 | `temporal_overlap` | `INT` | 4 ～ 4096 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 3 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 4 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-55"></a>

### Leapfusion Hunyuan I2V Patcher

工作流标识 `LeapfusionHunyuanI2VPatcher`　·　菜单 `KJNodes/hunyuanvideo`

```mermaid
flowchart LR
    N["Leapfusion Hunyuan I2V Patcher"]
    A["model · MODEL<br/>latent · LATENT<br/>index · INT<br/>start_percent · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `index` | `INT` | -1 ～ 1000 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-56"></a>

### BBOX to Bounding Box KJ

工作流标识 `BBOXToBoundingBoxKJ`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["BBOX to Bounding Box KJ"]
    A["bbox · BBOX<br/>bbox_format · COMBO<br/>index · INT"] -->|必填| N
    N -->|输出| Z["bounding_box · BOUNDING_BOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bbox` | `BBOX` | — |
| 必填 | `bbox_format` | `COMBO` | 下拉选项 |
| 必填 | `index` | `INT` | 0 ～ 4096 |
| 输出 1 | `bounding_box` | `BOUNDING_BOX` | — |

<a name="node-57"></a>

### Color Match

工作流标识 `ColorMatch`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Color Match"]
    A["image_ref · IMAGE<br/>image_target · IMAGE<br/>method · COMBO"] -->|必填| N
    B["strength · FLOAT<br/>multithread · BOOLEAN"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_ref` | `IMAGE` | 图像批次 |
| 必填 | `image_target` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | `mkl` / `hm` / `reinhard` / `mvgd` / `hm-mvgd-hm` / `hm-mkl-hm` |
| 可选 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `multithread` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-58"></a>

### ColorMatchV2

工作流标识 `ColorMatchV2`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["ColorMatchV2"]
    A["image_target · IMAGE<br/>image_ref · IMAGE<br/>method · COMBO<br/>strength · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_target` | `IMAGE` | 图像批次 |
| 必填 | `image_ref` | `IMAGE` | 图像批次 |
| 必填 | `method` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `multithread` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-59"></a>

### Create Gradient From Coords

工作流标识 `CreateGradientFromCoords`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Create Gradient From Coords"]
    A["coordinates · STRING<br/>frame_width · INT<br/>frame_height · INT<br/>start_color · STRING<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `start_color` | `STRING` | 文本 |
| 必填 | `end_color` | `STRING` | 文本 |
| 必填 | `multiplier` | `FLOAT` | 0.01 ～ 100.0 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-60"></a>

### Create Shape Image On Path

工作流标识 `CreateShapeImageOnPath`　·　菜单 `KJNodes/image`

```mermaid
flowchart LR
    N["Create Shape Image On Path"]
    A["shape · COMBO<br/>coordinates · STRING<br/>frame_width · INT<br/>frame_height · INT<br/>另有 6 项"] -->|必填| N
    B["size_multiplier · FLOAT<br/>trailing · FLOAT<br/>border_width · INT<br/>border_color · STRING"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `shape_width` | `INT` | 2 ～ 4096 |
| 必填 | `shape_height` | `INT` | 2 ～ 4096 |
| 必填 | `shape_color` | `STRING` | 文本 |
| 必填 | `bg_color` | `STRING` | 文本 |
| 必填 | `blur_radius` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `intensity` | `FLOAT` | 0.01 ～ 100.0 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 可选 | `trailing` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `border_width` | `INT` | 0 ～ 100 |
| 可选 | `border_color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
