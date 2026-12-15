# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Split Bboxes](#node-161) | `SplitBboxes` | 2 / 0 | `BBOX` |
| [Conditioning Multi Combine](#node-162) | `ConditioningMultiCombine` | 4 / 0 | `CONDITIONING` · `INT` |
| [ConditioningSetMaskAndCombine](#node-163) | `ConditioningSetMaskAndCombine` | 9 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine3](#node-164) | `ConditioningSetMaskAndCombine3` | 13 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine4](#node-165) | `ConditioningSetMaskAndCombine4` | 17 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine5](#node-166) | `ConditioningSetMaskAndCombine5` | 21 / 0 | `CONDITIONING` |
| [Create Fade Mask Advanced](#node-167) | `CreateFadeMaskAdvanced` | 6 / 0 | `MASK` |
| [Create Fluid Mask](#node-168) | `CreateFluidMask` | 9 / 0 | `IMAGE` · `MASK` |
| [Create Gradient Mask](#node-169) | `CreateGradientMask` | 4 / 0 | `MASK` |
| [Create Magic Mask](#node-170) | `CreateMagicMask` | 7 / 0 | `MASK` |

<a name="node-161"></a>

### Split Bboxes

Workflow ID `SplitBboxes` · Menu `KJNodes/masking`

![Split Bboxes · wiring diagram](../docs-cn/art/node-161.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `bboxes` | `BBOX,BOUNDING_BOX` | — |
| Required | `index` | `INT` | 0 to 99999999 |
| Output 1 | `bboxes_a` | `BBOX` | — |
| Output 2 | `bboxes_b` | `BBOX` | — |

<a name="node-162"></a>

### Conditioning Multi Combine

Workflow ID `ConditioningMultiCombine` · Menu `KJNodes/masking/conditioning`

![Conditioning Multi Combine · wiring diagram](../docs-cn/art/node-162.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 20 |
| Required | `operation` | `COMBO` | `combine` / `concat` |
| Required | `conditioning_1` | `CONDITIONING` | Conditioning |
| Required | `conditioning_2` | `CONDITIONING` | Conditioning |
| Output 1 | `combined` | `CONDITIONING` | Conditioning |
| Output 2 | `inputcount` | `INT` | Integer |

<a name="node-163"></a>

### ConditioningSetMaskAndCombine

Workflow ID `ConditioningSetMaskAndCombine` · Menu `KJNodes/masking/conditioning`

![ConditioningSetMaskAndCombine · wiring diagram](../docs-cn/art/node-163.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_1` | `CONDITIONING` | Conditioning |
| Required | `negative_1` | `CONDITIONING` | Conditioning |
| Required | `positive_2` | `CONDITIONING` | Conditioning |
| Required | `negative_2` | `CONDITIONING` | Conditioning |
| Required | `mask_1` | `MASK` | Mask |
| Required | `mask_2` | `MASK` | Mask |
| Required | `mask_1_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_2_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `set_cond_area` | `COMBO` | Dropdown |
| Output 1 | `combined_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `combined_negative` | `CONDITIONING` | Conditioning |

<a name="node-164"></a>

### ConditioningSetMaskAndCombine3

Workflow ID `ConditioningSetMaskAndCombine3` · Menu `KJNodes/masking/conditioning`

![ConditioningSetMaskAndCombine3 · wiring diagram](../docs-cn/art/node-164.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_1` | `CONDITIONING` | Conditioning |
| Required | `negative_1` | `CONDITIONING` | Conditioning |
| Required | `positive_2` | `CONDITIONING` | Conditioning |
| Required | `negative_2` | `CONDITIONING` | Conditioning |
| Required | `positive_3` | `CONDITIONING` | Conditioning |
| Required | `negative_3` | `CONDITIONING` | Conditioning |
| Required | `mask_1` | `MASK` | Mask |
| Required | `mask_2` | `MASK` | Mask |
| Required | `mask_3` | `MASK` | Mask |
| Required | `mask_1_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_2_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_3_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `set_cond_area` | `COMBO` | Dropdown |
| Output 1 | `combined_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `combined_negative` | `CONDITIONING` | Conditioning |

<a name="node-165"></a>

### ConditioningSetMaskAndCombine4

Workflow ID `ConditioningSetMaskAndCombine4` · Menu `KJNodes/masking/conditioning`

![ConditioningSetMaskAndCombine4 · wiring diagram](../docs-cn/art/node-165.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_1` | `CONDITIONING` | Conditioning |
| Required | `negative_1` | `CONDITIONING` | Conditioning |
| Required | `positive_2` | `CONDITIONING` | Conditioning |
| Required | `negative_2` | `CONDITIONING` | Conditioning |
| Required | `positive_3` | `CONDITIONING` | Conditioning |
| Required | `negative_3` | `CONDITIONING` | Conditioning |
| Required | `positive_4` | `CONDITIONING` | Conditioning |
| Required | `negative_4` | `CONDITIONING` | Conditioning |
| Required | `mask_1` | `MASK` | Mask |
| Required | `mask_2` | `MASK` | Mask |
| Required | `mask_3` | `MASK` | Mask |
| Required | `mask_4` | `MASK` | Mask |
| Required | `mask_1_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_2_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_3_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_4_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `set_cond_area` | `COMBO` | Dropdown |
| Output 1 | `combined_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `combined_negative` | `CONDITIONING` | Conditioning |

<a name="node-166"></a>

### ConditioningSetMaskAndCombine5

Workflow ID `ConditioningSetMaskAndCombine5` · Menu `KJNodes/masking/conditioning`

![ConditioningSetMaskAndCombine5 · wiring diagram](../docs-cn/art/node-166.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `positive_1` | `CONDITIONING` | Conditioning |
| Required | `negative_1` | `CONDITIONING` | Conditioning |
| Required | `positive_2` | `CONDITIONING` | Conditioning |
| Required | `negative_2` | `CONDITIONING` | Conditioning |
| Required | `positive_3` | `CONDITIONING` | Conditioning |
| Required | `negative_3` | `CONDITIONING` | Conditioning |
| Required | `positive_4` | `CONDITIONING` | Conditioning |
| Required | `negative_4` | `CONDITIONING` | Conditioning |
| Required | `positive_5` | `CONDITIONING` | Conditioning |
| Required | `negative_5` | `CONDITIONING` | Conditioning |
| Required | `mask_1` | `MASK` | Mask |
| Required | `mask_2` | `MASK` | Mask |
| Required | `mask_3` | `MASK` | Mask |
| Required | `mask_4` | `MASK` | Mask |
| Required | `mask_5` | `MASK` | Mask |
| Required | `mask_1_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_2_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_3_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_4_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `mask_5_strength` | `FLOAT` | 0.0 to 10.0 |
| Required | `set_cond_area` | `COMBO` | Dropdown |
| Output 1 | `combined_positive` | `CONDITIONING` | Conditioning |
| Output 2 | `combined_negative` | `CONDITIONING` | Conditioning |

<a name="node-167"></a>

### Create Fade Mask Advanced

Workflow ID `CreateFadeMaskAdvanced` · Menu `KJNodes/masking/generate`

![Create Fade Mask Advanced · wiring diagram](../docs-cn/art/node-167.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `points_string` | `STRING` | Text |
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 2 to 10000 |
| Required | `width` | `INT` | 1 to 4096 |
| Required | `height` | `INT` | 1 to 4096 |
| Required | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `none` / `default_to_black` |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-168"></a>

### Create Fluid Mask

Workflow ID `CreateFluidMask` · Menu `KJNodes/masking/generate`

![Create Fluid Mask · wiring diagram](../docs-cn/art/node-168.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 1 to 4096 |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `inflow_count` | `INT` | 0 to 255 |
| Required | `inflow_velocity` | `INT` | 0 to 255 |
| Required | `inflow_radius` | `INT` | 0 to 255 |
| Required | `inflow_padding` | `INT` | 0 to 255 |
| Required | `inflow_duration` | `INT` | 0 to 255 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-169"></a>

### Create Gradient Mask

Workflow ID `CreateGradientMask` · Menu `KJNodes/masking/generate`

![Create Gradient Mask · wiring diagram](../docs-cn/art/node-169.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 0 to 255 |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-170"></a>

### Create Magic Mask

Workflow ID `CreateMagicMask` · Menu `KJNodes/masking/generate`

![Create Magic Mask · wiring diagram](../docs-cn/art/node-170.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `INT` | 2 to 4096 |
| Required | `depth` | `INT` | 1 to 500 |
| Required | `distortion` | `FLOAT` | 0.0 to 100.0 |
| Required | `seed` | `INT` | 0 to 99999999 |
| Required | `transitions` | `INT` | 1 to 20 |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `mask_inverted` | `MASK` | Mask |

[Node index](nodes.md) · [Previous](ports-16.md) · [Next](ports-18.md)
