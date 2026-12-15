# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Preview Image Or Mask](#node-191) | `PreviewImageOrMask` | 1 / 0 | Output node |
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

Workflow ID `PreviewImageOrMask` · Menu `KJNodes/misc`

![Preview Image Or Mask · wiring diagram](../docs-cn/art/node-191.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `IMAGE,MASK` | — |

This node can serve as a workflow output.

<a name="node-192"></a>

### Save String KJ

Workflow ID `SaveStringKJ` · Menu `KJNodes/misc`

![Save String KJ · wiring diagram](../docs-cn/art/node-192.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Connected input |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `output_folder` | `STRING` | Text |
| Optional | `file_extension` | `STRING` | Text |
| Output 1 | `filename` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-193"></a>

### Scale Batch Prompt Schedule

Workflow ID `ScaleBatchPromptSchedule` · Menu `KJNodes/misc`

![Scale Batch Prompt Schedule · wiring diagram](../docs-cn/art/node-193.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_str` | `STRING` | Connected input |
| Required | `old_frame_count` | `INT` | Connected input |
| Required | `new_frame_count` | `INT` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-194"></a>

### SimpleCalculatorKJ

Workflow ID `SimpleCalculatorKJ` · Menu `KJNodes/misc`

![SimpleCalculatorKJ · wiring diagram](../docs-cn/art/node-194.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `expression` | `STRING` | Text |
| Required | `variables` | `COMFY_AUTOGROW_V3` | — |
| Output 1 | `FLOAT` | `FLOAT` | Float |
| Output 2 | `INT` | `INT` | Integer |
| Output 3 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-195"></a>

### Sleep

Workflow ID `Sleep` · Menu `KJNodes/misc`

![Sleep · wiring diagram](../docs-cn/art/node-195.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Required | `minutes` | `INT` | 0 to 1439 |
| Required | `seconds` | `FLOAT` | 0.0 to 59.99 |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-196"></a>

### String to Float List

Workflow ID `StringToFloatList` · Menu `KJNodes/misc`

![String to Float List · wiring diagram](../docs-cn/art/node-196.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-197"></a>

### Timer Node KJ

Workflow ID `TimerNodeKJ` · Menu `KJNodes/misc`

![Timer Node KJ · wiring diagram](../docs-cn/art/node-197.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any_input` | `*` | Wildcard |
| Required | `mode` | `COMBO` | `start` / `stop` |
| Required | `name` | `STRING` | Text |
| Optional | `timer` | `TIMER` | — |
| Output 1 | `any_output` | `*` | Wildcard |
| Output 2 | `timer` | `TIMER` | — |
| Output 3 | `time` | `INT` | Integer |

<a name="node-198"></a>

### VisualizeSigmasKJ

Workflow ID `VisualizeSigmasKJ` · Menu `KJNodes/misc`

![VisualizeSigmasKJ · wiring diagram](../docs-cn/art/node-198.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sigmas` | `SIGMAS` | Sigma schedule |
| Required | `start_step` | `INT` | -1 to 1000 |
| Required | `end_step` | `INT` | -1 to 1000 |
| Output 1 | `sigmas_out` | `SIGMAS` | Sigma schedule |
| Output 2 | `image` | `IMAGE` | Image batch |

<a name="node-199"></a>

### CheckpointLoaderKJ

Workflow ID `CheckpointLoaderKJ` · Menu `KJNodes/model_loaders`

![CheckpointLoaderKJ · wiring diagram](../docs-cn/art/node-199.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `ckpt_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Required | `compute_dtype` | `COMBO` | Dropdown |
| Required | `patch_cublaslinear` | `BOOLEAN` | Boolean |
| Required | `sage_attention` | `COMBO` | Dropdown |
| Required | `enable_fp16_accumulation` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |
| Output 2 | `CLIP` | `CLIP` | Text encoder |
| Output 3 | `VAE` | `VAE` | VAE |

<a name="node-200"></a>

### Diffusion Model Loader KJ

Workflow ID `DiffusionModelLoaderKJ` · Menu `KJNodes/model_loaders`

![Diffusion Model Loader KJ · wiring diagram](../docs-cn/art/node-200.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model_name` | `COMBO` | Dropdown |
| Required | `weight_dtype` | `COMBO` | Dropdown |
| Required | `compute_dtype` | `COMBO` | Dropdown |
| Required | `patch_cublaslinear` | `BOOLEAN` | Boolean |
| Required | `sage_attention` | `COMBO` | Dropdown |
| Required | `enable_fp16_accumulation` | `BOOLEAN` | Boolean |
| Optional | `extra_state_dict` | `STRING` | Connected input |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-19.md) · [Next](ports-21.md)
