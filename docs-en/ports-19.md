# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VRAM Debug](#node-181) | `VRAM_Debug` | 3 / 3 | `*` · `IMAGE` · `MODEL` … |
| [MiniMax H3 Mem Eff Sage Attention Patch](#node-182) | `MiniMaxH3MemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [Camera Pose Visualizer](#node-183) | `CameraPoseVisualizer` | 7 / 1 | `IMAGE` |
| [CondPassThrough](#node-184) | `CondPassThrough` | 0 / 2 | `CONDITIONING` |
| [Context Windows Visualizer (KJ)](#node-185) | `ContextWindowsVisualizerKJ` | 13 / 1 | `MODEL` |
| [Dummy Out](#node-186) | `DummyOut` | 1 / 0 | `*` |
| [Lazy Switch KJ](#node-187) | `LazySwitchKJ` | 3 / 0 | `*` |
| [Load Videos From Folder](#node-188) | `LoadVideosFromFolder` | 10 / 0 | `IMAGE` |
| [MiniMax H3 Token Counter](#node-189) | `MiniMaxH3TokenCounter` | 2 / 0 | `LATENT` · `CONDITIONING` · `INT` … |
| [ModelPass](#node-190) | `ModelPassThrough` | 0 / 1 | `MODEL` |

<a name="node-181"></a>

### VRAM Debug

Workflow ID `VRAM_Debug` · Menu `KJNodes/memory`

![VRAM Debug · wiring diagram](../docs-cn/art/node-181.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `empty_cache` | `BOOLEAN` | Boolean |
| Required | `gc_collect` | `BOOLEAN` | Boolean |
| Required | `unload_all_models` | `BOOLEAN` | Boolean |
| Optional | `any_input` | `*` | Wildcard |
| Optional | `image_pass` | `IMAGE` | Image batch |
| Optional | `model_pass` | `MODEL` | Diffusion model |
| Output 1 | `any_output` | `*` | Wildcard |
| Output 2 | `image_pass` | `IMAGE` | Image batch |
| Output 3 | `model_pass` | `MODEL` | Diffusion model |
| Output 4 | `freemem_before` | `INT` | Integer |
| Output 5 | `freemem_after` | `INT` | Integer |

<a name="node-182"></a>

### MiniMax H3 Mem Eff Sage Attention Patch

Workflow ID `MiniMaxH3MemoryEfficientSageAttentionPatch` · Menu `KJNodes/minimax`

![MiniMax H3 Mem Eff Sage Attention Patch · wiring diagram](../docs-cn/art/node-182.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-183"></a>

### Camera Pose Visualizer

Workflow ID `CameraPoseVisualizer` · Menu `KJNodes/misc`

![Camera Pose Visualizer · wiring diagram](../docs-cn/art/node-183.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `pose_file_path` | `STRING` | Text |
| Required | `base_xval` | `FLOAT` | 0 to 100 |
| Required | `zval` | `FLOAT` | 0 to 100 |
| Required | `scale` | `FLOAT` | 0.01 to 10.0 |
| Required | `use_exact_fx` | `BOOLEAN` | Boolean |
| Required | `relative_c2w` | `BOOLEAN` | Boolean |
| Required | `use_viewer` | `BOOLEAN` | Boolean |
| Optional | `cameractrl_poses` | `CAMERACTRL_POSES` | — |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-184"></a>

### CondPassThrough

Workflow ID `CondPassThrough` · Menu `KJNodes/misc`

![CondPassThrough · wiring diagram](../docs-cn/art/node-184.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `positive` | `CONDITIONING` | Conditioning |
| Optional | `negative` | `CONDITIONING` | Conditioning |
| Output 1 | `positive` | `CONDITIONING` | Conditioning |
| Output 2 | `negative` | `CONDITIONING` | Conditioning |

<a name="node-185"></a>

### Context Windows Visualizer (KJ)

Workflow ID `ContextWindowsVisualizerKJ` · Menu `KJNodes/misc`

![Context Windows Visualizer (KJ) · wiring diagram](../docs-cn/art/node-185.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `frame_units` | `COMBO` | Dropdown |
| Required | `dim` | `INT` | 0 to 5 |
| Required | `temporal_downscale` | `INT` | 1 to 16 |
| Required | `num_frames` | `INT` | 1 to 100000 |
| Required | `context_length` | `INT` | 1 to 100000 |
| Required | `context_overlap` | `INT` | 0 to 100000 |
| Required | `context_schedule` | `COMBO` | Dropdown |
| Required | `context_stride` | `INT` | 1 to 32 |
| Required | `closed_loop` | `BOOLEAN` | Boolean |
| Required | `fuse_method` | `COMBO` | Dropdown |
| Required | `causal_window_fix` | `BOOLEAN` | Boolean |
| Required | `freenoise` | `BOOLEAN` | Boolean |
| Required | `cond_retain_index_list` | `STRING` | Text |
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |

<a name="node-186"></a>

### Dummy Out

Workflow ID `DummyOut` · Menu `KJNodes/misc`

![Dummy Out · wiring diagram](../docs-cn/art/node-186.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `any_input` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-187"></a>

### Lazy Switch KJ

Workflow ID `LazySwitchKJ` · Menu `KJNodes/misc`

![Lazy Switch KJ · wiring diagram](../docs-cn/art/node-187.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `switch` | `BOOLEAN` | Boolean |
| Required | `on_false` | `*` | Wildcard |
| Required | `on_true` | `*` | Wildcard |
| Output 1 | `*` | `*` | Wildcard |

<a name="node-188"></a>

### Load Videos From Folder

Workflow ID `LoadVideosFromFolder` · Menu `KJNodes/misc`

![Load Videos From Folder · wiring diagram](../docs-cn/art/node-188.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video` | `STRING` | Text |
| Required | `force_rate` | `FLOAT` | 0 to 60 |
| Required | `custom_width` | `INT` | 0 to 4096 |
| Required | `custom_height` | `INT` | 0 to 4096 |
| Required | `frame_load_cap` | `INT` | 0 to 10000 |
| Required | `skip_first_frames` | `INT` | 0 to 10000 |
| Required | `select_every_nth` | `INT` | 1 to 1000 |
| Required | `output_type` | `COMBO` | Dropdown |
| Required | `grid_max_columns` | `INT` | 1 to 16 |
| Required | `add_label` | `BOOLEAN` | Boolean |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-189"></a>

### MiniMax H3 Token Counter

Workflow ID `MiniMaxH3TokenCounter` · Menu `KJNodes/misc`

![MiniMax H3 Token Counter · wiring diagram](../docs-cn/art/node-189.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `samples` | `LATENT` | Latent samples |
| Required | `conditioning` | `CONDITIONING` | Conditioning |
| Output 1 | `samples` | `LATENT` | Latent samples |
| Output 2 | `conditioning` | `CONDITIONING` | Conditioning |
| Output 3 | `tokens` | `INT` | Integer |
| Output 4 | `breakdown` | `STRING` | Text |

<a name="node-190"></a>

### ModelPass

Workflow ID `ModelPassThrough` · Menu `KJNodes/misc`

![ModelPass · wiring diagram](../docs-cn/art/node-190.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `model` | `MODEL` | Diffusion model |
| Output 1 | `model` | `MODEL` | Diffusion model |

[Node index](nodes.md) · [Previous](ports-18.md) · [Next](ports-20.md)
