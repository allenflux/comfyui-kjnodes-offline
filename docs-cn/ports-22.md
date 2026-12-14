# KJNodes · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Model Preview Override](#node-211) | `ModelPreviewOverrideKJ` | 6 / 3 | `MODEL` |
| [Add Label](#node-212) | `AddLabel` | 10 / 1 | `IMAGE` |
| [Append Strings To List](#node-213) | `AppendStringsToList` | 2 / 0 | `STRING` |
| [Create Text Mask](#node-214) | `CreateTextMask` | 12 / 0 | `IMAGE` · `MASK` |
| [Ideogram 4 Prompt Builder KJ](#node-215) | `Ideogram4PromptBuilderKJ` | 15 / 3 | `STRING` · `IMAGE` · `BOUNDING_BOX` … |
| [ImageBatchTestPattern](#node-216) | `ImageBatchTestPattern` | 8 / 0 | `IMAGE` |
| [Join String Multi](#node-217) | `JoinStringMulti` | 4 / 1 | `STRING` |
| [Join Strings](#node-218) | `JoinStrings` | 1 / 2 | `STRING` |
| [Something To String](#node-219) | `SomethingToString` | 1 / 2 | `STRING` |
| [Superprompt](#node-220) | `Superprompt` | 3 / 0 | `STRING` |

<a name="node-211"></a>

### Model Preview Override

工作流标识 `ModelPreviewOverrideKJ`　·　菜单 `KJNodes/sampling`

![Model Preview Override · 接线图](art/node-211.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `max_resolution` | `INT` | 0 ～ 8192 |
| 必填 | `jpeg_quality` | `INT` | 30 ～ 100 |
| 必填 | `suppress_default_preview` | `BOOLEAN` | 布尔值 |
| 必填 | `preview_frames` | `INT` | 1 ～ 1024 |
| 必填 | `preview_fps` | `INT` | 1 ～ 60 |
| 可选 | `vae` | `VAE` | 图像编解码器 |
| 可选 | `tiny_vae` | `COMBO` | 下拉选项 |
| 可选 | `audio_vae` | `VAE` | 图像编解码器 |
| 输出 1 | `MODEL` | `MODEL` | 扩散模型 |

<a name="node-212"></a>

### Add Label

工作流标识 `AddLabel`　·　菜单 `KJNodes/text`

![Add Label · 接线图](art/node-212.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image` | `IMAGE` | 图像批次 |
| 必填 | `text_x` | `INT` | 0 ～ 4096 |
| 必填 | `text_y` | `INT` | 0 ～ 4096 |
| 必填 | `height` | `INT` | -1 ～ 4096 |
| 必填 | `font_size` | `INT` | 0 ～ 4096 |
| 必填 | `font_color` | `STRING` | 文本 |
| 必填 | `label_color` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `direction` | `COMBO` | `up` / `down` / `left` / `right` / `overlay` |
| 可选 | `caption` | `STRING` | 接线输入 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-213"></a>

### Append Strings To List

工作流标识 `AppendStringsToList`　·　菜单 `KJNodes/text`

![Append Strings To List · 接线图](art/node-213.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `string1` | `STRING` | 接线输入 |
| 必填 | `string2` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-214"></a>

### Create Text Mask

工作流标识 `CreateTextMask`　·　菜单 `KJNodes/text`

![Create Text Mask · 接线图](art/node-214.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `invert` | `BOOLEAN` | 布尔值 |
| 必填 | `frames` | `INT` | 1 ～ 4096 |
| 必填 | `text_x` | `INT` | 0 ～ 4096 |
| 必填 | `text_y` | `INT` | 0 ～ 4096 |
| 必填 | `font_size` | `INT` | 8 ～ 4096 |
| 必填 | `font_color` | `STRING` | 文本 |
| 必填 | `text` | `STRING` | 文本 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `start_rotation` | `INT` | 0 ～ 359 |
| 必填 | `end_rotation` | `INT` | -359 ～ 359 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |
| 输出 2 | `MASK` | `MASK` | 遮罩 |

<a name="node-215"></a>

### Ideogram 4 Prompt Builder KJ

工作流标识 `Ideogram4PromptBuilderKJ`　·　菜单 `KJNodes/text`

![Ideogram 4 Prompt Builder KJ · 接线图](art/node-215.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 16384 |
| 必填 | `height` | `INT` | 64 ～ 16384 |
| 必填 | `high_level_description` | `STRING` | 文本 |
| 必填 | `background` | `STRING` | 文本 |
| 必填 | `style` | `COMFY_DYNAMICCOMBO_V3` | — |
| 必填 | `aesthetics` | `STRING` | 文本 |
| 必填 | `lighting` | `STRING` | 文本 |
| 必填 | `medium` | `STRING` | 文本 |
| 必填 | `style_palette_data` | `STRING` | 文本 |
| 必填 | `elements_data` | `STRING` | 文本 |
| 必填 | `bg_brightness` | `INT` | 0 ～ 100 |
| 必填 | `import_mode` | `COMBO` | 下拉选项 |
| 必填 | `output_format` | `STRING` | 文本 |
| 必填 | `coord_mode` | `STRING` | 文本 |
| 必填 | `bbox_order` | `STRING` | 文本 |
| 可选 | `image` | `IMAGE` | 图像批次 |
| 可选 | `import_json` | `STRING` | 接线输入 |
| 可选 | `bboxes` | `BOUNDING_BOX` | 接线输入 |
| 输出 1 | `prompt` | `STRING` | 文本 |
| 输出 2 | `preview` | `IMAGE` | 图像批次 |
| 输出 3 | `bboxes` | `BOUNDING_BOX` | — |
| 输出 4 | `width` | `INT` | 整数 |
| 输出 5 | `height` | `INT` | 整数 |

<a name="node-216"></a>

### ImageBatchTestPattern

工作流标识 `ImageBatchTestPattern`　·　菜单 `KJNodes/text`

![ImageBatchTestPattern · 接线图](art/node-216.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `batch_size` | `INT` | 1 ～ 4096 |
| 必填 | `start_from` | `INT` | 0 ～ 4096 |
| 必填 | `text_x` | `INT` | 0 ～ 4096 |
| 必填 | `text_y` | `INT` | 0 ～ 4096 |
| 必填 | `width` | `INT` | 16 ～ 4096 |
| 必填 | `height` | `INT` | 16 ～ 4096 |
| 必填 | `font` | `COMBO` | 下拉选项 |
| 必填 | `font_size` | `INT` | 8 ～ 4096 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-217"></a>

### Join String Multi

工作流标识 `JoinStringMulti`　·　菜单 `KJNodes/text`

![Join String Multi · 接线图](art/node-217.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `inputcount` | `INT` | 2 ～ 1000 |
| 必填 | `string_1` | `STRING` | 接线输入 |
| 必填 | `delimiter` | `STRING` | 文本 |
| 必填 | `return_list` | `BOOLEAN` | 布尔值 |
| 可选 | `string_2` | `STRING` | 接线输入 |
| 输出 1 | `string` | `STRING` | 文本 |

<a name="node-218"></a>

### Join Strings

工作流标识 `JoinStrings`　·　菜单 `KJNodes/text`

![Join Strings · 接线图](art/node-218.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `delimiter` | `STRING` | 文本 |
| 可选 | `string1` | `STRING` | 接线输入 |
| 可选 | `string2` | `STRING` | 接线输入 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-219"></a>

### Something To String

工作流标识 `SomethingToString`　·　菜单 `KJNodes/text`

![Something To String · 接线图](art/node-219.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `input` | `*` | 通配类型 |
| 可选 | `prefix` | `STRING` | 文本 |
| 可选 | `suffix` | `STRING` | 文本 |
| 输出 1 | `STRING` | `STRING` | 文本 |

<a name="node-220"></a>

### Superprompt

工作流标识 `Superprompt`　·　菜单 `KJNodes/text`

![Superprompt · 接线图](art/node-220.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `instruction_prompt` | `STRING` | 文本 |
| 必填 | `prompt` | `STRING` | 接线输入 |
| 必填 | `max_new_tokens` | `INT` | 1 ～ 4096 |
| 输出 1 | `STRING` | `STRING` | 文本 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-21.md)　·　[下一页](ports-23.md)
