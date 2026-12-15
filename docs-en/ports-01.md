# KJNodes · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AppendInstanceDiffusionTracking](#node-1) | `AppendInstanceDiffusionTracking` | 2 / 2 | `TRACKING` · `STRING` |
| [CreateInstanceDiffusionTracking](#node-2) | `CreateInstanceDiffusionTracking` | 8 / 2 | `TRACKING` · `STRING` · `INT` |
| [DrawInstanceDiffusionTracking](#node-3) | `DrawInstanceDiffusionTracking` | 6 / 0 | `IMAGE` |
| [AudioConcatenate](#node-4) | `AudioConcatenate` | 3 / 0 | `AUDIO` |
| [ImageTransformByNormalizedAmplitude](#node-5) | `ImageTransformByNormalizedAmplitude` | 6 / 0 | `IMAGE` |
| [NormalizedAmplitudeToFloatList](#node-6) | `NormalizedAmplitudeToFloatList` | 1 / 0 | `FLOAT` |
| [NormalizedAmplitudeToMask](#node-7) | `NormalizedAmplitudeToMask` | 9 / 0 | `MASK` |
| [OffsetMaskByNormalizedAmplitude](#node-8) | `OffsetMaskByNormalizedAmplitude` | 6 / 0 | `MASK` |
| [PlaySoundKJ](#node-9) | `PlaySoundKJ` | 4 / 2 | `*` |
| [Sound Reactive](#node-10) | `SoundReactive` | 6 / 0 | `FLOAT` · `INT` |

<a name="node-1"></a>

### AppendInstanceDiffusionTracking

Workflow ID `AppendInstanceDiffusionTracking` · Menu `KJNodes/InstanceDiffusion`

![AppendInstanceDiffusionTracking · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `tracking_1` | `TRACKING` | Connected input |
| Required | `tracking_2` | `TRACKING` | Connected input |
| Optional | `prompt_1` | `STRING` | Connected input |
| Optional | `prompt_2` | `STRING` | Connected input |
| Output 1 | `tracking` | `TRACKING` | — |
| Output 2 | `prompt` | `STRING` | Text |

<a name="node-2"></a>

### CreateInstanceDiffusionTracking

Workflow ID `CreateInstanceDiffusionTracking` · Menu `KJNodes/InstanceDiffusion`

![CreateInstanceDiffusionTracking · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `coordinates` | `STRING` | Connected input |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `bbox_width` | `INT` | 16 to 4096 |
| Required | `bbox_height` | `INT` | 16 to 4096 |
| Required | `class_name` | `STRING` | Text |
| Required | `class_id` | `INT` | 0 to 255 |
| Required | `prompt` | `STRING` | Text |
| Optional | `size_multiplier` | `FLOAT` | Connected input |
| Optional | `fit_in_frame` | `BOOLEAN` | Boolean |
| Output 1 | `tracking` | `TRACKING` | — |
| Output 2 | `prompt` | `STRING` | Text |
| Output 3 | `width` | `INT` | Integer |
| Output 4 | `height` | `INT` | Integer |
| Output 5 | `bbox_width` | `INT` | Integer |
| Output 6 | `bbox_height` | `INT` | Integer |

<a name="node-3"></a>

### DrawInstanceDiffusionTracking

Workflow ID `DrawInstanceDiffusionTracking` · Menu `KJNodes/InstanceDiffusion`

![DrawInstanceDiffusionTracking · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `image` | `IMAGE` | Image batch |
| Required | `tracking` | `TRACKING` | Connected input |
| Required | `box_line_width` | `INT` | 1 to 10 |
| Required | `draw_text` | `BOOLEAN` | Boolean |
| Required | `font` | `COMBO` | Dropdown |
| Required | `font_size` | `INT` | Integer |
| Output 1 | `image` | `IMAGE` | Image batch |

<a name="node-4"></a>

### AudioConcatenate

Workflow ID `AudioConcatenate` · Menu `KJNodes/audio`

![AudioConcatenate · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio1` | `AUDIO` | Audio |
| Required | `audio2` | `AUDIO` | Audio |
| Required | `direction` | `COMBO` | `right` / `left` |
| Output 1 | `AUDIO` | `AUDIO` | Audio |

<a name="node-5"></a>

### ImageTransformByNormalizedAmplitude

Workflow ID `ImageTransformByNormalizedAmplitude` · Menu `KJNodes/audio`

![ImageTransformByNormalizedAmplitude · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| Required | `zoom_scale` | `FLOAT` | -1.0 to 1.0 |
| Required | `x_offset` | `INT` | -16383 to 16384 |
| Required | `y_offset` | `INT` | -16383 to 16384 |
| Required | `cumulative` | `BOOLEAN` | Boolean |
| Required | `image` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-6"></a>

### NormalizedAmplitudeToFloatList

Workflow ID `NormalizedAmplitudeToFloatList` · Menu `KJNodes/audio`

![NormalizedAmplitudeToFloatList · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| Output 1 | `FLOAT` | `FLOAT` | Float |

<a name="node-7"></a>

### NormalizedAmplitudeToMask

Workflow ID `NormalizedAmplitudeToMask` · Menu `KJNodes/audio`

![NormalizedAmplitudeToMask · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| Required | `width` | `INT` | 16 to 4096 |
| Required | `height` | `INT` | 16 to 4096 |
| Required | `frame_offset` | `INT` | -255 to 255 |
| Required | `location_x` | `INT` | 0 to 4096 |
| Required | `location_y` | `INT` | 0 to 4096 |
| Required | `size` | `INT` | 8 to 4096 |
| Required | `shape` | `COMBO` | Dropdown |
| Required | `color` | `COMBO` | Dropdown |
| Output 1 | `MASK` | `MASK` | Mask |

<a name="node-8"></a>

### OffsetMaskByNormalizedAmplitude

Workflow ID `OffsetMaskByNormalizedAmplitude` · Menu `KJNodes/audio`

![OffsetMaskByNormalizedAmplitude · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `normalized_amp` | `NORMALIZED_AMPLITUDE` | — |
| Required | `mask` | `MASK` | Mask |
| Required | `x` | `INT` | -4096 to 16384 |
| Required | `y` | `INT` | -4096 to 16384 |
| Required | `rotate` | `BOOLEAN` | Boolean |
| Required | `angle_multiplier` | `FLOAT` | -1.0 to 1.0 |
| Output 1 | `mask` | `MASK` | Mask |

<a name="node-9"></a>

### PlaySoundKJ

Workflow ID `PlaySoundKJ` · Menu `KJNodes/audio`

![PlaySoundKJ · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_path` | `STRING` | Text |
| Required | `mode` | `COMBO` | Dropdown |
| Required | `volume` | `FLOAT` | 0.0 to 1.0 |
| Required | `duration` | `FLOAT` | 0.0 to 300.0 |
| Optional | `any_input` | `*` | Wildcard |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `any_output` | `*` | Wildcard |

This node can serve as a workflow output.

<a name="node-10"></a>

### Sound Reactive

Workflow ID `SoundReactive` · Menu `KJNodes/audio`

![Sound Reactive · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `sound_level` | `FLOAT` | 0.0 to 99999 |
| Required | `start_range_hz` | `INT` | 0 to 9999 |
| Required | `end_range_hz` | `INT` | 0 to 9999 |
| Required | `multiplier` | `FLOAT` | 0.01 to 99999 |
| Required | `smoothing_factor` | `FLOAT` | 0.0 to 1.0 |
| Required | `normalize` | `BOOLEAN` | Boolean |
| Output 1 | `sound_level` | `FLOAT` | Float |
| Output 2 | `sound_level_int` | `INT` | Integer |

[Node index](nodes.md) · [Next](ports-02.md)
