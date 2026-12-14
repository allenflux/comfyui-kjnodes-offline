# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Cross Fade Images](#node-61) | `CrossFadeImages` | 7 / 0 | `IMAGE` |
| [Cross Fade Images Multi](#node-62) | `CrossFadeImagesMulti` | 4 / 1 | `IMAGE` |
| [Cut And Drag On Path](#node-63) | `CutAndDragOnPath` | 6 / 1 | `IMAGE` · `MASK` |
| [Decode and Save Video](#node-64) | `DecodeAndSaveVideo` | 7 / 2 | 执行终点 |
| [Encode Video Components](#node-65) | `EncodeVideoComponents` | 7 / 0 | `LATENT` · `AUDIO` · `FLOAT` … |
| [Get Image or Mask Range From Batch](#node-66) | `GetImageRangeFromBatch` | 2 / 2 | `IMAGE` · `MASK` |
| [Get Image Size &amp; Count](#node-67) | `GetImageSizeAndCount` | 1 / 0 | `IMAGE` · `INT` |
| [Get Images From Batch Indexed](#node-68) | `GetImagesFromBatchIndexed` | 2 / 0 | `IMAGE` |
| [Get Latent Size &amp; Count](#node-69) | `GetLatentSizeAndCount` | 1 / 0 | `LATENT` · `INT` |
| [Gradient To Float](#node-70) | `GradientToFloat` | 2 / 0 | `FLOAT` |

<a name="node-61"></a>

### Cross Fade Images

工作流标识 `CrossFadeImages`　·　菜单 `KJNodes/image`

![Cross Fade Images · 接线图](art/node-061.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images_1` | `IMAGE` | 图像批次 |
| 必填 | `images_2` | `IMAGE` | 图像批次 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| 必填 | `transition_start_index` | `INT` | -4096 ～ 4096 |
| 必填 | `transitioning_frames` | `INT` | 0 ～ 4096 |
| 必填 | `start_level` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_level` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-62"></a>

### Cross Fade Images Multi

工作流标识 `CrossFadeImagesMulti`　·　菜单 `KJNodes/image`

![Cross Fade Images Multi · 接线图](art/node-062.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `interpolation` | `COMBO` | `linear` / `ease_in` / `ease_out` / `ease_in_out` / `bounce` / `elastic` / `glitchy` / `exponential_ease_out` |
| 必填 | `transitioning_frames` | `INT` | 0 ～ 4096 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-63"></a>

### Cut And Drag On Path

工作流标识 `CutAndDragOnPath`　·　菜单 `KJNodes/image`

![Cut And Drag On Path · 接线图](art/node-063.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `coordinates` | `STRING` | 接线输入 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `frame_width` | `INT` | 16 ～ 4096 |
| 必填 | `frame_height` | `INT` | 16 ～ 4096 |
| 必填 | `inpaint` | `BOOLEAN` | 布尔值 |
| 可选 | `bg_image` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-64"></a>

### Decode and Save Video

工作流标识 `DecodeAndSaveVideo`　·　菜单 `KJNodes/image`

![Decode and Save Video · 接线图](art/node-064.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_latent` | `LATENT` | 潜空间样本 |
| 必填 | `fps` | `FLOAT` | 0.0 ～ 999.0 |
| 必填 | `filename_prefix` | `STRING` | 文本 |
| 必填 | `format` | `COMBO` | 下拉选项 |
| 必填 | `codec` | `COMBO` | 下拉选项 |
| 必填 | `video_vae` | `VAE` | 图像编解码器 |
| 必填 | `tiling` | `COMFY_DYNAMICCOMBO_V3` | — |
| 可选 | `audio_latent` | `LATENT` | 潜空间样本 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |

可作为工作流执行终点。

<a name="node-65"></a>

### Encode Video Components

工作流标识 `EncodeVideoComponents`　·　菜单 `KJNodes/image`

![Encode Video Components · 接线图](art/node-065.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video` | `VIDEO` | 视频 |
| 必填 | `vae` | `VAE` | 图像编解码器 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `max_frames` | `INT` | 0 ～ 999999 |
| 必填 | `upscale_method` | `COMBO` | 下拉选项 |
| 必填 | `keep_proportion` | `COMFY_DYNAMICCOMBO_V3` | — |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `audio` | `AUDIO` | 音频 |
| 输出 3 | `fps` | `FLOAT` | 浮点数 |
| 输出 4 | `frame_count` | `INT` | 整数 |

<a name="node-66"></a>

### Get Image or Mask Range From Batch

工作流标识 `GetImageRangeFromBatch`　·　菜单 `KJNodes/image`

![Get Image or Mask Range From Batch · 接线图](art/node-066.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_index` | `INT` | -1 ～ 4096 |
| 必填 | `num_frames` | `INT` | 1 ～ 4096 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 可选 | `masks` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-67"></a>

### Get Image Size &amp; Count

工作流标识 `GetImageSizeAndCount`　·　菜单 `KJNodes/image`

![Get Image Size & Count · 接线图](art/node-067.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `width` | `INT` | 整数 |
| 输出 3 | `height` | `INT` | 整数 |
| 输出 4 | `count` | `INT` | 整数 |

<a name="node-68"></a>

### Get Images From Batch Indexed

工作流标识 `GetImagesFromBatchIndexed`　·　菜单 `KJNodes/image`

![Get Images From Batch Indexed · 接线图](art/node-068.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `indexes` | `STRING` | 文本 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### Get Latent Size &amp; Count

工作流标识 `GetLatentSizeAndCount`　·　菜单 `KJNodes/image`

![Get Latent Size & Count · 接线图](art/node-069.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `latent` | `LATENT` | 潜空间样本 |
| 输出 2 | `batch_size` | `INT` | 整数 |
| 输出 3 | `channels` | `INT` | 整数 |
| 输出 4 | `frames` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |
| 输出 6 | `width` | `INT` | 整数 |

<a name="node-70"></a>

### Gradient To Float

工作流标识 `GradientToFloat`　·　菜单 `KJNodes/image`

![Gradient To Float · 接线图](art/node-070.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `steps` | `INT` | 2 ～ 10000 |
| 输出 1 | `float_x` | `FLOAT` | 浮点数 |
| 输出 2 | `float_y` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
