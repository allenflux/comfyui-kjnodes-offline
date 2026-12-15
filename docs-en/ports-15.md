# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Batch Crop From Mask](#node-141) | `BatchCropFromMask` | 4 / 0 | `IMAGE` · `BBOX` · `INT` |
| [Batch Crop From Mask Advanced](#node-142) | `BatchCropFromMaskAdvanced` | 4 / 0 | `IMAGE` · `MASK` · `BBOX` … |
| [Batch Uncrop](#node-143) | `BatchUncrop` | 9 / 0 | `IMAGE` |
| [Batch Uncrop Advanced](#node-144) | `BatchUncropAdvanced` | 9 / 1 | `IMAGE` |
| [Bbox To Int](#node-145) | `BboxToInt` | 2 / 0 | `INT` |
| [Bbox Visualize](#node-146) | `BboxVisualize` | 4 / 0 | `IMAGE` |
| [Blockify Mask](#node-147) | `BlockifyMask` | 2 / 1 | `MASK` |
| [Color To Mask](#node-148) | `ColorToMask` | 7 / 0 | `MASK` |
| [Consolidate Masks](#node-149) | `ConsolidateMasksKJ` | 4 / 0 | `MASK` |
| [Draw Mask On Image](#node-150) | `DrawMaskOnImage` | 3 / 1 | `IMAGE` |

<a name="node-141"></a>

### Batch Crop From Mask

Workflow ID `BatchCropFromMask` · Menu `KJNodes/masking`

![Batch Crop From Mask · wiring diagram](../docs-cn/art/node-141.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_images` | `IMAGE` | Image batch |
| Required | `masks` | `MASK` | Mask |
| Required | `crop_size_mult` | `FLOAT` | 0.0 to 10.0 |
| Required | `bbox_smooth_alpha` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `original_images` | `IMAGE` | Image batch |
| Output 2 | `cropped_images` | `IMAGE` | Image batch |
| Output 3 | `bboxes` | `BBOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-142"></a>

### Batch Crop From Mask Advanced

Workflow ID `BatchCropFromMaskAdvanced` · Menu `KJNodes/masking`

![Batch Crop From Mask Advanced · wiring diagram](../docs-cn/art/node-142.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_images` | `IMAGE` | Image batch |
| Required | `masks` | `MASK` | Mask |
| Required | `crop_size_mult` | `FLOAT` | 0.0 to 10.0 |
| Required | `bbox_smooth_alpha` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `original_images` | `IMAGE` | Image batch |
| Output 2 | `cropped_images` | `IMAGE` | Image batch |
| Output 3 | `cropped_masks` | `MASK` | Mask |
| Output 4 | `combined_crop_image` | `IMAGE` | Image batch |
| Output 5 | `combined_crop_masks` | `MASK` | Mask |
| Output 6 | `bboxes` | `BBOX` | — |
| Output 7 | `combined_bounding_box` | `BBOX` | — |
| Output 8 | `bbox_width` | `INT` | Integer |
| Output 9 | `bbox_height` | `INT` | Integer |

<a name="node-143"></a>

### Batch Uncrop

Workflow ID `BatchUncrop` · Menu `KJNodes/masking`

![Batch Uncrop · wiring diagram](../docs-cn/art/node-143.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_images` | `IMAGE` | Image batch |
| Required | `cropped_images` | `IMAGE` | Image batch |
| Required | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| Required | `border_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_rescale` | `FLOAT` | 0.0 to 10.0 |
| Required | `border_top` | `BOOLEAN` | Boolean |
| Required | `border_bottom` | `BOOLEAN` | Boolean |
| Required | `border_left` | `BOOLEAN` | Boolean |
| Required | `border_right` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-144"></a>

### Batch Uncrop Advanced

Workflow ID `BatchUncropAdvanced` · Menu `KJNodes/masking`

![Batch Uncrop Advanced · wiring diagram](../docs-cn/art/node-144.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_images` | `IMAGE` | Image batch |
| Required | `cropped_images` | `IMAGE` | Image batch |
| Required | `cropped_masks` | `MASK` | Mask |
| Required | `combined_crop_mask` | `MASK` | Mask |
| Required | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| Required | `border_blending` | `FLOAT` | 0.0 to 1.0 |
| Required | `crop_rescale` | `FLOAT` | 0.0 to 10.0 |
| Required | `use_combined_mask` | `BOOLEAN` | Boolean |
| Required | `use_square_mask` | `BOOLEAN` | Boolean |
| Optional | `combined_bounding_box` | `BBOX,BOUNDING_BOX` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-145"></a>

### Bbox To Int

Workflow ID `BboxToInt` · Menu `KJNodes/masking`

![Bbox To Int · wiring diagram](../docs-cn/art/node-145.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| Required | `index` | `INT` | 0 to 99999999 |
| Output 1 | `x_min` | `INT` | Integer |
| Output 2 | `y_min` | `INT` | Integer |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |
| Output 5 | `center_x` | `INT` | Integer |
| Output 6 | `center_y` | `INT` | Integer |

<a name="node-146"></a>

### Bbox Visualize

Workflow ID `BboxVisualize` · Menu `KJNodes/masking`

![Bbox Visualize · wiring diagram](../docs-cn/art/node-146.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| Required | `line_width` | `INT` | 1 to 10 |
| Required | `bbox_format` | `COMBO` | Dropdown |
| Output 1 | `images` | `IMAGE` | Image batch |

<a name="node-147"></a>

### Blockify Mask

Workflow ID `BlockifyMask` · Menu `KJNodes/masking`

![Blockify Mask · wiring diagram](../docs-cn/art/node-147.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `block_size` | `INT` | 8 to 512 |
| Optional | `device` | `COMBO` | `cpu` / `gpu` |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-148"></a>

### Color To Mask

Workflow ID `ColorToMask` · Menu `KJNodes/masking`

![Color To Mask · wiring diagram](../docs-cn/art/node-148.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `red` | `INT` | 0 to 255 |
| Required | `green` | `INT` | 0 to 255 |
| Required | `blue` | `INT` | 0 to 255 |
| Required | `threshold` | `INT` | 0 to 255 |
| Required | `per_batch` | `INT` | 1 to 4096 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-149"></a>

### Consolidate Masks

Workflow ID `ConsolidateMasksKJ` · Menu `KJNodes/masking`

![Consolidate Masks · wiring diagram](../docs-cn/art/node-149.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `masks` | `MASK` | Mask |
| Required | `width` | `INT` | 0 to 4096 |
| Required | `height` | `INT` | 0 to 4096 |
| Required | `padding` | `INT` | 0 to 4096 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-150"></a>

### Draw Mask On Image

Workflow ID `DrawMaskOnImage` · Menu `KJNodes/masking`

![Draw Mask On Image · wiring diagram](../docs-cn/art/node-150.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `color` | `STRING` | Text |
| Optional | `device` | `COMBO` | `cpu` / `gpu` |
| Output 1 | `images` | `IMAGE` | Image batch |

[Node index](nodes.md) · [Previous](ports-14.md) · [Next](ports-16.md)
