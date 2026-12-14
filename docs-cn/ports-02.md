# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [BOOL Constant](#node-11) | `BOOLConstant` | 1 / 0 | `BOOLEAN` |
| [Float Constant](#node-12) | `FloatConstant` | 1 / 0 | `FLOAT` |
| [INT Constant](#node-13) | `INTConstant` | 1 / 0 | `INT` |
| [String Constant](#node-14) | `StringConstant` | 1 / 0 | `STRING` |
| [String Constant Multiline](#node-15) | `StringConstantMultiline` | 2 / 0 | `STRING` |
| [Custom ControlNet Weights Flux From List](#node-16) | `CustomControlNetWeightsFluxFromList` | 1 / 3 | `CONTROL_NET_WEIGHTS` · `TIMESTEP_KEYFRAME` |
| [Create Audio Mask](#node-17) | `CreateAudioMask` | 6 / 0 | `IMAGE` |
| [Create Fade Mask](#node-18) | `CreateFadeMask` | 9 / 0 | `MASK` |
| [Patch Model Patcher Order](#node-19) | `PatchModelPatcherOrder` | 3 / 0 | `MODEL` |
| [TorchCompileCosmosModel](#node-20) | `TorchCompileCosmosModel` | 1 / 0 | `*` |

<a name="node-11"></a>

### BOOL Constant

工作流标识 `BOOLConstant`　·　菜单 `KJNodes/constants`

![BOOL Constant · 接线图](art/node-011.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `BOOLEAN` | 布尔值 |
| 输出 1 | `value` | `BOOLEAN` | 布尔值 |

<a name="node-12"></a>

### Float Constant

工作流标识 `FloatConstant`　·　菜单 `KJNodes/constants`

![Float Constant · 接线图](art/node-012.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `FLOAT` | 浮点数 |
| 输出 1 | `value` | `FLOAT` | 浮点数 |

<a name="node-13"></a>

### INT Constant

工作流标识 `INTConstant`　·　菜单 `KJNodes/constants`

![INT Constant · 接线图](art/node-013.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `value` | `INT` | 整数 |
| 输出 1 | `value` | `INT` | 整数 |

<a name="node-14"></a>

### String Constant

工作流标识 `StringConstant`　·　菜单 `KJNodes/constants`

![String Constant · 接线图](art/node-014.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-15"></a>

### String Constant Multiline

工作流标识 `StringConstantMultiline`　·　菜单 `KJNodes/constants`

![String Constant Multiline · 接线图](art/node-015.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string` | `STRING` | 文本 |
| 必填 | `strip_newlines` | `BOOLEAN` | 布尔值 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-16"></a>

### Custom ControlNet Weights Flux From List

工作流标识 `CustomControlNetWeightsFluxFromList`　·　菜单 `KJNodes/controlnet`

![Custom ControlNet Weights Flux From List · 接线图](art/node-016.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `list_of_floats` | `FLOAT` | 接线输入 |
| 可选 | `uncond_multiplier` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `cn_extras` | `CN_WEIGHTS_EXTRAS` | — |
| 可选 | `autosize` | `ACNAUTOSIZE` | — |
| 输出 1 | `CN_WEIGHTS` | `CONTROL_NET_WEIGHTS` | — |
| 输出 2 | `TK_SHORTCUT` | `TIMESTEP_KEYFRAME` | — |

<a name="node-17"></a>

### Create Audio Mask

工作流标识 `CreateAudioMask`　·　菜单 `KJNodes/deprecated`

![Create Audio Mask · 接线图](art/node-017.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 1 ～ 255 |
| 必填 | `scale` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `audio_path` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-18"></a>

### Create Fade Mask

工作流标识 `CreateFadeMask`　·　菜单 `KJNodes/deprecated`

![Create Fade Mask · 接线图](art/node-018.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 2 ～ 10000 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| 必填 | `start_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `midpoint_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `midpoint_frame` | `INT` | 0 ～ 4096 |
| 输出 1 | `MASK` | `MASK` | 遮罩 |

<a name="node-19"></a>

### Patch Model Patcher Order

工作流标识 `PatchModelPatcherOrder`　·　菜单 `KJNodes/deprecated`

![Patch Model Patcher Order · 接线图](art/node-019.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `patch_order` | `COMBO` | 下拉选项 |
| 必填 | `full_load` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-20"></a>

### TorchCompileCosmosModel

工作流标识 `TorchCompileCosmosModel`　·　菜单 `KJNodes/deprecated`

![TorchCompileCosmosModel · 接线图](art/node-020.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `*` | 通配类型 |
| 输出 1 | `*` | `*` | 通配类型 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
