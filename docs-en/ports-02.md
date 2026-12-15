# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BOOL Constant](#node-11) | `BOOLConstant` | 1 / 0 | `BOOLEAN` |
| [Float Constant](#node-12) | `FloatConstant` | 1 / 0 | `FLOAT` |
| [INT Constant](#node-13) | `INTConstant` | 1 / 0 | `INT` |
| [String Constant](#node-14) | `StringConstant` | 1 / 0 | `STRING` |
| [String Constant Multiline](#node-15) | `StringConstantMultiline` | 2 / 0 | `STRING` |
| [Custom ControlNet Weights Flux From List](#node-16) | `CustomControlNetWeightsFluxFromList` | 1 / 3 | `CONTROL_NET_WEIGHTS` · `TIMESTEP_KEYFRAME` |
| [Create Audio Mask](#node-17) | `CreateAudioMask` | 6 / 0 | `IMAGE` |
| [Create Fade Mask](#node-18) | `CreateFadeMask` | 9 / 0 | `MASK` |
| [Patch Model Patcher Order](#node-19) | `PatchModelPatcherOrder` | 3 / 0 | `MODEL` |
| [TorchCompileCosmosModel](#node-20) | `TorchCompileCosmosModel` | 1 / 0 | `*` |

<a name="node-11"></a>

### BOOL Constant

Workflow ID `BOOLConstant` · Menu `KJNodes/constants`

![BOOL Constant · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `BOOLEAN` | Boolean |
| Output 1 | `value` | `BOOLEAN` | Boolean |

<a name="node-12"></a>

### Float Constant

Workflow ID `FloatConstant` · Menu `KJNodes/constants`

![Float Constant · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `FLOAT` | Float |
| Output 1 | `value` | `FLOAT` | Float |

<a name="node-13"></a>

### INT Constant

Workflow ID `INTConstant` · Menu `KJNodes/constants`

![INT Constant · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `value` | `INT` | Integer |
| Output 1 | `value` | `INT` | Integer |

<a name="node-14"></a>

### String Constant

Workflow ID `StringConstant` · Menu `KJNodes/constants`

![String Constant · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-15"></a>

### String Constant Multiline

Workflow ID `StringConstantMultiline` · Menu `KJNodes/constants`

![String Constant Multiline · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string` | `STRING` | Text |
| Required | `strip_newlines` | `BOOLEAN` | Boolean |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-16"></a>

### Custom ControlNet Weights Flux From List

Workflow ID `CustomControlNetWeightsFluxFromList` · Menu `KJNodes/controlnet`

![Custom ControlNet Weights Flux From List · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `list_of_floats` | `FLOAT` | Connected input |
| Optional | `uncond_multiplier` | `FLOAT` | 0.0 to 1.0 |
| Optional | `cn_extras` | `CN_WEIGHTS_EXTRAS` | — |
| Optional | `autosize` | `ACNAUTOSIZE` | — |
| Output 1 | `CN_WEIGHTS` | `CONTROL_NET_WEIGHTS` | — |
| Output 2 | `TK_SHORTCUT` | `TIMESTEP_KEYFRAME` | — |

<a name="node-17"></a>

### Create Audio Mask

Workflow ID `CreateAudioMask` · Menu `KJNodes/deprecated`

![Create Audio Mask · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 1 to 255 |
| Required | `scale` | `FLOAT` | 0.0 to 2.0 |
| Required | `audio_path` | `STRING` | Text |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-18"></a>

### Create Fade Mask

Workflow ID `CreateFadeMask` · Menu `KJNodes/deprecated`

![Create Fade Mask · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 2 to 10000 |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| Required | `start_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `midpoint_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `midpoint_frame` | `INT` | 0 to 4096 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-19"></a>

### Patch Model Patcher Order

Workflow ID `PatchModelPatcherOrder` · Menu `KJNodes/deprecated`

![Patch Model Patcher Order · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `patch_order` | `COMBO` | Dropdown |
| Required | `full_load` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-20"></a>

### TorchCompileCosmosModel

Workflow ID `TorchCompileCosmosModel` · Menu `KJNodes/deprecated`

![TorchCompileCosmosModel · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
