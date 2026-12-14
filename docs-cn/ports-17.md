# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Split Bboxes](#node-161) | `SplitBboxes` | 2 / 0 | `BBOX` |
| [Conditioning Multi Combine](#node-162) | `ConditioningMultiCombine` | 4 / 0 | `CONDITIONING` · `INT` |
| [ConditioningSetMaskAndCombine](#node-163) | `ConditioningSetMaskAndCombine` | 9 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine3](#node-164) | `ConditioningSetMaskAndCombine3` | 13 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine4](#node-165) | `ConditioningSetMaskAndCombine4` | 17 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine5](#node-166) | `ConditioningSetMaskAndCombine5` | 21 / 0 | `CONDITIONING` |
| [Create Fade Mask Advanced](#node-167) | `CreateFadeMaskAdvanced` | 6 / 0 | `MASK` |
| [Create Fluid Mask](#node-168) | `CreateFluidMask` | 9 / 0 | `IMAGE` · `MASK` |
| [Create Gradient Mask](#node-169) | `CreateGradientMask` | 4 / 0 | `MASK` |
| [Create Magic Mask](#node-170) | `CreateMagicMask` | 7 / 0 | `MASK` |

<a name="node-161"></a>

### Split Bboxes

工作流标识 `SplitBboxes`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Split Bboxes"]
    A["bboxes · BBOX BOUNDING_BOX<br/>index · INT"] -->|必填| N
    N -->|输出| Z["bboxes_a · BBOX<br/>bboxes_b · BBOX"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| 必填 | `index` | `INT` | 0 ～ 99999999 |
| 输出 1 | `bboxes_a` | `BBOX` | — |
| 输出 2 | `bboxes_b` | `BBOX` | — |

<a name="node-162"></a>

### Conditioning Multi Combine

工作流标识 `ConditioningMultiCombine`　·　菜单 `KJNodes/masking/conditioning`

```mermaid
flowchart LR
    N["Conditioning Multi Combine"]
    A["inputcount · INT<br/>operation · COMBO<br/>conditioning_1 · CONDITIONING<br/>conditioning_2 · CONDITIONING"] -->|必填| N
    N -->|输出| Z["combined · CONDITIONING<br/>inputcount · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 20 |
| 必填 | `operation` | `COMBO` | `combine` / `concat` |
| 必填 | `conditioning_1` | `CONDITIONING` | 条件数据 |
| 必填 | `conditioning_2` | `CONDITIONING` | 条件数据 |
| 输出 1 | `combined` | `CONDITIONING` | 条件数据 |
| 输出 2 | `inputcount` | `INT` | 整数 |

<a name="node-163"></a>

### ConditioningSetMaskAndCombine

工作流标识 `ConditioningSetMaskAndCombine`　·　菜单 `KJNodes/masking/conditioning`

```mermaid
flowchart LR
    N["ConditioningSetMaskAndCombine"]
    A["positive_1 · CONDITIONING<br/>negative_1 · CONDITIONING<br/>positive_2 · CONDITIONING<br/>negative_2 · CONDITIONING<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["combined_positive · CONDITIONING<br/>combined_negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_1` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_1` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_2` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_2` | `CONDITIONING` | 条件数据 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 必填 | `mask_1_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_2_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `set_cond_area` | `COMBO` | 下拉选项 |
| 输出 1 | `combined_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `combined_negative` | `CONDITIONING` | 条件数据 |

<a name="node-164"></a>

### ConditioningSetMaskAndCombine3

工作流标识 `ConditioningSetMaskAndCombine3`　·　菜单 `KJNodes/masking/conditioning`

```mermaid
flowchart LR
    N["ConditioningSetMaskAndCombine3"]
    A["positive_1 · CONDITIONING<br/>negative_1 · CONDITIONING<br/>positive_2 · CONDITIONING<br/>negative_2 · CONDITIONING<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["combined_positive · CONDITIONING<br/>combined_negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_1` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_1` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_2` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_2` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_3` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_3` | `CONDITIONING` | 条件数据 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 必填 | `mask_3` | `MASK` | 遮罩 |
| 必填 | `mask_1_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_2_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_3_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `set_cond_area` | `COMBO` | 下拉选项 |
| 输出 1 | `combined_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `combined_negative` | `CONDITIONING` | 条件数据 |

<a name="node-165"></a>

### ConditioningSetMaskAndCombine4

工作流标识 `ConditioningSetMaskAndCombine4`　·　菜单 `KJNodes/masking/conditioning`

```mermaid
flowchart LR
    N["ConditioningSetMaskAndCombine4"]
    A["positive_1 · CONDITIONING<br/>negative_1 · CONDITIONING<br/>positive_2 · CONDITIONING<br/>negative_2 · CONDITIONING<br/>另有 13 项"] -->|必填| N
    N -->|输出| Z["combined_positive · CONDITIONING<br/>combined_negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_1` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_1` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_2` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_2` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_3` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_3` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_4` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_4` | `CONDITIONING` | 条件数据 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 必填 | `mask_3` | `MASK` | 遮罩 |
| 必填 | `mask_4` | `MASK` | 遮罩 |
| 必填 | `mask_1_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_2_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_3_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_4_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `set_cond_area` | `COMBO` | 下拉选项 |
| 输出 1 | `combined_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `combined_negative` | `CONDITIONING` | 条件数据 |

<a name="node-166"></a>

### ConditioningSetMaskAndCombine5

工作流标识 `ConditioningSetMaskAndCombine5`　·　菜单 `KJNodes/masking/conditioning`

```mermaid
flowchart LR
    N["ConditioningSetMaskAndCombine5"]
    A["positive_1 · CONDITIONING<br/>negative_1 · CONDITIONING<br/>positive_2 · CONDITIONING<br/>negative_2 · CONDITIONING<br/>另有 17 项"] -->|必填| N
    N -->|输出| Z["combined_positive · CONDITIONING<br/>combined_negative · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive_1` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_1` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_2` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_2` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_3` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_3` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_4` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_4` | `CONDITIONING` | 条件数据 |
| 必填 | `positive_5` | `CONDITIONING` | 条件数据 |
| 必填 | `negative_5` | `CONDITIONING` | 条件数据 |
| 必填 | `mask_1` | `MASK` | 遮罩 |
| 必填 | `mask_2` | `MASK` | 遮罩 |
| 必填 | `mask_3` | `MASK` | 遮罩 |
| 必填 | `mask_4` | `MASK` | 遮罩 |
| 必填 | `mask_5` | `MASK` | 遮罩 |
| 必填 | `mask_1_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_2_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_3_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_4_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `mask_5_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `set_cond_area` | `COMBO` | 下拉选项 |
| 输出 1 | `combined_positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `combined_negative` | `CONDITIONING` | 条件数据 |

<a name="node-167"></a>

### Create Fade Mask Advanced

工作流标识 `CreateFadeMaskAdvanced`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Fade Mask Advanced"]
    A["points_string · STRING<br/>invert · BOOLEAN<br/>frames · INT<br/>width · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `points_string` | `STRING` | 文本 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 2 ～ 10000 |
| 必填 | `width` | `INT` | 1 ～ 4096 |
| 必填 | `height` | `INT` | 1 ～ 4096 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `none` / `default_to_black` |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-168"></a>

### Create Fluid Mask

工作流标识 `CreateFluidMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Fluid Mask"]
    A["invert · BOOLEAN<br/>frames · INT<br/>width · INT<br/>height · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["IMAGE<br/>MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 1 ～ 4096 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `inflow_count` | `INT` | 0 ～ 255 |
| 必填 | `inflow_velocity` | `INT` | 0 ～ 255 |
| 必填 | `inflow_radius` | `INT` | 0 ～ 255 |
| 必填 | `inflow_padding` | `INT` | 0 ～ 255 |
| 必填 | `inflow_duration` | `INT` | 0 ～ 255 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-169"></a>

### Create Gradient Mask

工作流标识 `CreateGradientMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Gradient Mask"]
    A["invert · BOOLEAN<br/>frames · INT<br/>width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 0 ～ 255 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-170"></a>

### Create Magic Mask

工作流标识 `CreateMagicMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Magic Mask"]
    A["frames · INT<br/>depth · INT<br/>distortion · FLOAT<br/>seed · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>mask_inverted · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `INT` | 2 ～ 4096 |
| 必填 | `depth` | `INT` | 1 ～ 500 |
| 必填 | `distortion` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `seed` | `INT` | 0 ～ 99999999 |
| 必填 | `transitions` | `INT` | 1 ～ 20 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_inverted` | `MASK` | 遮罩 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-16.md)　·　[下一页](ports-18.md)
