# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [FilterZeroMasksAndCorrespondingImages](#node-151) | `FilterZeroMasksAndCorrespondingImages` | 1 / 1 | `MASK` · `IMAGE` · `INDEXES` |
| [Get Mask Size &amp; Count](#node-152) | `GetMaskSizeAndCount` | 1 / 0 | `MASK` · `INT` |
| [Grow Mask With Blur](#node-153) | `GrowMaskWithBlur` | 8 / 1 | `MASK` |
| [ImageAndMaskPreview](#node-154) | `ImageAndMaskPreview` | 3 / 2 | `IMAGE` |
| [Mask Batch Multi](#node-155) | `MaskBatchMulti` | 3 / 0 | `MASK` |
| [Offset Mask](#node-156) | `OffsetMask` | 8 / 0 | `MASK` |
| [Remap Mask Range](#node-157) | `RemapMaskRange` | 3 / 0 | `MASK` |
| [Resize Mask](#node-158) | `ResizeMask` | 6 / 0 | `MASK` · `INT` |
| [Round Mask](#node-159) | `RoundMask` | 1 / 0 | `MASK` |
| [Separate Masks](#node-160) | `SeparateMasks` | 5 / 0 | `MASK` |

<a name="node-151"></a>

### FilterZeroMasksAndCorrespondingImages

Workflow ID `FilterZeroMasksAndCorrespondingImages` · Menu `KJNodes/masking`

![FilterZeroMasksAndCorrespondingImages · wiring diagram](../docs-cn/art/node-151.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Optional | `original_images` | `IMAGE` | Image batch |
| Output 1 | `non_zero_masks_out` | `MASK` | Mask |
| Output 2 | `non_zero_mask_images_out` | `IMAGE` | Image batch |
| Output 3 | `zero_mask_images_out` | `IMAGE` | Image batch |
| Output 4 | `zero_mask_images_out_indexes` | `INDEXES` | — |

<a name="node-152"></a>

### Get Mask Size &amp; Count

Workflow ID `GetMaskSizeAndCount` · Menu `KJNodes/masking`

![Get Mask Size & Count · wiring diagram](../docs-cn/art/node-152.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |
| Output 4 | `count` | `INT` | Integer |

<a name="node-153"></a>

### Grow Mask With Blur

Workflow ID `GrowMaskWithBlur` · Menu `KJNodes/masking`

![Grow Mask With Blur · wiring diagram](../docs-cn/art/node-153.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `expand` | `INT` | -16384 to 16384 |
| Required | `incremental_expandrate` | `FLOAT` | 0.0 to 100.0 |
| Required | `tapered_corners` | `BOOLEAN` | Boolean |
| Required | `flip_input` | `BOOLEAN` | Boolean |
| Required | `blur_radius` | `FLOAT` | 0.0 to 100 |
| Required | `lerp_alpha` | `FLOAT` | 0.0 to 1.0 |
| Required | `decay_factor` | `FLOAT` | 0.0 to 1.0 |
| Optional | `fill_holes` | `BOOLEAN` | Boolean |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `mask_inverted` | `MASK` | Mask |

<a name="node-154"></a>

### ImageAndMaskPreview

Workflow ID `ImageAndMaskPreview` · Menu `KJNodes/masking`

![ImageAndMaskPreview · wiring diagram](../docs-cn/art/node-154.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask_opacity` | `FLOAT` | 0.0 to 1.0 |
| Required | `mask_color` | `STRING` | Text |
| Required | `pass_through` | `BOOLEAN` | Boolean |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `composite` | `IMAGE` | Image batch |

This node can serve as a workflow output.

<a name="node-155"></a>

### Mask Batch Multi

Workflow ID `MaskBatchMulti` · Menu `KJNodes/masking`

![Mask Batch Multi · wiring diagram](../docs-cn/art/node-155.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `mask_1` | `MASK` | Mask |
| Required | `mask_2` | `MASK` | Mask |
| Output 1 | `masks` | `MASK` | Mask |

<a name="node-156"></a>

### Offset Mask

Workflow ID `OffsetMask` · Menu `KJNodes/masking`

![Offset Mask · wiring diagram](../docs-cn/art/node-156.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `x` | `INT` | -4096 to 16384 |
| Required | `y` | `INT` | -4096 to 16384 |
| Required | `angle` | `INT` | -360 to 360 |
| Required | `duplication_factor` | `INT` | 1 to 1000 |
| Required | `roll` | `BOOLEAN` | Boolean |
| Required | `incremental` | `BOOLEAN` | Boolean |
| Required | `padding_mode` | `COMBO` | Dropdown |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-157"></a>

### Remap Mask Range

Workflow ID `RemapMaskRange` · Menu `KJNodes/masking`

![Remap Mask Range · wiring diagram](../docs-cn/art/node-157.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `min` | `FLOAT` | -10.0 to 1.0 |
| Required | `max` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-158"></a>

### Resize Mask

Workflow ID `ResizeMask` · Menu `KJNodes/masking`

![Resize Mask · wiring diagram](../docs-cn/art/node-158.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `keep_proportions` | `BOOLEAN` | Boolean |
| Required | `upscale_method` | `COMBO` | `nearest-exact` / `bilinear` / `area` / `bicubic` / `lanczos` |
| Required | `crop` | `COMBO` | Dropdown |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `width` | `INT` | Integer |
| Output 3 | `height` | `INT` | Integer |

<a name="node-159"></a>

### Round Mask

Workflow ID `RoundMask` · Menu `KJNodes/masking`

![Round Mask · wiring diagram](../docs-cn/art/node-159.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-160"></a>

### Separate Masks

Workflow ID `SeparateMasks` · Menu `KJNodes/masking`

![Separate Masks · wiring diagram](../docs-cn/art/node-160.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mask` | `MASK` | Mask |
| Required | `size_threshold_width` | `INT` | 0.0 to 4096 |
| Required | `size_threshold_height` | `INT` | 0.0 to 4096 |
| Required | `mode` | `COMBO` | `convex_polygons` / `area` / `box` |
| Required | `max_poly_points` | `INT` | 3 to 32 |
| Output 1 | `mask` | `MASK` | Mask |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-15.md) · [Next](ports-17.md)
