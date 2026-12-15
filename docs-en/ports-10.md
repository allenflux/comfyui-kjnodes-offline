# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ImageUncropByMask` · Menu `KJNodes/image`

![Image Uncrop By Mask · wiring diagram](../docs-cn/art/node-091.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `destination` | `IMAGE` | Image batch |
| Required | `source` | `IMAGE` | Image batch |
| Required | `mask` | `MASK` | Mask |
| Required | `bbox` | `BBOX,BOUNDING_BOX` | — |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-92"></a>

### Image Upscale With Model Batched

Workflow ID `ImageUpscaleWithModelBatched` · Menu `KJNodes/image`

![Image Upscale With Model Batched · wiring diagram](../docs-cn/art/node-092.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `upscale_model` | `UPSCALE_MODEL` | — |
| Required | `images` | `IMAGE` | Image batch |
| Required | `per_batch` | `INT` | 1 to 4096 |
| Optional | `downscale_ratio` | `FLOAT` | 0.01 to 1.0 |
| Optional | `downscale_method` | `COMBO` | Dropdown |
| Optional | `precision` | `COMBO` | `float32` / `float16` / `bfloat16` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-93"></a>

### ImageBatchRepeatInterleaving

Workflow ID `ImageBatchRepeatInterleaving` · Menu `KJNodes/image`

![ImageBatchRepeatInterleaving · wiring diagram](../docs-cn/art/node-093.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `repeats` | `INT` | 1 to 4096 |
| Optional | `mask` | `MASK` | Mask |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-94"></a>

### ImageConcanate

Workflow ID `ImageConcanate` · Menu `KJNodes/image`

![ImageConcanate · wiring diagram](../docs-cn/art/node-094.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image1` | `COMFY_MATCHTYPE_V3` | — |
| Required | `image2` | `IMAGE,MASK` | — |
| Required | `direction` | `COMBO` | Dropdown |
| Required | `match_image_size` | `BOOLEAN` | Boolean |
| Output 1 | `output` | `COMFY_MATCHTYPE_V3` | — |

<a name="node-95"></a>

### ImagePad KJ

Workflow ID `ImagePadKJ` · Menu `KJNodes/image`

![ImagePad KJ · wiring diagram](../docs-cn/art/node-095.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `left` | `INT` | 0 to 16384 |
| Required | `right` | `INT` | 0 to 16384 |
| Required | `top` | `INT` | 0 to 16384 |
| Required | `bottom` | `INT` | 0 to 16384 |
| Required | `extra_padding` | `INT` | 0 to 16384 |
| Required | `pad_mode` | `COMBO` | Dropdown |
| Required | `color` | `STRING` | Text |
| Optional | `mask` | `MASK` | Mask |
| Optional | `target_width` | `INT` | Connected input |
| Optional | `target_height` | `INT` | Connected input |
| Output 1 | `images` | `IMAGE` | Image batch |
| Output 2 | `masks` | `MASK` | Mask |

<a name="node-96"></a>

### ImagePass

Workflow ID `ImagePass` · Menu `KJNodes/image`

![ImagePass · wiring diagram](../docs-cn/art/node-096.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-97"></a>

### Insert Image Batch By Indexes

Workflow ID `InsertImageBatchByIndexes` · Menu `KJNodes/image`

![Insert Image Batch By Indexes · wiring diagram](../docs-cn/art/node-097.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `images_to_insert` | `IMAGE` | Image batch |
| Required | `insert_indexes` | `INDEXES` | — |
| Output 1 | `images_after_insert` | `IMAGE` | Image batch |

<a name="node-98"></a>

### Insert Images To Batch Indexed

Workflow ID `InsertImagesToBatchIndexed` · Menu `KJNodes/image`

![Insert Images To Batch Indexed · wiring diagram](../docs-cn/art/node-098.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `original_images` | `IMAGE` | Image batch |
| Required | `images_to_insert` | `IMAGE` | Image batch |
| Required | `indexes` | `STRING` | Text |
| Optional | `mode` | `COMBO` | `replace` / `insert` |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-99"></a>

### Load &amp; Resize Image

Workflow ID `LoadAndResizeImage` · Menu `KJNodes/image`

![Load & Resize Image · wiring diagram](../docs-cn/art/node-099.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `COMBO` | Dropdown |
| Required | `resize` | `BOOLEAN` | Boolean |
| Required | `width` | `INT` | 0 to 16384 |
| Required | `height` | `INT` | 0 to 16384 |
| Required | `repeat` | `INT` | 1 to 4096 |
| Required | `keep_proportion` | `BOOLEAN` | Boolean |
| Required | `divisible_by` | `INT` | 0 to 512 |
| Required | `mask_channel` | `COMBO` | Dropdown |
| Required | `background_color` | `STRING` | Text |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |
| Output 5 | `image_path` | `STRING` | Text |

<a name="node-100"></a>

### Load Images From Folder (KJ)

Workflow ID `LoadImagesFromFolderKJ` · Menu `KJNodes/image`

![Load Images From Folder (KJ) · wiring diagram](../docs-cn/art/node-100.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `folder` | `STRING` | Text |
| Required | `width` | `INT` | Integer |
| Required | `height` | `INT` | Integer |
| Required | `keep_aspect_ratio` | `COMBO` | Dropdown |
| Optional | `image_load_cap` | `INT` | Integer |
| Optional | `start_index` | `INT` | Integer |
| Optional | `include_subfolders` | `BOOLEAN` | Boolean |
| Output 1 | `image` | `IMAGE` | Image batch |
| Output 2 | `mask` | `MASK` | Mask |
| Output 3 | `count` | `INT` | Integer |
| Output 4 | `image_path` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-09.md) · [Next](ports-11.md)
