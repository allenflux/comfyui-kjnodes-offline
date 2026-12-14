# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Create Shape Mask](#node-171) | `CreateShapeMask` | 9 / 0 | `MASK` |
| [Create Shape Mask On Path](#node-172) | `CreateShapeMaskOnPath` | 6 / 1 | `MASK` |
| [Create Text On Path](#node-173) | `CreateTextOnPath` | 8 / 1 | `IMAGE` · `MASK` |
| [Create Voronoi Mask](#node-174) | `CreateVoronoiMask` | 6 / 0 | `MASK` |
| [Float To Mask](#node-175) | `FloatToMask` | 3 / 0 | `MASK` |
| [End Recording CUDAMemory History](#node-176) | `EndRecordCUDAMemoryHistory` | 2 / 0 | `*` · `STRING` |
| [Model Memory Usage Factor Override](#node-177) | `ModelMemoryUsageFactorOverride` | 2 / 0 | `MODEL` |
| [Model Memory Use Report Patch](#node-178) | `ModelMemoryUseReportPatch` | 1 / 0 | `MODEL` |
| [Start Recording CUDAMemory History](#node-179) | `StartRecordCUDAMemoryHistory` | 5 / 0 | `*` |
| [Visualize CUDAMemory History](#node-180) | `VisualizeCUDAMemoryHistory` | 1 / 0 | `STRING` |

<a name="node-171"></a>

### Create Shape Mask

工作流标识 `CreateShapeMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Shape Mask"]
    A["shape · COMBO<br/>frames · INT<br/>location_x · INT<br/>location_y · INT<br/>另有 5 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>mask_inverted · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shape` | `COMBO` | 下拉选项 |
| 必填 | `frames` | `INT` | 1 ～ 4096 |
| 必填 | `location_x` | `INT` | 0 ～ 4096 |
| 必填 | `location_y` | `INT` | 0 ～ 4096 |
| 必填 | `grow` | `INT` | -512 ～ 512 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `shape_width` | `INT` | 8 ～ 4096 |
| 必填 | `shape_height` | `INT` | 8 ～ 4096 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_inverted` | `MASK` | 遮罩 |

<a name="node-172"></a>

### Create Shape Mask On Path

工作流标识 `CreateShapeMaskOnPath`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Shape Mask On Path"]
    A["shape · COMBO<br/>coordinates · STRING<br/>frame_width · INT<br/>frame_height · INT<br/>另有 2 项"] -->|必填| N
    B["size_multiplier · FLOAT"] -->|可选| N
    N -->|输出| Z["mask · MASK<br/>mask_inverted · MASK"]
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
| 必填 | `shape_width` | `INT` | 8 ～ 4096 |
| 必填 | `shape_height` | `INT` | 8 ～ 4096 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_inverted` | `MASK` | 遮罩 |

<a name="node-173"></a>

### Create Text On Path

工作流标识 `CreateTextOnPath`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Text On Path"]
    A["coordinates · STRING<br/>text · STRING<br/>frame_width · INT<br/>frame_height · INT<br/>另有 4 项"] -->|必填| N
    B["size_multiplier · FLOAT"] -->|可选| N
    N -->|输出| Z["image · IMAGE<br/>mask · MASK<br/>mask_inverted · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 整数 |
| 必填 | `alignment` | `COMBO` | `left` / `center` / `right` |
| 必填 | `text_color` | `STRING` | 文本 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `mask_inverted` | `MASK` | 遮罩 |

<a name="node-174"></a>

### Create Voronoi Mask

工作流标识 `CreateVoronoiMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Create Voronoi Mask"]
    A["frames · INT<br/>num_points · INT<br/>line_width · INT<br/>speed · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["mask · MASK<br/>mask_inverted · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frames` | `INT` | 2 ～ 4096 |
| 必填 | `num_points` | `INT` | 1 ～ 4096 |
| 必填 | `line_width` | `INT` | 1 ～ 4096 |
| 必填 | `speed` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `mask_inverted` | `MASK` | 遮罩 |

<a name="node-175"></a>

### Float To Mask

工作流标识 `FloatToMask`　·　菜单 `KJNodes/masking/generate`

```mermaid
flowchart LR
    N["Float To Mask"]
    A["input_values · FLOAT<br/>width · INT<br/>height · INT"] -->|必填| N
    N -->|输出| Z["MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_values` | `FLOAT` | 接线输入 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-176"></a>

### End Recording CUDAMemory History

工作流标识 `EndRecordCUDAMemoryHistory`　·　菜单 `KJNodes/memory`

```mermaid
flowchart LR
    N["End Recording CUDAMemory History"]
    A["input · *<br/>output_path · STRING"] -->|必填| N
    N -->|输出| Z["input · *<br/>output_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 必填 | `output_path` | `STRING` | 文本 |
| 输出 1 | `input` | `*` | 通配类型 |
| 输出 2 | `output_path` | `STRING` | 文本 |

<a name="node-177"></a>

### Model Memory Usage Factor Override

工作流标识 `ModelMemoryUsageFactorOverride`　·　菜单 `KJNodes/memory`

```mermaid
flowchart LR
    N["Model Memory Usage Factor Override"]
    A["model · MODEL<br/>memory_usage_factor · FLOAT"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `memory_usage_factor` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-178"></a>

### Model Memory Use Report Patch

工作流标识 `ModelMemoryUseReportPatch`　·　菜单 `KJNodes/memory`

```mermaid
flowchart LR
    N["Model Memory Use Report Patch"]
    A["model · MODEL"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-179"></a>

### Start Recording CUDAMemory History

工作流标识 `StartRecordCUDAMemoryHistory`　·　菜单 `KJNodes/memory`

```mermaid
flowchart LR
    N["Start Recording CUDAMemory History"]
    A["input · *<br/>enabled · COMBO<br/>context · COMBO<br/>stacks · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["input · *"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 必填 | `enabled` | `COMBO` | 下拉选项 |
| 必填 | `context` | `COMBO` | 下拉选项 |
| 必填 | `stacks` | `COMBO` | 下拉选项 |
| 必填 | `max_entries` | `INT` | 1000 ～ 10000000 |
| 输出 1 | `input` | `*` | 通配类型 |

<a name="node-180"></a>

### Visualize CUDAMemory History

工作流标识 `VisualizeCUDAMemoryHistory`　·　菜单 `KJNodes/memory`

```mermaid
flowchart LR
    N["Visualize CUDAMemory History"]
    A["snapshot_path · STRING"] -->|必填| N
    N -->|输出| Z["output_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `snapshot_path` | `STRING` | 文本 |
| 输出 1 | `output_path` | `STRING` | 文本 |

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)　·　[上一页](ports-17.md)　·　[下一页](ports-19.md)
