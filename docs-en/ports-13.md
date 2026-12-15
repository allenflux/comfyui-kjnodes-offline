# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Get Latents From Batch Indexed](#node-121) | `GetLatentsFromBatchIndexed` | 3 / 0 | `LATENT` |
| [Insert Latent To Index](#node-122) | `InsertLatentToIndexed` | 3 / 0 | `LATENT` |
| [PreviewLatentNoiseMask](#node-123) | `PreviewLatentNoiseMask` | 1 / 0 | `MASK` |
| [DiT Block Lora Loader](#node-124) | `DiTBlockLoraLoader` | 2 / 3 | `MODEL` · `STRING` |
| [LoraExtractKJ](#node-125) | `LoraExtractKJ` | 11 / 0 | Output node |
| [LoraReduceRank](#node-126) | `LoraReduceRankKJ` | 6 / 0 | Output node |
| [LTX2 Attention Tuner Patch](#node-127) | `LTX2AttentionTunerPatch` | 7 / 0 | `MODEL` |
| [LTX2 Audio Latent Normalizing Sampling](#node-128) | `LTX2AudioLatentNormalizingSampling` | 2 / 0 | `MODEL` |
| [LTX2 Block Lora Select](#node-129) | `LTX2BlockLoraSelect` | 48 / 0 | `SELECTEDDITBLOCKS` |
| [LTX2 LoRA Loader Advanced](#node-130) | `LTX2LoraLoaderAdvanced` | 8 / 2 | `MODEL` · `STRING` |

<a name="node-121"></a>

### Get Latents From Batch Indexed

Workflow ID `GetLatentsFromBatchIndexed` · Menu `KJNodes/latents`

![Get Latents From Batch Indexed · wiring diagram](../docs-cn/art/node-121.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latents` | `LATENT` | Latent samples |
| Required | `indexes` | `STRING` | Text |
| Required | `latent_format` | `COMBO` | Dropdown |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-122"></a>

### Insert Latent To Index

Workflow ID `InsertLatentToIndexed` · Menu `KJNodes/latents`

![Insert Latent To Index · wiring diagram](../docs-cn/art/node-122.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source` | `LATENT` | Latent samples |
| Required | `destination` | `LATENT` | Latent samples |
| Required | `index` | `INT` | -1 to 4096 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-123"></a>

### PreviewLatentNoiseMask

Workflow ID `PreviewLatentNoiseMask` · Menu `KJNodes/latents`

![PreviewLatentNoiseMask · wiring diagram](../docs-cn/art/node-123.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-124"></a>

### DiT Block Lora Loader

Workflow ID `DiTBlockLoraLoader` · Menu `KJNodes/lora`

![DiT Block Lora Loader · wiring diagram](../docs-cn/art/node-124.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength_model` | `FLOAT` | -100.0 to 100.0 |
| Optional | `lora_name` | `COMBO` | Dropdown |
| Optional | `opt_lora_path` | `STRING` | Connected input |
| Optional | `blocks` | `SELECTEDDITBLOCKS` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `rank` | `STRING` | Text |

<a name="node-125"></a>

### LoraExtractKJ

Workflow ID `LoraExtractKJ` · Menu `KJNodes/lora`

![LoraExtractKJ · wiring diagram](../docs-cn/art/node-125.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `finetuned` | `MODEL,CLIP` | — |
| Required | `original` | `MODEL,CLIP` | — |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `rank` | `INT` | 1 to 4096 |
| Required | `lora_type` | `COMBO` | Dropdown |
| Required | `algorithm` | `COMBO` | Dropdown |
| Required | `lowrank_iters` | `INT` | 1 to 100 |
| Required | `output_dtype` | `COMBO` | Dropdown |
| Required | `bias_diff` | `BOOLEAN` | Boolean |
| Required | `adaptive_param` | `FLOAT` | 0.0 to 1.0 |
| Required | `clamp_quantile` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-126"></a>

### LoraReduceRank

Workflow ID `LoraReduceRankKJ` · Menu `KJNodes/lora`

![LoraReduceRank · wiring diagram](../docs-cn/art/node-126.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `new_rank` | `INT` | 1 to 4096 |
| Required | `dynamic_method` | `COMBO` | Dropdown |
| Required | `dynamic_param` | `FLOAT` | 0.0 to 2.0 |
| Required | `output_dtype` | `COMBO` | Dropdown |
| Required | `verbose` | `BOOLEAN` | Boolean |

This node can serve as a workflow output.

<a name="node-127"></a>

### LTX2 Attention Tuner Patch

Workflow ID `LTX2AttentionTunerPatch` · Menu `KJNodes/ltxv`

![LTX2 Attention Tuner Patch · wiring diagram](../docs-cn/art/node-127.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `blocks` | `STRING` | Text |
| Required | `video_scale` | `FLOAT` | 0.0 to 100 |
| Required | `audio_scale` | `FLOAT` | 0.0 to 100 |
| Required | `audio_to_video_scale` | `FLOAT` | 0.0 to 100 |
| Required | `video_to_audio_scale` | `FLOAT` | 0.0 to 100 |
| Required | `triton_kernels` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-128"></a>

### LTX2 Audio Latent Normalizing Sampling

Workflow ID `LTX2AudioLatentNormalizingSampling` · Menu `KJNodes/ltxv`

![LTX2 Audio Latent Normalizing Sampling · wiring diagram](../docs-cn/art/node-128.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `audio_normalization_factors` | `STRING` | Text |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-129"></a>

### LTX2 Block Lora Select

Workflow ID `LTX2BlockLoraSelect` · Menu `KJNodes/ltxv`

![LTX2 Block Lora Select · wiring diagram](../docs-cn/art/node-129.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks.0.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.1.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.2.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.3.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.4.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.5.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.6.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.7.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.8.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.9.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.10.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.11.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.12.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.13.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.14.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.15.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.16.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.17.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.18.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.19.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.20.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.21.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.22.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.23.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.24.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.25.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.26.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.27.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.28.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.29.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.30.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.31.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.32.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.33.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.34.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.35.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.36.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.37.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.38.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.39.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.40.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.41.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.42.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.43.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.44.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.45.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.46.` | `FLOAT` | 0.0 to 10000.0 |
| Required | `blocks.47.` | `FLOAT` | 0.0 to 10000.0 |
| Output 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-130"></a>

### LTX2 LoRA Loader Advanced

Workflow ID `LTX2LoraLoaderAdvanced` · Menu `KJNodes/ltxv`

![LTX2 LoRA Loader Advanced · wiring diagram](../docs-cn/art/node-130.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `lora_name` | `COMBO` | Dropdown |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength_model` | `FLOAT` | -100.0 to 100.0 |
| Required | `video` | `FLOAT` | 0.0 to 1.0 |
| Required | `video_to_audio` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio` | `FLOAT` | 0.0 to 1.0 |
| Required | `audio_to_video` | `FLOAT` | 0.0 to 1.0 |
| Required | `other` | `FLOAT` | 0.0 to 1.0 |
| Optional | `opt_lora_path` | `STRING` | Connected input |
| Optional | `blocks` | `SELECTEDDITBLOCKS` | — |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `rank` | `STRING` | Text |
| Output 3 | `loaded_keys_info` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-12.md) · [Next](ports-14.md)
