# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Model Save KJ](#node-251) | `ModelSaveKJ` | 3 / 0 | 执行终点 |
| [Set Shakker Labs Union ControlNet Type](#node-252) | `SetShakkerLabsUnionControlNetType` | 2 / 0 | `CONTROL_NET` |
| [LTXVAddGuidesFromBatch](#node-253) | `LTXVAddGuidesFromBatch` | 6 / 0 | `CONDITIONING` · `LATENT` |
| [AddNoiseToTrackPath](#node-254) | `AddNoiseToTrackPath` | 6 / 0 | `TRACKS` |
| [GetTrackRange](#node-255) | `GetTrackRange` | 3 / 0 | `TRACKS` |
| [WanImageToVideoSVIPro](#node-256) | `WanImageToVideoSVIPro` | 5 / 1 | `CONDITIONING` · `LATENT` |
| [Image Pad For Outpaint Masked](#node-257) | `ImagePadForOutpaintMasked` | 6 / 1 | `IMAGE` · `MASK` |
| [Image Pad For Outpaint Target Size](#node-258) | `ImagePadForOutpaintTargetSize` | 5 / 1 | `IMAGE` · `MASK` |
| [Image Prep For ICLora](#node-259) | `ImagePrepForICLora` | 4 / 3 | `IMAGE` · `MASK` |
| [While Loop Close](#node-260) | `_WhileLoopClose` | 2 / 5 | `*` |

<a name="node-251"></a>

### Model Save KJ

工作流标识 `ModelSaveKJ`　·　菜单 `advanced/model_merging`

```mermaid
flowchart LR
    N["Model Save KJ"]
    A["model · MODEL<br/>filename_prefix · STRING<br/>model_key_prefix · STRING"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `model_key_prefix` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-252"></a>

### Set Shakker Labs Union ControlNet Type

工作流标识 `SetShakkerLabsUnionControlNetType`　·　菜单 `conditioning/controlnet`

```mermaid
flowchart LR
    N["Set Shakker Labs Union ControlNet Type"]
    A["control_net · CONTROL_NET<br/>type · COMBO"] -->|必填| N
    N -->|输出| Z["CONTROL_NET"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `control_net` | `CONTROL_NET` | 控制网络 |
| 必填 | `type` | `COMBO` | 下拉选项 |
| 输出 1 | `CONTROL_NET` | `CONTROL_NET` | 控制网络 |

<a name="node-253"></a>

### LTXVAddGuidesFromBatch

工作流标识 `LTXVAddGuidesFromBatch`　·　菜单 `conditioning/ltxv`

```mermaid
flowchart LR
    N["LTXVAddGuidesFromBatch"]
    A["positive · CONDITIONING<br/>negative · CONDITIONING<br/>vae · VAE<br/>latent · LATENT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-254"></a>

### AddNoiseToTrackPath

工作流标识 `AddNoiseToTrackPath`　·　菜单 `conditioning/video_models`

```mermaid
flowchart LR
    N["AddNoiseToTrackPath"]
    A["tracks · TRACKS<br/>strength · FLOAT<br/>seed · INT<br/>noise_x_ratio · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["TRACKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tracks` | `TRACKS` | — |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `noise_x_ratio` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `noise_y_ratio` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `noise_temporal_ratio` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `TRACKS` | `TRACKS` | — |

<a name="node-255"></a>

### GetTrackRange

工作流标识 `GetTrackRange`　·　菜单 `conditioning/video_models`

```mermaid
flowchart LR
    N["GetTrackRange"]
    A["tracks · TRACKS<br/>start_index · INT<br/>num_frames · INT"] -->|必填| N
    N -->|输出| Z["TRACKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tracks` | `TRACKS` | — |
| 必填 | `start_index` | `INT` | -10000 ～ 10000 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 输出 1 | `TRACKS` | `TRACKS` | — |

<a name="node-256"></a>

### WanImageToVideoSVIPro

工作流标识 `WanImageToVideoSVIPro`　·　菜单 `conditioning/video_models`

```mermaid
flowchart LR
    N["WanImageToVideoSVIPro"]
    A["positive · CONDITIONING<br/>negative · CONDITIONING<br/>length · INT<br/>anchor_samples · LATENT<br/>另有 1 项"] -->|必填| N
    B["prev_samples · LATENT"] -->|可选| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `length` | `INT` | 1 ～ 16384 |
| 必填 | `anchor_samples` | `LATENT` | 潜空间样本 |
| 必填 | `motion_latent_count` | `INT` | 0 ～ 128 |
| 可选 | `prev_samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-257"></a>

### Image Pad For Outpaint Masked

工作流标识 `ImagePadForOutpaintMasked`　·　菜单 `image`

```mermaid
flowchart LR
    N["Image Pad For Outpaint Masked"]
    A["image · IMAGE<br/>left · INT<br/>top · INT<br/>right · INT<br/>另有 2 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `left` | `INT` | 0 ～ 16384 |
| 必填 | `top` | `INT` | 0 ～ 16384 |
| 必填 | `right` | `INT` | 0 ～ 16384 |
| 必填 | `bottom` | `INT` | 0 ～ 16384 |
| 必填 | `feathering` | `INT` | 0 ～ 16384 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-258"></a>

### Image Pad For Outpaint Target Size

工作流标识 `ImagePadForOutpaintTargetSize`　·　菜单 `image`

```mermaid
flowchart LR
    N["Image Pad For Outpaint Target Size"]
    A["image · IMAGE<br/>target_width · INT<br/>target_height · INT<br/>feathering · INT<br/>另有 1 项"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `target_width` | `INT` | 0 ～ 16384 |
| 必填 | `target_height` | `INT` | 0 ～ 16384 |
| 必填 | `feathering` | `INT` | 0 ～ 16384 |
| 必填 | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-259"></a>

### Image Prep For ICLora

工作流标识 `ImagePrepForICLora`　·　菜单 `image`

```mermaid
flowchart LR
    N["Image Prep For ICLora"]
    A["reference_image · IMAGE<br/>output_width · INT<br/>output_height · INT<br/>border_width · INT"] -->|必填| N
    B["latent_image · IMAGE<br/>latent_mask · MASK<br/>reference_mask · MASK"] -->|可选| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `reference_image` | `IMAGE` | 图像批次 |
| 必填 | `output_width` | `INT` | 1 ～ 4096 |
| 必填 | `output_height` | `INT` | 1 ～ 4096 |
| 必填 | `border_width` | `INT` | 0 ～ 4096 |
| 可选 | `latent_image` | `IMAGE` | 图像批次 |
| 可选 | `latent_mask` | `MASK` | 遮罩 |
| 可选 | `reference_mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-260"></a>

### While Loop Close

工作流标识 `_WhileLoopClose`　·　菜单 `looping`

```mermaid
flowchart LR
    N["While Loop Close"]
    A["flow_control · FLOW_CONTROL<br/>condition · BOOLEAN"] -->|必填| N
    B["initial_value0 · *<br/>initial_value1 · *<br/>initial_value2 · *<br/>initial_value3 · *<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["value0 · *<br/>value1 · *<br/>value2 · *<br/>value3 · *<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `flow_control` | `FLOW_CONTROL` | — |
| 必填 | `condition` | `BOOLEAN` | 接线输入 |
| 可选 | `initial_value0` | `*` | 通配类型 |
| 可选 | `initial_value1` | `*` | 通配类型 |
| 可选 | `initial_value2` | `*` | 通配类型 |
| 可选 | `initial_value3` | `*` | 通配类型 |
| 可选 | `initial_value4` | `*` | 通配类型 |
| 输出 1 | `value0` | `*` | 通配类型 |
| 输出 2 | `value1` | `*` | 通配类型 |
| 输出 3 | `value2` | `*` | 通配类型 |
| 输出 4 | `value3` | `*` | 通配类型 |
| 输出 5 | `value4` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-25.md)　·　[下一页](ports-27.md)
