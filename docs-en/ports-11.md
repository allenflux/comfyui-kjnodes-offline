# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Merge Image Channels](#node-101) | `MergeImageChannels` | 3 / 1 | `IMAGE` |
| [Pad Image Batch Interleaved](#node-102) | `PadImageBatchInterleaved` | 4 / 0 | `IMAGE` · `MASK` |
| [Preview Animation](#node-103) | `PreviewAnimation` | 1 / 2 | Output node |
| [Random Image From Batch](#node-104) | `RandomImageFromBatch` | 8 / 0 | `COMFY_MATCHTYPE_V3` |
| [Remap Image Range](#node-105) | `RemapImageRange` | 4 / 0 | `IMAGE` |
| [Replace Images In Batch](#node-106) | `ReplaceImagesInBatch` | 1 / 4 | `IMAGE` · `MASK` |
| [Resize Image (deprecated)](#node-107) | `ImageResizeKJ` | 6 / 2 | `IMAGE` · `INT` |
| [Resize Image v2](#node-108) | `ImageResizeKJv2` | 8 / 2 | `IMAGE` · `INT` · `MASK` |
| [Reverse Image Batch](#node-109) | `ReverseImageBatch` | 1 / 0 | `IMAGE` |
| [Save Image KJ](#node-110) | `SaveImageKJ` | 3 / 2 | `STRING` |

<a name="node-101"></a>

### Merge Image Channels

Workflow ID `MergeImageChannels` · Menu `KJNodes/image`

![Merge Image Channels · wiring diagram](../docs-cn/art/node-101.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `red` | `IMAGE` | Image batch |
| Required | `green` | `IMAGE` | Image batch |
| Required | `blue` | `IMAGE` | Image batch |
| Optional | `alpha` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-102"></a>

### Pad Image Batch Interleaved

Workflow ID `PadImageBatchInterleaved` · Menu `KJNodes/image`

![Pad Image Batch Interleaved · wiring diagram](../docs-cn/art/node-102.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `empty_frames_per_image` | `INT` | 0 to 4096 |
| Required | `pad_frame_value` | `FLOAT` | 0.0 to 1.0 |
| Required | `add_after_last` | `BOOLEAN` | Boolean |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

<a name="node-103"></a>

### Preview Animation

Workflow ID `PreviewAnimation` · Menu `KJNodes/image`

![Preview Animation · wiring diagram](../docs-cn/art/node-103.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `fps` | `FLOAT` | 0.01 to 1000.0 |
| Optional | `images` | `IMAGE` | Image batch |
| Optional | `masks` | `MASK` | Mask |

This node can serve as a workflow output.

<a name="node-104"></a>

### Random Image From Batch

Workflow ID `RandomImageFromBatch` · Menu `KJNodes/image`

![Random Image From Batch · wiring diagram](../docs-cn/art/node-104.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `COMFY_MATCHTYPE_V3` | — |
| Required | `start_index` | `INT` | -4096 to 4096 |
| Required | `end_index` | `INT` | -4096 to 4096 |
| Required | `num_frames` | `INT` | 1 to 4096 |
| Required | `randomness` | `FLOAT` | 0.0 to 1.0 |
| Required | `min_distance` | `INT` | 0 to 4096 |
| Required | `max_distance` | `INT` | 0 to 4096 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-105"></a>

### Remap Image Range

Workflow ID `RemapImageRange` · Menu `KJNodes/image`

![Remap Image Range · wiring diagram](../docs-cn/art/node-105.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `min` | `FLOAT` | -10.0 to 1.0 |
| Required | `max` | `FLOAT` | 0.0 to 10.0 |
| Required | `clamp` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-106"></a>

### Replace Images In Batch

Workflow ID `ReplaceImagesInBatch` · Menu `KJNodes/image`

![Replace Images In Batch · wiring diagram](../docs-cn/art/node-106.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `start_index` | `INT` | 0 to 4096 |
| Optional | `original_images` | `IMAGE` | Image batch |
| Optional | `replacement_images` | `IMAGE` | Image batch |
| Optional | `original_masks` | `MASK` | Mask |
| Optional | `replacement_masks` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-107"></a>

### Resize Image (deprecated)

Workflow ID `ImageResizeKJ` · Menu `KJNodes/image`

![Resize Image (deprecated) · wiring diagram](../docs-cn/art/node-107.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Required | `keep_proportion` | `BOOLEAN` | Boolean |
| Required | `divisible_by` | `INT` | 0 to 512 |
| Optional | `get_image_size` | `IMAGE` | Image batch |
| Optional | `crop` | `COMBO` | Dropdown |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

<a name="node-108"></a>

### Resize Image v2

Workflow ID `ImageResizeKJv2` · Menu `KJNodes/image`

![Resize Image v2 · wiring diagram](../docs-cn/art/node-108.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` / `nvidia_rtx_vsr` |
| Required | `keep_proportion` | `COMBO` | Dropdown |
| Required | `pad_color` | `STRING` | Text |
| Required | `crop_position` | `COMBO` | Dropdown |
| Required | `divisible_by` | `INT` | 0 to 512 |
| Optional | `mask` | `MASK` | Mask |
| Optional | `device` | `COMBO` | `cpu` / `gpu` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `mask` | `MASK` | Mask |

<a name="node-109"></a>

### Reverse Image Batch

Workflow ID `ReverseImageBatch` · Menu `KJNodes/image`

![Reverse Image Batch · wiring diagram](../docs-cn/art/node-109.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-110"></a>

### Save Image KJ

Workflow ID `SaveImageKJ` · Menu `KJNodes/image`

![Save Image KJ · wiring diagram](../docs-cn/art/node-110.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `filename_prefix` | `STRING` | Text |
| Required | `output_folder` | `STRING` | Text |
| Optional | `caption_file_extension` | `STRING` | Text |
| Optional | `caption` | `STRING` | Connected input |
| Output 1 | `filename` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-10.md) · [Next](ports-12.md)
