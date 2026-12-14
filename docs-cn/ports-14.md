# ComfyUI-KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [LTX2 Mem Eff Sage Attention Patch](#node-131) | `LTX2MemoryEfficientSageAttentionPatch` | 2 / 0 | `MODEL` |
| [LTX2 NAG](#node-132) | `LTX2_NAG` | 4 / 3 | `MODEL` |
| [LTX2 Sampling Preview Override](#node-133) | `LTX2SamplingPreviewOverride` | 2 / 2 | `MODEL` |
| [LTXV Chunk FeedForward](#node-134) | `LTXVChunkFeedForward` | 3 / 0 | `MODEL` |
| [LTXV Enhance A Video KJ](#node-135) | `LTXVEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [LTXVAddGuideMulti](#node-136) | `LTXVAddGuideMulti` | 5 / 0 | `CONDITIONING` · `LATENT` |
| [LTXVAudioVideoMask](#node-137) | `LTXVAudioVideoMask` | 6 / 3 | `LATENT` |
| [LTXVImgToVideoInplaceKJ](#node-138) | `LTXVImgToVideoInplaceKJ` | 3 / 0 | `LATENT` |
| [(Down)load CLIPSeg](#node-139) | `DownloadAndLoadCLIPSeg` | 1 / 0 | `CLIPSEGMODEL` |
| [Batch CLIPSeg](#node-140) | `BatchCLIPSeg` | 6 / 5 | `MASK` · `IMAGE` |

<a name="node-131"></a>

### LTX2 Mem Eff Sage Attention Patch

工作流标识 `LTX2MemoryEfficientSageAttentionPatch`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 Mem Eff Sage Attention Patch"]
    A["model · MODEL<br/>triton_kernels · BOOLEAN"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `triton_kernels` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-132"></a>

### LTX2 NAG

工作流标识 `LTX2_NAG`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 NAG"]
    A["model · MODEL<br/>nag_scale · FLOAT<br/>nag_alpha · FLOAT<br/>nag_tau · FLOAT"] -->|必填| N
    B["nag_cond_video · CONDITIONING<br/>nag_cond_audio · CONDITIONING<br/>inplace · BOOLEAN"] -->|可选| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `nag_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `nag_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nag_tau` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `nag_cond_video` | `CONDITIONING` | 条件数据 |
| 可选 | `nag_cond_audio` | `CONDITIONING` | 条件数据 |
| 可选 | `inplace` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-133"></a>

### LTX2 Sampling Preview Override

工作流标识 `LTX2SamplingPreviewOverride`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTX2 Sampling Preview Override"]
    A["model · MODEL<br/>preview_rate · FLOAT INT"] -->|必填| N
    B["latent_upscale_model · LATENT_UPSCALE_MODEL<br/>vae · VAE"] -->|可选| N
    N -->|输出| Z["MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `preview_rate` | `FLOAT,INT` | 1.0 ～ 60.0 |
| 可选 | `latent_upscale_model` | `LATENT_UPSCALE_MODEL` | — |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-134"></a>

### LTXV Chunk FeedForward

工作流标识 `LTXVChunkFeedForward`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTXV Chunk FeedForward"]
    A["model · MODEL<br/>chunks · INT<br/>dim_threshold · INT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `chunks` | `INT` | 1 ～ 100 |
| 必填 | `dim_threshold` | `INT` | 0 ～ 16384 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-135"></a>

### LTXV Enhance A Video KJ

工作流标识 `LTXVEnhanceAVideoKJ`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTXV Enhance A Video KJ"]
    A["model · MODEL<br/>latent · LATENT<br/>weight · FLOAT"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-136"></a>

### LTXVAddGuideMulti

工作流标识 `LTXVAddGuideMulti`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTXVAddGuideMulti"]
    A["positive · CONDITIONING<br/>negative · CONDITIONING<br/>vae · VAE<br/>latent · LATENT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["positive · CONDITIONING<br/>negative · CONDITIONING<br/>latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `num_guides` | `COMFY_DYNAMICCOMBO_V3` | — |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-137"></a>

### LTXVAudioVideoMask

工作流标识 `LTXVAudioVideoMask`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTXVAudioVideoMask"]
    A["video_fps · FLOAT<br/>video_start_time · FLOAT<br/>video_end_time · FLOAT<br/>audio_start_time · FLOAT<br/>另有 2 项"] -->|必填| N
    B["video_latent · LATENT<br/>audio_latent · LATENT<br/>existing_mask_mode · COMBO"] -->|可选| N
    N -->|输出| Z["video_latent · LATENT<br/>audio_latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_fps` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `video_start_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `video_end_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `audio_start_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `audio_end_time` | `FLOAT` | 0.0 ～ 10000.0 |
| 必填 | `max_length` | `COMBO` | 下拉选项 |
| 可选 | `video_latent` | `LATENT` | 潜空间样本 |
| 可选 | `audio_latent` | `LATENT` | 潜空间样本 |
| 可选 | `existing_mask_mode` | `COMBO` | 下拉选项 |
| 输出 1 | `video_latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `audio_latent` | `LATENT` | 潜空间样本 |

<a name="node-138"></a>

### LTXVImgToVideoInplaceKJ

工作流标识 `LTXVImgToVideoInplaceKJ`　·　菜单 `KJNodes/ltxv`

```mermaid
flowchart LR
    N["LTXVImgToVideoInplaceKJ"]
    A["vae · VAE<br/>latent · LATENT<br/>num_images · COMFY_DYNAMICCOMBO_V3"] -->|必填| N
    N -->|输出| Z["latent · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `num_images` | `COMFY_DYNAMICCOMBO_V3` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-139"></a>

### (Down)load CLIPSeg

工作流标识 `DownloadAndLoadCLIPSeg`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["(Down)load CLIPSeg"]
    A["model · COMBO"] -->|必填| N
    N -->|输出| Z["clipseg_model · CLIPSEGMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 输出 1 | `clipseg_model` | `CLIPSEGMODEL` | — |

<a name="node-140"></a>

### Batch CLIPSeg

工作流标识 `BatchCLIPSeg`　·　菜单 `KJNodes/masking`

```mermaid
flowchart LR
    N["Batch CLIPSeg"]
    A["images · IMAGE<br/>text · STRING<br/>threshold · FLOAT<br/>binary_mask · BOOLEAN<br/>另有 2 项"] -->|必填| N
    B["blur_sigma · FLOAT<br/>opt_model · CLIPSEGMODEL<br/>prev_mask · MASK<br/>image_bg_level · FLOAT<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["Mask · MASK<br/>Image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `threshold` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `binary_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `combine_mask` | `BOOLEAN` | 布尔值 |
| 必填 | `use_cuda` | `BOOLEAN` | 布尔值 |
| 可选 | `blur_sigma` | `FLOAT` | 0.0 ～ 100.0 |
| 可选 | `opt_model` | `CLIPSEGMODEL` | — |
| 可选 | `prev_mask` | `MASK` | 遮罩 |
| 可选 | `image_bg_level` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `invert` | `BOOLEAN` | 布尔值 |
| 输出 1 | `Mask` | `MASK` | 遮罩 |
| 输出 2 | `Image` | `IMAGE` | 图像批次 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-13.md)　·　[下一页](ports-15.md)
