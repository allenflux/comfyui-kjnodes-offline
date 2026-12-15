# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `DiffusionModelSelector` · Menu `KJNodes/model_loaders`

![Diffusion Model Selector · wiring diagram](../docs-cn/art/node-201.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Output 1 | `model_path` | `STRING` | Text |

<a name="node-202"></a>

### GGUFLoaderKJ

Workflow ID `GGUFLoaderKJ` · Menu `KJNodes/model_loaders`

![GGUFLoaderKJ · wiring diagram](../docs-cn/art/node-202.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `extra_model_name` | `COMBO` | Dropdown |
| Required | `dequant_dtype` | `COMBO` | Dropdown |
| Required | `patch_dtype` | `COMBO` | Dropdown |
| Required | `patch_on_device` | `BOOLEAN` | Boolean |
| Required | `enable_fp16_accumulation` | `BOOLEAN` | Boolean |
| Required | `attention_override` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-203"></a>

### Custom Sigmas

Workflow ID `CustomSigmas` · Menu `KJNodes/noise`

![Custom Sigmas · wiring diagram](../docs-cn/art/node-203.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas_string` | `STRING` | Text |
| Required | `interpolate_to_steps` | `INT` | 0 to 255 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-204"></a>

### Flip Sigmas Adjusted

Workflow ID `FlipSigmasAdjusted` · Menu `KJNodes/noise`

![Flip Sigmas Adjusted · wiring diagram](../docs-cn/art/node-204.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `divide_by_last_sigma` | `BOOLEAN` | Boolean |
| Required | `divide_by` | `FLOAT` | 1 to 255 |
| Required | `offset_by` | `INT` | -100 to 100 |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |
| Output 2 | `sigmas_string` | `STRING` | Text |

<a name="node-205"></a>

### Float To Sigmas

Workflow ID `FloatToSigmas` · Menu `KJNodes/noise`

![Float To Sigmas · wiring diagram](../docs-cn/art/node-205.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `float_list` | `FLOAT` | Connected input |
| Output 1 | `SIGMAS` | `SIGMAS` | Sigma schedule |

<a name="node-206"></a>

### Generate Noise

Workflow ID `GenerateNoise` · Menu `KJNodes/noise`

![Generate Noise · wiring diagram](../docs-cn/art/node-206.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `seed` | `INT` | Integer |
| Required | `multiplier` | `FLOAT` | 0.0 to 4096 |
| Required | `constant_batch_noise` | `BOOLEAN` | Boolean |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Optional | `model` | `MODEL` | Diffusion model |
| Optional | `sigmas` | `SIGMAS` | Sigma schedule |
| Optional | `latent_channels` | `COMBO` | Dropdown |
| Optional | `shape` | `COMBO` | Dropdown |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-207"></a>

### Inject Noise To Latent

Workflow ID `InjectNoiseToLatent` · Menu `KJNodes/noise`

![Inject Noise To Latent · wiring diagram](../docs-cn/art/node-207.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latents` | `LATENT` | Latent samples |
| Required | `strength` | `FLOAT` | 0.0 to 200.0 |
| Required | `noise` | `LATENT` | Latent samples |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Required | `average` | `BOOLEAN` | Boolean |
| Optional | `mask` | `MASK` | Mask |
| Optional | `mix_randn_amount` | `FLOAT` | 0.0 to 1000.0 |
| Optional | `seed` | `INT` | Integer |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

<a name="node-208"></a>

### Sigmas To Float

Workflow ID `SigmasToFloat` · Menu `KJNodes/noise`

![Sigmas To Float · wiring diagram](../docs-cn/art/node-208.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Output 1 | `float` | `FLOAT` | Float |

<a name="node-209"></a>

### SamplerSelfRefineVideo

Workflow ID `SamplerSelfRefineVideo` · Menu `KJNodes/samplers`

![SamplerSelfRefineVideo · wiring diagram](../docs-cn/art/node-209.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `certain_percentage` | `FLOAT` | 0.0 to 1.0 |
| Required | `uncertainty_threshold` | `FLOAT` | 0.0 to 1.0 |
| Required | `verbose` | `BOOLEAN` | Boolean |
| Required | `seed` | `INT` | Integer |
| Optional | `latent` | `LATENT` | Latent samples |
| Output 1 | `SAMPLER` | `SAMPLER` | Sampler |

<a name="node-210"></a>

### Get Preview Override Frames

Workflow ID `GetPreviewOverrideFramesKJ` · Menu `KJNodes/sampling`

![Get Preview Override Frames · wiring diagram](../docs-cn/art/node-210.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `after_sample` | `LATENT,IMAGE` | — |
| Output 1 | `frames` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-20.md) · [Next](ports-22.md)
