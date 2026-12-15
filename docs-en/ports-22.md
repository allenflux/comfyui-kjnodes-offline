# KJNodes · Node reference

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `ModelPreviewOverrideKJ` · Menu `KJNodes/sampling`

![Model Preview Override · wiring diagram](../docs-cn/art/node-211.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `model` | `MODEL` | Diffusion model |
| Required | `max_resolution` | `INT` | 0 to 8192 |
| Required | `jpeg_quality` | `INT` | 30 to 100 |
| Required | `suppress_default_preview` | `BOOLEAN` | Boolean |
| Required | `preview_frames` | `INT` | 1 to 1024 |
| Required | `preview_fps` | `INT` | 1 to 60 |
| Optional | `vae` | `VAE` | VAE |
| Optional | `tiny_vae` | `COMBO` | Dropdown |
| Optional | `audio_vae` | `VAE` | VAE |
| Output 1 | `MODEL` | `MODEL` | Diffusion model |

<a name="node-212"></a>

### Add Label

Workflow ID `AddLabel` · Menu `KJNodes/text`

![Add Label · wiring diagram](../docs-cn/art/node-212.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `text_x` | `INT` | 0 to 4096 |
| Required | `text_y` | `INT` | 0 to 4096 |
| Required | `height` | `INT` | -1 to 4096 |
| Required | `font_size` | `INT` | 0 to 4096 |
| Required | `font_color` | `STRING` | Text |
| Required | `label_color` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `text` | `STRING` | Text |
| Required | `direction` | `COMBO` | `up` / `down` / `left` / `right` / `overlay` |
| Optional | `caption` | `STRING` | Connected input |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-213"></a>

### Append Strings To List

Workflow ID `AppendStringsToList` · Menu `KJNodes/text`

![Append Strings To List · wiring diagram](../docs-cn/art/node-213.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `string1` | `STRING` | Connected input |
| Required | `string2` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-214"></a>

### Create Text Mask

Workflow ID `CreateTextMask` · Menu `KJNodes/text`

![Create Text Mask · wiring diagram](../docs-cn/art/node-214.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `invert` | `BOOLEAN` | Boolean |
| Required | `frames` | `INT` | 1 to 4096 |
| Required | `text_x` | `INT` | 0 to 4096 |
| Required | `text_y` | `INT` | 0 to 4096 |
| Required | `font_size` | `INT` | 8 to 4096 |
| Required | `font_color` | `STRING` | Text |
| Required | `text` | `STRING` | Text |
| Required | `font` | `COMBO` | Dropdown |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `start_rotation` | `INT` | 0 to 359 |
| Required | `end_rotation` | `INT` | -359 to 359 |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |
| Output 2 | `MASK` | `MASK` | Mask |

<a name="node-215"></a>

### Ideogram 4 Prompt Builder KJ

Workflow ID `Ideogram4PromptBuilderKJ` · Menu `KJNodes/text`

![Ideogram 4 Prompt Builder KJ · wiring diagram](../docs-cn/art/node-215.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `width` | `INT` | 64 to 16384 |
| Required | `height` | `INT` | 64 to 16384 |
| Required | `high_level_description` | `STRING` | Text |
| Required | `background` | `STRING` | Text |
| Required | `style` | `COMFY_DYNAMICCOMBO_V3` | — |
| Required | `aesthetics` | `STRING` | Text |
| Required | `lighting` | `STRING` | Text |
| Required | `medium` | `STRING` | Text |
| Required | `style_palette_data` | `STRING` | Text |
| Required | `elements_data` | `STRING` | Text |
| Required | `bg_brightness` | `INT` | 0 to 100 |
| Required | `import_mode` | `COMBO` | Dropdown |
| Required | `output_format` | `STRING` | Text |
| Required | `coord_mode` | `STRING` | Text |
| Required | `bbox_order` | `STRING` | Text |
| Optional | `image` | `IMAGE` | Image batch |
| Optional | `import_json` | `STRING` | Connected input |
| Optional | `bboxes` | `BOUNDING_BOX` | Connected input |
| Output 1 | `prompt` | `STRING` | Text |
| Output 2 | `preview` | `IMAGE` | Image batch |
| Output 3 | `bboxes` | `BOUNDING_BOX` | — |
| Output 4 | `width` | `INT` | Integer |
| Output 5 | `height` | `INT` | Integer |

<a name="node-216"></a>

### ImageBatchTestPattern

Workflow ID `ImageBatchTestPattern` · Menu `KJNodes/text`

![ImageBatchTestPattern · wiring diagram](../docs-cn/art/node-216.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `batch_size` | `INT` | 1 to 4096 |
| Required | `start_from` | `INT` | 0 to 4096 |
| Required | `text_x` | `INT` | 0 to 4096 |
| Required | `text_y` | `INT` | 0 to 4096 |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `font` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | 8 to 4096 |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-217"></a>

### Join String Multi

Workflow ID `JoinStringMulti` · Menu `KJNodes/text`

![Join String Multi · wiring diagram](../docs-cn/art/node-217.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `inputcount` | `INT` | 2 to 1000 |
| Required | `string_1` | `STRING` | Connected input |
| Required | `delimiter` | `STRING` | Text |
| Required | `return_list` | `BOOLEAN` | Boolean |
| Optional | `string_2` | `STRING` | Connected input |
| Output 1 | `string` | `STRING` | Text |

<a name="node-218"></a>

### Join Strings

Workflow ID `JoinStrings` · Menu `KJNodes/text`

![Join Strings · wiring diagram](../docs-cn/art/node-218.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `delimiter` | `STRING` | Text |
| Optional | `string1` | `STRING` | Connected input |
| Optional | `string2` | `STRING` | Connected input |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-219"></a>

### Something To String

Workflow ID `SomethingToString` · Menu `KJNodes/text`

![Something To String · wiring diagram](../docs-cn/art/node-219.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `input` | `*` | Wildcard |
| Optional | `prefix` | `STRING` | Text |
| Optional | `suffix` | `STRING` | Text |
| Output 1 | `STRING` | `STRING` | Text |

<a name="node-220"></a>

### Superprompt

Workflow ID `Superprompt` · Menu `KJNodes/text`

![Superprompt · wiring diagram](../docs-cn/art/node-220.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `instruction_prompt` | `STRING` | Text |
| Required | `prompt` | `STRING` | Connected input |
| Required | `max_new_tokens` | `INT` | 1 to 4096 |
| Output 1 | `STRING` | `STRING` | Text |

[Node index](nodes.md) · [Previous](ports-21.md) · [Next](ports-23.md)
