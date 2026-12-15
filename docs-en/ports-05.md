# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Patch Flash Attention KJ](#node-41) | `PatchFlashAttentionKJ` | 1 / 1 | `MODEL` |
| [Patch Sage Attention KJ](#node-42) | `PathchSageAttentionKJ` | 2 / 1 | `MODEL` |
| [Patch Triton VAE](#node-43) | `PatchTritonVAE` | 5 / 0 | `VAE` |
| [PiD Color Bias Correction](#node-44) | `PiDColorBiasCorrection` | 3 / 0 | `MODEL` |
| [Plot Coordinates](#node-45) | `PlotCoordinates` | 6 / 1 | `IMAGE` · `INT` |
| [Points Editor](#node-46) | `PointsEditor` | 9 / 1 | `STRING` · `BBOX` · `MASK` … |
| [Scheduled CFG Guidance](#node-47) | `ScheduledCFGGuidance` | 6 / 0 | `GUIDER` |
| [Stable Zero123 Batch Schedule](#node-48) | `StableZero123_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Style Model Apply Advanced](#node-49) | `StyleModelApplyAdvanced` | 4 / 0 | `CONDITIONING` |
| [SV3D Batch Schedule](#node-50) | `SV3D_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |

<a name="node-41"></a>

### Patch Flash Attention KJ

Workflow ID `PatchFlashAttentionKJ` · Menu `KJNodes/experimental`

![Patch Flash Attention KJ · wiring diagram](../docs-cn/art/node-041.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Optional | `allow_compile` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-42"></a>

### Patch Sage Attention KJ

Workflow ID `PathchSageAttentionKJ` · Menu `KJNodes/experimental`

![Patch Sage Attention KJ · wiring diagram](../docs-cn/art/node-042.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `sage_attention` | `COMBO` | Dropdown |
| Optional | `allow_compile` | `BOOLEAN` | Boolean |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-43"></a>

### Patch Triton VAE

Workflow ID `PatchTritonVAE` · Menu `KJNodes/experimental`

![Patch Triton VAE · wiring diagram](../docs-cn/art/node-043.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `vae` | `VAE` | VAE |
| Required | `fuse_norm_silu` | `BOOLEAN` | Boolean |
| Required | `channels_last` | `BOOLEAN` | Boolean |
| Required | `int8_conv` | `BOOLEAN` | Boolean |
| Required | `autotune` | `BOOLEAN` | Boolean |
| Output 1 | `vae` | `VAE` | VAE |

<a name="node-44"></a>

### PiD Color Bias Correction

Workflow ID `PiDColorBiasCorrection` · Menu `KJNodes/experimental`

![PiD Color Bias Correction · wiring diagram](../docs-cn/art/node-044.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `strength` | `FLOAT` | -20.0 to 20.0 |
| Required | `backbone` | `COMBO` | Dropdown |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-45"></a>

### Plot Coordinates

Workflow ID `PlotCoordinates` · Menu `KJNodes/experimental`

![Plot Coordinates · wiring diagram](../docs-cn/art/node-045.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coordinates` | `STRING` | Connected input |
| Required | `text` | `STRING` | Text |
| Required | `width` | `INT` | 8 to 4096 |
| Required | `height` | `INT` | 8 to 4096 |
| Required | `bbox_width` | `INT` | 8 to 4096 |
| Required | `bbox_height` | `INT` | 8 to 4096 |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `bbox_width` | `INT` | Integer |
| Output 5 | `bbox_height` | `INT` | Integer |

<a name="node-46"></a>

### Points Editor

Workflow ID `PointsEditor` · Menu `KJNodes/experimental`

![Points Editor · wiring diagram](../docs-cn/art/node-046.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `points_store` | `STRING` | Text |
| Required | `coordinates` | `STRING` | Text |
| Required | `neg_coordinates` | `STRING` | Text |
| Required | `bbox_store` | `STRING` | Text |
| Required | `bboxes` | `STRING` | Text |
| Required | `bbox_format` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 8 to 4096 |
| Required | `height` | `INT` | 8 to 4096 |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Optional | `bg_image` | `IMAGE` | Image batch |
| Output 1 | `positive_coords` | `STRING` | Text |
| Output 2 | `negative_coords` | `STRING` | Text |
| Output 3 | `bbox` | `BBOX` | — |
| Output 4 | `bbox_mask` | `MASK` | Mask |
| Output 5 | `cropped_image` | `IMAGE` | Image batch |

<a name="node-47"></a>

### Scheduled CFG Guidance

Workflow ID `ScheduledCFGGuidance` · Menu `KJNodes/experimental`

![Scheduled CFG Guidance · wiring diagram](../docs-cn/art/node-047.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `negative` | `CONDITIONING` | Conditioning |
| Required | `cfg` | `FLOAT` | 0.0 to 100.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `GUIDER` | `GUIDER` | — |

<a name="node-48"></a>

### Stable Zero123 Batch Schedule

Workflow ID `StableZero123_BatchSchedule` · Menu `KJNodes/experimental`

![Stable Zero123 Batch Schedule · wiring diagram](../docs-cn/art/node-048.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `init_image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 16 to 16384 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| Required | `azimuth_points_string` | `STRING` | Text |
| Required | `elevation_points_string` | `STRING` | Text |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

<a name="node-49"></a>

### Style Model Apply Advanced

Workflow ID `StyleModelApplyAdvanced` · Menu `KJNodes/experimental`

![Style Model Apply Advanced · wiring diagram](../docs-cn/art/node-049.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Required | `style_model` | `STYLE_MODEL` | — |
| Required | `clip_vision_output` | `CLIP_VISION_OUTPUT` | — |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `CONDITIONING` | `CONDITIONING` | Conditioning |

<a name="node-50"></a>

### SV3D Batch Schedule

Workflow ID `SV3D_BatchSchedule` · Menu `KJNodes/experimental`

![SV3D Batch Schedule · wiring diagram](../docs-cn/art/node-050.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `clip_vision` | `CLIP_VISION` | — |
| Required | `init_image` | `IMAGE` | Image batch |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 16 to 16384 |
| Required | `height` | `INT` | 16 to 16384 |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| Required | `azimuth_points_string` | `STRING` | Text |
| Required | `elevation_points_string` | `STRING` | Text |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |
| Output 3 | `latent` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-04.md) · [Next](ports-06.md)
