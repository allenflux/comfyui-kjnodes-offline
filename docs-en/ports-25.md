# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Skip Layer Guidance WanVideo](#node-241) | `SkipLayerGuidanceWanVideo` | 4 / 0 | `MODEL` |
| [Accumulate](#node-242) | `_AccumulateNode` | 1 / 1 | `ACCUMULATION` |
| [Accumulation to Batch](#node-243) | `_AccumulationToImageBatch` | 3 / 0 | `*` |
| [Batch Ops](#node-244) | `_BatchOps` | 3 / 1 | `*` |
| [Close Tensor Loop](#node-245) | `TensorLoopClose` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Conditional Select](#node-246) | `_ConditionalSelect` | 3 / 0 | `*` |
| [Image Accum State Pack](#node-247) | `_ImageAccumStatePack` | 7 / 1 | `*` · `BOOLEAN` |
| [Image Accum State Unpack](#node-248) | `_ImageAccumStateUnpack` | 1 / 0 | `INT` · `ACCUMULATION` · `*` |
| [Int Operations](#node-249) | `_IntOperations` | 3 / 0 | `INT` · `BOOLEAN` |
| [Open Tensor Loop](#node-250) | `TensorLoopOpen` | 1 / 1 | `FLOW_CONTROL` · `COMFY_MATCHTYPE_V3` · `INT` |

<a name="node-241"></a>

### Skip Layer Guidance WanVideo

Workflow ID `SkipLayerGuidanceWanVideo` · Menu `advanced/guidance`

![Skip Layer Guidance WanVideo · wiring diagram](../docs-cn/art/node-241.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `blocks` | `STRING` | Text |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-242"></a>

### Accumulate

Workflow ID `_AccumulateNode` · Menu `advanced/looping`

![Accumulate · wiring diagram](../docs-cn/art/node-242.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `to_add` | `*` | Wildcard |
| Optional | `accumulation` | `ACCUMULATION` | — |
| Output 1 | `ACCUMULATION` | `ACCUMULATION` | — |

<a name="node-243"></a>

### Accumulation to Batch

Workflow ID `_AccumulationToImageBatch` · Menu `advanced/looping`

![Accumulation to Batch · wiring diagram](../docs-cn/art/node-243.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `accumulation` | `ACCUMULATION` | — |
| Required | `overlap_frames` | `INT` | Integer |
| Required | `overlap_mode` | `COMBO` | Dropdown |
| Output 1 | `result` | `*` | Wildcard |

<a name="node-244"></a>

### Batch Ops

Workflow ID `_BatchOps` · Menu `advanced/looping`

![Batch Ops · wiring diagram](../docs-cn/art/node-244.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch` | `*` | Wildcard |
| Required | `operation` | `COMBO` | Dropdown |
| Required | `amount` | `INT` | Integer |
| Optional | `batch_b` | `*` | Wildcard |
| Output 1 | `output` | `*` | Wildcard |

<a name="node-245"></a>

### Close Tensor Loop

Workflow ID `TensorLoopClose` · Menu `advanced/looping`

![Close Tensor Loop · wiring diagram](../docs-cn/art/node-245.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `flow_control` | `FLOW_CONTROL` | — |
| Required | `processed` | `COMFY_MATCHTYPE_V3` | — |
| Required | `accumulate` | `BOOLEAN` | Boolean |
| Required | `overlap` | `COMFY_DYNAMICCOMBO_V3` | — |
| Optional | `stop` | `BOOLEAN` | Connected input |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-246"></a>

### Conditional Select

Workflow ID `_ConditionalSelect` · Menu `advanced/looping`

![Conditional Select · wiring diagram](../docs-cn/art/node-246.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `condition` | `BOOLEAN` | Boolean |
| Required | `value_if_true` | `*` | Wildcard |
| Required | `value_if_false` | `*` | Wildcard |
| Output 1 | `result` | `*` | Wildcard |

<a name="node-247"></a>

### Image Accum State Pack

Workflow ID `_ImageAccumStatePack` · Menu `advanced/looping`

![Image Accum State Pack · wiring diagram](../docs-cn/art/node-247.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `remaining` | `*` | Wildcard |
| Required | `previous_value` | `*` | Wildcard |
| Required | `count` | `*` | Wildcard |
| Required | `open_node_id` | `*` | Wildcard |
| Required | `total_frames` | `*` | Wildcard |
| Required | `prev_accumulated_count` | `INT` | Integer |
| Required | `blend_overlap` | `INT` | Integer |
| Optional | `accum` | `ACCUMULATION` | — |
| Output 1 | `loop_state` | `*` | Wildcard |
| Output 2 | `should_continue` | `BOOLEAN` | Boolean |

<a name="node-248"></a>

### Image Accum State Unpack

Workflow ID `_ImageAccumStateUnpack` · Menu `advanced/looping`

![Image Accum State Unpack · wiring diagram](../docs-cn/art/node-248.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `loop_state` | `*` | Wildcard |
| Output 1 | `remaining` | `INT` | Integer |
| Output 2 | `accumulation` | `ACCUMULATION` | — |
| Output 3 | `previous_value` | `*` | Wildcard |
| Output 4 | `accumulated_count` | `INT` | Integer |
| Output 5 | `count` | `INT` | Integer |
| Output 6 | `open_node_id` | `*` | Wildcard |
| Output 7 | `total_frames` | `INT` | Integer |

<a name="node-249"></a>

### Int Operations

Workflow ID `_IntOperations` · Menu `advanced/looping`

![Int Operations · wiring diagram](../docs-cn/art/node-249.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `a` | `INT` | Integer |
| Required | `b` | `INT` | Integer |
| Required | `operation` | `COMBO` | Dropdown |
| Output 1 | `INT` | `INT` | Integer |
| Output 2 | `BOOLEAN` | `BOOLEAN` | Boolean |

<a name="node-250"></a>

### Open Tensor Loop

Workflow ID `TensorLoopOpen` · Menu `advanced/looping`

![Open Tensor Loop · wiring diagram](../docs-cn/art/node-250.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `mode` | `COMFY_DYNAMICCOMBO_V3` | — |
| Optional | `initial_value` | `COMFY_MATCHTYPE_V3` | — |
| Output 1 | `flow_control` | `FLOW_CONTROL` | — |
| Output 2 | `previous_value` | `COMFY_MATCHTYPE_V3` | — |
| Output 3 | `accumulated_count` | `INT` | Integer |
| Output 4 | `current_iteration` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-24.md) · [Next](ports-26.md)
