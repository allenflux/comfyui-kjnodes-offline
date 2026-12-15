# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TorchCompileLTXModel](#node-21) | `TorchCompileLTXModel` | 1 / 0 | `*` |
| [TorchCompileModelFluxAdvanced](#node-22) | `TorchCompileModelFluxAdvanced` | 1 / 0 | `*` |
| [TorchCompileModelHyVideo](#node-23) | `TorchCompileModelHyVideo` | 1 / 0 | `*` |
| [TorchCompileModelQwenImage](#node-24) | `TorchCompileModelQwenImage` | 1 / 0 | `*` |
| [TorchCompileModelWanVideo](#node-25) | `TorchCompileModelWanVideo` | 1 / 0 | `*` |
| [WanVideo Tea Cache (native)](#node-26) | `WanVideoTeaCacheKJ` | 6 / 0 | `MODEL` |
| [CFG Zero Star/Init](#node-27) | `CFGZeroStarAndInit` | 3 / 0 | `MODEL` |
| [CheckpointPerturbWeights](#node-28) | `CheckpointPerturbWeights` | 5 / 0 | `MODEL` |
| [Fast Preview](#node-29) | `FastPreview` | 3 / 0 | Output node |
| [Fast Preview Batch](#node-30) | `FastPreviewBatch` | 4 / 0 | Output node |

<a name="node-21"></a>

### TorchCompileLTXModel

Workflow ID `TorchCompileLTXModel` · Menu `KJNodes/deprecated`

![TorchCompileLTXModel · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-22"></a>

### TorchCompileModelFluxAdvanced

Workflow ID `TorchCompileModelFluxAdvanced` · Menu `KJNodes/deprecated`

![TorchCompileModelFluxAdvanced · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-23"></a>

### TorchCompileModelHyVideo

Workflow ID `TorchCompileModelHyVideo` · Menu `KJNodes/deprecated`

![TorchCompileModelHyVideo · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-24"></a>

### TorchCompileModelQwenImage

Workflow ID `TorchCompileModelQwenImage` · Menu `KJNodes/deprecated`

![TorchCompileModelQwenImage · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-25"></a>

### TorchCompileModelWanVideo

Workflow ID `TorchCompileModelWanVideo` · Menu `KJNodes/deprecated`

![TorchCompileModelWanVideo · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-26"></a>

### WanVideo Tea Cache (native)

Workflow ID `WanVideoTeaCacheKJ` · Menu `KJNodes/deprecated`

![WanVideo Tea Cache (native) · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `rel_l1_thresh` | `FLOAT` | 0.0 to 10.0 |
| Required | `start_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `end_percent` | `FLOAT` | 0.0 to 1.0 |
| Required | `cache_device` | `COMBO` | Dropdown |
| Required | `coefficients` | `COMBO` | Dropdown |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-27"></a>

### CFG Zero Star/Init

Workflow ID `CFGZeroStarAndInit` · Menu `KJNodes/experimental`

![CFG Zero Star/Init · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `use_zero_init` | `BOOLEAN` | Boolean |
| Required | `zero_init_steps` | `INT` | Integer |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-28"></a>

### CheckpointPerturbWeights

Workflow ID `CheckpointPerturbWeights` · Menu `KJNodes/experimental`

![CheckpointPerturbWeights · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `joint_blocks` | `FLOAT` | 0.001 to 10.0 |
| Required | `final_layer` | `FLOAT` | 0.001 to 10.0 |
| Required | `rest_of_the_blocks` | `FLOAT` | 0.001 to 10.0 |
| Required | `seed` | `INT` | Integer |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

This node can serve as a workflow output.

<a name="node-29"></a>

### Fast Preview

Workflow ID `FastPreview` · Menu `KJNodes/experimental`

![Fast Preview · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `format` | `COMBO` | `JPEG` / `PNG` |
| Required | `max_size` | `INT` | 128 to 4096 |

This node can serve as a workflow output.

<a name="node-30"></a>

### Fast Preview Batch

Workflow ID `FastPreviewBatch` · Menu `KJNodes/experimental`

![Fast Preview Batch · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `IMAGE,MASK` | — |
| Required | `max_thumb_size` | `INT` | 512 to 1024 |
| Required | `crf` | `INT` | 0 to 51 |
| Required | `max_grid_frames` | `INT` | 1 to 4096 |

This node can serve as a workflow output.

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
