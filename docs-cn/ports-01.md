# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [AppendInstanceDiffusionTracking](#node-1) | `AppendInstanceDiffusionTracking` | 2 / 2 | `TRACKING` · `STRING` |
| [CreateInstanceDiffusionTracking](#node-2) | `CreateInstanceDiffusionTracking` | 8 / 2 | `TRACKING` · `STRING` · `INT` |
| [DrawInstanceDiffusionTracking](#node-3) | `DrawInstanceDiffusionTracking` | 6 / 0 | `IMAGE` |
| [AudioConcatenate](#node-4) | `AudioConcatenate` | 3 / 0 | `AUDIO` |
| [ImageTransformByNormalizedAmplitude](#node-5) | `ImageTransformByNormalizedAmplitude` | 6 / 0 | `IMAGE` |
| [NormalizedAmplitudeToFloatList](#node-6) | `NormalizedAmplitudeToFloatList` | 1 / 0 | `FLOAT` |
| [NormalizedAmplitudeToMask](#node-7) | `NormalizedAmplitudeToMask` | 9 / 0 | `MASK` |
| [OffsetMaskByNormalizedAmplitude](#node-8) | `OffsetMaskByNormalizedAmplitude` | 6 / 0 | `MASK` |
| [PlaySoundKJ](#node-9) | `PlaySoundKJ` | 4 / 2 | `*` |
| [Sound Reactive](#node-10) | `SoundReactive` | 6 / 0 | `FLOAT` · `INT` |

<a name="node-1"></a>

### AppendInstanceDiffusionTracking

工作流标识 `AppendInstanceDiffusionTracking`　·　菜单 `KJNodes/InstanceDiffusion`

```mermaid
flowchart LR
    N["AppendInstanceDiffusionTracking"]
    A["tracking_1 · TRACKING<br/>tracking_2 · TRACKING"] -->|必填| N
    B["prompt_1 · STRING<br/>prompt_2 · STRING"] -->|可选| N
    N -->|输出| Z["tracking · TRACKING<br/>prompt · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `tracking_1` | `TRACKING` | 接线输入 |
| 必填 | `tracking_2` | `TRACKING` | 接线输入 |
| 可选 | `prompt_1` | `STRING` | 接线输入 |
| 可选 | `prompt_2` | `STRING` | 接线输入 |
| 输出 1 | `tracking` | `TRACKING` | — |
| 输出 2 | `prompt` | `STRING` | 文本 |

<a name="node-2"></a>

### CreateInstanceDiffusionTracking

工作流标识 `CreateInstanceDiffusionTracking`　·　菜单 `KJNodes/InstanceDiffusion`

```mermaid
flowchart LR
    N["CreateInstanceDiffusionTracking"]
    A["coordinates · STRING<br/>width · INT<br/>height · INT<br/>bbox_width · INT<br/>另有 4 项"] -->|必填| N
    B["size_multiplier · FLOAT<br/>fit_in_frame · BOOLEAN"] -->|可选| N
    N -->|输出| Z["tracking · TRACKING<br/>prompt · STRING<br/>width · INT<br/>height · INT<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `bbox_width` | `INT` | 16 ～ 4096 |
| 必填 | `bbox_height` | `INT` | 16 ～ 4096 |
| 必填 | `class_name` | `STRING` | 文本 |
| 必填 | `class_id` | `INT` | 0 ～ 255 |
| 必填 | `prompt` | `STRING` | 文本 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 可选 | `fit_in_frame` | `BOOLEAN` | 布尔值 |
| 输出 1 | `tracking` | `TRACKING` | — |
| 输出 2 | `prompt` | `STRING` | 文本 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `bbox_width` | `INT` | 整数 |
| 输出 6 | `bbox_height` | `INT` | 整数 |

<a name="node-3"></a>

### DrawInstanceDiffusionTracking

工作流标识 `DrawInstanceDiffusionTracking`　·　菜单 `KJNodes/InstanceDiffusion`

```mermaid
flowchart LR
    N["DrawInstanceDiffusionTracking"]
    A["image · IMAGE<br/>tracking · TRACKING<br/>box_line_width · INT<br/>draw_text · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `tracking` | `TRACKING` | 接线输入 |
| 必填 | `box_line_width` | `INT` | 1 ～ 10 |
| 必填 | `draw_text` | `BOOLEAN` | 布尔值 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 整数 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-4"></a>

### AudioConcatenate

工作流标识 `AudioConcatenate`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["AudioConcatenate"]
    A["audio1 · AUDIO<br/>audio2 · AUDIO<br/>direction · COMBO"] -->|必填| N
    N -->|输出| Z["AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio1` | `AUDIO` | 音频 |
| 必填 | `audio2` | `AUDIO` | 音频 |
| 必填 | `direction` | `COMBO` | `right` / `left` |
| 输出 1 | `AUDIO` | `AUDIO` | 音频 |

<a name="node-5"></a>

### ImageTransformByNormalizedAmplitude

工作流标识 `ImageTransformByNormalizedAmplitude`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["ImageTransformByNormalizedAmplitude"]
    A["normalized_amp · NORMALIZED_AMPLITUDE<br/>zoom_scale · FLOAT<br/>x_offset · INT<br/>y_offset · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| 必填 | `zoom_scale` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `x_offset` | `INT` | -16383 ～ 16384 |
| 必填 | `y_offset` | `INT` | -16383 ～ 16384 |
| 必填 | `cumulative` | `BOOLEAN` | 布尔值 |
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### NormalizedAmplitudeToFloatList

工作流标识 `NormalizedAmplitudeToFloatList`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["NormalizedAmplitudeToFloatList"]
    A["normalized_amp · NORMALIZED_AMPLITUDE"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-7"></a>

### NormalizedAmplitudeToMask

工作流标识 `NormalizedAmplitudeToMask`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["NormalizedAmplitudeToMask"]
    A["normalized_amp · NORMALIZED_AMPLITUDE<br/>width · INT<br/>height · INT<br/>frame_offset · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `frame_offset` | `INT` | -255 ～ 255 |
| 必填 | `location_x` | `INT` | 0 ～ 4096 |
| 必填 | `location_y` | `INT` | 0 ～ 4096 |
| 必填 | `size` | `INT` | 8 ～ 4096 |
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `color` | `COMBO` | 下拉选项 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-8"></a>

### OffsetMaskByNormalizedAmplitude

工作流标识 `OffsetMaskByNormalizedAmplitude`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["OffsetMaskByNormalizedAmplitude"]
    A["normalized_amp · NORMALIZED_AMPLITUDE<br/>mask · MASK<br/>x · INT<br/>y · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `x` | `INT` | -4096 ～ 16384 |
| 必填 | `y` | `INT` | -4096 ～ 16384 |
| 必填 | `rotate` | `BOOLEAN` | 布尔值 |
| 必填 | `angle_multiplier` | `FLOAT` | -1.0 ～ 1.0 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-9"></a>

### PlaySoundKJ

工作流标识 `PlaySoundKJ`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["PlaySoundKJ"]
    A["audio_path · STRING<br/>mode · COMBO<br/>volume · FLOAT<br/>duration · FLOAT"] -->|必填| N
    B["any_input · *<br/>audio · AUDIO"] -->|可选| N
    N -->|输出| Z["any_output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_path` | `STRING` | 文本 |
| 必填 | `mode` | `COMBO` | 下拉选项 |
| 必填 | `volume` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `duration` | `FLOAT` | 0.0 ～ 300.0 |
| 可选 | `any_input` | `*` | 通配类型 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `any_output` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-10"></a>

### Sound Reactive

工作流标识 `SoundReactive`　·　菜单 `KJNodes/audio`

```mermaid
flowchart LR
    N["Sound Reactive"]
    A["sound_level · FLOAT<br/>start_range_hz · INT<br/>end_range_hz · INT<br/>multiplier · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["sound_level · FLOAT<br/>sound_level_int · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sound_level` | `FLOAT` | 0.0 ～ 99999 |
| 必填 | `start_range_hz` | `INT` | 0 ～ 9999 |
| 必填 | `end_range_hz` | `INT` | 0 ～ 9999 |
| 必填 | `multiplier` | `FLOAT` | 0.01 ～ 99999 |
| 必填 | `smoothing_factor` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sound_level` | `FLOAT` | 浮点数 |
| 输出 2 | `sound_level_int` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
