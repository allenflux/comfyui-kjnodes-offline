# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [HDR Preview KJ](#node-71) | `HDRPreviewKJ` | 3 / 2 | `IMAGE` |
| [Image Add Multi](#node-72) | `ImageAddMulti` | 5 / 0 | `IMAGE` |
| [Image Batch Extend With Overlap](#node-73) | `ImageBatchExtendWithOverlap` | 4 / 1 | `IMAGE` |
| [Image Batch Filter](#node-74) | `ImageBatchFilter` | 3 / 1 | `IMAGE` · `STRING` |
| [Image Batch Join With Transition](#node-75) | `ImageBatchJoinWithTransition` | 9 / 0 | `IMAGE` |
| [Image Batch Multi](#node-76) | `ImageBatchMulti` | 2 / 1 | `IMAGE` |
| [Image Concatenate From Batch](#node-77) | `ImageConcatFromBatch` | 4 / 0 | `IMAGE` |
| [Image Concatenate Multi](#node-78) | `ImageConcatMulti` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Image Crop By Mask](#node-79) | `ImageCropByMask` | 2 / 0 | `IMAGE` |
| [Image Crop By Mask And Resize](#node-80) | `ImageCropByMaskAndResize` | 6 / 0 | `IMAGE` · `MASK` · `BBOX` |

<a name="node-71"></a>

### HDR Preview KJ

Workflow ID `HDRPreviewKJ` · Menu `KJNodes/image`

![HDR Preview KJ · wiring diagram](../docs-cn/art/node-071.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `exposure` | `FLOAT` | -10.0 to 10.0 |
| Required | `saturation` | `FLOAT` | 0.0 to 2.0 |
| Optional | `fps` | `FLOAT` | 1.0 to 120.0 |
| Optional | `input_space` | `COMBO` | Dropdown |
| Output 1 | `image` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-72"></a>

### Image Add Multi

Workflow ID `ImageAddMulti` · Menu `KJNodes/image`

![Image Add Multi · wiring diagram](../docs-cn/art/node-072.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `image_1` | `IMAGE` | Image batch |
| Required | `image_2` | `IMAGE` | Image batch |
| Required | `blending` | `COMBO` | Dropdown |
| Required | `blend_amount` | `FLOAT` | 0 to 1 |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-73"></a>

### Image Batch Extend With Overlap

Workflow ID `ImageBatchExtendWithOverlap` · Menu `KJNodes/image`

![Image Batch Extend With Overlap · wiring diagram](../docs-cn/art/node-073.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `source_images` | `IMAGE` | Image batch |
| Required | `overlap` | `INT` | 1 to 4096 |
| Required | `overlap_side` | `COMBO` | Dropdown |
| Required | `overlap_mode` | `COMBO` | Dropdown |
| Optional | `new_images` | `IMAGE` | Image batch |
| Output 1 | `source_images` | `IMAGE` | Image batch |
| Output 2 | `start_images` | `IMAGE` | Image batch |
| Output 3 | `extended_images` | `IMAGE` | Image batch |

<a name="node-74"></a>

### Image Batch Filter

Workflow ID `ImageBatchFilter` · Menu `KJNodes/image`

![Image Batch Filter · wiring diagram](../docs-cn/art/node-074.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `empty_color` | `STRING` | Text |
| Required | `empty_threshold` | `FLOAT` | 0.0 to 1.0 |
| Optional | `replacement_image` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `removed_indices` | `STRING` | Text |

<a name="node-75"></a>

### Image Batch Join With Transition

Workflow ID `ImageBatchJoinWithTransition` · Menu `KJNodes/image`

![Image Batch Join With Transition · wiring diagram](../docs-cn/art/node-075.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images_1` | `IMAGE` | Image batch |
| Required | `images_2` | `IMAGE` | Image batch |
| Required | `start_index` | `INT` | -10000 to 10000 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| Required | `transition_type` | `COMBO` | Dropdown |
| Required | `transitioning_frames` | `INT` | 1 to 4096 |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100.0 |
| Required | `reverse` | `BOOLEAN` | Boolean |
| Required | `device` | `COMBO` | `CPU` / `GPU` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-76"></a>

### Image Batch Multi

Workflow ID `ImageBatchMulti` · Menu `KJNodes/image`

![Image Batch Multi · wiring diagram](../docs-cn/art/node-076.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-77"></a>

### Image Concatenate From Batch

Workflow ID `ImageConcatFromBatch` · Menu `KJNodes/image`

![Image Concatenate From Batch · wiring diagram](../docs-cn/art/node-077.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `num_columns` | `INT` | 1 to 255 |
| Required | `match_image_size` | `BOOLEAN` | Boolean |
| Required | `max_resolution` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-78"></a>

### Image Concatenate Multi

Workflow ID `ImageConcatMulti` · Menu `KJNodes/image`

![Image Concatenate Multi · wiring diagram](../docs-cn/art/node-078.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `image_1` | `COMFY_MATCHTYPE_V3` | — |
| Required | `direction` | `COMBO` | Dropdown |
| Required | `match_image_size` | `BOOLEAN` | Boolean |
| Optional | `image_2` | `IMAGE,MASK` | — |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-79"></a>

### Image Crop By Mask

Workflow ID `ImageCropByMask` · Menu `KJNodes/image`

![Image Crop By Mask · wiring diagram](../docs-cn/art/node-079.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-80"></a>

### Image Crop By Mask And Resize

Workflow ID `ImageCropByMaskAndResize` · Menu `KJNodes/image`

![Image Crop By Mask And Resize · wiring diagram](../docs-cn/art/node-080.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `base_resolution` | `INT` | 0 to 16384 |
| Required | `padding` | `INT` | 0 to 16384 |
| Required | `min_crop_resolution` | `INT` | 0 to 16384 |
| Required | `max_crop_resolution` | `INT` | 0 to 16384 |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |
| Output 3 | `bbox` | `BBOX` | — |

[Node index](nodes.md) · [Previous](ports-07.md) · [Next](ports-09.md)
