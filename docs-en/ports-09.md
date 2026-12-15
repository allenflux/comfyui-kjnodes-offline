# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Crop By Mask Batch](#node-81) | `ImageCropByMaskBatch` | 7 / 0 | `IMAGE` · `MASK` |
| [Image Grab PIL](#node-82) | `ImageGrabPIL` | 6 / 0 | `IMAGE` |
| [Image Grid Composite 2x2](#node-83) | `ImageGridComposite2x2` | 4 / 0 | `IMAGE` |
| [Image Grid Composite 3x3](#node-84) | `ImageGridComposite3x3` | 9 / 0 | `IMAGE` |
| [Image Grid To Batch](#node-85) | `ImageGridtoBatch` | 3 / 0 | `IMAGE` |
| [Image Noise Augmentation](#node-86) | `ImageNoiseAugmentation` | 3 / 0 | `IMAGE` |
| [Image Normalize -1 to 1](#node-87) | `ImageNormalize_Neg1_To_1` | 1 / 0 | `IMAGE` |
| [Image Sharpen KJ](#node-88) | `ImageSharpenKJ` | 2 / 0 | `COMFY_MATCHTYPE_V3` |
| [Image Tensor List](#node-89) | `ImageTensorList` | 2 / 0 | `IMAGE` |
| [Image Transform KJ](#node-90) | `ImageTransformKJ` | 9 / 1 | `COMFY_MATCHTYPE_V3` · `MASK` · `BBOX` … |

<a name="node-81"></a>

### Image Crop By Mask Batch

Workflow ID `ImageCropByMaskBatch` · Menu `KJNodes/image`

![Image Crop By Mask Batch · wiring diagram](../docs-cn/art/node-081.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `masks` | `MASK` | Mask |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `padding` | `INT` | 0 to 4096 |
| Required | `preserve_size` | `BOOLEAN` | Boolean |
| Required | `bg_color` | `STRING` | Text |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

<a name="node-82"></a>

### Image Grab PIL

Workflow ID `ImageGrabPIL` · Menu `KJNodes/image`

![Image Grab PIL · wiring diagram](../docs-cn/art/node-082.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `x` | `INT` | 0 to 4096 |
| Required | `y` | `INT` | 0 to 4096 |
| Required | `width` | `INT` | 0 to 4096 |
| Required | `height` | `INT` | 0 to 4096 |
| Required | `num_frames` | `INT` | 1 to 255 |
| Required | `delay` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-83"></a>

### Image Grid Composite 2x2

Workflow ID `ImageGridComposite2x2` · Menu `KJNodes/image`

![Image Grid Composite 2x2 · wiring diagram](../docs-cn/art/node-083.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Required | `image3` | `IMAGE` | Image batch |
| Required | `image4` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-84"></a>

### Image Grid Composite 3x3

Workflow ID `ImageGridComposite3x3` · Menu `KJNodes/image`

![Image Grid Composite 3x3 · wiring diagram](../docs-cn/art/node-084.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Required | `image3` | `IMAGE` | Image batch |
| Required | `image4` | `IMAGE` | Image batch |
| Required | `image5` | `IMAGE` | Image batch |
| Required | `image6` | `IMAGE` | Image batch |
| Required | `image7` | `IMAGE` | Image batch |
| Required | `image8` | `IMAGE` | Image batch |
| Required | `image9` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-85"></a>

### Image Grid To Batch

Workflow ID `ImageGridtoBatch` · Menu `KJNodes/image`

![Image Grid To Batch · wiring diagram](../docs-cn/art/node-085.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `columns` | `INT` | 1 to 8 |
| Required | `rows` | `INT` | 1 to 8 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-86"></a>

### Image Noise Augmentation

Workflow ID `ImageNoiseAugmentation` · Menu `KJNodes/image`

![Image Noise Augmentation · wiring diagram](../docs-cn/art/node-086.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `noise_aug_strength` | `FLOAT` | 0.0 to 100.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-87"></a>

### Image Normalize -1 to 1

Workflow ID `ImageNormalize_Neg1_To_1` · Menu `KJNodes/image`

![Image Normalize -1 to 1 · wiring diagram](../docs-cn/art/node-087.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-88"></a>

### Image Sharpen KJ

Workflow ID `ImageSharpenKJ` · Menu `KJNodes/image`

![Image Sharpen KJ · wiring diagram](../docs-cn/art/node-088.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMFY_MATCHTYPE_V3` | — |
| Required | `method` | `COMFY_DYNAMICCOMBO_V3` | — |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-89"></a>

### Image Tensor List

Workflow ID `ImageTensorList` · Menu `KJNodes/image`

![Image Tensor List · wiring diagram](../docs-cn/art/node-089.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `IMAGE` | Image batch |
| Required | `image2` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-90"></a>

### Image Transform KJ

Workflow ID `ImageTransformKJ` · Menu `KJNodes/image`

![Image Transform KJ · wiring diagram](../docs-cn/art/node-090.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMFY_MATCHTYPE_V3` | — |
| Required | `target_width` | `INT` | 0 to 16384 |
| Required | `target_height` | `INT` | 0 to 16384 |
| Required | `upscale_method` | `COMBO` | Dropdown |
| Required | `keep_proportion` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `divisible_by` | `INT` | 0 to 512 |
| Required | `extra_padding` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `invert_crop` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `bboxes` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | List |
| Output 2 | `output_mask` | `MASK` | List |
| Output 3 | `bbox` | `BBOX` | List |
| Output 4 | `bbox_mask` | `MASK` | List |
| Output 5 | `width` | `INT` | Integer |
| Output 6 | `height` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-08.md) · [Next](ports-10.md)
