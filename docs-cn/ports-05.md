# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Patch Flash Attention KJ](#node-41) | `PatchFlashAttentionKJ` | 1 / 1 | `MODEL` |
| [Patch Sage Attention KJ](#node-42) | `PathchSageAttentionKJ` | 2 / 1 | `MODEL` |
| [Patch Triton VAE](#node-43) | `PatchTritonVAE` | 5 / 0 | `VAE` |
| [PiD Color Bias Correction](#node-44) | `PiDColorBiasCorrection` | 3 / 0 | `MODEL` |
| [Plot Coordinates](#node-45) | `PlotCoordinates` | 6 / 1 | `IMAGE` · `INT` |
| [Points Editor](#node-46) | `PointsEditor` | 9 / 1 | `STRING` · `BBOX` · `MASK` … |
| [Scheduled CFG Guidance](#node-47) | `ScheduledCFGGuidance` | 6 / 0 | `GUIDER` |
| [Stable Zero123 Batch Schedule](#node-48) | `StableZero123_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Style Model Apply Advanced](#node-49) | `StyleModelApplyAdvanced` | 4 / 0 | `CONDITIONING` |
| [SV3D Batch Schedule](#node-50) | `SV3D_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |

<a name="node-41"></a>

### Patch Flash Attention KJ

工作流标识 `PatchFlashAttentionKJ`　·　菜单 `KJNodes/experimental`

![Patch Flash Attention KJ · 接线图](art/node-041.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 可选 | `allow_compile` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-42"></a>

### Patch Sage Attention KJ

工作流标识 `PathchSageAttentionKJ`　·　菜单 `KJNodes/experimental`

![Patch Sage Attention KJ · 接线图](art/node-042.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `sage_attention` | `COMBO` | 下拉选项 |
| 可选 | `allow_compile` | `BOOLEAN` | 布尔值 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-43"></a>

### Patch Triton VAE

工作流标识 `PatchTritonVAE`　·　菜单 `KJNodes/experimental`

![Patch Triton VAE · 接线图](art/node-043.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `fuse_norm_silu` | `BOOLEAN` | 布尔值 |
| 必填 | `channels_last` | `BOOLEAN` | 布尔值 |
| 必填 | `int8_conv` | `BOOLEAN` | 布尔值 |
| 必填 | `autotune` | `BOOLEAN` | 布尔值 |
| 输出 1 | `vae` | `VAE` | 图像编解码器 |

<a name="node-44"></a>

### PiD Color Bias Correction

工作流标识 `PiDColorBiasCorrection`　·　菜单 `KJNodes/experimental`

![PiD Color Bias Correction · 接线图](art/node-044.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `strength` | `FLOAT` | -20.0 ～ 20.0 |
| 必填 | `backbone` | `COMBO` | 下拉选项 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-45"></a>

### Plot Coordinates

工作流标识 `PlotCoordinates`　·　菜单 `KJNodes/experimental`

![Plot Coordinates · 接线图](art/node-045.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 8 ～ 4096 |
| 必填 | `height` | `INT` | 8 ～ 4096 |
| 必填 | `bbox_width` | `INT` | 8 ～ 4096 |
| 必填 | `bbox_height` | `INT` | 8 ～ 4096 |
| 可选 | `size_multiplier` | `FLOAT` | 接线输入 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `bbox_width` | `INT` | 整数 |
| 输出 5 | `bbox_height` | `INT` | 整数 |

<a name="node-46"></a>

### Points Editor

工作流标识 `PointsEditor`　·　菜单 `KJNodes/experimental`

![Points Editor · 接线图](art/node-046.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `points_store` | `STRING` | 文本 |
| 必填 | `coordinates` | `STRING` | 文本 |
| 必填 | `neg_coordinates` | `STRING` | 文本 |
| 必填 | `bbox_store` | `STRING` | 文本 |
| 必填 | `bboxes` | `STRING` | 文本 |
| 必填 | `bbox_format` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 8 ～ 4096 |
| 必填 | `height` | `INT` | 8 ～ 4096 |
| 必填 | `normalize` | `BOOLEAN` | 布尔值 |
| 可选 | `bg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `positive_coords` | `STRING` | 文本 |
| 输出 2 | `negative_coords` | `STRING` | 文本 |
| 输出 3 | `bbox` | `BBOX` | — |
| 输出 4 | `bbox_mask` | `MASK` | 遮罩 |
| 输出 5 | `cropped_image` | `IMAGE` | 图像批次 |

<a name="node-47"></a>

### Scheduled CFG Guidance

工作流标识 `ScheduledCFGGuidance`　·　菜单 `KJNodes/experimental`

![Scheduled CFG Guidance · 接线图](art/node-047.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `positive` | `CONDITIONING` | 条件数据 |
| 必填 | `negative` | `CONDITIONING` | 条件数据 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `GUIDER` | `GUIDER` | — |

<a name="node-48"></a>

### Stable Zero123 Batch Schedule

工作流标识 `StableZero123_BatchSchedule`　·　菜单 `KJNodes/experimental`

![Stable Zero123 Batch Schedule · 接线图](art/node-048.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `init_image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| 必填 | `azimuth_points_string` | `STRING` | 文本 |
| 必填 | `elevation_points_string` | `STRING` | 文本 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

<a name="node-49"></a>

### Style Model Apply Advanced

工作流标识 `StyleModelApplyAdvanced`　·　菜单 `KJNodes/experimental`

![Style Model Apply Advanced · 接线图](art/node-049.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `conditioning` | `CONDITIONING` | 条件数据 |
| 必填 | `style_model` | `STYLE_MODEL` | — |
| 必填 | `clip_vision_output` | `CLIP_VISION_OUTPUT` | — |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 输出 1 | `CONDITIONING` | `CONDITIONING` | 条件数据 |

<a name="node-50"></a>

### SV3D Batch Schedule

工作流标识 `SV3D_BatchSchedule`　·　菜单 `KJNodes/experimental`

![SV3D Batch Schedule · 接线图](art/node-050.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `init_image` | `IMAGE` | 图像批次 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 16 ～ 16384 |
| 必填 | `height` | `INT` | 16 ～ 16384 |
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` |
| 必填 | `azimuth_points_string` | `STRING` | 文本 |
| 必填 | `elevation_points_string` | `STRING` | 文本 |
| 输出 1 | `positive` | `CONDITIONING` | 条件数据 |
| 输出 2 | `negative` | `CONDITIONING` | 条件数据 |
| 输出 3 | `latent` | `LATENT` | 潜空间样本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
