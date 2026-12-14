# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Diffusion Model Selector](#node-201) | `DiffusionModelSelector` | 1 / 0 | `STRING` |
| [GGUFLoaderKJ](#node-202) | `GGUFLoaderKJ` | 7 / 0 | `MODEL` |
| [Custom Sigmas](#node-203) | `CustomSigmas` | 2 / 0 | `SIGMAS` |
| [Flip Sigmas Adjusted](#node-204) | `FlipSigmasAdjusted` | 4 / 0 | `SIGMAS` · `STRING` |
| [Float To Sigmas](#node-205) | `FloatToSigmas` | 1 / 0 | `SIGMAS` |
| [Generate Noise](#node-206) | `GenerateNoise` | 7 / 4 | `LATENT` |
| [Inject Noise To Latent](#node-207) | `InjectNoiseToLatent` | 5 / 3 | `LATENT` |
| [Sigmas To Float](#node-208) | `SigmasToFloat` | 1 / 0 | `FLOAT` |
| [SamplerSelfRefineVideo](#node-209) | `SamplerSelfRefineVideo` | 5 / 1 | `SAMPLER` |
| [Get Preview Override Frames](#node-210) | `GetPreviewOverrideFramesKJ` | 2 / 0 | `IMAGE` |

<a name="node-201"></a>

### Diffusion Model Selector

工作流标识 `DiffusionModelSelector`　·　菜单 `KJNodes/model_loaders`

```mermaid
flowchart LR
    N["Diffusion Model Selector"]
    A["model_name · COMBO"] -->|必填| N
    N -->|输出| Z["model_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 输出 1 | `model_path` | `STRING` | 文本 |

<a name="node-202"></a>

### GGUFLoaderKJ

工作流标识 `GGUFLoaderKJ`　·　菜单 `KJNodes/model_loaders`

```mermaid
flowchart LR
    N["GGUFLoaderKJ"]
    A["model_name · COMBO<br/>extra_model_name · COMBO<br/>dequant_dtype · COMBO<br/>patch_dtype · COMBO<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `extra_model_name` | `COMBO` | 下拉选项 |
| 必填 | `dequant_dtype` | `COMBO` | 下拉选项 |
| 必填 | `patch_dtype` | `COMBO` | 下拉选项 |
| 必填 | `patch_on_device` | `BOOLEAN` | 布尔值 |
| 必填 | `enable_fp16_accumulation` | `BOOLEAN` | 布尔值 |
| 必填 | `attention_override` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-203"></a>

### Custom Sigmas

工作流标识 `CustomSigmas`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Custom Sigmas"]
    A["sigmas_string · STRING<br/>interpolate_to_steps · INT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas_string` | `STRING` | 文本 |
| 必填 | `interpolate_to_steps` | `INT` | 0 ～ 255 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-204"></a>

### Flip Sigmas Adjusted

工作流标识 `FlipSigmasAdjusted`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Flip Sigmas Adjusted"]
    A["sigmas · SIGMAS<br/>divide_by_last_sigma · BOOLEAN<br/>divide_by · FLOAT<br/>offset_by · INT"] -->|必填| N
    N -->|输出| Z["SIGMAS<br/>sigmas_string · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 必填 | `divide_by_last_sigma` | `BOOLEAN` | 布尔值 |
| 必填 | `divide_by` | `FLOAT` | 1 ～ 255 |
| 必填 | `offset_by` | `INT` | -100 ～ 100 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `sigmas_string` | `STRING` | 文本 |

<a name="node-205"></a>

### Float To Sigmas

工作流标识 `FloatToSigmas`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Float To Sigmas"]
    A["float_list · FLOAT"] -->|必填| N
    N -->|输出| Z["SIGMAS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `float_list` | `FLOAT` | 接线输入 |
| 输出 1 | `SIGMAS` | `SIGMAS` | 噪声强度序列 |

<a name="node-206"></a>

### Generate Noise

工作流标识 `GenerateNoise`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Generate Noise"]
    A["width · INT<br/>height · INT<br/>batch_size · INT<br/>seed · INT<br/>另有 3 项"] -->|必填| N
    B["model · MODEL<br/>sigmas · SIGMAS<br/>latent_channels · COMBO<br/>shape · COMBO"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `multiplier` | `FLOAT` | 0.0 ～ 4096 |
| 必填 | `constant_batch_noise` | `BOOLEAN` | 布尔值 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `latent_channels` | `COMBO` | 下拉选项 |
| 可选 | `shape` | `COMBO` | 下拉选项 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-207"></a>

### Inject Noise To Latent

工作流标识 `InjectNoiseToLatent`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Inject Noise To Latent"]
    A["latents · LATENT<br/>strength · FLOAT<br/>noise · LATENT<br/>normalize · BOOLEAN<br/>另有 1 项"] -->|必填| N
    B["mask · MASK<br/>mix_randn_amount · FLOAT<br/>seed · INT"] -->|可选| N
    N -->|输出| Z["LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 200.0 |
| 必填 | `noise` | `LATENT` | 潜空间样本 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 必填 | `average` | `BOOLEAN` | 布尔值 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `mix_randn_amount` | `FLOAT` | 0.0 ～ 1000.0 |
| 可选 | `seed` | `INT` | 整数 |
| 输出 1 | `LATENT` | `LATENT` | 潜空间样本 |

<a name="node-208"></a>

### Sigmas To Float

工作流标识 `SigmasToFloat`　·　菜单 `KJNodes/noise`

```mermaid
flowchart LR
    N["Sigmas To Float"]
    A["sigmas · SIGMAS"] -->|必填| N
    N -->|输出| Z["float · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 1 | `float` | `FLOAT` | 浮点数 |

<a name="node-209"></a>

### SamplerSelfRefineVideo

工作流标识 `SamplerSelfRefineVideo`　·　菜单 `KJNodes/samplers`

```mermaid
flowchart LR
    N["SamplerSelfRefineVideo"]
    A["input_mode · COMFY_DYNAMICCOMBO_V3<br/>certain_percentage · FLOAT<br/>uncertainty_threshold · FLOAT<br/>verbose · BOOLEAN<br/>另有 1 项"] -->|必填| N
    B["latent · LATENT"] -->|可选| N
    N -->|输出| Z["SAMPLER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `certain_percentage` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `uncertainty_threshold` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `SAMPLER` | `SAMPLER` | 采样器 |

<a name="node-210"></a>

### Get Preview Override Frames

工作流标识 `GetPreviewOverrideFramesKJ`　·　菜单 `KJNodes/sampling`

```mermaid
flowchart LR
    N["Get Preview Override Frames"]
    A["model · MODEL<br/>after_sample · LATENT IMAGE"] -->|必填| N
    N -->|输出| Z["frames · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `after_sample` | `LATENT,IMAGE` | — |
| 输出 1 | `frames` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-20.md)　·　[下一页](ports-22.md)
