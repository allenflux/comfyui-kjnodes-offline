# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `FluxBlockLoraSelect` · Menu `KJNodes/experimental`

![Flux Block Lora Select · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `double_blocks.0.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.1.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.2.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.3.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.4.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.5.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.6.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.7.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.8.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.9.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.10.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.11.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.12.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.13.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.14.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.15.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.16.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.17.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `double_blocks.18.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.0.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.1.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.2.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.3.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.4.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.5.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.6.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.7.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.8.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.9.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.10.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.11.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.12.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.13.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.14.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.15.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.16.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.17.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.18.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.19.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.20.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.21.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.22.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.23.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.24.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.25.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.26.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.27.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.28.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.29.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.30.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.31.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.32.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.33.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.34.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.35.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.36.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.37.` | `FLOAT` | 0.0 to 1000.0 |
| Output 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-32"></a>

### GLIGENTextBoxApplyBatchCoords

Workflow ID `GLIGENTextBoxApplyBatchCoords` · Menu `KJNodes/experimental`

![GLIGENTextBoxApplyBatchCoords · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning_to` | `CONDITIONING` | Conditioning |
| Required | `latents` | `LATENT` | Latent samples |
| Required | `clip` | `CLIP` | Text encoder |
| Required | `gligen_textbox_model` | `GLIGEN` | — |
| Required | `coordinates` | `STRING` | Connected input |
| Required | `text` | `STRING` | Text |
| Required | `width` | `INT` | 8 to 4096 |
| Required | `height` | `INT` | 8 to 4096 |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Output 1 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 2 | `coord_preview` | `IMAGE` | Image batch |

<a name="node-33"></a>

### Ideogram4 Optimizations KJ

Workflow ID `Ideogram4OptimizationsKJ` · Menu `KJNodes/experimental`

![Ideogram4 Optimizations KJ · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `chunk_ffn` | `BOOLEAN` | Boolean |
| Required | `ffn_chunks` | `INT` | 1 to 64 |
| Required | `ffn_seq_threshold` | `INT` | 256 to 65536 |
| Required | `bf16_rope` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-34"></a>

### Interpolate Coords

Workflow ID `InterpolateCoords` · Menu `KJNodes/experimental`

![Interpolate Coords · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coordinates` | `STRING` | Connected input |
| Required | `interpolation_curve` | `FLOAT` | Connected input |
| Output 1 | `coordinates` | `STRING` | Text |

<a name="node-35"></a>

### Krea2 Prompt Weight

Workflow ID `Krea2PromptWeight` · Menu `KJNodes/experimental`

![Krea2 Prompt Weight · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip` | `CLIP` | Text encoder |
| Required | `model` | `MODEL` | Diffusion model |
| Required | `text` | `STRING` | Text |
| Required | `strength` | `FLOAT` | 0.0 to 4.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `conditioning` | `CONDITIONING` | Conditioning |

<a name="node-36"></a>

### Latent Inpaint TTM

Workflow ID `LatentInpaintTTM` · Menu `KJNodes/experimental`

![Latent Inpaint TTM · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `steps` | `INT` | 0 to 888 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-37"></a>

### MiniMax H3 Chunk FeedForward

Workflow ID `MiniMaxChunkFeedForward` · Menu `KJNodes/experimental`

![MiniMax H3 Chunk FeedForward · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `chunks` | `INT` | 1 to 64 |
| Required | `seq_threshold` | `INT` | 256 to 262144 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-38"></a>

### MiniMax H3 Low VRAM Attention

Workflow ID `MiniMaxLowVRAMAttention` · Menu `KJNodes/experimental`

![MiniMax H3 Low VRAM Attention · wiring diagram](../docs-cn/art/node-038.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `head_chunks` | `INT` | 1 to 56 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-39"></a>

### Model Patch Torch Settings

Workflow ID `ModelPatchTorchSettings` · Menu `KJNodes/experimental`

![Model Patch Torch Settings · wiring diagram](../docs-cn/art/node-039.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `enable_fp16_accumulation` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-40"></a>

### NABLA Attention KJ

Workflow ID `NABLA_AttentionKJ` · Menu `KJNodes/experimental`

![NABLA Attention KJ · wiring diagram](../docs-cn/art/node-040.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `window_time` | `INT` | Integer |
| Required | `window_width` | `INT` | Integer |
| Required | `window_height` | `INT` | Integer |
| Required | `sparsity` | `FLOAT` | 0.0 to 1.0 |
| Required | `torch_compile` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-03.md) · [Next](ports-05.md)
