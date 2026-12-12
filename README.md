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
