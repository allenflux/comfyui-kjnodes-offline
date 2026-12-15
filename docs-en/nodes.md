# KJNodes · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [KJNodes/InstanceDiffusion](#group-1) (3)
- [KJNodes/audio](#group-2) (7)
- [KJNodes/constants](#group-3) (5)
- [KJNodes/controlnet](#group-4) (1)
- [KJNodes/deprecated](#group-5) (10)
- [KJNodes/experimental](#group-6) (25)
- [KJNodes/hunyuanvideo](#group-7) (4)
- [KJNodes/image](#group-8) (62)
- [KJNodes/latents](#group-9) (6)
- [KJNodes/lora](#group-10) (3)
- [KJNodes/ltxv](#group-11) (12)
- [KJNodes/masking](#group-12) (23)
- [KJNodes/masking/conditioning](#group-13) (5)
- [KJNodes/masking/generate](#group-14) (9)
- [KJNodes/memory](#group-15) (6)
- [KJNodes/minimax](#group-16) (1)
- [KJNodes/misc](#group-17) (16)
- [KJNodes/model_loaders](#group-18) (4)
- [KJNodes/noise](#group-19) (6)
- [KJNodes/samplers](#group-20) (1)
- [KJNodes/sampling](#group-21) (2)
- [KJNodes/text](#group-22) (10)
- [KJNodes/torchcompile](#group-23) (5)
- [KJNodes/vae](#group-24) (3)
- [KJNodes/wan](#group-25) (6)
- [KJNodes/weights](#group-26) (4)
- [_for_testing](#group-27) (1)
- [advanced/guidance](#group-28) (1)
- [advanced/looping](#group-29) (9)
- [advanced/model_merging](#group-30) (1)
- [conditioning/controlnet](#group-31) (1)
- [conditioning/ltxv](#group-32) (1)
- [conditioning/video_models](#group-33) (3)
- [image](#group-34) (3)
- [looping](#group-35) (2)

</details>

<a name="group-1"></a>

### KJNodes/InstanceDiffusion

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AppendInstanceDiffusionTracking](ports-01.md#node-1) | `AppendInstanceDiffusionTracking` | 2 / 2 | `TRACKING` · `STRING` |
| [CreateInstanceDiffusionTracking](ports-01.md#node-2) | `CreateInstanceDiffusionTracking` | 8 / 2 | `TRACKING` · `STRING` · `INT` |
| [DrawInstanceDiffusionTracking](ports-01.md#node-3) | `DrawInstanceDiffusionTracking` | 6 / 0 | `IMAGE` |

<a name="group-2"></a>

### KJNodes/audio

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AudioConcatenate](ports-01.md#node-4) | `AudioConcatenate` | 3 / 0 | `AUDIO` |
| [ImageTransformByNormalizedAmplitude](ports-01.md#node-5) | `ImageTransformByNormalizedAmplitude` | 6 / 0 | `IMAGE` |
| [NormalizedAmplitudeToFloatList](ports-01.md#node-6) | `NormalizedAmplitudeToFloatList` | 1 / 0 | `FLOAT` |
| [NormalizedAmplitudeToMask](ports-01.md#node-7) | `NormalizedAmplitudeToMask` | 9 / 0 | `MASK` |
| [OffsetMaskByNormalizedAmplitude](ports-01.md#node-8) | `OffsetMaskByNormalizedAmplitude` | 6 / 0 | `MASK` |
| [PlaySoundKJ](ports-01.md#node-9) | `PlaySoundKJ` | 4 / 2 | `*` |
| [Sound Reactive](ports-01.md#node-10) | `SoundReactive` | 6 / 0 | `FLOAT` · `INT` |

<a name="group-3"></a>

### KJNodes/constants

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BOOL Constant](ports-02.md#node-11) | `BOOLConstant` | 1 / 0 | `BOOLEAN` |
| [Float Constant](ports-02.md#node-12) | `FloatConstant` | 1 / 0 | `FLOAT` |
| [INT Constant](ports-02.md#node-13) | `INTConstant` | 1 / 0 | `INT` |
| [String Constant](ports-02.md#node-14) | `StringConstant` | 1 / 0 | `STRING` |
| [String Constant Multiline](ports-02.md#node-15) | `StringConstantMultiline` | 2 / 0 | `STRING` |

<a name="group-4"></a>

### KJNodes/controlnet

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Custom ControlNet Weights Flux From List](ports-02.md#node-16) | `CustomControlNetWeightsFluxFromList` | 1 / 3 | `CONTROL_NET_WEIGHTS` · `TIMESTEP_KEYFRAME` |

<a name="group-5"></a>

### KJNodes/deprecated

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Audio Mask](ports-02.md#node-17) | `CreateAudioMask` | 6 / 0 | `IMAGE` |
| [Create Fade Mask](ports-02.md#node-18) | `CreateFadeMask` | 9 / 0 | `MASK` |
| [Patch Model Patcher Order](ports-02.md#node-19) | `PatchModelPatcherOrder` | 3 / 0 | `MODEL` |
| [TorchCompileCosmosModel](ports-02.md#node-20) | `TorchCompileCosmosModel` | 1 / 0 | `*` |
| [TorchCompileLTXModel](ports-03.md#node-21) | `TorchCompileLTXModel` | 1 / 0 | `*` |
| [TorchCompileModelFluxAdvanced](ports-03.md#node-22) | `TorchCompileModelFluxAdvanced` | 1 / 0 | `*` |
| [TorchCompileModelHyVideo](ports-03.md#node-23) | `TorchCompileModelHyVideo` | 1 / 0 | `*` |
| [TorchCompileModelQwenImage](ports-03.md#node-24) | `TorchCompileModelQwenImage` | 1 / 0 | `*` |
| [TorchCompileModelWanVideo](ports-03.md#node-25) | `TorchCompileModelWanVideo` | 1 / 0 | `*` |
| [WanVideo Tea Cache (native)](ports-03.md#node-26) | `WanVideoTeaCacheKJ` | 6 / 0 | `MODEL` |

<a name="group-6"></a>

### KJNodes/experimental

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CFG Zero Star/Init](ports-03.md#node-27) | `CFGZeroStarAndInit` | 3 / 0 | `MODEL` |
| [CheckpointPerturbWeights](ports-03.md#node-28) | `CheckpointPerturbWeights` | 5 / 0 | `MODEL` |
| [Fast Preview](ports-03.md#node-29) | `FastPreview` | 3 / 0 | Output node |
| [Fast Preview Batch](ports-03.md#node-30) | `FastPreviewBatch` | 4 / 0 | Output node |
| [Flux Block Lora Select](ports-04.md#node-31) | `FluxBlockLoraSelect` | 57 / 0 | `SELECTEDDITBLOCKS` |
| [GLIGENTextBoxApplyBatchCoords](ports-04.md#node-32) | `GLIGENTextBoxApplyBatchCoords` | 8 / 1 | `CONDITIONING` · `IMAGE` |
| [Ideogram4 Optimizations KJ](ports-04.md#node-33) | `Ideogram4OptimizationsKJ` | 5 / 0 | `MODEL` |
| [Interpolate Coords](ports-04.md#node-34) | `InterpolateCoords` | 2 / 0 | `STRING` |
| [Krea2 Prompt Weight](ports-04.md#node-35) | `Krea2PromptWeight` | 4 / 0 | `MODEL` · `CONDITIONING` |
| [Latent Inpaint TTM](ports-04.md#node-36) | `LatentInpaintTTM` | 2 / 1 | `MODEL` |
| [MiniMax H3 Chunk FeedForward](ports-04.md#node-37) | `MiniMaxChunkFeedForward` | 3 / 0 | `MODEL` |
| [MiniMax H3 Low VRAM Attention](ports-04.md#node-38) | `MiniMaxLowVRAMAttention` | 2 / 0 | `MODEL` |
| [Model Patch Torch Settings](ports-04.md#node-39) | `ModelPatchTorchSettings` | 2 / 0 | `MODEL` |
| [NABLA Attention KJ](ports-04.md#node-40) | `NABLA_AttentionKJ` | 7 / 0 | `MODEL` |
| [Patch Flash Attention KJ](ports-05.md#node-41) | `PatchFlashAttentionKJ` | 1 / 1 | `MODEL` |
| [Patch Sage Attention KJ](ports-05.md#node-42) | `PathchSageAttentionKJ` | 2 / 1 | `MODEL` |
| [Patch Triton VAE](ports-05.md#node-43) | `PatchTritonVAE` | 5 / 0 | `VAE` |
| [PiD Color Bias Correction](ports-05.md#node-44) | `PiDColorBiasCorrection` | 3 / 0 | `MODEL` |
| [Plot Coordinates](ports-05.md#node-45) | `PlotCoordinates` | 6 / 1 | `IMAGE` · `INT` |
| [Points Editor](ports-05.md#node-46) | `PointsEditor` | 9 / 1 | `STRING` · `BBOX` · `MASK` … |
| [Scheduled CFG Guidance](ports-05.md#node-47) | `ScheduledCFGGuidance` | 6 / 0 | `GUIDER` |
| [Stable Zero123 Batch Schedule](ports-05.md#node-48) | `StableZero123_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Style Model Apply Advanced](ports-05.md#node-49) | `StyleModelApplyAdvanced` | 4 / 0 | `CONDITIONING` |
| [SV3D Batch Schedule](ports-05.md#node-50) | `SV3D_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Webcam Capture CV2](ports-06.md#node-51) | `WebcamCaptureCV2` | 6 / 0 | `IMAGE` |

<a name="group-7"></a>

### KJNodes/hunyuanvideo

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply RifleXRoPE HunuyanVideo](ports-06.md#node-52) | `ApplyRifleXRoPE_HunuyanVideo` | 3 / 0 | `MODEL` |
| [Hunyuan Video Block Lora Select](ports-06.md#node-53) | `HunyuanVideoBlockLoraSelect` | 60 / 0 | `SELECTEDDITBLOCKS` |
| [HunyuanVideo Encode Keyframes To Cond](ports-06.md#node-54) | `HunyuanVideoEncodeKeyframesToCond` | 10 / 1 | `MODEL` · `CONDITIONING` · `LATENT` |
| [Leapfusion Hunyuan I2V Patcher](ports-06.md#node-55) | `LeapfusionHunyuanI2VPatcher` | 6 / 0 | `MODEL` |

<a name="group-8"></a>

### KJNodes/image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [BBOX to Bounding Box KJ](ports-06.md#node-56) | `BBOXToBoundingBoxKJ` | 3 / 0 | `BOUNDING_BOX` |
| [Color Match](ports-06.md#node-57) | `ColorMatch` | 3 / 2 | `IMAGE` |
| [ColorMatchV2](ports-06.md#node-58) | `ColorMatchV2` | 5 / 0 | `IMAGE` |
| [Create Gradient From Coords](ports-06.md#node-59) | `CreateGradientFromCoords` | 6 / 0 | `IMAGE` |
| [Create Shape Image On Path](ports-06.md#node-60) | `CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |
| [Cross Fade Images](ports-07.md#node-61) | `CrossFadeImages` | 7 / 0 | `IMAGE` |
| [Cross Fade Images Multi](ports-07.md#node-62) | `CrossFadeImagesMulti` | 4 / 1 | `IMAGE` |
| [Cut And Drag On Path](ports-07.md#node-63) | `CutAndDragOnPath` | 6 / 1 | `IMAGE` · `MASK` |
| [Decode and Save Video](ports-07.md#node-64) | `DecodeAndSaveVideo` | 7 / 2 | Output node |
| [Encode Video Components](ports-07.md#node-65) | `EncodeVideoComponents` | 7 / 0 | `LATENT` · `AUDIO` · `FLOAT` … |
| [Get Image or Mask Range From Batch](ports-07.md#node-66) | `GetImageRangeFromBatch` | 2 / 2 | `IMAGE` · `MASK` |
| [Get Image Size &amp; Count](ports-07.md#node-67) | `GetImageSizeAndCount` | 1 / 0 | `IMAGE` · `INT` |
| [Get Images From Batch Indexed](ports-07.md#node-68) | `GetImagesFromBatchIndexed` | 2 / 0 | `IMAGE` |
| [Get Latent Size &amp; Count](ports-07.md#node-69) | `GetLatentSizeAndCount` | 1 / 0 | `LATENT` · `INT` |
| [Gradient To Float](ports-07.md#node-70) | `GradientToFloat` | 2 / 0 | `FLOAT` |
| [HDR Preview KJ](ports-08.md#node-71) | `HDRPreviewKJ` | 3 / 2 | `IMAGE` |
| [Image Add Multi](ports-08.md#node-72) | `ImageAddMulti` | 5 / 0 | `IMAGE` |
| [Image Batch Extend With Overlap](ports-08.md#node-73) | `ImageBatchExtendWithOverlap` | 4 / 1 | `IMAGE` |
| [Image Batch Filter](ports-08.md#node-74) | `ImageBatchFilter` | 3 / 1 | `IMAGE` · `STRING` |
| [Image Batch Join With Transition](ports-08.md#node-75) | `ImageBatchJoinWithTransition` | 9 / 0 | `IMAGE` |
| [Image Batch Multi](ports-08.md#node-76) | `ImageBatchMulti` | 2 / 1 | `IMAGE` |
| [Image Concatenate From Batch](ports-08.md#node-77) | `ImageConcatFromBatch` | 4 / 0 | `IMAGE` |
| [Image Concatenate Multi](ports-08.md#node-78) | `ImageConcatMulti` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Image Crop By Mask](ports-08.md#node-79) | `ImageCropByMask` | 2 / 0 | `IMAGE` |
| [Image Crop By Mask And Resize](ports-08.md#node-80) | `ImageCropByMaskAndResize` | 6 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [Image Crop By Mask Batch](ports-09.md#node-81) | `ImageCropByMaskBatch` | 7 / 0 | `IMAGE` · `MASK` |
| [Image Grab PIL](ports-09.md#node-82) | `ImageGrabPIL` | 6 / 0 | `IMAGE` |
| [Image Grid Composite 2x2](ports-09.md#node-83) | `ImageGridComposite2x2` | 4 / 0 | `IMAGE` |
| [Image Grid Composite 3x3](ports-09.md#node-84) | `ImageGridComposite3x3` | 9 / 0 | `IMAGE` |
| [Image Grid To Batch](ports-09.md#node-85) | `ImageGridtoBatch` | 3 / 0 | `IMAGE` |
| [Image Noise Augmentation](ports-09.md#node-86) | `ImageNoiseAugmentation` | 3 / 0 | `IMAGE` |
| [Image Normalize -1 to 1](ports-09.md#node-87) | `ImageNormalize_Neg1_To_1` | 1 / 0 | `IMAGE` |
| [Image Sharpen KJ](ports-09.md#node-88) | `ImageSharpenKJ` | 2 / 0 | `COMFY_MATCHTYPE_V3` |
| [Image Tensor List](ports-09.md#node-89) | `ImageTensorList` | 2 / 0 | `IMAGE` |
| [Image Transform KJ](ports-09.md#node-90) | `ImageTransformKJ` | 9 / 1 | `COMFY_MATCHTYPE_V3` · `MASK` · `BBOX` … |
| [Image Uncrop By Mask](ports-10.md#node-91) | `ImageUncropByMask` | 4 / 0 | `IMAGE` |
| [Image Upscale With Model Batched](ports-10.md#node-92) | `ImageUpscaleWithModelBatched` | 3 / 3 | `IMAGE` |
| [ImageBatchRepeatInterleaving](ports-10.md#node-93) | `ImageBatchRepeatInterleaving` | 2 / 1 | `IMAGE` · `MASK` |
| [ImageConcanate](ports-10.md#node-94) | `ImageConcanate` | 4 / 0 | `COMFY_MATCHTYPE_V3` |
| [ImagePad KJ](ports-10.md#node-95) | `ImagePadKJ` | 8 / 3 | `IMAGE` · `MASK` |
| [ImagePass](ports-10.md#node-96) | `ImagePass` | 0 / 1 | `IMAGE` |
| [Insert Image Batch By Indexes](ports-10.md#node-97) | `InsertImageBatchByIndexes` | 3 / 0 | `IMAGE` |
| [Insert Images To Batch Indexed](ports-10.md#node-98) | `InsertImagesToBatchIndexed` | 3 / 1 | `IMAGE` |
| [Load &amp; Resize Image](ports-10.md#node-99) | `LoadAndResizeImage` | 9 / 0 | `IMAGE` · `MASK` · `INT` … |
| [Load Images From Folder (KJ)](ports-10.md#node-100) | `LoadImagesFromFolderKJ` | 4 / 3 | `IMAGE` · `MASK` · `INT` … |
| [Merge Image Channels](ports-11.md#node-101) | `MergeImageChannels` | 3 / 1 | `IMAGE` |
| [Pad Image Batch Interleaved](ports-11.md#node-102) | `PadImageBatchInterleaved` | 4 / 0 | `IMAGE` · `MASK` |
| [Preview Animation](ports-11.md#node-103) | `PreviewAnimation` | 1 / 2 | Output node |
| [Random Image From Batch](ports-11.md#node-104) | `RandomImageFromBatch` | 8 / 0 | `COMFY_MATCHTYPE_V3` |
| [Remap Image Range](ports-11.md#node-105) | `RemapImageRange` | 4 / 0 | `IMAGE` |
| [Replace Images In Batch](ports-11.md#node-106) | `ReplaceImagesInBatch` | 1 / 4 | `IMAGE` · `MASK` |
| [Resize Image (deprecated)](ports-11.md#node-107) | `ImageResizeKJ` | 6 / 2 | `IMAGE` · `INT` |
| [Resize Image v2](ports-11.md#node-108) | `ImageResizeKJv2` | 8 / 2 | `IMAGE` · `INT` · `MASK` |
| [Reverse Image Batch](ports-11.md#node-109) | `ReverseImageBatch` | 1 / 0 | `IMAGE` |
| [Save Image KJ](ports-11.md#node-110) | `SaveImageKJ` | 3 / 2 | `STRING` |
| [Save Image With Alpha](ports-12.md#node-111) | `SaveImageWithAlpha` | 3 / 0 | Output node |
| [Screencap mss](ports-12.md#node-112) | `Screencap_mss` | 6 / 0 | `IMAGE` |
| [Screencap Stream](ports-12.md#node-113) | `ScreencapStream` | 3 / 0 | `IMAGE` |
| [Shuffle Image Batch](ports-12.md#node-114) | `ShuffleImageBatch` | 2 / 0 | `IMAGE` |
| [Split Image Channels (KJ)](ports-12.md#node-115) | `KJSplitImageChannels` | 1 / 0 | `IMAGE` · `MASK` |
| [Transition Images In Batch](ports-12.md#node-116) | `TransitionImagesInBatch` | 7 / 0 | `IMAGE` |
| [Transition Images Multi](ports-12.md#node-117) | `TransitionImagesMulti` | 8 / 1 | `IMAGE` |

<a name="group-9"></a>

### KJNodes/latents

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Empty Latent Image Custom Presets](ports-12.md#node-118) | `EmptyLatentImageCustomPresets` | 3 / 0 | `LATENT` · `INT` |
| [Empty Latent Image Presets](ports-12.md#node-119) | `EmptyLatentImagePresets` | 3 / 0 | `LATENT` · `INT` |
| [Get Latent Range From Batch](ports-12.md#node-120) | `GetLatentRangeFromBatch` | 3 / 0 | `LATENT` |
| [Get Latents From Batch Indexed](ports-13.md#node-121) | `GetLatentsFromBatchIndexed` | 3 / 0 | `LATENT` |
| [Insert Latent To Index](ports-13.md#node-122) | `InsertLatentToIndexed` | 3 / 0 | `LATENT` |
| [PreviewLatentNoiseMask](ports-13.md#node-123) | `PreviewLatentNoiseMask` | 1 / 0 | `MASK` |

<a name="group-10"></a>

### KJNodes/lora

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [DiT Block Lora Loader](ports-13.md#node-124) | `DiTBlockLoraLoader` | 2 / 3 | `MODEL` · `STRING` |
| [LoraExtractKJ](ports-13.md#node-125) | `LoraExtractKJ` | 11 / 0 | Output node |
| [LoraReduceRank](ports-13.md#node-126) | `LoraReduceRankKJ` | 6 / 0 | Output node |

<a name="group-11"></a>

### KJNodes/ltxv

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LTX2 Attention Tuner Patch](ports-13.md#node-127) | `LTX2AttentionTunerPatch` | 7 / 0 | `MODEL` |
| [LTX2 Audio Latent Normalizing Sampling](ports-13.md#node-128) | `LTX2AudioLatentNormalizingSampling` | 2 / 0 | `MODEL` |
| [LTX2 Block Lora Select](ports-13.md#node-129) | `LTX2BlockLoraSelect` | 48 / 0 | `SELECTEDDITBLOCKS` |
| [LTX2 LoRA Loader Advanced](ports-13.md#node-130) | `LTX2LoraLoaderAdvanced` | 8 / 2 | `MODEL` · `STRING` |
| [LTX2 Mem Eff Sage Attention Patch](ports-14.md#node-131) | `LTX2MemoryEfficientSageAttentionPatch` | 2 / 0 | `MODEL` |
| [LTX2 NAG](ports-14.md#node-132) | `LTX2_NAG` | 4 / 3 | `MODEL` |
| [LTX2 Sampling Preview Override](ports-14.md#node-133) | `LTX2SamplingPreviewOverride` | 2 / 2 | `MODEL` |
| [LTXV Chunk FeedForward](ports-14.md#node-134) | `LTXVChunkFeedForward` | 3 / 0 | `MODEL` |
| [LTXV Enhance A Video KJ](ports-14.md#node-135) | `LTXVEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [LTXVAddGuideMulti](ports-14.md#node-136) | `LTXVAddGuideMulti` | 5 / 0 | `CONDITIONING` · `LATENT` |
| [LTXVAudioVideoMask](ports-14.md#node-137) | `LTXVAudioVideoMask` | 6 / 3 | `LATENT` |
| [LTXVImgToVideoInplaceKJ](ports-14.md#node-138) | `LTXVImgToVideoInplaceKJ` | 3 / 0 | `LATENT` |

<a name="group-12"></a>

### KJNodes/masking

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [(Down)load CLIPSeg](ports-14.md#node-139) | `DownloadAndLoadCLIPSeg` | 1 / 0 | `CLIPSEGMODEL` |
| [Batch CLIPSeg](ports-14.md#node-140) | `BatchCLIPSeg` | 6 / 5 | `MASK` · `IMAGE` |
| [Batch Crop From Mask](ports-15.md#node-141) | `BatchCropFromMask` | 4 / 0 | `IMAGE` · `BBOX` · `INT` |
| [Batch Crop From Mask Advanced](ports-15.md#node-142) | `BatchCropFromMaskAdvanced` | 4 / 0 | `IMAGE` · `MASK` · `BBOX` … |
| [Batch Uncrop](ports-15.md#node-143) | `BatchUncrop` | 9 / 0 | `IMAGE` |
| [Batch Uncrop Advanced](ports-15.md#node-144) | `BatchUncropAdvanced` | 9 / 1 | `IMAGE` |
| [Bbox To Int](ports-15.md#node-145) | `BboxToInt` | 2 / 0 | `INT` |
| [Bbox Visualize](ports-15.md#node-146) | `BboxVisualize` | 4 / 0 | `IMAGE` |
| [Blockify Mask](ports-15.md#node-147) | `BlockifyMask` | 2 / 1 | `MASK` |
| [Color To Mask](ports-15.md#node-148) | `ColorToMask` | 7 / 0 | `MASK` |
| [Consolidate Masks](ports-15.md#node-149) | `ConsolidateMasksKJ` | 4 / 0 | `MASK` |
| [Draw Mask On Image](ports-15.md#node-150) | `DrawMaskOnImage` | 3 / 1 | `IMAGE` |
| [FilterZeroMasksAndCorrespondingImages](ports-16.md#node-151) | `FilterZeroMasksAndCorrespondingImages` | 1 / 1 | `MASK` · `IMAGE` · `INDEXES` |
| [Get Mask Size &amp; Count](ports-16.md#node-152) | `GetMaskSizeAndCount` | 1 / 0 | `MASK` · `INT` |
| [Grow Mask With Blur](ports-16.md#node-153) | `GrowMaskWithBlur` | 8 / 1 | `MASK` |
| [ImageAndMaskPreview](ports-16.md#node-154) | `ImageAndMaskPreview` | 3 / 2 | `IMAGE` |
| [Mask Batch Multi](ports-16.md#node-155) | `MaskBatchMulti` | 3 / 0 | `MASK` |
| [Offset Mask](ports-16.md#node-156) | `OffsetMask` | 8 / 0 | `MASK` |
| [Remap Mask Range](ports-16.md#node-157) | `RemapMaskRange` | 3 / 0 | `MASK` |
| [Resize Mask](ports-16.md#node-158) | `ResizeMask` | 6 / 0 | `MASK` · `INT` |
| [Round Mask](ports-16.md#node-159) | `RoundMask` | 1 / 0 | `MASK` |
| [Separate Masks](ports-16.md#node-160) | `SeparateMasks` | 5 / 0 | `MASK` |
| [Split Bboxes](ports-17.md#node-161) | `SplitBboxes` | 2 / 0 | `BBOX` |

<a name="group-13"></a>

### KJNodes/masking/conditioning

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Conditioning Multi Combine](ports-17.md#node-162) | `ConditioningMultiCombine` | 4 / 0 | `CONDITIONING` · `INT` |
| [ConditioningSetMaskAndCombine](ports-17.md#node-163) | `ConditioningSetMaskAndCombine` | 9 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine3](ports-17.md#node-164) | `ConditioningSetMaskAndCombine3` | 13 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine4](ports-17.md#node-165) | `ConditioningSetMaskAndCombine4` | 17 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine5](ports-17.md#node-166) | `ConditioningSetMaskAndCombine5` | 21 / 0 | `CONDITIONING` |

<a name="group-14"></a>

### KJNodes/masking/generate

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Create Fade Mask Advanced](ports-17.md#node-167) | `CreateFadeMaskAdvanced` | 6 / 0 | `MASK` |
| [Create Fluid Mask](ports-17.md#node-168) | `CreateFluidMask` | 9 / 0 | `IMAGE` · `MASK` |
| [Create Gradient Mask](ports-17.md#node-169) | `CreateGradientMask` | 4 / 0 | `MASK` |
| [Create Magic Mask](ports-17.md#node-170) | `CreateMagicMask` | 7 / 0 | `MASK` |
| [Create Shape Mask](ports-18.md#node-171) | `CreateShapeMask` | 9 / 0 | `MASK` |
| [Create Shape Mask On Path](ports-18.md#node-172) | `CreateShapeMaskOnPath` | 6 / 1 | `MASK` |
| [Create Text On Path](ports-18.md#node-173) | `CreateTextOnPath` | 8 / 1 | `IMAGE` · `MASK` |
| [Create Voronoi Mask](ports-18.md#node-174) | `CreateVoronoiMask` | 6 / 0 | `MASK` |
| [Float To Mask](ports-18.md#node-175) | `FloatToMask` | 3 / 0 | `MASK` |

<a name="group-15"></a>

### KJNodes/memory

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [End Recording CUDAMemory History](ports-18.md#node-176) | `EndRecordCUDAMemoryHistory` | 2 / 0 | `*` · `STRING` |
| [Model Memory Usage Factor Override](ports-18.md#node-177) | `ModelMemoryUsageFactorOverride` | 2 / 0 | `MODEL` |
| [Model Memory Use Report Patch](ports-18.md#node-178) | `ModelMemoryUseReportPatch` | 1 / 0 | `MODEL` |
| [Start Recording CUDAMemory History](ports-18.md#node-179) | `StartRecordCUDAMemoryHistory` | 5 / 0 | `*` |
| [Visualize CUDAMemory History](ports-18.md#node-180) | `VisualizeCUDAMemoryHistory` | 1 / 0 | `STRING` |
| [VRAM Debug](ports-19.md#node-181) | `VRAM_Debug` | 3 / 3 | `*` · `IMAGE` · `MODEL` … |

<a name="group-16"></a>

### KJNodes/minimax

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [MiniMax H3 Mem Eff Sage Attention Patch](ports-19.md#node-182) | `MiniMaxH3MemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |

<a name="group-17"></a>

### KJNodes/misc

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Camera Pose Visualizer](ports-19.md#node-183) | `CameraPoseVisualizer` | 7 / 1 | `IMAGE` |
| [CondPassThrough](ports-19.md#node-184) | `CondPassThrough` | 0 / 2 | `CONDITIONING` |
| [Context Windows Visualizer (KJ)](ports-19.md#node-185) | `ContextWindowsVisualizerKJ` | 13 / 1 | `MODEL` |
| [Dummy Out](ports-19.md#node-186) | `DummyOut` | 1 / 0 | `*` |
| [Lazy Switch KJ](ports-19.md#node-187) | `LazySwitchKJ` | 3 / 0 | `*` |
| [Load Videos From Folder](ports-19.md#node-188) | `LoadVideosFromFolder` | 10 / 0 | `IMAGE` |
| [MiniMax H3 Token Counter](ports-19.md#node-189) | `MiniMaxH3TokenCounter` | 2 / 0 | `LATENT` · `CONDITIONING` · `INT` … |
| [ModelPass](ports-19.md#node-190) | `ModelPassThrough` | 0 / 1 | `MODEL` |
| [Preview Image Or Mask](ports-20.md#node-191) | `PreviewImageOrMask` | 1 / 0 | Output node |
| [Save String KJ](ports-20.md#node-192) | `SaveStringKJ` | 3 / 1 | `STRING` |
| [Scale Batch Prompt Schedule](ports-20.md#node-193) | `ScaleBatchPromptSchedule` | 3 / 0 | `STRING` |
| [SimpleCalculatorKJ](ports-20.md#node-194) | `SimpleCalculatorKJ` | 2 / 0 | `FLOAT` · `INT` · `BOOLEAN` |
| [Sleep](ports-20.md#node-195) | `Sleep` | 3 / 0 | `*` |
| [String to Float List](ports-20.md#node-196) | `StringToFloatList` | 1 / 0 | `FLOAT` |
| [Timer Node KJ](ports-20.md#node-197) | `TimerNodeKJ` | 3 / 1 | `*` · `TIMER` · `INT` |
| [VisualizeSigmasKJ](ports-20.md#node-198) | `VisualizeSigmasKJ` | 3 / 0 | `SIGMAS` · `IMAGE` |

<a name="group-18"></a>

### KJNodes/model_loaders

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [CheckpointLoaderKJ](ports-20.md#node-199) | `CheckpointLoaderKJ` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Diffusion Model Loader KJ](ports-20.md#node-200) | `DiffusionModelLoaderKJ` | 6 / 1 | `MODEL` |
| [Diffusion Model Selector](ports-21.md#node-201) | `DiffusionModelSelector` | 1 / 0 | `STRING` |
| [GGUFLoaderKJ](ports-21.md#node-202) | `GGUFLoaderKJ` | 7 / 0 | `MODEL` |

<a name="group-19"></a>

### KJNodes/noise

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Custom Sigmas](ports-21.md#node-203) | `CustomSigmas` | 2 / 0 | `SIGMAS` |
| [Flip Sigmas Adjusted](ports-21.md#node-204) | `FlipSigmasAdjusted` | 4 / 0 | `SIGMAS` · `STRING` |
| [Float To Sigmas](ports-21.md#node-205) | `FloatToSigmas` | 1 / 0 | `SIGMAS` |
| [Generate Noise](ports-21.md#node-206) | `GenerateNoise` | 7 / 4 | `LATENT` |
| [Inject Noise To Latent](ports-21.md#node-207) | `InjectNoiseToLatent` | 5 / 3 | `LATENT` |
| [Sigmas To Float](ports-21.md#node-208) | `SigmasToFloat` | 1 / 0 | `FLOAT` |

<a name="group-20"></a>

### KJNodes/samplers

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [SamplerSelfRefineVideo](ports-21.md#node-209) | `SamplerSelfRefineVideo` | 5 / 1 | `SAMPLER` |

<a name="group-21"></a>

### KJNodes/sampling

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Get Preview Override Frames](ports-21.md#node-210) | `GetPreviewOverrideFramesKJ` | 2 / 0 | `IMAGE` |
| [Model Preview Override](ports-22.md#node-211) | `ModelPreviewOverrideKJ` | 6 / 3 | `MODEL` |

<a name="group-22"></a>

### KJNodes/text

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Add Label](ports-22.md#node-212) | `AddLabel` | 10 / 1 | `IMAGE` |
| [Append Strings To List](ports-22.md#node-213) | `AppendStringsToList` | 2 / 0 | `STRING` |
| [Create Text Mask](ports-22.md#node-214) | `CreateTextMask` | 12 / 0 | `IMAGE` · `MASK` |
| [Ideogram 4 Prompt Builder KJ](ports-22.md#node-215) | `Ideogram4PromptBuilderKJ` | 15 / 3 | `STRING` · `IMAGE` · `BOUNDING_BOX` … |
| [ImageBatchTestPattern](ports-22.md#node-216) | `ImageBatchTestPattern` | 8 / 0 | `IMAGE` |
| [Join String Multi](ports-22.md#node-217) | `JoinStringMulti` | 4 / 1 | `STRING` |
| [Join Strings](ports-22.md#node-218) | `JoinStrings` | 1 / 2 | `STRING` |
| [Something To String](ports-22.md#node-219) | `SomethingToString` | 1 / 2 | `STRING` |
| [Superprompt](ports-22.md#node-220) | `Superprompt` | 3 / 0 | `STRING` |
| [Widget To String](ports-23.md#node-221) | `WidgetToString` | 3 / 3 | `STRING` |

<a name="group-23"></a>

### KJNodes/torchcompile

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [TorchCompileControlNet](ports-23.md#node-222) | `TorchCompileControlNet` | 4 / 0 | `CONTROL_NET` |
| [TorchCompileModelAdvanced](ports-23.md#node-223) | `TorchCompileModelAdvanced` | 8 / 1 | `MODEL` |
| [TorchCompileModelFluxAdvancedV2](ports-23.md#node-224) | `TorchCompileModelFluxAdvancedV2` | 7 / 2 | `MODEL` |
| [TorchCompileModelWanVideoV2](ports-23.md#node-225) | `TorchCompileModelWanVideoV2` | 7 / 1 | `MODEL` |
| [TorchCompileVAE](ports-23.md#node-226) | `TorchCompileVAE` | 6 / 0 | `VAE` |

<a name="group-24"></a>

### KJNodes/vae

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [VAE Decode Loop KJ](ports-23.md#node-227) | `VAEDecodeLoopKJ` | 3 / 0 | `IMAGE` |
| [VAELoader KJ](ports-23.md#node-228) | `VAELoaderKJ` | 3 / 0 | `VAE` |
| [VAEMergeKJ](ports-23.md#node-229) | `VAEMergeKJ` | 3 / 0 | `VAE` |

<a name="group-25"></a>

### KJNodes/wan

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Apply RifleXRoPE WanVideo](ports-23.md#node-230) | `ApplyRifleXRoPE_WanVideo` | 3 / 0 | `MODEL` |
| [Wan Chunk FeedForward](ports-24.md#node-231) | `WanChunkFeedForward` | 3 / 0 | `MODEL` |
| [Wan21 Block Lora Select](ports-24.md#node-232) | `Wan21BlockLoraSelect` | 40 / 0 | `SELECTEDDITBLOCKS` |
| [WanVideo Enhance A Video (native)](ports-24.md#node-233) | `WanVideoEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [WanVideo Mem Eff Sage Attention Patch](ports-24.md#node-234) | `WanVideoMemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [WanVideoNAG](ports-24.md#node-235) | `WanVideoNAG` | 5 / 2 | `MODEL` |

<a name="group-26"></a>

### KJNodes/weights

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Mask Or Image To Weight](ports-24.md#node-236) | `MaskOrImageToWeight` | 1 / 2 | `FLOAT` · `STRING` |
| [Spline Editor](ports-24.md#node-237) | `SplineEditor` | 10 / 3 | `MASK` · `STRING` · `FLOAT` … |
| [Weight Schedule Convert](ports-24.md#node-238) | `WeightScheduleConvert` | 4 / 5 | `FLOAT` · `STRING` · `INT` |
| [Weight Schedule Extend](ports-24.md#node-239) | `WeightScheduleExtend` | 3 / 0 | `FLOAT` |

<a name="group-27"></a>

### _for_testing

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Differential Diffusion Advanced](ports-24.md#node-240) | `DifferentialDiffusionAdvanced` | 4 / 0 | `MODEL` · `LATENT` |

<a name="group-28"></a>

### advanced/guidance

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Skip Layer Guidance WanVideo](ports-25.md#node-241) | `SkipLayerGuidanceWanVideo` | 4 / 0 | `MODEL` |

<a name="group-29"></a>

### advanced/looping

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Accumulate](ports-25.md#node-242) | `_AccumulateNode` | 1 / 1 | `ACCUMULATION` |
| [Accumulation to Batch](ports-25.md#node-243) | `_AccumulationToImageBatch` | 3 / 0 | `*` |
| [Batch Ops](ports-25.md#node-244) | `_BatchOps` | 3 / 1 | `*` |
| [Close Tensor Loop](ports-25.md#node-245) | `TensorLoopClose` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Conditional Select](ports-25.md#node-246) | `_ConditionalSelect` | 3 / 0 | `*` |
| [Image Accum State Pack](ports-25.md#node-247) | `_ImageAccumStatePack` | 7 / 1 | `*` · `BOOLEAN` |
| [Image Accum State Unpack](ports-25.md#node-248) | `_ImageAccumStateUnpack` | 1 / 0 | `INT` · `ACCUMULATION` · `*` |
| [Int Operations](ports-25.md#node-249) | `_IntOperations` | 3 / 0 | `INT` · `BOOLEAN` |
| [Open Tensor Loop](ports-25.md#node-250) | `TensorLoopOpen` | 1 / 1 | `FLOW_CONTROL` · `COMFY_MATCHTYPE_V3` · `INT` |

<a name="group-30"></a>

### advanced/model_merging

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Model Save KJ](ports-26.md#node-251) | `ModelSaveKJ` | 3 / 0 | Output node |

<a name="group-31"></a>

### conditioning/controlnet

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Set Shakker Labs Union ControlNet Type](ports-26.md#node-252) | `SetShakkerLabsUnionControlNetType` | 2 / 0 | `CONTROL_NET` |

<a name="group-32"></a>

### conditioning/ltxv

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [LTXVAddGuidesFromBatch](ports-26.md#node-253) | `LTXVAddGuidesFromBatch` | 6 / 0 | `CONDITIONING` · `LATENT` |

<a name="group-33"></a>

### conditioning/video_models

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [AddNoiseToTrackPath](ports-26.md#node-254) | `AddNoiseToTrackPath` | 6 / 0 | `TRACKS` |
| [GetTrackRange](ports-26.md#node-255) | `GetTrackRange` | 3 / 0 | `TRACKS` |
| [WanImageToVideoSVIPro](ports-26.md#node-256) | `WanImageToVideoSVIPro` | 5 / 1 | `CONDITIONING` · `LATENT` |

<a name="group-34"></a>

### image

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Image Pad For Outpaint Masked](ports-26.md#node-257) | `ImagePadForOutpaintMasked` | 6 / 1 | `IMAGE` · `MASK` |
| [Image Pad For Outpaint Target Size](ports-26.md#node-258) | `ImagePadForOutpaintTargetSize` | 5 / 1 | `IMAGE` · `MASK` |
| [Image Prep For ICLora](ports-26.md#node-259) | `ImagePrepForICLora` | 4 / 3 | `IMAGE` · `MASK` |

<a name="group-35"></a>

### looping

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [While Loop Close](ports-26.md#node-260) | `_WhileLoopClose` | 2 / 5 | `*` |
| [While Loop Open](ports-27.md#node-261) | `_WhileLoopOpen` | 1 / 5 | `FLOW_CONTROL` · `*` |
