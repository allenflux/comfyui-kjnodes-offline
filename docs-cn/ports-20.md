# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Preview Image Or Mask](#node-191) | `PreviewImageOrMask` | 1 / 0 | 执行终点 |
| [Save String KJ](#node-192) | `SaveStringKJ` | 3 / 1 | `STRING` |
| [Scale Batch Prompt Schedule](#node-193) | `ScaleBatchPromptSchedule` | 3 / 0 | `STRING` |
| [SimpleCalculatorKJ](#node-194) | `SimpleCalculatorKJ` | 2 / 0 | `FLOAT` · `INT` · `BOOLEAN` |
| [Sleep](#node-195) | `Sleep` | 3 / 0 | `*` |
| [String to Float List](#node-196) | `StringToFloatList` | 1 / 0 | `FLOAT` |
| [Timer Node KJ](#node-197) | `TimerNodeKJ` | 3 / 1 | `*` · `TIMER` · `INT` |
| [VisualizeSigmasKJ](#node-198) | `VisualizeSigmasKJ` | 3 / 0 | `SIGMAS` · `IMAGE` |
| [CheckpointLoaderKJ](#node-199) | `CheckpointLoaderKJ` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Diffusion Model Loader KJ](#node-200) | `DiffusionModelLoaderKJ` | 6 / 1 | `MODEL` |

<a name="node-191"></a>

### Preview Image Or Mask

工作流标识 `PreviewImageOrMask`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["Preview Image Or Mask"]
    A["input · IMAGE MASK"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `IMAGE,MASK` | — |

可作为工作流执行终点。

<a name="node-192"></a>

### Save String KJ

工作流标识 `SaveStringKJ`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["Save String KJ"]
    A["string · STRING<br/>filename_prefix · STRING<br/>output_folder · STRING"] -->|必填| N
    B["file_extension · STRING"] -->|可选| N
    N -->|输出| Z["filename · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 接线输入 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `output_folder` | `STRING` | 文本 |
| 可选 | `file_extension` | `STRING` | 文本 |
| 输出 1 | `filename` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-193"></a>

### Scale Batch Prompt Schedule

工作流标识 `ScaleBatchPromptSchedule`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["Scale Batch Prompt Schedule"]
    A["input_str · STRING<br/>old_frame_count · INT<br/>new_frame_count · INT"] -->|必填| N
    N -->|输出| Z["STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_str` | `STRING` | 接线输入 |
| 必填 | `old_frame_count` | `INT` | 接线输入 |
| 必填 | `new_frame_count` | `INT` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-194"></a>

### SimpleCalculatorKJ

工作流标识 `SimpleCalculatorKJ`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["SimpleCalculatorKJ"]
    A["expression · STRING<br/>variables · COMFY_AUTOGROW_V3"] -->|必填| N
    N -->|输出| Z["FLOAT<br/>INT<br/>BOOLEAN"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `expression` | `STRING` | 文本 |
| 必填 | `variables` | `COMFY_AUTOGROW_V3` | — |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `INT` | `INT` | 整数 |
| 输出 3 | `BOOLEAN` | `BOOLEAN` | 布尔值 |

<a name="node-195"></a>

### Sleep

工作流标识 `Sleep`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["Sleep"]
    A["input · *<br/>minutes · INT<br/>seconds · FLOAT"] -->|必填| N
    N -->|输出| Z["*"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 必填 | `minutes` | `INT` | 0 ～ 1439 |
| 必填 | `seconds` | `FLOAT` | 0.0 ～ 59.99 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-196"></a>

### String to Float List

工作流标识 `StringToFloatList`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["String to Float List"]
    A["string · STRING"] -->|必填| N
    N -->|输出| Z["FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-197"></a>

### Timer Node KJ

工作流标识 `TimerNodeKJ`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["Timer Node KJ"]
    A["any_input · *<br/>mode · COMBO<br/>name · STRING"] -->|必填| N
    B["timer · TIMER"] -->|可选| N
    N -->|输出| Z["any_output · *<br/>timer · TIMER<br/>time · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_input` | `*` | 通配类型 |
| 必填 | `mode` | `COMBO` | `start` / `stop` |
| 必填 | `name` | `STRING` | 文本 |
| 可选 | `timer` | `TIMER` | — |
| 输出 1 | `any_output` | `*` | 通配类型 |
| 输出 2 | `timer` | `TIMER` | — |
| 输出 3 | `time` | `INT` | 整数 |

<a name="node-198"></a>

### VisualizeSigmasKJ

工作流标识 `VisualizeSigmasKJ`　·　菜单 `KJNodes/misc`

```mermaid
flowchart LR
    N["VisualizeSigmasKJ"]
    A["sigmas · SIGMAS<br/>start_step · INT<br/>end_step · INT"] -->|必填| N
    N -->|输出| Z["sigmas_out · SIGMAS<br/>image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `start_step` | `INT` | -1 ～ 1000 |
| 必填 | `end_step` | `INT` | -1 ～ 1000 |
| 输出 1 | `sigmas_out` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `image` | `IMAGE` | 图像批次 |

<a name="node-199"></a>

### CheckpointLoaderKJ

工作流标识 `CheckpointLoaderKJ`　·　菜单 `KJNodes/model_loaders`

```mermaid
flowchart LR
    N["CheckpointLoaderKJ"]
    A["ckpt_name · COMBO<br/>weight_dtype · COMBO<br/>compute_dtype · COMBO<br/>patch_cublaslinear · BOOLEAN<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["MODEL<br/>CLIP<br/>VAE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ckpt_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 必填 | `compute_dtype` | `COMBO` | 下拉选项 |
| 必填 | `patch_cublaslinear` | `BOOLEAN` | 布尔值 |
| 必填 | `sage_attention` | `COMBO` | 下拉选项 |
| 必填 | `enable_fp16_accumulation` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `CLIP` | `CLIP` | 文本编码器 |
| 输出 3 | `VAE` | `VAE` | 图像编解码器 |

<a name="node-200"></a>

### Diffusion Model Loader KJ

工作流标识 `DiffusionModelLoaderKJ`　·　菜单 `KJNodes/model_loaders`

```mermaid
flowchart LR
    N["Diffusion Model Loader KJ"]
    A["model_name · COMBO<br/>weight_dtype · COMBO<br/>compute_dtype · COMBO<br/>patch_cublaslinear · BOOLEAN<br/>另有 2 项"] -->|必填| N
    B["extra_state_dict · STRING"] -->|可选| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `weight_dtype` | `COMBO` | 下拉选项 |
| 必填 | `compute_dtype` | `COMBO` | 下拉选项 |
| 必填 | `patch_cublaslinear` | `BOOLEAN` | 布尔值 |
| 必填 | `sage_attention` | `COMBO` | 下拉选项 |
| 必填 | `enable_fp16_accumulation` | `BOOLEAN` | 布尔值 |
| 可选 | `extra_state_dict` | `STRING` | 接线输入 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-19.md)　·　[下一页](ports-21.md)
