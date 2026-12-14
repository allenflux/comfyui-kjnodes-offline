# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Image Uncrop By Mask](#node-91) | `ImageUncropByMask` | 4 / 0 | `IMAGE` |
| [Image Upscale With Model Batched](#node-92) | `ImageUpscaleWithModelBatched` | 3 / 3 | `IMAGE` |
| [ImageBatchRepeatInterleaving](#node-93) | `ImageBatchRepeatInterleaving` | 2 / 1 | `IMAGE` · `MASK` |
| [ImageConcanate](#node-94) | `ImageConcanate` | 4 / 0 | `COMFY_MATCHTYPE_V3` |
| [ImagePad KJ](#node-95) | `ImagePadKJ` | 8 / 3 | `IMAGE` · `MASK` |
| [ImagePass](#node-96) | `ImagePass` | 0 / 1 | `IMAGE` |
| [Insert Image Batch By Indexes](#node-97) | `InsertImageBatchByIndexes` | 3 / 0 | `IMAGE` |
| [Insert Images To Batch Indexed](#node-98) | `InsertImagesToBatchIndexed` | 3 / 1 | `IMAGE` |
| [Load &amp; Resize Image](#node-99) | `LoadAndResizeImage` | 9 / 0 | `IMAGE` · `MASK` · `INT` … |
| [Load Images From Folder (KJ)](#node-100) | `LoadImagesFromFolderKJ` | 4 / 3 | `IMAGE` · `MASK` · `INT` … |

<a name="node-91"></a>

### Image Uncrop By Mask

工作流标识 `ImageUncropByMask`　·　菜单 `KJNodes/image`

![Image Uncrop By Mask · 接线图](art/node-091.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `destination` | `IMAGE` | 图像批次 |
| 必填 | `source` | `IMAGE` | 图像批次 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `bbox` | `BBOX,BOUNDING_BOX` | — |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-92"></a>

### Image Upscale With Model Batched

工作流标识 `ImageUpscaleWithModelBatched`　·　菜单 `KJNodes/image`

![Image Upscale With Model Batched · 接线图](art/node-092.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `upscale_model` | `UPSCALE_MODEL` | — |
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `per_batch` | `INT` | 1 ～ 4096 |
| 可选 | `downscale_ratio` | `FLOAT` | 0.01 ～ 1.0 |
| 可选 | `downscale_method` | `COMBO` | 下拉选项 |
| 可选 | `precision` | `COMBO` | `float32` / `float16` / `bfloat16` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-93"></a>

### ImageBatchRepeatInterleaving

工作流标识 `ImageBatchRepeatInterleaving`　·　菜单 `KJNodes/image`

![ImageBatchRepeatInterleaving · 接线图](art/node-093.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `repeats` | `INT` | 1 ～ 4096 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-94"></a>

### ImageConcanate

工作流标识 `ImageConcanate`　·　菜单 `KJNodes/image`

![ImageConcanate · 接线图](art/node-094.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image1` | `COMFY_MATCHTYPE_V3` | — |
| 必填 | `image2` | `IMAGE,MASK` | — |
| 必填 | `direction` | `COMBO` | 下拉选项 |
| 必填 | `match_image_size` | `BOOLEAN` | 布尔值 |
| 输出 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-95"></a>

### ImagePad KJ

工作流标识 `ImagePadKJ`　·　菜单 `KJNodes/image`

![ImagePad KJ · 接线图](art/node-095.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `left` | `INT` | 0 ～ 16384 |
| 必填 | `right` | `INT` | 0 ～ 16384 |
| 必填 | `top` | `INT` | 0 ～ 16384 |
| 必填 | `bottom` | `INT` | 0 ～ 16384 |
| 必填 | `extra_padding` | `INT` | 0 ～ 16384 |
| 必填 | `pad_mode` | `COMBO` | 下拉选项 |
| 必填 | `color` | `STRING` | 文本 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `target_width` | `INT` | 接线输入 |
| 可选 | `target_height` | `INT` | 接线输入 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `masks` | `MASK` | 遮罩 |

<a name="node-96"></a>

### ImagePass

工作流标识 `ImagePass`　·　菜单 `KJNodes/image`

![ImagePass · 接线图](art/node-096.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-97"></a>

### Insert Image Batch By Indexes

工作流标识 `InsertImageBatchByIndexes`　·　菜单 `KJNodes/image`

![Insert Image Batch By Indexes · 接线图](art/node-097.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `images_to_insert` | `IMAGE` | 图像批次 |
| 必填 | `insert_indexes` | `INDEXES` | — |
| 输出 1 | `images_after_insert` | `IMAGE` | 图像批次 |

<a name="node-98"></a>

### Insert Images To Batch Indexed

工作流标识 `InsertImagesToBatchIndexed`　·　菜单 `KJNodes/image`

![Insert Images To Batch Indexed · 接线图](art/node-098.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_images` | `IMAGE` | 图像批次 |
| 必填 | `images_to_insert` | `IMAGE` | 图像批次 |
| 必填 | `indexes` | `STRING` | 文本 |
| 可选 | `mode` | `COMBO` | `replace` / `insert` |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-99"></a>

### Load &amp; Resize Image

工作流标识 `LoadAndResizeImage`　·　菜单 `KJNodes/image`

![Load & Resize Image · 接线图](art/node-099.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `COMBO` | 下拉选项 |
| 必填 | `resize` | `BOOLEAN` | 布尔值 |
| 必填 | `width` | `INT` | 0 ～ 16384 |
| 必填 | `height` | `INT` | 0 ～ 16384 |
| 必填 | `repeat` | `INT` | 1 ～ 4096 |
| 必填 | `keep_proportion` | `BOOLEAN` | 布尔值 |
| 必填 | `divisible_by` | `INT` | 0 ～ 512 |
| 必填 | `mask_channel` | `COMBO` | 下拉选项 |
| 必填 | `background_color` | `STRING` | 文本 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `width` | `INT` | 整数 |
| 输出 4 | `height` | `INT` | 整数 |
| 输出 5 | `image_path` | `STRING` | 文本 |

<a name="node-100"></a>

### Load Images From Folder (KJ)

工作流标识 `LoadImagesFromFolderKJ`　·　菜单 `KJNodes/image`

![Load Images From Folder (KJ) · 接线图](art/node-100.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `folder` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 整数 |
| 必填 | `height` | `INT` | 整数 |
| 必填 | `keep_aspect_ratio` | `COMBO` | 下拉选项 |
| 可选 | `image_load_cap` | `INT` | 整数 |
| 可选 | `start_index` | `INT` | 整数 |
| 可选 | `include_subfolders` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |
| 输出 2 | `mask` | `MASK` | 遮罩 |
| 输出 3 | `count` | `INT` | 整数 |
| 输出 4 | `image_path` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
