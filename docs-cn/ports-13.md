# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Get Latents From Batch Indexed](#node-121) | `GetLatentsFromBatchIndexed` | 3 / 0 | `LATENT` |
| [Insert Latent To Index](#node-122) | `InsertLatentToIndexed` | 3 / 0 | `LATENT` |
| [PreviewLatentNoiseMask](#node-123) | `PreviewLatentNoiseMask` | 1 / 0 | `MASK` |
| [DiT Block Lora Loader](#node-124) | `DiTBlockLoraLoader` | 2 / 3 | `MODEL` · `STRING` |
| [LoraExtractKJ](#node-125) | `LoraExtractKJ` | 11 / 0 | 执行终点 |
| [LoraReduceRank](#node-126) | `LoraReduceRankKJ` | 6 / 0 | 执行终点 |
| [LTX2 Attention Tuner Patch](#node-127) | `LTX2AttentionTunerPatch` | 7 / 0 | `MODEL` |
| [LTX2 Audio Latent Normalizing Sampling](#node-128) | `LTX2AudioLatentNormalizingSampling` | 2 / 0 | `MODEL` |
| [LTX2 Block Lora Select](#node-129) | `LTX2BlockLoraSelect` | 48 / 0 | `SELECTEDDITBLOCKS` |
| [LTX2 LoRA Loader Advanced](#node-130) | `LTX2LoraLoaderAdvanced` | 8 / 2 | `MODEL` · `STRING` |

<a name="node-121"></a>

### Get Latents From Batch Indexed

工作流标识 `GetLatentsFromBatchIndexed`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["Get Latents From Batch Indexed"]
    A["latents · LATENT<br/>indexes · STRING<br/>latent_format · COMBO"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 必填 | `indexes` | `STRING` | 文本 |
| 必填 | `latent_format` | `COMBO` | 下拉选项 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-122"></a>

### Insert Latent To Index

工作流标识 `InsertLatentToIndexed`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["Insert Latent To Index"]
    A["source · LATENT<br/>destination · LATENT<br/>index · INT"] -->|必填| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `source` | `LATENT` | 潜空间样本 |
| 必填 | `destination` | `LATENT` | 潜空间样本 |
| 必填 | `index` | `INT` | -1 ～ 4096 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-123"></a>

### PreviewLatentNoiseMask

工作流标识 `PreviewLatentNoiseMask`　·　菜单 `KJNodes/latents`

```mermaid
flowchart LR
    N["PreviewLatentNoiseMask"]
    A["latent · LATENT"] -->|必填| N
    N -->|输出| Z["mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `mask` | `MASK` | 遮罩 |

<a name="node-124"></a>

### DiT Block Lora Loader

工作流标识 `DiTBlockLoraLoader`　·　菜单 `KJNodes/lora`

```mermaid
flowchart LR
    N["DiT Block Lora Loader"]
    A["model · MODEL<br/>strength_model · FLOAT"] -->|必填| N
    B["lora_name · COMBO<br/>opt_lora_path · STRING<br/>blocks · SELECTEDDITBLOCKS"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>rank · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength_model` | `FLOAT` | -100.0 ～ 100.0 |
| 可选 | `lora_name` | `COMBO` | 下拉选项 |
| 可选 | `opt_lora_path` | `STRING` | 接线输入 |
| 可选 | `blocks` | `SELECTEDDITBLOCKS` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `rank` | `STRING` | 文本 |

<a name="node-125"></a>

### LoraExtractKJ

工作流标识 `LoraExtractKJ`　·　菜单 `KJNodes/lora`

```mermaid
flowchart LR
    N["LoraExtractKJ"]
    A["finetuned · MODEL CLIP<br/>original · MODEL CLIP<br/>filename_prefix · STRING<br/>rank · INT<br/>另有 7 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `finetuned` | `MODEL,CLIP` | — |
| 必填 | `original` | `MODEL,CLIP` | — |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `rank` | `INT` | 1 ～ 4096 |
| 必填 | `lora_type` | `COMBO` | 下拉选项 |
| 必填 | `algorithm` | `COMBO` | 下拉选项 |
| 必填 | `lowrank_iters` | `INT` | 1 ～ 100 |
| 必填 | `output_dtype` | `COMBO` | 下拉选项 |
| 必填 | `bias_diff` | `BOOLEAN` | 布尔值 |
| 必填 | `adaptive_param` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `clamp_quantile` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-126"></a>

### LoraReduceRank

工作流标识 `LoraReduceRankKJ`　·　菜单 `KJNodes/lora`

```mermaid
flowchart LR
    N["LoraReduceRank"]
    A["lora_name · COMBO<br/>new_rank · INT<br/>dynamic_method · COMBO<br/>dynamic_param · FLOAT<br/>另有 2 项"] -->|必填| N
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `new_rank` | `INT` | 1 ～ 4096 |
| 必填 | `dynamic_method` | `COMBO` | 下拉选项 |
| 必填 | `dynamic_param` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `output_dtype` | `COMBO` | 下拉选项 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |

可作为工作流执行终点。

<a name="node-127"></a>

### LTX2 Attention Tuner Patch

工作流标识 `LTX2AttentionTunerPatch`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 Attention Tuner Patch"]
    A["model · MODEL<br/>blocks · STRING<br/>video_scale · FLOAT<br/>audio_scale · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `blocks` | `STRING` | 文本 |
| 必填 | `video_scale` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `audio_to_video_scale` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `video_to_audio_scale` | `FLOAT` | 0.0 ～ 100 |
| 必填 | `triton_kernels` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-128"></a>

### LTX2 Audio Latent Normalizing Sampling

工作流标识 `LTX2AudioLatentNormalizingSampling`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 Audio Latent Normalizing Sampling"]
    A["model · MODEL<br/>audio_normalization_factors · STRING"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `audio_normalization_factors` | `STRING` | 文本 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-129"></a>

### LTX2 Block Lora Select

工作流标识 `LTX2BlockLoraSelect`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 Block Lora Select"]
    A["blocks.0. · FLOAT<br/>blocks.1. · FLOAT<br/>blocks.2. · FLOAT<br/>blocks.3. · FLOAT<br/>另有 44 项"] -->|必填| N
    N -->|输出| Z["blocks · SELECTEDDITBLOCKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks.0.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.1.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.2.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.3.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.4.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.5.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.6.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.7.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.8.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.9.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.10.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.11.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.12.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.13.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.14.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.15.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.16.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.17.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.18.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.19.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.20.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.21.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.22.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.23.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.24.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.25.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.26.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.27.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.28.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.29.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.30.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.31.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.32.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.33.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.34.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.35.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.36.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.37.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.38.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.39.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.40.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.41.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.42.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.43.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.44.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.45.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.46.` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `blocks.47.` | `FLOAT` | 0.0 ～ 10000.0 |
| 输出 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-130"></a>

### LTX2 LoRA Loader Advanced

工作流标识 `LTX2LoraLoaderAdvanced`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 LoRA Loader Advanced"]
    A["lora_name · COMBO<br/>model · MODEL<br/>strength_model · FLOAT<br/>video · FLOAT<br/>另有 4 项"] -->|必填| N
    B["opt_lora_path · STRING<br/>blocks · SELECTEDDITBLOCKS"] -->|可选| N
    N -->|输出| Z["model · MODEL<br/>rank · STRING<br/>loaded_keys_info · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `COMBO` | 下拉选项 |
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength_model` | `FLOAT` | -100.0 ～ 100.0 |
| 必填 | `video` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `video_to_audio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `audio_to_video` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `other` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `opt_lora_path` | `STRING` | 接线输入 |
| 可选 | `blocks` | `SELECTEDDITBLOCKS` | — |
| 输出 1 | `model` | `MODEL` | 扩散模型 |
| 输出 2 | `rank` | `STRING` | 文本 |
| 输出 3 | `loaded_keys_info` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-12.md)　·　[下一页](ports-14.md)
