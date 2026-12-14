# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [TorchCompileLTXModel](#node-21) | `TorchCompileLTXModel` | 1 / 0 | `*` |
| [TorchCompileModelFluxAdvanced](#node-22) | `TorchCompileModelFluxAdvanced` | 1 / 0 | `*` |
| [TorchCompileModelHyVideo](#node-23) | `TorchCompileModelHyVideo` | 1 / 0 | `*` |
| [TorchCompileModelQwenImage](#node-24) | `TorchCompileModelQwenImage` | 1 / 0 | `*` |
| [TorchCompileModelWanVideo](#node-25) | `TorchCompileModelWanVideo` | 1 / 0 | `*` |
| [WanVideo Tea Cache (native)](#node-26) | `WanVideoTeaCacheKJ` | 6 / 0 | `MODEL` |
| [CFG Zero Star/Init](#node-27) | `CFGZeroStarAndInit` | 3 / 0 | `MODEL` |
| [CheckpointPerturbWeights](#node-28) | `CheckpointPerturbWeights` | 5 / 0 | `MODEL` |
| [Fast Preview](#node-29) | `FastPreview` | 3 / 0 | 执行终点 |
| [Fast Preview Batch](#node-30) | `FastPreviewBatch` | 4 / 0 | 执行终点 |

<a name="node-21"></a>

### TorchCompileLTXModel

工作流标识 `TorchCompileLTXModel`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileLTXModel"]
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

<a name="node-22"></a>

### TorchCompileModelFluxAdvanced

工作流标识 `TorchCompileModelFluxAdvanced`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileModelFluxAdvanced"]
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

<a name="node-23"></a>

### TorchCompileModelHyVideo

工作流标识 `TorchCompileModelHyVideo`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileModelHyVideo"]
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

<a name="node-24"></a>

### TorchCompileModelQwenImage

工作流标识 `TorchCompileModelQwenImage`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileModelQwenImage"]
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

<a name="node-25"></a>

### TorchCompileModelWanVideo

工作流标识 `TorchCompileModelWanVideo`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["TorchCompileModelWanVideo"]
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

<a name="node-26"></a>

### WanVideo Tea Cache (native)

工作流标识 `WanVideoTeaCacheKJ`　·　菜单 `KJNodes/deprecated`

```mermaid
flowchart LR
    N["WanVideo Tea Cache (native)"]
    A["model · MODEL<br/>rel_l1_thresh · FLOAT<br/>start_percent · FLOAT<br/>end_percent · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `rel_l1_thresh` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `cache_device` | `COMBO` | 下拉选项 |
| 必填 | `coefficients` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-27"></a>

### CFG Zero Star/Init

工作流标识 `CFGZeroStarAndInit`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["CFG Zero Star/Init"]
    A["model · MODEL<br/>use_zero_init · BOOLEAN<br/>zero_init_steps · INT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `use_zero_init` | `BOOLEAN` | 布尔值 |
| 必填 | `zero_init_steps` | `INT` | 整数 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-28"></a>

### CheckpointPerturbWeights

工作流标识 `CheckpointPerturbWeights`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["CheckpointPerturbWeights"]
    A["model · MODEL<br/>joint_blocks · FLOAT<br/>final_layer · FLOAT<br/>rest_of_the_blocks · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `joint_blocks` | `FLOAT` | 0.001 ～ 10.0 |
| 必填 | `final_layer` | `FLOAT` | 0.001 ～ 10.0 |
| 必填 | `rest_of_the_blocks` | `FLOAT` | 0.001 ～ 10.0 |
| 必填 | `seed` | `INT` | 整数 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

可作为工作流执行终点。

<a name="node-29"></a>

### Fast Preview

工作流标识 `FastPreview`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Fast Preview"]
    A["image · IMAGE<br/>format · COMBO<br/>max_size · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `format` | `COMBO` | `JPEG` / `PNG` |
| 必填 | `max_size` | `INT` | 128 ～ 4096 |

可作为工作流执行终点。

<a name="node-30"></a>

### Fast Preview Batch

工作流标识 `FastPreviewBatch`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Fast Preview Batch"]
    A["input · IMAGE MASK<br/>max_thumb_size · INT<br/>crf · INT<br/>max_grid_frames · INT"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `IMAGE,MASK` | — |
| 必填 | `max_thumb_size` | `INT` | 512 ～ 1024 |
| 必填 | `crf` | `INT` | 0 ～ 51 |
| 必填 | `max_grid_frames` | `INT` | 1 ～ 4096 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
