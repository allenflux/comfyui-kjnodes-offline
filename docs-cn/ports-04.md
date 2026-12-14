# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Flux Block Lora Select](#node-31) | `FluxBlockLoraSelect` | 57 / 0 | `SELECTEDDITBLOCKS` |
| [GLIGENTextBoxApplyBatchCoords](#node-32) | `GLIGENTextBoxApplyBatchCoords` | 8 / 1 | `CONDITIONING` · `IMAGE` |
| [Ideogram4 Optimizations KJ](#node-33) | `Ideogram4OptimizationsKJ` | 5 / 0 | `MODEL` |
| [Interpolate Coords](#node-34) | `InterpolateCoords` | 2 / 0 | `STRING` |
| [Krea2 Prompt Weight](#node-35) | `Krea2PromptWeight` | 4 / 0 | `MODEL` · `CONDITIONING` |
| [Latent Inpaint TTM](#node-36) | `LatentInpaintTTM` | 2 / 1 | `MODEL` |
| [MiniMax H3 Chunk FeedForward](#node-37) | `MiniMaxChunkFeedForward` | 3 / 0 | `MODEL` |
| [MiniMax H3 Low VRAM Attention](#node-38) | `MiniMaxLowVRAMAttention` | 2 / 0 | `MODEL` |
| [Model Patch Torch Settings](#node-39) | `ModelPatchTorchSettings` | 2 / 0 | `MODEL` |
| [NABLA Attention KJ](#node-40) | `NABLA_AttentionKJ` | 7 / 0 | `MODEL` |

<a name="node-31"></a>

### Flux Block Lora Select

工作流标识 `FluxBlockLoraSelect`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Flux Block Lora Select"]
    A["double_blocks.0. · FLOAT<br/>double_blocks.1. · FLOAT<br/>double_blocks.2. · FLOAT<br/>double_blocks.3. · FLOAT<br/>另有 53 项"] -->|必填| N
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
| 输出 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-32"></a>

### GLIGENTextBoxApplyBatchCoords

工作流标识 `GLIGENTextBoxApplyBatchCoords`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["GLIGENTextBoxApplyBatchCoords"]
    A["conditioning_to · CONDITIONING<br/>latents · LATENT<br/>clip · CLIP<br/>gligen_textbox_model · GLIGEN<br/>另有 4 项"] -->|必填| N
    B["size_multiplier · FLOAT"] -->|可选| N
    N -->|输出| Z["conditioning · CONDITIONING<br/>coord_preview · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning_to` | `CONDITIONING` | 条件数据 |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `gligen_textbox_model` | `GLIGEN` | — |
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 8 ～ 4096 |
| 必填 | `height` | `INT` | 8 ～ 4096 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 输出 1 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 2 | `coord_preview` | `IMAGE` | 图像批次 |

<a name="node-33"></a>

### Ideogram4 Optimizations KJ

工作流标识 `Ideogram4OptimizationsKJ`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Ideogram4 Optimizations KJ"]
    A["model · MODEL<br/>chunk_ffn · BOOLEAN<br/>ffn_chunks · INT<br/>ffn_seq_threshold · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `chunk_ffn` | `BOOLEAN` | 布尔值 |
| 必填 | `ffn_chunks` | `INT` | 1 ～ 64 |
| 必填 | `ffn_seq_threshold` | `INT` | 256 ～ 65536 |
| 必填 | `bf16_rope` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-34"></a>

### Interpolate Coords

工作流标识 `InterpolateCoords`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Interpolate Coords"]
    A["coordinates · STRING<br/>interpolation_curve · FLOAT"] -->|必填| N
    N -->|输出| Z["coordinates · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `interpolation_curve` | `FLOAT` | 接线输入 |
| 输出 1 | `coordinates` | `STRING` | 文本 |

<a name="node-35"></a>

### Krea2 Prompt Weight

工作流标识 `Krea2PromptWeight`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Krea2 Prompt Weight"]
    A["clip · CLIP<br/>model · MODEL<br/>text · STRING<br/>strength · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL<br/>conditioning · CONDITIONING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip` | `CLIP` | 文本编码器 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 4.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `conditioning` | `CONDITIONING` | 条件数据 |

<a name="node-36"></a>

### Latent Inpaint TTM

工作流标识 `LatentInpaintTTM`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Latent Inpaint TTM"]
    A["model · MODEL<br/>steps · INT"] -->|必填| N
    B["mask · MASK"] -->|可选| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `steps` | `INT` | 0 ～ 888 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-37"></a>

### MiniMax H3 Chunk FeedForward

工作流标识 `MiniMaxChunkFeedForward`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Chunk FeedForward"]
    A["model · MODEL<br/>chunks · INT<br/>seq_threshold · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `chunks` | `INT` | 1 ～ 64 |
| 必填 | `seq_threshold` | `INT` | 256 ～ 262144 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-38"></a>

### MiniMax H3 Low VRAM Attention

工作流标识 `MiniMaxLowVRAMAttention`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["MiniMax H3 Low VRAM Attention"]
    A["model · MODEL<br/>head_chunks · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `head_chunks` | `INT` | 1 ～ 56 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-39"></a>

### Model Patch Torch Settings

工作流标识 `ModelPatchTorchSettings`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["Model Patch Torch Settings"]
    A["model · MODEL<br/>enable_fp16_accumulation · BOOLEAN"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `enable_fp16_accumulation` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-40"></a>

### NABLA Attention KJ

工作流标识 `NABLA_AttentionKJ`　·　菜单 `KJNodes/experimental`

```mermaid
flowchart LR
    N["NABLA Attention KJ"]
    A["model · MODEL<br/>latent · LATENT<br/>window_time · INT<br/>window_width · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `window_time` | `INT` | 整数 |
| 必填 | `window_width` | `INT` | 整数 |
| 必填 | `window_height` | `INT` | 整数 |
| 必填 | `sparsity` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `torch_compile` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)　·　[下一页](ports-05.md)
