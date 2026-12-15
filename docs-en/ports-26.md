# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Model Save KJ](#node-251) | `ModelSaveKJ` | 3 / 0 | Output node |
| [Set Shakker Labs Union ControlNet Type](#node-252) | `SetShakkerLabsUnionControlNetType` | 2 / 0 | `CONTROL_NET` |
| [LTXVAddGuidesFromBatch](#node-253) | `LTXVAddGuidesFromBatch` | 6 / 0 | `CONDITIONING` · `LATENT` |
| [AddNoiseToTrackPath](#node-254) | `AddNoiseToTrackPath` | 6 / 0 | `TRACKS` |
| [GetTrackRange](#node-255) | `GetTrackRange` | 3 / 0 | `TRACKS` |
| [WanImageToVideoSVIPro](#node-256) | `WanImageToVideoSVIPro` | 5 / 1 | `CONDITIONING` · `LATENT` |
| [Image Pad For Outpaint Masked](#node-257) | `ImagePadForOutpaintMasked` | 6 / 1 | `IMAGE` · `MASK` |
| [Image Pad For Outpaint Target Size](#node-258) | `ImagePadForOutpaintTargetSize` | 5 / 1 | `IMAGE` · `MASK` |
| [Image Prep For ICLora](#node-259) | `ImagePrepForICLora` | 4 / 3 | `IMAGE` · `MASK` |
| [While Loop Close](#node-260) | `_WhileLoopClose` | 2 / 5 | `*` |

<a name="node-251"></a>

### Model Save KJ

Workflow ID `ModelSaveKJ` · Menu `advanced/model_merging`

![Model Save KJ · wiring diagram](../docs-cn/art/node-251.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `model_key_prefix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-252"></a>

### Set Shakker Labs Union ControlNet Type

Workflow ID `SetShakkerLabsUnionControlNetType` · Menu `conditioning/controlnet`

![Set Shakker Labs Union ControlNet Type · wiring diagram](../docs-cn/art/node-252.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `control_net` | `CONTROL_NET` | ControlNet |
| Required | `type` | `COMBO` | Dropdown |
| Output 1 | `CONTROL_NET` | `CONTROL_NET` | ControlNet |

<a name="node-253"></a>

### LTXVAddGuidesFromBatch

Workflow ID `LTXVAddGuidesFromBatch` · Menu `conditioning/ltxv`

![LTXVAddGuidesFromBatch · wiring diagram](../docs-cn/art/node-253.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `images` | `IMAGE` | Image batch |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-254"></a>

### AddNoiseToTrackPath

Workflow ID `AddNoiseToTrackPath` · Menu `conditioning/video_models`

![AddNoiseToTrackPath · wiring diagram](../docs-cn/art/node-254.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tracks` | `TRACKS` | — |
| Required | `strength` | `FLOAT` | 0.0 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Required | `noise_x_ratio` | `FLOAT` | 0.0 to 100.0 |
| Required | `noise_y_ratio` | `FLOAT` | 0.0 to 100.0 |
| Required | `noise_temporal_ratio` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `TRACKS` | `TRACKS` | — |

<a name="node-255"></a>

### GetTrackRange

Workflow ID `GetTrackRange` · Menu `conditioning/video_models`

![GetTrackRange · wiring diagram](../docs-cn/art/node-255.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tracks` | `TRACKS` | — |
| Required | `start_index` | `INT` | -10000 to 10000 |
| Required | `num_frames` | `INT` | 1 to 10000 |
| Output 1 | `TRACKS` | `TRACKS` | — |

<a name="node-256"></a>

### WanImageToVideoSVIPro

Workflow ID `WanImageToVideoSVIPro` · Menu `conditioning/video_models`

![WanImageToVideoSVIPro · wiring diagram](../docs-cn/art/node-256.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `length` | `INT` | 1 to 16384 |
| Required | `anchor_samples` | `LATENT` | Latent samples |
| Required | `motion_latent_count` | `INT` | 0 to 128 |
| Optional | `prev_samples` | `LATENT` | Latent samples |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-257"></a>

### Image Pad For Outpaint Masked

Workflow ID `ImagePadForOutpaintMasked` · Menu `image`

![Image Pad For Outpaint Masked · wiring diagram](../docs-cn/art/node-257.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `left` | `INT` | 0 to 16384 |
| Required | `top` | `INT` | 0 to 16384 |
| Required | `right` | `INT` | 0 to 16384 |
| Required | `bottom` | `INT` | 0 to 16384 |
| Required | `feathering` | `INT` | 0 to 16384 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-258"></a>

### Image Pad For Outpaint Target Size

Workflow ID `ImagePadForOutpaintTargetSize` · Menu `image`

![Image Pad For Outpaint Target Size · wiring diagram](../docs-cn/art/node-258.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `target_width` | `INT` | 0 to 16384 |
| Required | `target_height` | `INT` | 0 to 16384 |
| Required | `feathering` | `INT` | 0 to 16384 |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-259"></a>

### Image Prep For ICLora

Workflow ID `ImagePrepForICLora` · Menu `image`

![Image Prep For ICLora · wiring diagram](../docs-cn/art/node-259.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `reference_image` | `IMAGE` | Image batch |
| Required | `output_width` | `INT` | 1 to 4096 |
| Required | `output_height` | `INT` | 1 to 4096 |
| Required | `border_width` | `INT` | 0 to 4096 |
| Optional | `latent_image` | `IMAGE` | Image batch |
| Optional | `latent_mask` | `MASK` | Mask |
| Optional | `reference_mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-260"></a>

### While Loop Close

Workflow ID `_WhileLoopClose` · Menu `looping`

![While Loop Close · wiring diagram](../docs-cn/art/node-260.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `flow_control` | `FLOW_CONTROL` | — |
| Required | `condition` | `BOOLEAN` | Connected input |
| Optional | `initial_value0` | `*` | Wildcard |
| Optional | `initial_value1` | `*` | Wildcard |
| Optional | `initial_value2` | `*` | Wildcard |
| Optional | `initial_value3` | `*` | Wildcard |
| Optional | `initial_value4` | `*` | Wildcard |
| Output 1 | `value0` | `*` | Wildcard |
| Output 2 | `value1` | `*` | Wildcard |
| Output 3 | `value2` | `*` | Wildcard |
| Output 4 | `value3` | `*` | Wildcard |
| Output 5 | `value4` | `*` | Wildcard |

[Node index](nodes.md) · [Previous](ports-25.md) · [Next](ports-27.md)
