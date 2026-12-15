# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Cross Fade Images](#node-61) | `CrossFadeImages` | 7 / 0 | `IMAGE` |
| [Cross Fade Images Multi](#node-62) | `CrossFadeImagesMulti` | 4 / 1 | `IMAGE` |
| [Cut And Drag On Path](#node-63) | `CutAndDragOnPath` | 6 / 1 | `IMAGE` · `MASK` |
| [Decode and Save Video](#node-64) | `DecodeAndSaveVideo` | 7 / 2 | Output node |
| [Encode Video Components](#node-65) | `EncodeVideoComponents` | 7 / 0 | `LATENT` · `AUDIO` · `FLOAT` … |
| [Get Image or Mask Range From Batch](#node-66) | `GetImageRangeFromBatch` | 2 / 2 | `IMAGE` · `MASK` |
| [Get Image Size &amp; Count](#node-67) | `GetImageSizeAndCount` | 1 / 0 | `IMAGE` · `INT` |
| [Get Images From Batch Indexed](#node-68) | `GetImagesFromBatchIndexed` | 2 / 0 | `IMAGE` |
| [Get Latent Size &amp; Count](#node-69) | `GetLatentSizeAndCount` | 1 / 0 | `LATENT` · `INT` |
| [Gradient To Float](#node-70) | `GradientToFloat` | 2 / 0 | `FLOAT` |

<a name="node-61"></a>

### Cross Fade Images

Workflow ID `CrossFadeImages` · Menu `KJNodes/image`

![Cross Fade Images · wiring diagram](../docs-cn/art/node-061.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_1` | `IMAGE` | Image batch |
| Required | `images_2` | `IMAGE` | Image batch |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| Required | `transition_start_index` | `INT` | -4096 to 4096 |
| Required | `transitioning_frames` | `INT` | 0 to 4096 |
| Required | `start_level` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_level` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-62"></a>

### Cross Fade Images Multi

Workflow ID `CrossFadeImagesMulti` · Menu `KJNodes/image`

![Cross Fade Images Multi · wiring diagram](../docs-cn/art/node-062.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| Required | `transitioning_frames` | `INT` | 0 to 4096 |
| Optional | `image_2` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-63"></a>

### Cut And Drag On Path

Workflow ID `CutAndDragOnPath` · Menu `KJNodes/image`

![Cut And Drag On Path · wiring diagram](../docs-cn/art/node-063.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `coordinates` | `STRING` | Connected input |
| Required | `mask` | `MASK` | Mask |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `inpaint` | `BOOLEAN` | Boolean |
| Optional | `bg_image` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |

<a name="node-64"></a>

### Decode and Save Video

Workflow ID `DecodeAndSaveVideo` · Menu `KJNodes/image`

![Decode and Save Video · wiring diagram](../docs-cn/art/node-064.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_latent` | `LATENT` | Latent samples |
| Required | `fps` | `FLOAT` | 0.0 to 999.0 |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `format` | `COMBO` | Dropdown |
| Required | `codec` | `COMBO` | Dropdown |
| Required | `video_vae` | `VAE` | VAE |
| Required | `tiling` | `COMFY_DYNAMICCOMBO_V3` | — |
| Optional | `audio_latent` | `LATENT` | Latent samples |
| Optional | `audio_vae` | `VAE` | VAE |

This node can serve as a workflow output.

<a name="node-65"></a>

### Encode Video Components

Workflow ID `EncodeVideoComponents` · Menu `KJNodes/image`

![Encode Video Components · wiring diagram](../docs-cn/art/node-065.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video` | `VIDEO` | Video |
| Required | `vae` | `VAE` | VAE |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `max_frames` | `INT` | 0 to 999999 |
| Required | `upscale_method` | `COMBO` | Dropdown |
| Required | `keep_proportion` | `COMFY_DYNAMICCOMBO_V3` | — |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `audio` | `AUDIO` | Audio |
| Output 3 | `fps` | `FLOAT` | Float |
| Output 4 | `frame_count` | `INT` | Integer |

<a name="node-66"></a>

### Get Image or Mask Range From Batch

Workflow ID `GetImageRangeFromBatch` · Menu `KJNodes/image`

![Get Image or Mask Range From Batch · wiring diagram](../docs-cn/art/node-066.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start_index` | `INT` | -1 to 4096 |
| Required | `num_frames` | `INT` | 1 to 4096 |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `masks` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-67"></a>

### Get Image Size &amp; Count

Workflow ID `GetImageSizeAndCount` · Menu `KJNodes/image`

![Get Image Size & Count · wiring diagram](../docs-cn/art/node-067.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `count` | `INT` | Integer |

<a name="node-68"></a>

### Get Images From Batch Indexed

Workflow ID `GetImagesFromBatchIndexed` · Menu `KJNodes/image`

![Get Images From Batch Indexed · wiring diagram](../docs-cn/art/node-068.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `indexes` | `STRING` | Text |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-69"></a>

### Get Latent Size &amp; Count

Workflow ID `GetLatentSizeAndCount` · Menu `KJNodes/image`

![Get Latent Size & Count · wiring diagram](../docs-cn/art/node-069.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latent` | `LATENT` | Latent samples |
| Output 1 | `latent` | `LATENT` | Latent samples |
| Output 2 | `batch_size` | `INT` | Integer |
| Output 3 | `channels` | `INT` | Integer |
| Output 4 | `frames` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |
| Output 6 | `width` | `INT` | Integer |

<a name="node-70"></a>

### Gradient To Float

Workflow ID `GradientToFloat` · Menu `KJNodes/image`

![Gradient To Float · wiring diagram](../docs-cn/art/node-070.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `steps` | `INT` | 2 to 10000 |
| Output 1 | `float_x` | `FLOAT` | Float |
| Output 2 | `float_y` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-06.md) · [Next](ports-08.md)
