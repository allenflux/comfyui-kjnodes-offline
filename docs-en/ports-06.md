# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Webcam Capture CV2](#node-51) | `WebcamCaptureCV2` | 6 / 0 | `IMAGE` |
| [Apply RifleXRoPE HunuyanVideo](#node-52) | `ApplyRifleXRoPE_HunuyanVideo` | 3 / 0 | `MODEL` |
| [Hunyuan Video Block Lora Select](#node-53) | `HunyuanVideoBlockLoraSelect` | 60 / 0 | `SELECTEDDITBLOCKS` |
| [HunyuanVideo Encode Keyframes To Cond](#node-54) | `HunyuanVideoEncodeKeyframesToCond` | 10 / 1 | `MODEL` · `CONDITIONING` · `LATENT` |
| [Leapfusion Hunyuan I2V Patcher](#node-55) | `LeapfusionHunyuanI2VPatcher` | 6 / 0 | `MODEL` |
| [BBOX to Bounding Box KJ](#node-56) | `BBOXToBoundingBoxKJ` | 3 / 0 | `BOUNDING_BOX` |
| [Color Match](#node-57) | `ColorMatch` | 3 / 2 | `IMAGE` |
| [ColorMatchV2](#node-58) | `ColorMatchV2` | 5 / 0 | `IMAGE` |
| [Create Gradient From Coords](#node-59) | `CreateGradientFromCoords` | 6 / 0 | `IMAGE` |
| [Create Shape Image On Path](#node-60) | `CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |

<a name="node-51"></a>

### Webcam Capture CV2

Workflow ID `WebcamCaptureCV2` · Menu `KJNodes/experimental`

![Webcam Capture CV2 · wiring diagram](../docs-cn/art/node-051.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 4096 |
| Required | `y` | `INT` | 0 to 4096 |
| Required | `width` | `INT` | 0 to 4096 |
| Required | `height` | `INT` | 0 to 4096 |
| Required | `cam_index` | `INT` | 0 to 255 |
| Required | `release` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-52"></a>

### Apply RifleXRoPE HunuyanVideo

Workflow ID `ApplyRifleXRoPE_HunuyanVideo` · Menu `KJNodes/hunyuanvideo`

![Apply RifleXRoPE HunuyanVideo · wiring diagram](../docs-cn/art/node-052.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `k` | `INT` | 1 to 100 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-53"></a>

### Hunyuan Video Block Lora Select

Workflow ID `HunyuanVideoBlockLoraSelect` · Menu `KJNodes/hunyuanvideo`

![Hunyuan Video Block Lora Select · wiring diagram](../docs-cn/art/node-053.svg)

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
| Required | `double_blocks.19.` | `FLOAT` | 0.0 to 1000.0 |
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
| Required | `single_blocks.38.` | `FLOAT` | 0.0 to 1000.0 |
| Required | `single_blocks.39.` | `FLOAT` | 0.0 to 1000.0 |
| Output 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-54"></a>

### HunyuanVideo Encode Keyframes To Cond

Workflow ID `HunyuanVideoEncodeKeyframesToCond` · Menu `KJNodes/hunyuanvideo`

![HunyuanVideo Encode Keyframes To Cond · wiring diagram](../docs-cn/art/node-054.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `positive` | `CONDITIONING` | Conditioning |
| Required | `vae` | `VAE` | VAE |
| Required | `start_frame` | `IMAGE` | Image batch |
| Required | `end_frame` | `IMAGE` | Image batch |
| Required | `num_frames` | `INT` | 2 to 4096 |
| Required | `tile_size` | `INT` | 64 to 4096 |
| Required | `overlap` | `INT` | 0 to 4096 |
| Required | `temporal_size` | `INT` | 8 to 4096 |
| Required | `temporal_overlap` | `INT` | 4 to 4096 |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `model` | `MODEL` | Diffusion model |
| Output 2 | `positive` | `CONDITIONING` | Conditioning |
| Output 3 | `negative` | `CONDITIONING` | Conditioning |
| Output 4 | `latent` | `LATENT` | Latent samples |

<a name="node-55"></a>

### Leapfusion Hunyuan I2V Patcher

Workflow ID `LeapfusionHunyuanI2VPatcher` · Menu `KJNodes/hunyuanvideo`

![Leapfusion Hunyuan I2V Patcher · wiring diagram](../docs-cn/art/node-055.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `latent` | `LATENT` | Latent samples |
| Required | `index` | `INT` | -1 to 1000 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `strength` | `FLOAT` | -10.0 to 10.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-56"></a>

### BBOX to Bounding Box KJ

Workflow ID `BBOXToBoundingBoxKJ` · Menu `KJNodes/image`

![BBOX to Bounding Box KJ · wiring diagram](../docs-cn/art/node-056.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bbox` | `BBOX` | — |
| Required | `bbox_format` | `COMBO` | Dropdown |
| Required | `index` | `INT` | 0 to 4096 |
| Output 1 | `bounding_box` | `BOUNDING_BOX` | — |

<a name="node-57"></a>

### Color Match

Workflow ID `ColorMatch` · Menu `KJNodes/image`

![Color Match · wiring diagram](../docs-cn/art/node-057.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_ref` | `IMAGE` | Image batch |
| Required | `image_target` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | `mkl` / `hm` / `reinhard` / `mvgd` / `hm-mvgd-hm` / `hm-mkl-hm` |
| Optional | `strength` | `FLOAT` | 0.0 to 10.0 |
| Optional | `multithread` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-58"></a>

### ColorMatchV2

Workflow ID `ColorMatchV2` · Menu `KJNodes/image`

![ColorMatchV2 · wiring diagram](../docs-cn/art/node-058.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image_target` | `IMAGE` | Image batch |
| Required | `image_ref` | `IMAGE` | Image batch |
| Required | `method` | `COMBO` | Dropdown |
| Required | `strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `multithread` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-59"></a>

### Create Gradient From Coords

Workflow ID `CreateGradientFromCoords` · Menu `KJNodes/image`

![Create Gradient From Coords · wiring diagram](../docs-cn/art/node-059.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coordinates` | `STRING` | Connected input |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `start_color` | `STRING` | Text |
| Required | `end_color` | `STRING` | Text |
| Required | `multiplier` | `FLOAT` | 0.01 to 100.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-60"></a>

### Create Shape Image On Path

Workflow ID `CreateShapeImageOnPath` · Menu `KJNodes/image`

![Create Shape Image On Path · wiring diagram](../docs-cn/art/node-060.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shape` | `COMBO` | Dropdown |
| Required | `coordinates` | `STRING` | Connected input |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `shape_width` | `INT` | 2 to 4096 |
| Required | `shape_height` | `INT` | 2 to 4096 |
| Required | `shape_color` | `STRING` | Text |
| Required | `bg_color` | `STRING` | Text |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100 |
| Required | `intensity` | `FLOAT` | 0.01 to 100.0 |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Optional | `trailing` | `FLOAT` | 0.0 to 10.0 |
| Optional | `border_width` | `INT` | 0 to 100 |
| Optional | `border_color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-05.md) · [Next](ports-07.md)
