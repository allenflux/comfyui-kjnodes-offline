# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Save Image With Alpha](#node-111) | `SaveImageWithAlpha` | 3 / 0 | Output node |
| [Screencap mss](#node-112) | `Screencap_mss` | 6 / 0 | `IMAGE` |
| [Screencap Stream](#node-113) | `ScreencapStream` | 3 / 0 | `IMAGE` |
| [Shuffle Image Batch](#node-114) | `ShuffleImageBatch` | 2 / 0 | `IMAGE` |
| [Split Image Channels (KJ)](#node-115) | `KJSplitImageChannels` | 1 / 0 | `IMAGE` · `MASK` |
| [Transition Images In Batch](#node-116) | `TransitionImagesInBatch` | 7 / 0 | `IMAGE` |
| [Transition Images Multi](#node-117) | `TransitionImagesMulti` | 8 / 1 | `IMAGE` |
| [Empty Latent Image Custom Presets](#node-118) | `EmptyLatentImageCustomPresets` | 3 / 0 | `LATENT` · `INT` |
| [Empty Latent Image Presets](#node-119) | `EmptyLatentImagePresets` | 3 / 0 | `LATENT` · `INT` |
| [Get Latent Range From Batch](#node-120) | `GetLatentRangeFromBatch` | 3 / 0 | `LATENT` |

<a name="node-111"></a>

### Save Image With Alpha

Workflow ID `SaveImageWithAlpha` · Menu `KJNodes/image`

![Save Image With Alpha · wiring diagram](../docs-cn/art/node-111.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `filename_prefix` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-112"></a>

### Screencap mss

Workflow ID `Screencap_mss` · Menu `KJNodes/image`

![Screencap mss · wiring diagram](../docs-cn/art/node-112.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 10000 |
| Required | `y` | `INT` | 0 to 10000 |
| Required | `width` | `INT` | 0 to 10000 |
| Required | `height` | `INT` | 0 to 10000 |
| Required | `num_frames` | `INT` | 1 to 255 |
| Required | `delay` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-113"></a>

### Screencap Stream

Workflow ID `ScreencapStream` · Menu `KJNodes/image`

![Screencap Stream · wiring diagram](../docs-cn/art/node-113.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_data` | `STRING` | Text |
| Required | `crop_width` | `INT` | 1 to 16384 |
| Required | `crop_height` | `INT` | 1 to 16384 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-114"></a>

### Shuffle Image Batch

Workflow ID `ShuffleImageBatch` · Menu `KJNodes/image`

![Shuffle Image Batch · wiring diagram](../docs-cn/art/node-114.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `seed` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-115"></a>

### Split Image Channels (KJ)

Workflow ID `KJSplitImageChannels` · Menu `KJNodes/image`

![Split Image Channels (KJ) · wiring diagram](../docs-cn/art/node-115.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `red` | `IMAGE` | Image batch |
| Output 2 | `green` | `IMAGE` | Image batch |
| Output 3 | `blue` | `IMAGE` | Image batch |
| Output 4 | `mask` | `MASK` | Mask |

<a name="node-116"></a>

### Transition Images In Batch

Workflow ID `TransitionImagesInBatch` · Menu `KJNodes/image`

![Transition Images In Batch · wiring diagram](../docs-cn/art/node-116.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| Required | `transition_type` | `COMBO` | Dropdown |
| Required | `transitioning_frames` | `INT` | 0 to 4096 |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100.0 |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `CPU` / `GPU` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-117"></a>

### Transition Images Multi

Workflow ID `TransitionImagesMulti` · Menu `KJNodes/image`

![Transition Images Multi · wiring diagram](../docs-cn/art/node-117.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| Required | `transition_type` | `COMBO` | Dropdown |
| Required | `transitioning_frames` | `INT` | 2 to 4096 |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100.0 |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `CPU` / `GPU` |
| Optional | `image_2` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-118"></a>

### Empty Latent Image Custom Presets

Workflow ID `EmptyLatentImageCustomPresets` · Menu `KJNodes/latents`

![Empty Latent Image Custom Presets · wiring diagram](../docs-cn/art/node-118.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dimensions` | `COMBO` | Dropdown |
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Output 1 | `Latent` | `LATENT` | Latent samples |
| Output 2 | `Width` | `INT` | Integer |
| Output 3 | `Height` | `INT` | Integer |

<a name="node-119"></a>

### Empty Latent Image Presets

Workflow ID `EmptyLatentImagePresets` · Menu `KJNodes/latents`

![Empty Latent Image Presets · wiring diagram](../docs-cn/art/node-119.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `dimensions` | `COMBO` | Dropdown |
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `batch_size` | `INT` | 1 to 4096 |
| Output 1 | `Latent` | `LATENT` | Latent samples |
| Output 2 | `Width` | `INT` | Integer |
| Output 3 | `Height` | `INT` | Integer |

<a name="node-120"></a>

### Get Latent Range From Batch

Workflow ID `GetLatentRangeFromBatch` · Menu `KJNodes/latents`

![Get Latent Range From Batch · wiring diagram](../docs-cn/art/node-120.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `latents` | `LATENT` | Latent samples |
| Required | `start_index` | `INT` | -1 to 4096 |
| Required | `num_frames` | `INT` | -1 to 4096 |
| Output 1 | `LATENT` | `LATENT` | Latent samples |

[Node index](nodes.md) · [Previous](ports-11.md) · [Next](ports-13.md)
