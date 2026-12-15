# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Wan Chunk FeedForward](#node-231) | `WanChunkFeedForward` | 3 / 0 | `MODEL` |
| [Wan21 Block Lora Select](#node-232) | `Wan21BlockLoraSelect` | 40 / 0 | `SELECTEDDITBLOCKS` |
| [WanVideo Enhance A Video (native)](#node-233) | `WanVideoEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [WanVideo Mem Eff Sage Attention Patch](#node-234) | `WanVideoMemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [WanVideoNAG](#node-235) | `WanVideoNAG` | 5 / 2 | `MODEL` |
| [Mask Or Image To Weight](#node-236) | `MaskOrImageToWeight` | 1 / 2 | `FLOAT` · `STRING` |
| [Spline Editor](#node-237) | `SplineEditor` | 10 / 3 | `MASK` · `STRING` · `FLOAT` … |
| [Weight Schedule Convert](#node-238) | `WeightScheduleConvert` | 4 / 5 | `FLOAT` · `STRING` · `INT` |
| [Weight Schedule Extend](#node-239) | `WeightScheduleExtend` | 3 / 0 | `FLOAT` |
| [Differential Diffusion Advanced](#node-240) | `DifferentialDiffusionAdvanced` | 4 / 0 | `MODEL` · `LATENT` |

<a name="node-231"></a>

### Wan Chunk FeedForward

Workflow ID `WanChunkFeedForward` · Menu `KJNodes/wan`

![Wan Chunk FeedForward · wiring diagram](../docs-cn/art/node-231.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `chunks` | `INT` | 1 to 100 |
| Required | `dim_threshold` | `INT` | 1024 to 16384 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-232"></a>

### Wan21 Block Lora Select

Workflow ID `Wan21BlockLoraSelect` · Menu `KJNodes/wan`

![Wan21 Block Lora Select · wiring diagram](../docs-cn/art/node-232.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `blocks.0.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.1.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.2.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.3.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.4.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.5.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.6.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.7.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.8.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.9.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.10.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.11.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.12.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.13.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.14.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.15.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.16.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.17.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.18.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.19.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.20.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.21.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.22.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.23.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.24.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.25.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.26.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.27.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.28.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.29.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.30.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.31.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.32.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.33.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.34.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.35.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.36.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.37.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.38.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `blocks.39.` | `FLOAT` | 0.0 to 1000.0 |
| Output 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-233"></a>

### WanVideo Enhance A Video (native)

Workflow ID `WanVideoEnhanceAVideoKJ` · Menu `KJNodes/wan`

![WanVideo Enhance A Video (native) · wiring diagram](../docs-cn/art/node-233.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `weight` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-234"></a>

### WanVideo Mem Eff Sage Attention Patch

Workflow ID `WanVideoMemoryEfficientSageAttentionPatch` · Menu `KJNodes/wan`

![WanVideo Mem Eff Sage Attention Patch · wiring diagram](../docs-cn/art/node-234.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-235"></a>

### WanVideoNAG

Workflow ID `WanVideoNAG` · Menu `KJNodes/wan`

![WanVideoNAG · wiring diagram](../docs-cn/art/node-235.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `nag_scale` | `FLOAT` | 0.0 to 100.0 |
| Required | `nag_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `nag_tau` | `FLOAT` | 0.0 to 10.0 |
| Optional | `input_type` | `COMBO` | Dropdown |
| Optional | `inplace` | `BOOLEAN` | Boolean |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-236"></a>

### Mask Or Image To Weight

Workflow ID `MaskOrImageToWeight` · Menu `KJNodes/weights`

![Mask Or Image To Weight · wiring diagram](../docs-cn/art/node-236.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `output_type` | `COMBO` | Dropdown |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `masks` | `MASK` | Mask |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `STRING` | `STRING` | Text |

<a name="node-237"></a>

### Spline Editor

Workflow ID `SplineEditor` · Menu `KJNodes/weights`

![Spline Editor · wiring diagram](../docs-cn/art/node-237.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `points_store` | `STRING` | Text |
| Required | `coordinates` | `STRING` | Text |
| Required | `mask_width` | `INT` | 8 to 4096 |
| Required | `mask_height` | `INT` | 8 to 4096 |
| Required | `points_to_sample` | `INT` | 2 to 1000 |
| Required | `sampling_method` | `COMBO` | Dropdown |
| Required | `interpolation` | `COMBO` | Dropdown |
| Required | `tension` | `FLOAT` | 0.0 to 1.0 |
| Required | `repeat_output` | `INT` | 1 to 4096 |
| Required | `float_output_type` | `COMBO` | Dropdown |
| Optional | `min_value` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `max_value` | `FLOAT` | -10000.0 to 10000.0 |
| Optional | `bg_image` | `IMAGE` | Image batch |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `coord_str` | `STRING` | Text |
| Output 3 | `float` | `FLOAT` | Float |
| Output 4 | `count` | `INT` | Integer |
| Output 5 | `normalized_str` | `STRING` | Text |

<a name="node-238"></a>

### Weight Schedule Convert

Workflow ID `WeightScheduleConvert` · Menu `KJNodes/weights`

![Weight Schedule Convert · wiring diagram](../docs-cn/art/node-238.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_values` | `FLOAT` | Connected input |
| Required | `output_type` | `COMBO` | Dropdown |
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `repeat` | `INT` | 1 to 255 |
| Optional | `remap_to_frames` | `INT` | Integer |
| Optional | `interpolation_curve` | `FLOAT` | Connected input |
| Optional | `remap_values` | `BOOLEAN` | Boolean |
| Optional | `remap_min` | `FLOAT` | -100000 to 100000.0 |
| Optional | `remap_max` | `FLOAT` | -100000 to 100000.0 |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `STRING` | `STRING` | Text |
| Output 3 | `INT` | `INT` | Integer |

<a name="node-239"></a>

### Weight Schedule Extend

Workflow ID `WeightScheduleExtend` · Menu `KJNodes/weights`

![Weight Schedule Extend · wiring diagram](../docs-cn/art/node-239.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_values_1` | `FLOAT` | Connected input |
| Required | `input_values_2` | `FLOAT` | Connected input |
| Required | `output_type` | `COMBO` | Dropdown |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-240"></a>

### Differential Diffusion Advanced

Workflow ID `DifferentialDiffusionAdvanced` · Menu `_for_testing`

![Differential Diffusion Advanced · wiring diagram](../docs-cn/art/node-240.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `samples` | `LATENT` | Latent samples |
| Required | `mask` | `MASK` | Mask |
| Required | `multiplier` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-23.md) · [Next](ports-25.md)
