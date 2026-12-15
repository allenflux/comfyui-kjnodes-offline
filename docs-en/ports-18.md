# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Shape Mask](#node-171) | `CreateShapeMask` | 9 / 0 | `MASK` |
| [Create Shape Mask On Path](#node-172) | `CreateShapeMaskOnPath` | 6 / 1 | `MASK` |
| [Create Text On Path](#node-173) | `CreateTextOnPath` | 8 / 1 | `IMAGE` · `MASK` |
| [Create Voronoi Mask](#node-174) | `CreateVoronoiMask` | 6 / 0 | `MASK` |
| [Float To Mask](#node-175) | `FloatToMask` | 3 / 0 | `MASK` |
| [End Recording CUDAMemory History](#node-176) | `EndRecordCUDAMemoryHistory` | 2 / 0 | `*` · `STRING` |
| [Model Memory Usage Factor Override](#node-177) | `ModelMemoryUsageFactorOverride` | 2 / 0 | `MODEL` |
| [Model Memory Use Report Patch](#node-178) | `ModelMemoryUseReportPatch` | 1 / 0 | `MODEL` |
| [Start Recording CUDAMemory History](#node-179) | `StartRecordCUDAMemoryHistory` | 5 / 0 | `*` |
| [Visualize CUDAMemory History](#node-180) | `VisualizeCUDAMemoryHistory` | 1 / 0 | `STRING` |

<a name="node-171"></a>

### Create Shape Mask

Workflow ID `CreateShapeMask` · Menu `KJNodes/masking/generate`

![Create Shape Mask · wiring diagram](../docs-cn/art/node-171.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shape` | `COMBO` | Dropdown |
| Required | `frames` | `INT` | 1 to 4096 |
| Required | `location_x` | `INT` | 0 to 4096 |
| Required | `location_y` | `INT` | 0 to 4096 |
| Required | `grow` | `INT` | -512 to 512 |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `shape_width` | `INT` | 8 to 4096 |
| Required | `shape_height` | `INT` | 8 to 4096 |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `mask_inverted` | `MASK` | Mask |

<a name="node-172"></a>

### Create Shape Mask On Path

Workflow ID `CreateShapeMaskOnPath` · Menu `KJNodes/masking/generate`

![Create Shape Mask On Path · wiring diagram](../docs-cn/art/node-172.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `shape` | `COMBO` | Dropdown |
| Required | `coordinates` | `STRING` | Connected input |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `shape_width` | `INT` | 8 to 4096 |
| Required | `shape_height` | `INT` | 8 to 4096 |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `mask_inverted` | `MASK` | Mask |

<a name="node-173"></a>

### Create Text On Path

Workflow ID `CreateTextOnPath` · Menu `KJNodes/masking/generate`

![Create Text On Path · wiring diagram](../docs-cn/art/node-173.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coordinates` | `STRING` | Connected input |
| Required | `text` | `STRING` | Text |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Required | `font` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | Integer |
| Required | `alignment` | `COMBO` | `left` / `center` / `right` |
| Required | `text_color` | `STRING` | Text |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `mask_inverted` | `MASK` | Mask |

<a name="node-174"></a>

### Create Voronoi Mask

Workflow ID `CreateVoronoiMask` · Menu `KJNodes/masking/generate`

![Create Voronoi Mask · wiring diagram](../docs-cn/art/node-174.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frames` | `INT` | 2 to 4096 |
| Required | `num_points` | `INT` | 1 to 4096 |
| Required | `line_width` | `INT` | 1 to 4096 |
| Required | `speed` | `FLOAT` | 0.0 to 1.0 |
| Required | `frame_width` | `INT` | 16 to 4096 |
| Required | `frame_height` | `INT` | 16 to 4096 |
| Output 1 | `mask` | `MASK` | Mask |
| Output 2 | `mask_inverted` | `MASK` | Mask |

<a name="node-175"></a>

### Float To Mask

Workflow ID `FloatToMask` · Menu `KJNodes/masking/generate`

![Float To Mask · wiring diagram](../docs-cn/art/node-175.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input_values` | `FLOAT` | Connected input |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-176"></a>

### End Recording CUDAMemory History

Workflow ID `EndRecordCUDAMemoryHistory` · Menu `KJNodes/memory`

![End Recording CUDAMemory History · wiring diagram](../docs-cn/art/node-176.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Required | `output_path` | `STRING` | Text |
| Output 1 | `input` | `*` | Wildcard |
| Output 2 | `output_path` | `STRING` | Text |

<a name="node-177"></a>

### Model Memory Usage Factor Override

Workflow ID `ModelMemoryUsageFactorOverride` · Menu `KJNodes/memory`

![Model Memory Usage Factor Override · wiring diagram](../docs-cn/art/node-177.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `memory_usage_factor` | `FLOAT` | 0.0 to 100.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-178"></a>

### Model Memory Use Report Patch

Workflow ID `ModelMemoryUseReportPatch` · Menu `KJNodes/memory`

![Model Memory Use Report Patch · wiring diagram](../docs-cn/art/node-178.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-179"></a>

### Start Recording CUDAMemory History

Workflow ID `StartRecordCUDAMemoryHistory` · Menu `KJNodes/memory`

![Start Recording CUDAMemory History · wiring diagram](../docs-cn/art/node-179.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Required | `enabled` | `COMBO` | Dropdown |
| Required | `context` | `COMBO` | Dropdown |
| Required | `stacks` | `COMBO` | Dropdown |
| Required | `max_entries` | `INT` | 1000 to 10000000 |
| Output 1 | `input` | `*` | Wildcard |

<a name="node-180"></a>

### Visualize CUDAMemory History

Workflow ID `VisualizeCUDAMemoryHistory` · Menu `KJNodes/memory`

![Visualize CUDAMemory History · wiring diagram](../docs-cn/art/node-180.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `snapshot_path` | `STRING` | Text |
| Output 1 | `output_path` | `STRING` | Text |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-17.md) · [Next](ports-19.md)
