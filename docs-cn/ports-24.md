# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Wan Chunk FeedForward](#node-231) | `WanChunkFeedForward` | 3 / 0 | `MODEL` |
| [Wan21 Block Lora Select](#node-232) | `Wan21BlockLoraSelect` | 40 / 0 | `SELECTEDDITBLOCKS` |
| [WanVideo Enhance A Video (native)](#node-233) | `WanVideoEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [WanVideo Mem Eff Sage Attention Patch](#node-234) | `WanVideoMemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [WanVideoNAG](#node-235) | `WanVideoNAG` | 5 / 2 | `MODEL` |
| [Mask Or Image To Weight](#node-236) | `MaskOrImageToWeight` | 1 / 2 | `FLOAT` · `STRING` |
| [Spline Editor](#node-237) | `SplineEditor` | 10 / 3 | `MASK` · `STRING` · `FLOAT` … |
| [Weight Schedule Convert](#node-238) | `WeightScheduleConvert` | 4 / 5 | `FLOAT` · `STRING` · `INT` |
| [Weight Schedule Extend](#node-239) | `WeightScheduleExtend` | 3 / 0 | `FLOAT` |
| [Differential Diffusion Advanced](#node-240) | `DifferentialDiffusionAdvanced` | 4 / 0 | `MODEL` · `LATENT` |

<a name="node-231"></a>

### Wan Chunk FeedForward

工作流标识 `WanChunkFeedForward`　·　菜单 `KJNodes/wan`

![Wan Chunk FeedForward · 接线图](art/node-231.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `chunks` | `INT` | 1 ～ 100 |
| 必填 | `dim_threshold` | `INT` | 1024 ～ 16384 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-232"></a>

### Wan21 Block Lora Select

工作流标识 `Wan21BlockLoraSelect`　·　菜单 `KJNodes/wan`

![Wan21 Block Lora Select · 接线图](art/node-232.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks.0.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.1.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.2.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.3.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.4.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.5.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.6.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.7.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.8.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.9.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.10.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.11.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.12.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.13.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.14.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.15.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.16.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.17.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.18.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.19.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.20.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.21.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.22.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.23.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.24.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.25.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.26.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.27.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.28.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.29.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.30.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.31.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.32.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.33.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.34.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.35.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.36.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.37.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.38.` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `blocks.39.` | `FLOAT` | 0.0 ～ 1000.0 |
| 输出 1 | `blocks` | `SELECTEDDITBLOCKS` | — |

<a name="node-233"></a>

### WanVideo Enhance A Video (native)

工作流标识 `WanVideoEnhanceAVideoKJ`　·　菜单 `KJNodes/wan`

![WanVideo Enhance A Video (native) · 接线图](art/node-233.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 必填 | `weight` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-234"></a>

### WanVideo Mem Eff Sage Attention Patch

工作流标识 `WanVideoMemoryEfficientSageAttentionPatch`　·　菜单 `KJNodes/wan`

![WanVideo Mem Eff Sage Attention Patch · 接线图](art/node-234.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-235"></a>

### WanVideoNAG

工作流标识 `WanVideoNAG`　·　菜单 `KJNodes/wan`

![WanVideoNAG · 接线图](art/node-235.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `nag_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `nag_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `nag_tau` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `input_type` | `COMBO` | 下拉选项 |
| 可选 | `inplace` | `BOOLEAN` | 布尔值 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-236"></a>

### Mask Or Image To Weight

工作流标识 `MaskOrImageToWeight`　·　菜单 `KJNodes/weights`

![Mask Or Image To Weight · 接线图](art/node-236.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `output_type` | `COMBO` | 下拉选项 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `STRING` | `STRING` | 文本 |

<a name="node-237"></a>

### Spline Editor

工作流标识 `SplineEditor`　·　菜单 `KJNodes/weights`

![Spline Editor · 接线图](art/node-237.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `points_store` | `STRING` | 文本 |
| 必填 | `coordinates` | `STRING` | 文本 |
| 必填 | `mask_width` | `INT` | 8 ～ 4096 |
| 必填 | `mask_height` | `INT` | 8 ～ 4096 |
| 必填 | `points_to_sample` | `INT` | 2 ～ 1000 |
| 必填 | `sampling_method` | `COMBO` | 下拉选项 |
| 必填 | `interpolation` | `COMBO` | 下拉选项 |
| 必填 | `tension` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `repeat_output` | `INT` | 1 ～ 4096 |
| 必填 | `float_output_type` | `COMBO` | 下拉选项 |
| 可选 | `min_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `max_value` | `FLOAT` | -10000.0 ～ 10000.0 |
| 可选 | `bg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `mask` | `MASK` | 遮罩 |
| 输出 2 | `coord_str` | `STRING` | 文本 |
| 输出 3 | `float` | `FLOAT` | 浮点数 |
| 输出 4 | `count` | `INT` | 整数 |
| 输出 5 | `normalized_str` | `STRING` | 文本 |

<a name="node-238"></a>

### Weight Schedule Convert

工作流标识 `WeightScheduleConvert`　·　菜单 `KJNodes/weights`

![Weight Schedule Convert · 接线图](art/node-238.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_values` | `FLOAT` | 接线输入 |
| 必填 | `output_type` | `COMBO` | 下拉选项 |
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `repeat` | `INT` | 1 ～ 255 |
| 可选 | `remap_to_frames` | `INT` | 整数 |
| 可选 | `interpolation_curve` | `FLOAT` | 接线输入 |
| 可选 | `remap_values` | `BOOLEAN` | 布尔值 |
| 可选 | `remap_min` | `FLOAT` | -100000 ～ 100000.0 |
| 可选 | `remap_max` | `FLOAT` | -100000 ～ 100000.0 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |
| 输出 2 | `STRING` | `STRING` | 文本 |
| 输出 3 | `INT` | `INT` | 整数 |

<a name="node-239"></a>

### Weight Schedule Extend

工作流标识 `WeightScheduleExtend`　·　菜单 `KJNodes/weights`

![Weight Schedule Extend · 接线图](art/node-239.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input_values_1` | `FLOAT` | 接线输入 |
| 必填 | `input_values_2` | `FLOAT` | 接线输入 |
| 必填 | `output_type` | `COMBO` | 下拉选项 |
| 输出 1 | `FLOAT` | `FLOAT` | 浮点数 |

<a name="node-240"></a>

### Differential Diffusion Advanced

工作流标识 `DifferentialDiffusionAdvanced`　·　菜单 `_for_testing`

![Differential Diffusion Advanced · 接线图](art/node-240.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `multiplier` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |
| 输出 2 | `LATENT` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-23.md)　·　[下一页](ports-25.md)
