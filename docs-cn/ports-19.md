# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `VRAM_Debug`　·　菜单 `KJNodes/memory`

![VRAM Debug · 接线图](art/node-181.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `empty_cache` | `BOOLEAN` | 布尔值 |
| 必填 | `gc_collect` | `BOOLEAN` | 布尔值 |
| 必填 | `unload_all_models` | `BOOLEAN` | 布尔值 |
| 可选 | `any_input` | `*` | 通配类型 |
| 可选 | `image_pass` | `IMAGE` | 图像批次 |
| 可选 | `model_pass` | `MODEL` | 扩散模型 |
| 输出 1 | `any_output` | `*` | 通配类型 |
| 输出 2 | `image_pass` | `IMAGE` | 图像批次 |
| 输出 3 | `model_pass` | `MODEL` | 扩散模型 |
| 输出 4 | `freemem_before` | `INT` | 整数 |
| 输出 5 | `freemem_after` | `INT` | 整数 |

<a name="node-182"></a>

### MiniMax H3 Mem Eff Sage Attention Patch

工作流标识 `MiniMaxH3MemoryEfficientSageAttentionPatch`　·　菜单 `KJNodes/minimax`

![MiniMax H3 Mem Eff Sage Attention Patch · 接线图](art/node-182.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-183"></a>

### Camera Pose Visualizer

工作流标识 `CameraPoseVisualizer`　·　菜单 `KJNodes/misc`

![Camera Pose Visualizer · 接线图](art/node-183.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `pose_file_path` | `STRING` | 文本 |
| 必填 | `base_xval` | `FLOAT` | 0 ～ 100 |
| 必填 | `zval` | `FLOAT` | 0 ～ 100 |
| 必填 | `scale` | `FLOAT` | 0.01 ～ 10.0 |
| 必填 | `use_exact_fx` | `BOOLEAN` | 布尔值 |
| 必填 | `relative_c2w` | `BOOLEAN` | 布尔值 |
| 必填 | `use_viewer` | `BOOLEAN` | 布尔值 |
| 可选 | `cameractrl_poses` | `CAMERACTRL_POSES` | — |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-184"></a>

### CondPassThrough

工作流标识 `CondPassThrough`　·　菜单 `KJNodes/misc`

![CondPassThrough · 接线图](art/node-184.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `positive` | `CONDITIONING` | 条件数据 |
| 可选 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |

<a name="node-185"></a>

### Context Windows Visualizer (KJ)

工作流标识 `ContextWindowsVisualizerKJ`　·　菜单 `KJNodes/misc`

![Context Windows Visualizer (KJ) · 接线图](art/node-185.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `frame_units` | `COMBO` | 下拉选项 |
| 必填 | `dim` | `INT` | 0 ～ 5 |
| 必填 | `temporal_downscale` | `INT` | 1 ～ 16 |
| 必填 | `num_frames` | `INT` | 1 ～ 100000 |
| 必填 | `context_length` | `INT` | 1 ～ 100000 |
| 必填 | `context_overlap` | `INT` | 0 ～ 100000 |
| 必填 | `context_schedule` | `COMBO` | 下拉选项 |
| 必填 | `context_stride` | `INT` | 1 ～ 32 |
| 必填 | `closed_loop` | `BOOLEAN` | 布尔值 |
| 必填 | `fuse_method` | `COMBO` | 下拉选项 |
| 必填 | `causal_window_fix` | `BOOLEAN` | 布尔值 |
| 必填 | `freenoise` | `BOOLEAN` | 布尔值 |
| 必填 | `cond_retain_index_list` | `STRING` | 文本 |
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-186"></a>

### Dummy Out

工作流标识 `DummyOut`　·　菜单 `KJNodes/misc`

![Dummy Out · 接线图](art/node-186.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `any_input` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

可作为工作流执行终点。

<a name="node-187"></a>

### Lazy Switch KJ

工作流标识 `LazySwitchKJ`　·　菜单 `KJNodes/misc`

![Lazy Switch KJ · 接线图](art/node-187.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `switch` | `BOOLEAN` | 布尔值 |
| 必填 | `on_false` | `*` | 通配类型 |
| 必填 | `on_true` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

<a name="node-188"></a>

### Load Videos From Folder

工作流标识 `LoadVideosFromFolder`　·　菜单 `KJNodes/misc`

![Load Videos From Folder · 接线图](art/node-188.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video` | `STRING` | 文本 |
| 必填 | `force_rate` | `FLOAT` | 0 ～ 60 |
| 必填 | `custom_width` | `INT` | 0 ～ 4096 |
| 必填 | `custom_height` | `INT` | 0 ～ 4096 |
| 必填 | `frame_load_cap` | `INT` | 0 ～ 10000 |
| 必填 | `skip_first_frames` | `INT` | 0 ～ 10000 |
| 必填 | `select_every_nth` | `INT` | 1 ～ 1000 |
| 必填 | `output_type` | `COMBO` | 下拉选项 |
| 必填 | `grid_max_columns` | `INT` | 1 ～ 16 |
| 必填 | `add_label` | `BOOLEAN` | 布尔值 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-189"></a>

### MiniMax H3 Token Counter

工作流标识 `MiniMaxH3TokenCounter`　·　菜单 `KJNodes/misc`

![MiniMax H3 Token Counter · 接线图](art/node-189.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |
| 输出 2 | `conditioning` | `CONDITIONING` | 条件数据 |
| 输出 3 | `tokens` | `INT` | 整数 |
| 输出 4 | `breakdown` | `STRING` | 文本 |

<a name="node-190"></a>

### ModelPass

工作流标识 `ModelPassThrough`　·　菜单 `KJNodes/misc`

![ModelPass · 接线图](art/node-190.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-18.md)　·　[下一页](ports-20.md)
