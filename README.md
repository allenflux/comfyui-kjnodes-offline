# KJNodes

简体中文 · [English](README.en.md)

## 简介

KJNodes 是一组处理图像、遮罩和视频帧的 ComfyUI 节点。比如，可以把移动中的主体逐帧裁出来，处理后再贴回原来的位置。

**主要功能**

- 用 `crop_size_mult` 调整逐帧裁剪框的大小
- 用 `bbox_smooth_alpha` 平滑相邻帧的边界框
- 支持回贴时缩放局部画面并按边控制融合

<a name="catalog"></a>

[查看全部 261 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>逐帧裁剪并还原主体</summary>

把原始帧和遮罩接到 `Batch Crop From Mask`。保留输出的边界框，将处理后的局部图像和边界框一起接到 `Batch Uncrop`，再用 `border_blending` 调整接缝。

相关节点　[Batch Crop From Mask](docs-cn/ports-15.md#node-141) · [Batch Uncrop](docs-cn/ports-15.md#node-143)

![逐帧裁剪并还原主体](docs-cn/art/workflow.svg)

![Batch Crop From Mask 接线图](docs-cn/art/node-141.svg)

</details>

<details>
<summary>拉伸为横向画幅</summary>

在 CPU 上用 `bilinear` 插值和 `stretch` 模式将方形图像调整为横向画幅。

示例节点　[Resize Image v2](docs-cn/ports-11.md#node-108)

![拉伸为横向画幅](docs-cn/art/node-108.svg)

</details>

## ComfyUI 工作流

[拉伸为横向画幅 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/056-kj-resize.json)

示例将 `64 × 64` 的方形图像拉伸为 `96 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-kjnodes-offline@1.5.5 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Batch Crop From Mask`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
