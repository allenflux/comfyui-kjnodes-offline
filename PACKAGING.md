# Packaging & Verification Report — `comfyui-kjnodes-offline`

## Package Metadata

| Field | Value |
| --- | --- |
| Package Name | `comfyui-kjnodes-offline` |
| Version | `1.5.3` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/kijai/ComfyUI-KJNodes` (`d3cfe21625e5`) |
| License | GPL-3.0 (`LICENSE`) |
| Node Count | `261` (100% parity including LTXV, MiniMax, and TritonVAE nodes) |
| `WEB_DIRECTORY` | `./web` (+ local `/kjweb_async` route serving bundled `marked.min.js` & `purify.min.js`) |
| External Python Dependencies (`pyproject.toml`) | `[]` (base image provides `torch`, `numpy`, `PIL`, `scipy`, `kornia`, `torchvision`, `transformers`, `triton`) |

## Offline & Stability Modifications

1. **Zero runtime network downloads & zero remote assets**:
   - `BatchCLIPSeg` and `DownloadAndLoadCLIPSeg` (`nodes/mask_nodes.py`) check local `models/clip_seg` / `models/clipseg` and default to `local_files_only=True` instead of invoking `huggingface_hub.snapshot_download` on the network.
   - `Superprompt` (`nodes/nodes.py`) checks local `models/LLM/superprompt-v1` / `models/superprompt-v1` and loads both T5 model and tokenizer with `local_files_only=True` by default.
   - Removed remote GitHub avatar `Icon` URL from `pyproject.toml` and remote `<img>` preview tag from `RoundMask.DESCRIPTION`.
   - All bundled fonts (`fonts/`) and frontend scripts (`web/js/`, `kjweb_async/`) are served locally.
2. **Self-contained offline fallbacks for missing optional packages**:
   - `ColorMatch` & `ColorMatchV2` (`_color_matcher.py`): Built-in pure-NumPy/SciPy implementation supporting all 6 methods (`mkl`, `hm`, `reinhard`, `mvgd`, `hm-mvgd-hm`, `hm-mkl-hm`) when `color-matcher` is absent, alongside Kornia `reinhard_lab_gpu`.
   - `SeparateMasks` & `CutAndDragOnPath` (`_offline_plot.py`): SciPy `ConvexHull` + PIL polygonization and SciPy distance-transform inpainting fallbacks when `cv2` (`opencv-python`) is absent.
   - `VisualizeSigmasKJ`, `PlotCoordinates`, `CreateVoronoiMask`, `CreateMagicMask`, `DrawInstanceDiffusionTracking` (`_offline_plot.py`): Pure-PIL/SciPy fallback renderers and rainbow colormap when `matplotlib` is absent.
3. **Preflight RAM/VRAM OOM guards (`_offline_memory.py`)**:
   - Guards `ImageResizeKJ`, `ImageResizeKJv2` (upgrading upstream's log-only estimate into a real preflight check), `ImageBatchRepeatInterleaving`, `ImageBatchTestPattern`, `ImageBatchMulti`, `ImageConcanate`, `ImageConcatFromBatch`, `ImageGridComposite2x2`, `ImageGridComposite3x3`, `ImagePadKJ`, `ImagePadForOutpaintMasked`, `LoadImagesFromFolderKJ`, `ColorMatch`, `ColorMatchV2`, `BatchCLIPSeg`, `CreateTextMask`, `CreateFluidMask`, `CreateGradientMask`, `CreateFadeMask`, `CreateFadeMaskAdvanced`, `CreateMagicMask`, `CreateShapeMask`, `CreateVoronoiMask`, `MaskBatchMulti`, `OffsetMask`, `ResizeMask`, `EmptyLatentImagePresets`, `EmptyLatentImageCustomPresets`, `InjectNoiseToLatent`, `GenerateNoise`, `AudioConcatenate`, `PlotCoordinates`, `DrawInstanceDiffusionTracking`, `CutAndDragOnPath`, `BatchCropFromMask`, and `BatchUncrop`.
4. **Stability & determinism fixes**:
   - Fixed `LoadImagesFromFolderKJ` quadratic $O(N^2)$ `torch.cat` loop into single-pass `torch.cat` / `torch.stack`.
   - Fixed `CrossFadeImagesMulti` and `TransitionImagesInBatch` `ZeroDivisionError` when `transitioning_frames == 1`, and zero-denominator guards in `CreateTextMask`, `CreateFadeMask`, `CreateFadeMaskAdvanced`, and `CreateVoronoiMask`.
   - Fixed `InjectNoiseToLatent` no-op shape check (`samples.shape != samples.shape` -> `samples.shape != noise.shape`).
   - Fixed `BatchCLIPSeg` missing `torch.no_grad()`, unassigned `torch.clamp`, and flat-logit zero division.
   - Fixed `nodes/ltxv_nodes.py` import crash when `PromptServer.instance` is absent (`getattr(server.PromptServer, "instance", None)`).
   - Sorted dynamic `folder_paths.get_filename_list(...)` options across `image_nodes.py`, `mask_nodes.py`, `curve_nodes.py`, `lora_nodes.py`, `ltxv_nodes.py`, `model_optimization_nodes.py`, and `preview_override_node.py` for deterministic `/object_info`.

## Offline Container Verification Summary

Tested in an isolated `linux/amd64` container (`--network none --memory=2500m --memory-swap=2500m`, Python 3.12.3, PyTorch 2.14.1, without `color-matcher`, `cv2`, `matplotlib`, `mss`, `librosa`):

| Gate | Result |
| --- | --- |
| Node inventory & static routes (`/kjweb_async/marked.min.js`, `purify.min.js`) | **PASS** — 261/261 nodes + HTTP 200 static assets |
| Unit + offline fallback + bug-fix + 7 OOM preflight tests (`tests/test_offline_kjnodes.py`) | **PASS** (0.1–0.5 ms OOM guard response) |
| Live ComfyUI cold-start import time (`main.py --cpu`) | **PASS** — `0.1 seconds`, idle RSS `1148.2 MiB` |
| Clean `comfy-nodes.json` cross-`PYTHONHASHSEED` (`1` vs `99999`) parity | **PASS** — 261/261 nodes, `1,039,410` bytes exact match |
| Live offline `/prompt` pipeline (`ImageBatchTestPattern` -> `ImageResizeKJv2` -> `ColorMatchV2 [hm-mkl-hm]` -> `ImageConcanate` -> `PreviewImage`) | **PASS** (`160.7 ms`, 2 images) |
| Live over-budget `/prompt` OOM refusal (`ImageResizeKJv2` 16384×16384×4 = 24.00 GiB in 2.5 GiB container) | **PASS** — `RAMPressureInterrupt` in `157.6 ms`, `oom_kill_delta = 0` |
| Post-rejection recovery `/prompt` (`CreateShapeMask` -> `SeparateMasks [offline SciPy/PIL]`) | **PASS** (`160.5 ms`) |
