<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="KJNodes · 逐帧裁出主体并将处理结果贴回原位"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/056-kj-resize.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

面向图像批次和视频帧的处理工具集。可以根据每帧遮罩裁出主体，单独处理后按记录的位置贴回，也能把边界框画到图上检查。

## 使用示例

![输入帧序列与遮罩 → 逐帧裁出目标区域 → 批量处理裁剪结果 → 按记录位置贴回原帧](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.5.5**　·　**261** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-kjnodes-offline@1.5.5 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **AppendInstanceDiffusionTracking**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [AppendInstanceDiffusionTracking](docs-cn/ports-01.md#node-1) | `AppendInstanceDiffusionTracking` | 2 / 2 | `TRACKING` · `STRING` |
| [CreateInstanceDiffusionTracking](docs-cn/ports-01.md#node-2) | `CreateInstanceDiffusionTracking` | 8 / 2 | `TRACKING` · `STRING` · `INT` |
| [DrawInstanceDiffusionTracking](docs-cn/ports-01.md#node-3) | `DrawInstanceDiffusionTracking` | 6 / 0 | `IMAGE` |
| [AudioConcatenate](docs-cn/ports-01.md#node-4) | `AudioConcatenate` | 3 / 0 | `AUDIO` |
| [ImageTransformByNormalizedAmplitude](docs-cn/ports-01.md#node-5) | `ImageTransformByNormalizedAmplitude` | 6 / 0 | `IMAGE` |
| [NormalizedAmplitudeToFloatList](docs-cn/ports-01.md#node-6) | `NormalizedAmplitudeToFloatList` | 1 / 0 | `FLOAT` |
| [NormalizedAmplitudeToMask](docs-cn/ports-01.md#node-7) | `NormalizedAmplitudeToMask` | 9 / 0 | `MASK` |
| [OffsetMaskByNormalizedAmplitude](docs-cn/ports-01.md#node-8) | `OffsetMaskByNormalizedAmplitude` | 6 / 0 | `MASK` |
| [PlaySoundKJ](docs-cn/ports-01.md#node-9) | `PlaySoundKJ` | 4 / 2 | `*` |
| [Sound Reactive](docs-cn/ports-01.md#node-10) | `SoundReactive` | 6 / 0 | `FLOAT` · `INT` |
| [BOOL Constant](docs-cn/ports-02.md#node-11) | `BOOLConstant` | 1 / 0 | `BOOLEAN` |
| [Float Constant](docs-cn/ports-02.md#node-12) | `FloatConstant` | 1 / 0 | `FLOAT` |
| [INT Constant](docs-cn/ports-02.md#node-13) | `INTConstant` | 1 / 0 | `INT` |
| [String Constant](docs-cn/ports-02.md#node-14) | `StringConstant` | 1 / 0 | `STRING` |
| [String Constant Multiline](docs-cn/ports-02.md#node-15) | `StringConstantMultiline` | 2 / 0 | `STRING` |
| [Custom ControlNet Weights Flux From List](docs-cn/ports-02.md#node-16) | `CustomControlNetWeightsFluxFromList` | 1 / 3 | `CONTROL_NET_WEIGHTS` · `TIMESTEP_KEYFRAME` |
| [Create Audio Mask](docs-cn/ports-02.md#node-17) | `CreateAudioMask` | 6 / 0 | `IMAGE` |
| [Create Fade Mask](docs-cn/ports-02.md#node-18) | `CreateFadeMask` | 9 / 0 | `MASK` |
| [Patch Model Patcher Order](docs-cn/ports-02.md#node-19) | `PatchModelPatcherOrder` | 3 / 0 | `MODEL` |
| [TorchCompileCosmosModel](docs-cn/ports-02.md#node-20) | `TorchCompileCosmosModel` | 1 / 0 | `*` |
| [TorchCompileLTXModel](docs-cn/ports-03.md#node-21) | `TorchCompileLTXModel` | 1 / 0 | `*` |
| [TorchCompileModelFluxAdvanced](docs-cn/ports-03.md#node-22) | `TorchCompileModelFluxAdvanced` | 1 / 0 | `*` |
| [TorchCompileModelHyVideo](docs-cn/ports-03.md#node-23) | `TorchCompileModelHyVideo` | 1 / 0 | `*` |
| [TorchCompileModelQwenImage](docs-cn/ports-03.md#node-24) | `TorchCompileModelQwenImage` | 1 / 0 | `*` |
| [TorchCompileModelWanVideo](docs-cn/ports-03.md#node-25) | `TorchCompileModelWanVideo` | 1 / 0 | `*` |
| [WanVideo Tea Cache (native)](docs-cn/ports-03.md#node-26) | `WanVideoTeaCacheKJ` | 6 / 0 | `MODEL` |
| [CFG Zero Star/Init](docs-cn/ports-03.md#node-27) | `CFGZeroStarAndInit` | 3 / 0 | `MODEL` |
| [CheckpointPerturbWeights](docs-cn/ports-03.md#node-28) | `CheckpointPerturbWeights` | 5 / 0 | `MODEL` |
| [Fast Preview](docs-cn/ports-03.md#node-29) | `FastPreview` | 3 / 0 | 执行终点 |
| [Fast Preview Batch](docs-cn/ports-03.md#node-30) | `FastPreviewBatch` | 4 / 0 | 执行终点 |
| [Flux Block Lora Select](docs-cn/ports-04.md#node-31) | `FluxBlockLoraSelect` | 57 / 0 | `SELECTEDDITBLOCKS` |
| [GLIGENTextBoxApplyBatchCoords](docs-cn/ports-04.md#node-32) | `GLIGENTextBoxApplyBatchCoords` | 8 / 1 | `CONDITIONING` · `IMAGE` |
| [Ideogram4 Optimizations KJ](docs-cn/ports-04.md#node-33) | `Ideogram4OptimizationsKJ` | 5 / 0 | `MODEL` |
| [Interpolate Coords](docs-cn/ports-04.md#node-34) | `InterpolateCoords` | 2 / 0 | `STRING` |
| [Krea2 Prompt Weight](docs-cn/ports-04.md#node-35) | `Krea2PromptWeight` | 4 / 0 | `MODEL` · `CONDITIONING` |
| [Latent Inpaint TTM](docs-cn/ports-04.md#node-36) | `LatentInpaintTTM` | 2 / 1 | `MODEL` |
| [MiniMax H3 Chunk FeedForward](docs-cn/ports-04.md#node-37) | `MiniMaxChunkFeedForward` | 3 / 0 | `MODEL` |
| [MiniMax H3 Low VRAM Attention](docs-cn/ports-04.md#node-38) | `MiniMaxLowVRAMAttention` | 2 / 0 | `MODEL` |
| [Model Patch Torch Settings](docs-cn/ports-04.md#node-39) | `ModelPatchTorchSettings` | 2 / 0 | `MODEL` |
| [NABLA Attention KJ](docs-cn/ports-04.md#node-40) | `NABLA_AttentionKJ` | 7 / 0 | `MODEL` |
| [Patch Flash Attention KJ](docs-cn/ports-05.md#node-41) | `PatchFlashAttentionKJ` | 1 / 1 | `MODEL` |
| [Patch Sage Attention KJ](docs-cn/ports-05.md#node-42) | `PathchSageAttentionKJ` | 2 / 1 | `MODEL` |
| [Patch Triton VAE](docs-cn/ports-05.md#node-43) | `PatchTritonVAE` | 5 / 0 | `VAE` |
| [PiD Color Bias Correction](docs-cn/ports-05.md#node-44) | `PiDColorBiasCorrection` | 3 / 0 | `MODEL` |
| [Plot Coordinates](docs-cn/ports-05.md#node-45) | `PlotCoordinates` | 6 / 1 | `IMAGE` · `INT` |
| [Points Editor](docs-cn/ports-05.md#node-46) | `PointsEditor` | 9 / 1 | `STRING` · `BBOX` · `MASK` … |
| [Scheduled CFG Guidance](docs-cn/ports-05.md#node-47) | `ScheduledCFGGuidance` | 6 / 0 | `GUIDER` |
| [Stable Zero123 Batch Schedule](docs-cn/ports-05.md#node-48) | `StableZero123_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Style Model Apply Advanced](docs-cn/ports-05.md#node-49) | `StyleModelApplyAdvanced` | 4 / 0 | `CONDITIONING` |
| [SV3D Batch Schedule](docs-cn/ports-05.md#node-50) | `SV3D_BatchSchedule` | 9 / 0 | `CONDITIONING` · `LATENT` |
| [Webcam Capture CV2](docs-cn/ports-06.md#node-51) | `WebcamCaptureCV2` | 6 / 0 | `IMAGE` |
| [Apply RifleXRoPE HunuyanVideo](docs-cn/ports-06.md#node-52) | `ApplyRifleXRoPE_HunuyanVideo` | 3 / 0 | `MODEL` |
| [Hunyuan Video Block Lora Select](docs-cn/ports-06.md#node-53) | `HunyuanVideoBlockLoraSelect` | 60 / 0 | `SELECTEDDITBLOCKS` |
| [HunyuanVideo Encode Keyframes To Cond](docs-cn/ports-06.md#node-54) | `HunyuanVideoEncodeKeyframesToCond` | 10 / 1 | `MODEL` · `CONDITIONING` · `LATENT` |
| [Leapfusion Hunyuan I2V Patcher](docs-cn/ports-06.md#node-55) | `LeapfusionHunyuanI2VPatcher` | 6 / 0 | `MODEL` |
| [BBOX to Bounding Box KJ](docs-cn/ports-06.md#node-56) | `BBOXToBoundingBoxKJ` | 3 / 0 | `BOUNDING_BOX` |
| [Color Match](docs-cn/ports-06.md#node-57) | `ColorMatch` | 3 / 2 | `IMAGE` |
| [ColorMatchV2](docs-cn/ports-06.md#node-58) | `ColorMatchV2` | 5 / 0 | `IMAGE` |
| [Create Gradient From Coords](docs-cn/ports-06.md#node-59) | `CreateGradientFromCoords` | 6 / 0 | `IMAGE` |
| [Create Shape Image On Path](docs-cn/ports-06.md#node-60) | `CreateShapeImageOnPath` | 10 / 4 | `IMAGE` · `MASK` |
| [Cross Fade Images](docs-cn/ports-07.md#node-61) | `CrossFadeImages` | 7 / 0 | `IMAGE` |
| [Cross Fade Images Multi](docs-cn/ports-07.md#node-62) | `CrossFadeImagesMulti` | 4 / 1 | `IMAGE` |
| [Cut And Drag On Path](docs-cn/ports-07.md#node-63) | `CutAndDragOnPath` | 6 / 1 | `IMAGE` · `MASK` |
| [Decode and Save Video](docs-cn/ports-07.md#node-64) | `DecodeAndSaveVideo` | 7 / 2 | 执行终点 |
| [Encode Video Components](docs-cn/ports-07.md#node-65) | `EncodeVideoComponents` | 7 / 0 | `LATENT` · `AUDIO` · `FLOAT` … |
| [Get Image or Mask Range From Batch](docs-cn/ports-07.md#node-66) | `GetImageRangeFromBatch` | 2 / 2 | `IMAGE` · `MASK` |
| [Get Image Size &amp; Count](docs-cn/ports-07.md#node-67) | `GetImageSizeAndCount` | 1 / 0 | `IMAGE` · `INT` |
| [Get Images From Batch Indexed](docs-cn/ports-07.md#node-68) | `GetImagesFromBatchIndexed` | 2 / 0 | `IMAGE` |
| [Get Latent Size &amp; Count](docs-cn/ports-07.md#node-69) | `GetLatentSizeAndCount` | 1 / 0 | `LATENT` · `INT` |
| [Gradient To Float](docs-cn/ports-07.md#node-70) | `GradientToFloat` | 2 / 0 | `FLOAT` |
| [HDR Preview KJ](docs-cn/ports-08.md#node-71) | `HDRPreviewKJ` | 3 / 2 | `IMAGE` |
| [Image Add Multi](docs-cn/ports-08.md#node-72) | `ImageAddMulti` | 5 / 0 | `IMAGE` |
| [Image Batch Extend With Overlap](docs-cn/ports-08.md#node-73) | `ImageBatchExtendWithOverlap` | 4 / 1 | `IMAGE` |
| [Image Batch Filter](docs-cn/ports-08.md#node-74) | `ImageBatchFilter` | 3 / 1 | `IMAGE` · `STRING` |
| [Image Batch Join With Transition](docs-cn/ports-08.md#node-75) | `ImageBatchJoinWithTransition` | 9 / 0 | `IMAGE` |
| [Image Batch Multi](docs-cn/ports-08.md#node-76) | `ImageBatchMulti` | 2 / 1 | `IMAGE` |
| [Image Concatenate From Batch](docs-cn/ports-08.md#node-77) | `ImageConcatFromBatch` | 4 / 0 | `IMAGE` |
| [Image Concatenate Multi](docs-cn/ports-08.md#node-78) | `ImageConcatMulti` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Image Crop By Mask](docs-cn/ports-08.md#node-79) | `ImageCropByMask` | 2 / 0 | `IMAGE` |
| [Image Crop By Mask And Resize](docs-cn/ports-08.md#node-80) | `ImageCropByMaskAndResize` | 6 / 0 | `IMAGE` · `MASK` · `BBOX` |
| [Image Crop By Mask Batch](docs-cn/ports-09.md#node-81) | `ImageCropByMaskBatch` | 7 / 0 | `IMAGE` · `MASK` |
| [Image Grab PIL](docs-cn/ports-09.md#node-82) | `ImageGrabPIL` | 6 / 0 | `IMAGE` |
| [Image Grid Composite 2x2](docs-cn/ports-09.md#node-83) | `ImageGridComposite2x2` | 4 / 0 | `IMAGE` |
| [Image Grid Composite 3x3](docs-cn/ports-09.md#node-84) | `ImageGridComposite3x3` | 9 / 0 | `IMAGE` |
| [Image Grid To Batch](docs-cn/ports-09.md#node-85) | `ImageGridtoBatch` | 3 / 0 | `IMAGE` |
| [Image Noise Augmentation](docs-cn/ports-09.md#node-86) | `ImageNoiseAugmentation` | 3 / 0 | `IMAGE` |
| [Image Normalize -1 to 1](docs-cn/ports-09.md#node-87) | `ImageNormalize_Neg1_To_1` | 1 / 0 | `IMAGE` |
| [Image Sharpen KJ](docs-cn/ports-09.md#node-88) | `ImageSharpenKJ` | 2 / 0 | `COMFY_MATCHTYPE_V3` |
| [Image Tensor List](docs-cn/ports-09.md#node-89) | `ImageTensorList` | 2 / 0 | `IMAGE` |
| [Image Transform KJ](docs-cn/ports-09.md#node-90) | `ImageTransformKJ` | 9 / 1 | `COMFY_MATCHTYPE_V3` · `MASK` · `BBOX` … |
| [Image Uncrop By Mask](docs-cn/ports-10.md#node-91) | `ImageUncropByMask` | 4 / 0 | `IMAGE` |
| [Image Upscale With Model Batched](docs-cn/ports-10.md#node-92) | `ImageUpscaleWithModelBatched` | 3 / 3 | `IMAGE` |
| [ImageBatchRepeatInterleaving](docs-cn/ports-10.md#node-93) | `ImageBatchRepeatInterleaving` | 2 / 1 | `IMAGE` · `MASK` |
| [ImageConcanate](docs-cn/ports-10.md#node-94) | `ImageConcanate` | 4 / 0 | `COMFY_MATCHTYPE_V3` |
| [ImagePad KJ](docs-cn/ports-10.md#node-95) | `ImagePadKJ` | 8 / 3 | `IMAGE` · `MASK` |
| [ImagePass](docs-cn/ports-10.md#node-96) | `ImagePass` | 0 / 1 | `IMAGE` |
| [Insert Image Batch By Indexes](docs-cn/ports-10.md#node-97) | `InsertImageBatchByIndexes` | 3 / 0 | `IMAGE` |
| [Insert Images To Batch Indexed](docs-cn/ports-10.md#node-98) | `InsertImagesToBatchIndexed` | 3 / 1 | `IMAGE` |
| [Load &amp; Resize Image](docs-cn/ports-10.md#node-99) | `LoadAndResizeImage` | 9 / 0 | `IMAGE` · `MASK` · `INT` … |
| [Load Images From Folder (KJ)](docs-cn/ports-10.md#node-100) | `LoadImagesFromFolderKJ` | 4 / 3 | `IMAGE` · `MASK` · `INT` … |
| [Merge Image Channels](docs-cn/ports-11.md#node-101) | `MergeImageChannels` | 3 / 1 | `IMAGE` |
| [Pad Image Batch Interleaved](docs-cn/ports-11.md#node-102) | `PadImageBatchInterleaved` | 4 / 0 | `IMAGE` · `MASK` |
| [Preview Animation](docs-cn/ports-11.md#node-103) | `PreviewAnimation` | 1 / 2 | 执行终点 |
| [Random Image From Batch](docs-cn/ports-11.md#node-104) | `RandomImageFromBatch` | 8 / 0 | `COMFY_MATCHTYPE_V3` |
| [Remap Image Range](docs-cn/ports-11.md#node-105) | `RemapImageRange` | 4 / 0 | `IMAGE` |
| [Replace Images In Batch](docs-cn/ports-11.md#node-106) | `ReplaceImagesInBatch` | 1 / 4 | `IMAGE` · `MASK` |
| [Resize Image (deprecated)](docs-cn/ports-11.md#node-107) | `ImageResizeKJ` | 6 / 2 | `IMAGE` · `INT` |
| [Resize Image v2](docs-cn/ports-11.md#node-108) | `ImageResizeKJv2` | 8 / 2 | `IMAGE` · `INT` · `MASK` |
| [Reverse Image Batch](docs-cn/ports-11.md#node-109) | `ReverseImageBatch` | 1 / 0 | `IMAGE` |
| [Save Image KJ](docs-cn/ports-11.md#node-110) | `SaveImageKJ` | 3 / 2 | `STRING` |
| [Save Image With Alpha](docs-cn/ports-12.md#node-111) | `SaveImageWithAlpha` | 3 / 0 | 执行终点 |
| [Screencap mss](docs-cn/ports-12.md#node-112) | `Screencap_mss` | 6 / 0 | `IMAGE` |
| [Screencap Stream](docs-cn/ports-12.md#node-113) | `ScreencapStream` | 3 / 0 | `IMAGE` |
| [Shuffle Image Batch](docs-cn/ports-12.md#node-114) | `ShuffleImageBatch` | 2 / 0 | `IMAGE` |
| [Split Image Channels (KJ)](docs-cn/ports-12.md#node-115) | `KJSplitImageChannels` | 1 / 0 | `IMAGE` · `MASK` |
| [Transition Images In Batch](docs-cn/ports-12.md#node-116) | `TransitionImagesInBatch` | 7 / 0 | `IMAGE` |
| [Transition Images Multi](docs-cn/ports-12.md#node-117) | `TransitionImagesMulti` | 8 / 1 | `IMAGE` |
| [Empty Latent Image Custom Presets](docs-cn/ports-12.md#node-118) | `EmptyLatentImageCustomPresets` | 3 / 0 | `LATENT` · `INT` |
| [Empty Latent Image Presets](docs-cn/ports-12.md#node-119) | `EmptyLatentImagePresets` | 3 / 0 | `LATENT` · `INT` |
| [Get Latent Range From Batch](docs-cn/ports-12.md#node-120) | `GetLatentRangeFromBatch` | 3 / 0 | `LATENT` |
| [Get Latents From Batch Indexed](docs-cn/ports-13.md#node-121) | `GetLatentsFromBatchIndexed` | 3 / 0 | `LATENT` |
| [Insert Latent To Index](docs-cn/ports-13.md#node-122) | `InsertLatentToIndexed` | 3 / 0 | `LATENT` |
| [PreviewLatentNoiseMask](docs-cn/ports-13.md#node-123) | `PreviewLatentNoiseMask` | 1 / 0 | `MASK` |
| [DiT Block Lora Loader](docs-cn/ports-13.md#node-124) | `DiTBlockLoraLoader` | 2 / 3 | `MODEL` · `STRING` |
| [LoraExtractKJ](docs-cn/ports-13.md#node-125) | `LoraExtractKJ` | 11 / 0 | 执行终点 |
| [LoraReduceRank](docs-cn/ports-13.md#node-126) | `LoraReduceRankKJ` | 6 / 0 | 执行终点 |
| [LTX2 Attention Tuner Patch](docs-cn/ports-13.md#node-127) | `LTX2AttentionTunerPatch` | 7 / 0 | `MODEL` |
| [LTX2 Audio Latent Normalizing Sampling](docs-cn/ports-13.md#node-128) | `LTX2AudioLatentNormalizingSampling` | 2 / 0 | `MODEL` |
| [LTX2 Block Lora Select](docs-cn/ports-13.md#node-129) | `LTX2BlockLoraSelect` | 48 / 0 | `SELECTEDDITBLOCKS` |
| [LTX2 LoRA Loader Advanced](docs-cn/ports-13.md#node-130) | `LTX2LoraLoaderAdvanced` | 8 / 2 | `MODEL` · `STRING` |
| [LTX2 Mem Eff Sage Attention Patch](docs-cn/ports-14.md#node-131) | `LTX2MemoryEfficientSageAttentionPatch` | 2 / 0 | `MODEL` |
| [LTX2 NAG](docs-cn/ports-14.md#node-132) | `LTX2_NAG` | 4 / 3 | `MODEL` |
| [LTX2 Sampling Preview Override](docs-cn/ports-14.md#node-133) | `LTX2SamplingPreviewOverride` | 2 / 2 | `MODEL` |
| [LTXV Chunk FeedForward](docs-cn/ports-14.md#node-134) | `LTXVChunkFeedForward` | 3 / 0 | `MODEL` |
| [LTXV Enhance A Video KJ](docs-cn/ports-14.md#node-135) | `LTXVEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [LTXVAddGuideMulti](docs-cn/ports-14.md#node-136) | `LTXVAddGuideMulti` | 5 / 0 | `CONDITIONING` · `LATENT` |
| [LTXVAudioVideoMask](docs-cn/ports-14.md#node-137) | `LTXVAudioVideoMask` | 6 / 3 | `LATENT` |
| [LTXVImgToVideoInplaceKJ](docs-cn/ports-14.md#node-138) | `LTXVImgToVideoInplaceKJ` | 3 / 0 | `LATENT` |
| [(Down)load CLIPSeg](docs-cn/ports-14.md#node-139) | `DownloadAndLoadCLIPSeg` | 1 / 0 | `CLIPSEGMODEL` |
| [Batch CLIPSeg](docs-cn/ports-14.md#node-140) | `BatchCLIPSeg` | 6 / 5 | `MASK` · `IMAGE` |
| [Batch Crop From Mask](docs-cn/ports-15.md#node-141) | `BatchCropFromMask` | 4 / 0 | `IMAGE` · `BBOX` · `INT` |
| [Batch Crop From Mask Advanced](docs-cn/ports-15.md#node-142) | `BatchCropFromMaskAdvanced` | 4 / 0 | `IMAGE` · `MASK` · `BBOX` … |
| [Batch Uncrop](docs-cn/ports-15.md#node-143) | `BatchUncrop` | 9 / 0 | `IMAGE` |
| [Batch Uncrop Advanced](docs-cn/ports-15.md#node-144) | `BatchUncropAdvanced` | 9 / 1 | `IMAGE` |
| [Bbox To Int](docs-cn/ports-15.md#node-145) | `BboxToInt` | 2 / 0 | `INT` |
| [Bbox Visualize](docs-cn/ports-15.md#node-146) | `BboxVisualize` | 4 / 0 | `IMAGE` |
| [Blockify Mask](docs-cn/ports-15.md#node-147) | `BlockifyMask` | 2 / 1 | `MASK` |
| [Color To Mask](docs-cn/ports-15.md#node-148) | `ColorToMask` | 7 / 0 | `MASK` |
| [Consolidate Masks](docs-cn/ports-15.md#node-149) | `ConsolidateMasksKJ` | 4 / 0 | `MASK` |
| [Draw Mask On Image](docs-cn/ports-15.md#node-150) | `DrawMaskOnImage` | 3 / 1 | `IMAGE` |
| [FilterZeroMasksAndCorrespondingImages](docs-cn/ports-16.md#node-151) | `FilterZeroMasksAndCorrespondingImages` | 1 / 1 | `MASK` · `IMAGE` · `INDEXES` |
| [Get Mask Size &amp; Count](docs-cn/ports-16.md#node-152) | `GetMaskSizeAndCount` | 1 / 0 | `MASK` · `INT` |
| [Grow Mask With Blur](docs-cn/ports-16.md#node-153) | `GrowMaskWithBlur` | 8 / 1 | `MASK` |
| [ImageAndMaskPreview](docs-cn/ports-16.md#node-154) | `ImageAndMaskPreview` | 3 / 2 | `IMAGE` |
| [Mask Batch Multi](docs-cn/ports-16.md#node-155) | `MaskBatchMulti` | 3 / 0 | `MASK` |
| [Offset Mask](docs-cn/ports-16.md#node-156) | `OffsetMask` | 8 / 0 | `MASK` |
| [Remap Mask Range](docs-cn/ports-16.md#node-157) | `RemapMaskRange` | 3 / 0 | `MASK` |
| [Resize Mask](docs-cn/ports-16.md#node-158) | `ResizeMask` | 6 / 0 | `MASK` · `INT` |
| [Round Mask](docs-cn/ports-16.md#node-159) | `RoundMask` | 1 / 0 | `MASK` |
| [Separate Masks](docs-cn/ports-16.md#node-160) | `SeparateMasks` | 5 / 0 | `MASK` |
| [Split Bboxes](docs-cn/ports-17.md#node-161) | `SplitBboxes` | 2 / 0 | `BBOX` |
| [Conditioning Multi Combine](docs-cn/ports-17.md#node-162) | `ConditioningMultiCombine` | 4 / 0 | `CONDITIONING` · `INT` |
| [ConditioningSetMaskAndCombine](docs-cn/ports-17.md#node-163) | `ConditioningSetMaskAndCombine` | 9 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine3](docs-cn/ports-17.md#node-164) | `ConditioningSetMaskAndCombine3` | 13 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine4](docs-cn/ports-17.md#node-165) | `ConditioningSetMaskAndCombine4` | 17 / 0 | `CONDITIONING` |
| [ConditioningSetMaskAndCombine5](docs-cn/ports-17.md#node-166) | `ConditioningSetMaskAndCombine5` | 21 / 0 | `CONDITIONING` |
| [Create Fade Mask Advanced](docs-cn/ports-17.md#node-167) | `CreateFadeMaskAdvanced` | 6 / 0 | `MASK` |
| [Create Fluid Mask](docs-cn/ports-17.md#node-168) | `CreateFluidMask` | 9 / 0 | `IMAGE` · `MASK` |
| [Create Gradient Mask](docs-cn/ports-17.md#node-169) | `CreateGradientMask` | 4 / 0 | `MASK` |
| [Create Magic Mask](docs-cn/ports-17.md#node-170) | `CreateMagicMask` | 7 / 0 | `MASK` |
| [Create Shape Mask](docs-cn/ports-18.md#node-171) | `CreateShapeMask` | 9 / 0 | `MASK` |
| [Create Shape Mask On Path](docs-cn/ports-18.md#node-172) | `CreateShapeMaskOnPath` | 6 / 1 | `MASK` |
| [Create Text On Path](docs-cn/ports-18.md#node-173) | `CreateTextOnPath` | 8 / 1 | `IMAGE` · `MASK` |
| [Create Voronoi Mask](docs-cn/ports-18.md#node-174) | `CreateVoronoiMask` | 6 / 0 | `MASK` |
| [Float To Mask](docs-cn/ports-18.md#node-175) | `FloatToMask` | 3 / 0 | `MASK` |
| [End Recording CUDAMemory History](docs-cn/ports-18.md#node-176) | `EndRecordCUDAMemoryHistory` | 2 / 0 | `*` · `STRING` |
| [Model Memory Usage Factor Override](docs-cn/ports-18.md#node-177) | `ModelMemoryUsageFactorOverride` | 2 / 0 | `MODEL` |
| [Model Memory Use Report Patch](docs-cn/ports-18.md#node-178) | `ModelMemoryUseReportPatch` | 1 / 0 | `MODEL` |
| [Start Recording CUDAMemory History](docs-cn/ports-18.md#node-179) | `StartRecordCUDAMemoryHistory` | 5 / 0 | `*` |
| [Visualize CUDAMemory History](docs-cn/ports-18.md#node-180) | `VisualizeCUDAMemoryHistory` | 1 / 0 | `STRING` |
| [VRAM Debug](docs-cn/ports-19.md#node-181) | `VRAM_Debug` | 3 / 3 | `*` · `IMAGE` · `MODEL` … |
| [MiniMax H3 Mem Eff Sage Attention Patch](docs-cn/ports-19.md#node-182) | `MiniMaxH3MemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [Camera Pose Visualizer](docs-cn/ports-19.md#node-183) | `CameraPoseVisualizer` | 7 / 1 | `IMAGE` |
| [CondPassThrough](docs-cn/ports-19.md#node-184) | `CondPassThrough` | 0 / 2 | `CONDITIONING` |
| [Context Windows Visualizer (KJ)](docs-cn/ports-19.md#node-185) | `ContextWindowsVisualizerKJ` | 13 / 1 | `MODEL` |
| [Dummy Out](docs-cn/ports-19.md#node-186) | `DummyOut` | 1 / 0 | `*` |
| [Lazy Switch KJ](docs-cn/ports-19.md#node-187) | `LazySwitchKJ` | 3 / 0 | `*` |
| [Load Videos From Folder](docs-cn/ports-19.md#node-188) | `LoadVideosFromFolder` | 10 / 0 | `IMAGE` |
| [MiniMax H3 Token Counter](docs-cn/ports-19.md#node-189) | `MiniMaxH3TokenCounter` | 2 / 0 | `LATENT` · `CONDITIONING` · `INT` … |
| [ModelPass](docs-cn/ports-19.md#node-190) | `ModelPassThrough` | 0 / 1 | `MODEL` |
| [Preview Image Or Mask](docs-cn/ports-20.md#node-191) | `PreviewImageOrMask` | 1 / 0 | 执行终点 |
| [Save String KJ](docs-cn/ports-20.md#node-192) | `SaveStringKJ` | 3 / 1 | `STRING` |
| [Scale Batch Prompt Schedule](docs-cn/ports-20.md#node-193) | `ScaleBatchPromptSchedule` | 3 / 0 | `STRING` |
| [SimpleCalculatorKJ](docs-cn/ports-20.md#node-194) | `SimpleCalculatorKJ` | 2 / 0 | `FLOAT` · `INT` · `BOOLEAN` |
| [Sleep](docs-cn/ports-20.md#node-195) | `Sleep` | 3 / 0 | `*` |
| [String to Float List](docs-cn/ports-20.md#node-196) | `StringToFloatList` | 1 / 0 | `FLOAT` |
| [Timer Node KJ](docs-cn/ports-20.md#node-197) | `TimerNodeKJ` | 3 / 1 | `*` · `TIMER` · `INT` |
| [VisualizeSigmasKJ](docs-cn/ports-20.md#node-198) | `VisualizeSigmasKJ` | 3 / 0 | `SIGMAS` · `IMAGE` |
| [CheckpointLoaderKJ](docs-cn/ports-20.md#node-199) | `CheckpointLoaderKJ` | 6 / 0 | `MODEL` · `CLIP` · `VAE` |
| [Diffusion Model Loader KJ](docs-cn/ports-20.md#node-200) | `DiffusionModelLoaderKJ` | 6 / 1 | `MODEL` |
| [Diffusion Model Selector](docs-cn/ports-21.md#node-201) | `DiffusionModelSelector` | 1 / 0 | `STRING` |
| [GGUFLoaderKJ](docs-cn/ports-21.md#node-202) | `GGUFLoaderKJ` | 7 / 0 | `MODEL` |
| [Custom Sigmas](docs-cn/ports-21.md#node-203) | `CustomSigmas` | 2 / 0 | `SIGMAS` |
| [Flip Sigmas Adjusted](docs-cn/ports-21.md#node-204) | `FlipSigmasAdjusted` | 4 / 0 | `SIGMAS` · `STRING` |
| [Float To Sigmas](docs-cn/ports-21.md#node-205) | `FloatToSigmas` | 1 / 0 | `SIGMAS` |
| [Generate Noise](docs-cn/ports-21.md#node-206) | `GenerateNoise` | 7 / 4 | `LATENT` |
| [Inject Noise To Latent](docs-cn/ports-21.md#node-207) | `InjectNoiseToLatent` | 5 / 3 | `LATENT` |
| [Sigmas To Float](docs-cn/ports-21.md#node-208) | `SigmasToFloat` | 1 / 0 | `FLOAT` |
| [SamplerSelfRefineVideo](docs-cn/ports-21.md#node-209) | `SamplerSelfRefineVideo` | 5 / 1 | `SAMPLER` |
| [Get Preview Override Frames](docs-cn/ports-21.md#node-210) | `GetPreviewOverrideFramesKJ` | 2 / 0 | `IMAGE` |
| [Model Preview Override](docs-cn/ports-22.md#node-211) | `ModelPreviewOverrideKJ` | 6 / 3 | `MODEL` |
| [Add Label](docs-cn/ports-22.md#node-212) | `AddLabel` | 10 / 1 | `IMAGE` |
| [Append Strings To List](docs-cn/ports-22.md#node-213) | `AppendStringsToList` | 2 / 0 | `STRING` |
| [Create Text Mask](docs-cn/ports-22.md#node-214) | `CreateTextMask` | 12 / 0 | `IMAGE` · `MASK` |
| [Ideogram 4 Prompt Builder KJ](docs-cn/ports-22.md#node-215) | `Ideogram4PromptBuilderKJ` | 15 / 3 | `STRING` · `IMAGE` · `BOUNDING_BOX` … |
| [ImageBatchTestPattern](docs-cn/ports-22.md#node-216) | `ImageBatchTestPattern` | 8 / 0 | `IMAGE` |
| [Join String Multi](docs-cn/ports-22.md#node-217) | `JoinStringMulti` | 4 / 1 | `STRING` |
| [Join Strings](docs-cn/ports-22.md#node-218) | `JoinStrings` | 1 / 2 | `STRING` |
| [Something To String](docs-cn/ports-22.md#node-219) | `SomethingToString` | 1 / 2 | `STRING` |
| [Superprompt](docs-cn/ports-22.md#node-220) | `Superprompt` | 3 / 0 | `STRING` |
| [Widget To String](docs-cn/ports-23.md#node-221) | `WidgetToString` | 3 / 3 | `STRING` |
| [TorchCompileControlNet](docs-cn/ports-23.md#node-222) | `TorchCompileControlNet` | 4 / 0 | `CONTROL_NET` |
| [TorchCompileModelAdvanced](docs-cn/ports-23.md#node-223) | `TorchCompileModelAdvanced` | 8 / 1 | `MODEL` |
| [TorchCompileModelFluxAdvancedV2](docs-cn/ports-23.md#node-224) | `TorchCompileModelFluxAdvancedV2` | 7 / 2 | `MODEL` |
| [TorchCompileModelWanVideoV2](docs-cn/ports-23.md#node-225) | `TorchCompileModelWanVideoV2` | 7 / 1 | `MODEL` |
| [TorchCompileVAE](docs-cn/ports-23.md#node-226) | `TorchCompileVAE` | 6 / 0 | `VAE` |
| [VAE Decode Loop KJ](docs-cn/ports-23.md#node-227) | `VAEDecodeLoopKJ` | 3 / 0 | `IMAGE` |
| [VAELoader KJ](docs-cn/ports-23.md#node-228) | `VAELoaderKJ` | 3 / 0 | `VAE` |
| [VAEMergeKJ](docs-cn/ports-23.md#node-229) | `VAEMergeKJ` | 3 / 0 | `VAE` |
| [Apply RifleXRoPE WanVideo](docs-cn/ports-23.md#node-230) | `ApplyRifleXRoPE_WanVideo` | 3 / 0 | `MODEL` |
| [Wan Chunk FeedForward](docs-cn/ports-24.md#node-231) | `WanChunkFeedForward` | 3 / 0 | `MODEL` |
| [Wan21 Block Lora Select](docs-cn/ports-24.md#node-232) | `Wan21BlockLoraSelect` | 40 / 0 | `SELECTEDDITBLOCKS` |
| [WanVideo Enhance A Video (native)](docs-cn/ports-24.md#node-233) | `WanVideoEnhanceAVideoKJ` | 3 / 0 | `MODEL` |
| [WanVideo Mem Eff Sage Attention Patch](docs-cn/ports-24.md#node-234) | `WanVideoMemoryEfficientSageAttentionPatch` | 1 / 0 | `MODEL` |
| [WanVideoNAG](docs-cn/ports-24.md#node-235) | `WanVideoNAG` | 5 / 2 | `MODEL` |
| [Mask Or Image To Weight](docs-cn/ports-24.md#node-236) | `MaskOrImageToWeight` | 1 / 2 | `FLOAT` · `STRING` |
| [Spline Editor](docs-cn/ports-24.md#node-237) | `SplineEditor` | 10 / 3 | `MASK` · `STRING` · `FLOAT` … |
| [Weight Schedule Convert](docs-cn/ports-24.md#node-238) | `WeightScheduleConvert` | 4 / 5 | `FLOAT` · `STRING` · `INT` |
| [Weight Schedule Extend](docs-cn/ports-24.md#node-239) | `WeightScheduleExtend` | 3 / 0 | `FLOAT` |
| [Differential Diffusion Advanced](docs-cn/ports-24.md#node-240) | `DifferentialDiffusionAdvanced` | 4 / 0 | `MODEL` · `LATENT` |
| [Skip Layer Guidance WanVideo](docs-cn/ports-25.md#node-241) | `SkipLayerGuidanceWanVideo` | 4 / 0 | `MODEL` |
| [Accumulate](docs-cn/ports-25.md#node-242) | `_AccumulateNode` | 1 / 1 | `ACCUMULATION` |
| [Accumulation to Batch](docs-cn/ports-25.md#node-243) | `_AccumulationToImageBatch` | 3 / 0 | `*` |
| [Batch Ops](docs-cn/ports-25.md#node-244) | `_BatchOps` | 3 / 1 | `*` |
| [Close Tensor Loop](docs-cn/ports-25.md#node-245) | `TensorLoopClose` | 4 / 1 | `COMFY_MATCHTYPE_V3` |
| [Conditional Select](docs-cn/ports-25.md#node-246) | `_ConditionalSelect` | 3 / 0 | `*` |
| [Image Accum State Pack](docs-cn/ports-25.md#node-247) | `_ImageAccumStatePack` | 7 / 1 | `*` · `BOOLEAN` |
| [Image Accum State Unpack](docs-cn/ports-25.md#node-248) | `_ImageAccumStateUnpack` | 1 / 0 | `INT` · `ACCUMULATION` · `*` |
| [Int Operations](docs-cn/ports-25.md#node-249) | `_IntOperations` | 3 / 0 | `INT` · `BOOLEAN` |
| [Open Tensor Loop](docs-cn/ports-25.md#node-250) | `TensorLoopOpen` | 1 / 1 | `FLOW_CONTROL` · `COMFY_MATCHTYPE_V3` · `INT` |
| [Model Save KJ](docs-cn/ports-26.md#node-251) | `ModelSaveKJ` | 3 / 0 | 执行终点 |
| [Set Shakker Labs Union ControlNet Type](docs-cn/ports-26.md#node-252) | `SetShakkerLabsUnionControlNetType` | 2 / 0 | `CONTROL_NET` |
| [LTXVAddGuidesFromBatch](docs-cn/ports-26.md#node-253) | `LTXVAddGuidesFromBatch` | 6 / 0 | `CONDITIONING` · `LATENT` |
| [AddNoiseToTrackPath](docs-cn/ports-26.md#node-254) | `AddNoiseToTrackPath` | 6 / 0 | `TRACKS` |
| [GetTrackRange](docs-cn/ports-26.md#node-255) | `GetTrackRange` | 3 / 0 | `TRACKS` |
| [WanImageToVideoSVIPro](docs-cn/ports-26.md#node-256) | `WanImageToVideoSVIPro` | 5 / 1 | `CONDITIONING` · `LATENT` |
| [Image Pad For Outpaint Masked](docs-cn/ports-26.md#node-257) | `ImagePadForOutpaintMasked` | 6 / 1 | `IMAGE` · `MASK` |
| [Image Pad For Outpaint Target Size](docs-cn/ports-26.md#node-258) | `ImagePadForOutpaintTargetSize` | 5 / 1 | `IMAGE` · `MASK` |
| [Image Prep For ICLora](docs-cn/ports-26.md#node-259) | `ImagePrepForICLora` | 4 / 3 | `IMAGE` · `MASK` |
| [While Loop Close](docs-cn/ports-26.md#node-260) | `_WhileLoopClose` | 2 / 5 | `*` |
| [While Loop Open](docs-cn/ports-27.md#node-261) | `_WhileLoopOpen` | 1 / 5 | `FLOW_CONTROL` · `*` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-kjnodes-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-KJNodes](https://github.com/kijai/ComfyUI-KJNodes) for air-gapped ComfyUI deployments and memory-bounded containers.

## Highlights

- **100% workflow & node compatibility**: Preserves upstream `NODE_CLASS_MAPPINGS` IDs, `NODE_DISPLAY_NAME_MAPPINGS`, `INPUT_TYPES` / V3 `io.Schema`, `WEB_DIRECTORY` (`./web`), bundled `fonts/`, and local `/kjweb_async` assets (`marked.min.js`, `purify.min.js`).
- **Zero runtime network fetches**:
  - `BatchCLIPSeg` and `DownloadAndLoadCLIPSeg` check local `models/clip_seg` / `models/clipseg` and load with `local_files_only=True` by default instead of calling `huggingface_hub.snapshot_download` on the network.
  - `Superprompt` loads local `models/superprompt-v1` and local T5 tokenizer with `local_files_only=True` by default.
  - Cleared remote avatar `Icon` URL from `pyproject.toml`; zero CDN/external asset URLs in frontend JS.
- **Built-in offline fallbacks for missing optional packages**:
  - `ColorMatch` & `ColorMatchV2` (`_color_matcher.py`): Pure-NumPy/SciPy offline implementation of all 6 methods (`mkl`, `hm`, `reinhard`, `mvgd`, `hm-mvgd-hm`, `hm-mkl-hm`) when `color-matcher` is not installed (plus Kornia `reinhard_lab_gpu`).
  - `SeparateMasks` & `CutAndDragOnPath`: Pure-PIL/SciPy convex-hull polygonization and distance-transform inpainting fallbacks when `cv2` (`opencv-python`) is not installed.
  - `VisualizeSigmasKJ`, `PlotCoordinates`, `DrawInstanceDiffusionTracking`, `CreateVoronoiMask` (`_offline_plot.py`): Lightweight PIL/SciPy fallback renderers when `matplotlib` is not installed.
- **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**:
  - Guards high-amplification image, mask, video, latent, curve, and batch-crop nodes (`ImageResizeKJ`, `ImageResizeKJv2`, `LoadAndResizeImage`, `ImageBatchRepeatInterleaving`, `ImageBatchMulti`, `ImageConcatMulti`, `ImageConcanate`, `ImageConcatFromBatch`, `ImageBatchTestPattern`, `ImagePadKJ`, `ImagePadForOutpaintMasked`, `ImagePadForOutpaintTargetSize`, `ImageGridComposite2x2`, `ImageGridComposite3x3`, `ImageUpscaleWithModelBatched`, `CrossFadeImages`, `CrossFadeImagesMulti`, `TransitionImagesMulti`, `TransitionImagesInBatch`, `ImageBatchJoinWithTransition`, `ImageBatchExtendWithOverlap`, `PadImageBatchInterleaved`, `LoadImagesFromFolderKJ`, `LoadVideosFromFolder`, `ColorMatch`, `ColorMatchV2`, `CreateGradientMask`, `CreateFadeMask`, `CreateFadeMaskAdvanced`, `CreateShapeMask`, `CreateVoronoiMask`, `CreateFluidMask`, `CreateMagicMask`, `CreateTextMask`, `ResizeMask`, `MaskBatchMulti`, `GrowMaskWithBlur`, `DrawMaskOnImage`, `EmptyLatentImagePresets`, `EmptyLatentImageCustomPresets`, `GenerateNoise`, `InjectNoiseToLatent`, `AudioConcatenate`, `BatchCropFromMask`, `BatchCropFromMaskAdvanced`, `BatchUncrop`, `BatchUncropAdvanced`, `CreateShapeMaskOnPath`, `CreateShapeImageOnPath`, `CreateTextOnPath`, `FloatToMask`, `CutAndDragOnPath`, etc.) before allocating huge buffers.
- **Stability & determinism fixes**:
  - Fixed `nodes/ltxv_nodes.py` import crash when `PromptServer.instance` is not yet initialized (enabling all LTXV nodes cleanly in both live ComfyUI and headless unit tests).
  - Wrapped `BatchCLIPSeg` inference in `torch.no_grad()`, fixed unassigned `torch.clamp`, and guarded flat-logit division by zero.
  - Sorted dynamic `folder_paths.get_filename_list(...)` options for deterministic `/object_info` across `PYTHONHASHSEED`.

## License

GPL-3.0 License (preserved from upstream `ComfyUI-KJNodes`). See [LICENSE](LICENSE).


</details>
