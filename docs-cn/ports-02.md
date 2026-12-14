# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [BOOL Constant](#node-11) | `BOOLConstant` | 1 / 0 | `BOOLEAN` |
| [Float Constant](#node-12) | `FloatConstant` | 1 / 0 | `FLOAT` |
| [INT Constant](#node-13) | `INTConstant` | 1 / 0 | `INT` |
| [String Constant](#node-14) | `StringConstant` | 1 / 0 | `STRING` |
| [String Constant Multiline](#node-15) | `StringConstantMultiline` | 2 / 0 | `STRING` |
| [Custom ControlNet Weights Flux From List](#node-16) | `CustomControlNetWeightsFluxFromList` | 1 / 3 | `CONTROL_NET_WEIGHTS` · `TIMESTEP_KEYFRAME` |
| [Create Audio Mask](#node-17) | `CreateAudioMask` | 6 / 0 | `IMAGE` |
| [Create Fade Mask](#node-18) | `CreateFadeMask` | 9 / 0 | `MASK` |
| [Patch Model Patcher Order](#node-19) | `PatchModelPatcherOrder` | 3 / 0 | `MODEL` |
| [TorchCompileCosmosModel](#node-20) | `TorchCompileCosmosModel` | 1 / 0 | `*` |

<a name="node-11"></a>

### BOOL Constant

工作流标识 `BOOLConstant`　·　菜单 `KJNodes/constants`

```mermaid
flowchart LR
    N["BOOL Constant"]
    A["value · BOOLEAN"] -->|必填| N
    N -->|输出| Z["value · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `value` | `BOOLEAN` | 布尔值 |

<a name="node-12"></a>

### Float Constant

工作流标识 `FloatConstant`　·　菜单 `KJNodes/constants`

```mermaid
flowchart LR
    N["Float Constant"]
    A["value · FLOAT"] -->|必填| N
    N -->|输出| Z["value · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `value` | `FLOAT` | 浮点数 |

<a name="node-13"></a>

### INT Constant

工作流标识 `INTConstant`　·　菜单 `KJNodes/constants`

```mermaid
flowchart LR
    N["INT Constant"]
    A["value · INT"] -->|必填| N
    N -->|输出| Z["value · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 输出 1 | `value` | `INT` | 整数 |

<a name="node-14"></a>

### String Constant

工作流标识 `StringConstant`　·　菜单 `KJNodes/constants`

```mermaid
flowchart LR
    N["String Constant"]
    A["string · STRING"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-15"></a>

### String Constant Multiline

工作流标识 `StringConstantMultiline`　·　菜单 `KJNodes/constants`

```mermaid
flowchart LR
    N["String Constant Multiline"]
    A["string · STRING<br/>strip_newlines · BOOLEAN"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 必填 | `strip_newlines` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-16"></a>

### Custom ControlNet Weights Flux From List

工作流标识 `CustomControlNetWeightsFluxFromList`　·　菜单 `KJNodes/controlnet`

```mermaid
flowchart LR
    N["Custom ControlNet Weights Flux From List"]
    A["list_of_floats · FLOAT"] -->|必填| N
    B["uncond_multiplier · FLOAT<br/>cn_extras · CN_WEIGHTS_EXTRAS<br/>autosize · ACNAUTOSIZE"] -->|可选| N
    N -->|输出| Z["CN_WEIGHTS · CONTROL_NET_WEIGHTS<br/>TK_SHORTCUT · TIMESTEP_KEYFRAME"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `list_of_floats` | `FLOAT` | 接线输入 |
| 可选 | `uncond_multiplier` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `cn_extras` | `CN_WEIGHTS_EXTRAS` | — |
| 可选 | `autosize` | `ACNAUTOSIZE` | — |
| 输出 1 | `CN_WEIGHTS` | `CONTROL_NET_WEIGHTS` | — |
| 输出 2 | `TK_SHORTCUT` | `TIMESTEP_KEYFRAME` | — |

<a name="node-17"></a>

### Create Audio Mask

工作流标识 `CreateAudioMask`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["Create Audio Mask"]
    A["invert · BOOLEAN<br/>frames · INT<br/>scale · FLOAT<br/>audio_path · STRING<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 1 ～ 255 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `audio_path` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### Create Fade Mask

工作流标识 `CreateFadeMask`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["Create Fade Mask"]
    A["invert · BOOLEAN<br/>frames · INT<br/>width · INT<br/>height · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 2 ～ 10000 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| 必填 | `start_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `midpoint_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `midpoint_frame` | `INT` | 0 ～ 4096 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-19"></a>

### Patch Model Patcher Order

工作流标识 `PatchModelPatcherOrder`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["Patch Model Patcher Order"]
    A["model · MODEL<br/>patch_order · COMBO<br/>full_load · COMBO"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `patch_order` | `COMBO` | 下拉选项 |
| 必填 | `full_load` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-20"></a>

### TorchCompileCosmosModel

工作流标识 `TorchCompileCosmosModel`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileCosmosModel"]
    A["model · *"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
