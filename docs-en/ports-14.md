# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `LTX2MemoryEfficientSageAttentionPatch` · Menu `KJNodes/ltxv`

![LTX2 Mem Eff Sage Attention Patch · wiring diagram](../docs-cn/art/node-131.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `triton_kernels` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-132"></a>

### LTX2 NAG

Workflow ID `LTX2_NAG` · Menu `KJNodes/ltxv`

![LTX2 NAG · wiring diagram](../docs-cn/art/node-132.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `nag_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `nag_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `nag_tau` | `FLOAT` | 0.0 to 10.0 |
| Optional | `nag_cond_video` | `CONDITIONING` | Conditioning |
| Optional | `nag_cond_audio` | `CONDITIONING` | Conditioning |
| Optional | `inplace` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-133"></a>

### LTX2 Sampling Preview Override

Workflow ID `LTX2SamplingPreviewOverride` · Menu `KJNodes/ltxv`

![LTX2 Sampling Preview Override · wiring diagram](../docs-cn/art/node-133.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `preview_rate` | `FLOAT,INT` | 1.0 to 60.0 |
| Optional | `latent_upscale_model` | `LATENT_UPSCALE_MODEL` | — |
| Optional | `vae` | `VAE` | VAE |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-134"></a>

### LTXV Chunk FeedForward

Workflow ID `LTXVChunkFeedForward` · Menu `KJNodes/ltxv`

![LTXV Chunk FeedForward · wiring diagram](../docs-cn/art/node-134.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `chunks` | `INT` | 1 to 100 |
| Required | `dim_threshold` | `INT` | 0 to 16384 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-135"></a>

### LTXV Enhance A Video KJ

Workflow ID `LTXVEnhanceAVideoKJ` · Menu `KJNodes/ltxv`

![LTXV Enhance A Video KJ · wiring diagram](../docs-cn/art/node-135.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `weight` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-136"></a>

### LTXVAddGuideMulti

Workflow ID `LTXVAddGuideMulti` · Menu `KJNodes/ltxv`

![LTXVAddGuideMulti · wiring diagram](../docs-cn/art/node-136.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `num_guides` | `COMFY_DYNAMICCOMBO_V3` | — |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-137"></a>

### LTXVAudioVideoMask

Workflow ID `LTXVAudioVideoMask` · Menu `KJNodes/ltxv`

![LTXVAudioVideoMask · wiring diagram](../docs-cn/art/node-137.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_fps` | `FLOAT` | 0.0 to 100.0 |
| Required | `video_start_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `video_end_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `audio_start_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `audio_end_time` | `FLOAT` | 0.0 to 10000.0 |
| Required | `max_length` | `COMBO` | Dropdown |
| Optional | `video_latent` | `LATENT` | Latent samples |
| Optional | `audio_latent` | `LATENT` | Latent samples |
| Optional | `existing_mask_mode` | `COMBO` | Dropdown |
| Output 1 | `video_latent` | `LATENT` | Latent samples |
| Output 2 | `audio_latent` | `LATENT` | Latent samples |

<a name="node-138"></a>

### LTXVImgToVideoInplaceKJ

Workflow ID `LTXVImgToVideoInplaceKJ` · Menu `KJNodes/ltxv`

![LTXVImgToVideoInplaceKJ · wiring diagram](../docs-cn/art/node-138.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `VAE` | VAE |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `num_images` | `COMFY_DYNAMICCOMBO_V3` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |

<a name="node-139"></a>

### (Down)load CLIPSeg

Workflow ID `DownloadAndLoadCLIPSeg` · Menu `KJNodes/masking`

![(Down)load CLIPSeg · wiring diagram](../docs-cn/art/node-139.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `COMBO` | Dropdown |
| Output 1 | `clipseg_model` | `CLIPSEGMODEL` | — |

<a name="node-140"></a>

### Batch CLIPSeg

Workflow ID `BatchCLIPSeg` · Menu `KJNodes/masking`

![Batch CLIPSeg · wiring diagram](../docs-cn/art/node-140.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `text` | `STRING` | Text |
| Required | `threshold` | `FLOAT` | 0.0 to 10.0 |
| Required | `binary_mask` | `BOOLEAN` | Boolean |
| Required | `combine_mask` | `BOOLEAN` | Boolean |
| Required | `use_cuda` | `BOOLEAN` | Boolean |
| Optional | `blur_sigma` | `FLOAT` | 0.0 to 100.0 |
| Optional | `opt_model` | `CLIPSEGMODEL` | — |
| Optional | `prev_mask` | `MASK` | Mask |
| Optional | `image_bg_level` | `FLOAT` | 0.0 to 1.0 |
| Optional | `invert` | `BOOLEAN` | Boolean |
| Output 1 | `Mask` | `MASK` | Mask |
| Output 2 | `Image` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-13.md) · [Next](ports-15.md)
