# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Skip Layer Guidance WanVideo](#node-241) | `SkipLayerGuidanceWanVideo` | 4 / 0 | `MODEL` |
| [Accumulate](#node-242) | `_AccumulateNode` | 1 / 1 | `ACCUMULATION` |
| [Accumulation to Batch](#node-243) | `_AccumulationToImageBatch` | 3 / 0 | `*` |
| [Batch Ops](#node-244) | `_BatchOps` | 3 / 1 | `*` |
| [Close Tensor Loop](#node-245) | `TensorLoopClose` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Conditional Select](#node-246) | `_ConditionalSelect` | 3 / 0 | `*` |
| [Image Accum State Pack](#node-247) | `_ImageAccumStatePack` | 7 / 1 | `*` · `BOOLEAN` |
| [Image Accum State Unpack](#node-248) | `_ImageAccumStateUnpack` | 1 / 0 | `INT` · `ACCUMULATION` · `*` |
| [Int Operations](#node-249) | `_IntOperations` | 3 / 0 | `INT` · `BOOLEAN` |
| [Open Tensor Loop](#node-250) | `TensorLoopOpen` | 1 / 1 | `FLOW_CONTROL` · `COMFY_MATCHTYPE_V3` · `INT` |

<a name="node-241"></a>

### Skip Layer Guidance WanVideo

工作流标识 `SkipLayerGuidanceWanVideo`　·　菜单 `advanced/guidance`

```mermaid
flowchart LR
    N["Skip Layer Guidance WanVideo"]
    A["model · MODEL<br/>blocks · STRING<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `blocks` | `STRING` | 文本 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-242"></a>

### Accumulate

工作流标识 `_AccumulateNode`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Accumulate"]
    A["to_add · *"] -->|必填| N
    B["accumulation · ACCUMULATION"] -->|可选| N
    N -->|输出| Z["ACCUMULATION"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `to_add` | `*` | 通配类型 |
| 可选 | `accumulation` | `ACCUMULATION` | — |
| 输出 1 | `ACCUMULATION` | `ACCUMULATION` | — |

<a name="node-243"></a>

### Accumulation to Batch

工作流标识 `_AccumulationToImageBatch`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Accumulation to Batch"]
    A["accumulation · ACCUMULATION<br/>overlap_frames · INT<br/>overlap_mode · COMBO"] -->|必填| N
    N -->|输出| Z["result · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `accumulation` | `ACCUMULATION` | — |
| 必填 | `overlap_frames` | `INT` | 整数 |
| 必填 | `overlap_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `result` | `*` | 通配类型 |

<a name="node-244"></a>

### Batch Ops

工作流标识 `_BatchOps`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Batch Ops"]
    A["batch · *<br/>operation · COMBO<br/>amount · INT"] -->|必填| N
    B["batch_b · *"] -->|可选| N
    N -->|输出| Z["output · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch` | `*` | 通配类型 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 必填 | `amount` | `INT` | 整数 |
| 可选 | `batch_b` | `*` | 通配类型 |
| 输出 1 | `output` | `*` | 通配类型 |

<a name="node-245"></a>

### Close Tensor Loop

工作流标识 `TensorLoopClose`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Close Tensor Loop"]
    A["flow_control · FLOW_CONTROL<br/>processed · COMFY_MATCHTYPE_V3<br/>accumulate · BOOLEAN<br/>overlap · COMFY_DYNAMICCOMBO_V3"] -->|必填| N
    B["stop · BOOLEAN"] -->|可选| N
    N -->|输出| Z["output · COMFY_MATCHTYPE_V3"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `flow_control` | `FLOW_CONTROL` | — |
| 必填 | `processed` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `accumulate` | `BOOLEAN` | 布尔值 |
| 必填 | `overlap` | `COMFY_DYNAMICCOMBO_V3` | — |
| 可选 | `stop` | `BOOLEAN` | 接线输入 |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-246"></a>

### Conditional Select

工作流标识 `_ConditionalSelect`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Conditional Select"]
    A["condition · BOOLEAN<br/>value_if_true · *<br/>value_if_false · *"] -->|必填| N
    N -->|输出| Z["result · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `condition` | `BOOLEAN` | 布尔值 |
| 必填 | `value_if_true` | `*` | 通配类型 |
| 必填 | `value_if_false` | `*` | 通配类型 |
| 输出 1 | `result` | `*` | 通配类型 |

<a name="node-247"></a>

### Image Accum State Pack

工作流标识 `_ImageAccumStatePack`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Image Accum State Pack"]
    A["remaining · *<br/>previous_value · *<br/>count · *<br/>open_node_id · *<br/>另有 3 项"] -->|必填| N
    B["accum · ACCUMULATION"] -->|可选| N
    N -->|输出| Z["loop_state · *<br/>should_continue · BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `remaining` | `*` | 通配类型 |
| 必填 | `previous_value` | `*` | 通配类型 |
| 必填 | `count` | `*` | 通配类型 |
| 必填 | `open_node_id` | `*` | 通配类型 |
| 必填 | `total_frames` | `*` | 通配类型 |
| 必填 | `prev_accumulated_count` | `INT` | 整数 |
| 必填 | `blend_overlap` | `INT` | 整数 |
| 可选 | `accum` | `ACCUMULATION` | — |
| 输出 1 | `loop_state` | `*` | 通配类型 |
| 输出 2 | `should_continue` | `BOOLEAN` | 布尔值 |

<a name="node-248"></a>

### Image Accum State Unpack

工作流标识 `_ImageAccumStateUnpack`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Image Accum State Unpack"]
    A["loop_state · *"] -->|必填| N
    N -->|输出| Z["remaining · INT<br/>accumulation · ACCUMULATION<br/>previous_value · *<br/>accumulated_count · INT<br/>另有 3 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `loop_state` | `*` | 通配类型 |
| 输出 1 | `remaining` | `INT` | 整数 |
| 输出 2 | `accumulation` | `ACCUMULATION` | — |
| 输出 3 | `previous_value` | `*` | 通配类型 |
| 输出 4 | `accumulated_count` | `INT` | 整数 |
| 输出 5 | `count` | `INT` | 整数 |
| 输出 6 | `open_node_id` | `*` | 通配类型 |
| 输出 7 | `total_frames` | `INT` | 整数 |

<a name="node-249"></a>

### Int Operations

工作流标识 `_IntOperations`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Int Operations"]
    A["a · INT<br/>b · INT<br/>operation · COMBO"] -->|必填| N
    N -->|输出| Z["INT<br/>BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `a` | `INT` | 整数 |
| 必填 | `b` | `INT` | 整数 |
| 必填 | `operation` | `COMBO` | 下拉选项 |
| 输出 1 | `INT` | `INT` | 整数 |
| 输出 2 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-250"></a>

### Open Tensor Loop

工作流标识 `TensorLoopOpen`　·　菜单 `advanced/looping`

```mermaid
flowchart LR
    N["Open Tensor Loop"]
    A["mode · COMFY_DYNAMICCOMBO_V3"] -->|必填| N
    B["initial_value · COMFY_MATCHTYPE_V3"] -->|可选| N
    N -->|输出| Z["flow_control · FLOW_CONTROL<br/>previous_value · COMFY_MATCHTYPE_V3<br/>accumulated_count · INT<br/>current_iteration · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| 可选 | `initial_value` | `COMFY_MATCHTYPE_V3` | — |
| 输出 1 | `flow_control` | `FLOW_CONTROL` | — |
| 输出 2 | `previous_value` | `COMFY_MATCHTYPE_V3` | — |
| 输出 3 | `accumulated_count` | `INT` | 整数 |
| 输出 4 | `current_iteration` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-24.md)　·　[下一页](ports-26.md)
