"""comfyui-kjnodes-offline 离线功能回退、稳定性修复与防 OOM 验收测试。"""

import importlib
import importlib.util
import sys
import time
from pathlib import Path

import numpy as np
import torch

# CPU-only 容器中模拟 ComfyUI `--cpu` 模式
if not torch.cuda.is_available():
    try:
        import comfy.cli_args

        comfy.cli_args.args.cpu = True
    except Exception:
        pass


def _load_pkg():
    repo_root = Path(__file__).resolve().parent.parent
    pkg_name = "comfyui_kjnodes_offline_testpkg"
    if pkg_name in sys.modules:
        return sys.modules[pkg_name]
    spec = importlib.util.spec_from_file_location(
        pkg_name,
        str(repo_root / "__init__.py"),
        submodule_search_locations=[str(repo_root)],
    )
    mod = importlib.util.module_from_spec(spec)
    sys.modules[pkg_name] = mod
    spec.loader.exec_module(mod)
    return mod


def _oom_exc_types(pkg):
    mem_mod = importlib.import_module(f"{pkg.__name__}._offline_memory")
    excs = [mem_mod.MemoryBudgetExceeded]
    try:
        from comfy.memory_management import RAMPressureInterrupt

        excs.append(RAMPressureInterrupt)
    except Exception:
        pass
    return tuple(excs)


def test_import_and_inventory():
    t0 = time.perf_counter()
    pkg = _load_pkg()
    dt = time.perf_counter() - t0
    assert pkg.WEB_DIRECTORY == "./web"
    # 包含 LTXV + MiniMax + TritonVAE 全部节点（不因无 PromptServer.instance 而丢失 14 个 LTXV 节点）
    assert len(pkg.NODE_CLASS_MAPPINGS) >= 260, f"Unexpected node count: {len(pkg.NODE_CLASS_MAPPINGS)}"
    assert "LTXVAddGuideMulti" in pkg.NODE_CLASS_MAPPINGS, "LTXV nodes should import cleanly even without PromptServer.instance"
    assert "ColorMatchV2" in pkg.NODE_CLASS_MAPPINGS
    assert "ImageResizeKJv2" in pkg.NODE_CLASS_MAPPINGS
    # RoundMask description 不含外链图片
    round_desc = getattr(pkg.NODE_CLASS_MAPPINGS["RoundMask"], "DESCRIPTION", "")
    assert "https://github.com" not in round_desc
    print(f"[PASS] import_and_inventory: {len(pkg.NODE_CLASS_MAPPINGS)} nodes in {dt:.3f}s")


def test_offline_fallbacks():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS

    # 1. ColorMatch & ColorMatchV2 全部 6 种纯离线色彩迁移方法（无需安装 color-matcher）
    src = torch.rand(2, 32, 32, 3)
    ref = torch.rand(1, 32, 32, 3) * 0.6 + 0.2
    for method in ("mkl", "hm", "reinhard", "mvgd", "hm-mvgd-hm", "hm-mkl-hm"):
        out1 = N["ColorMatch"]().colormatch(ref, src, method, strength=0.8, multithread=False)[0]
        assert out1.shape == src.shape and torch.isfinite(out1).all()
        out2 = N["ColorMatchV2"].execute(src, ref, method, strength=1.0, multithread=True).result[0]
        assert out2.shape == src.shape and torch.isfinite(out2).all()

    # ColorMatchV2 kornia reinhard_lab_gpu (CPU 模式下也能跑)
    out_kornia = N["ColorMatchV2"].execute(src, ref, "reinhard_lab_gpu", strength=1.0, multithread=False).result[0]
    assert out_kornia.shape == src.shape and torch.isfinite(out_kornia).all()

    # 2. VisualizeSigmasKJ 无 matplotlib 离线 PIL 绘图回退
    sigmas = torch.linspace(14.0, 0.0, 8)
    s_out, s_img = N["VisualizeSigmasKJ"].execute(sigmas).result
    assert s_img.ndim == 4 and s_img.shape[0] == 1 and s_img.shape[-1] == 3

    # 3. CreateVoronoiMask & CreateMagicMask 无 matplotlib 离线回退
    vm, vm_inv = N["CreateVoronoiMask"]().createvoronoi(2, 8, 2, 0.5, 48, 48)
    assert vm.shape == (2, 48, 48) and vm_inv.shape == (2, 48, 48)
    mm, mm_inv = N["CreateMagicMask"]().createmagicmask(2, 1, 4, 1.5, 42, 48, 48)
    assert mm.shape == (2, 48, 48)

    # 4. SeparateMasks 无 cv2 离线 SciPy ConvexHull + PIL 多边形填充回退
    m = torch.zeros(1, 64, 64)
    m[0, 10:50, 10:50] = 1.0
    sep = N["SeparateMasks"]().separate(m, 16, 16, 6, "convex_polygons")[0]
    assert sep.shape[1:] == (64, 64) and sep.sum().item() > 0

    # 5. CutAndDragOnPath 无 cv2 离线 SciPy inpaint 回退
    bg = torch.rand(1, 48, 48, 3)
    cut_m = torch.zeros(1, 48, 48)
    cut_m[0, 16:32, 16:32] = 1.0
    coords = '[{"x": 20, "y": 20}, {"x": 30, "y": 30}]'
    cd_imgs, cd_masks = N["CutAndDragOnPath"]().cutanddrag(bg, coords, cut_m, 48, 48, True)
    assert cd_imgs.shape == (2, 48, 48, 3) and cd_masks.shape == (2, 48, 48)

    # 6. PlotCoordinates 无 matplotlib 离线 PIL 轨迹绘制回退
    plot_img = N["PlotCoordinates"]().append(coords, "test", 64, 64, 16, 16, size_multiplier=[1.0, 1.0])[0]
    assert plot_img.shape == (2, 64, 64, 3)

    # 7. BatchCLIPSeg / DownloadAndLoadCLIPSeg / Superprompt 离线立即报错，绝不发起联网下载
    for label, fn in (
        ("DownloadAndLoadCLIPSeg", lambda: N["DownloadAndLoadCLIPSeg"]().segment_image("CIDAS/clipseg-rd64-refined")),
        ("Superprompt", lambda: N["Superprompt"]().process("Expand", "a cat", 16)),
    ):
        try:
            fn()
        except RuntimeError as exc:
            assert "local_files_only=True" in str(exc), f"Unexpected error for {label}: {exc}"
    print("[PASS] offline_fallbacks")


def test_bug_fixes_and_core_ops():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS

    # ImageResizeKJv2 常规缩放 + pad
    img = torch.rand(2, 32, 48, 3)
    out, rw, rh, out_m = N["ImageResizeKJv2"]().resize(
        img, 64, 64, "pad", "bilinear", 2, "0, 0, 0", "center", unique_id=None, device="cpu"
    )
    assert (rw, rh) == (64, 64) and out.shape == (2, 64, 64, 3)

    # CrossFadeImagesMulti & TransitionImagesInBatch transitioning_frames == 1 不除零
    cf = N["CrossFadeImagesMulti"]().crossfadeimages(2, 1, "linear", image_1=img[:1], image_2=img[1:])[0]
    assert cf.shape == (3, 32, 48, 3)
    tr = N["TransitionImagesInBatch"]().transition(img, 1, "fade", "linear", "CPU", 0.0, False)[0]
    assert tr.shape == (1, 32, 48, 3)

    # InjectNoiseToLatent 修复了 samples.shape != samples.shape 的原版 bug，形状不匹配应抛 ValueError
    try:
        N["InjectNoiseToLatent"]().injectnoise(
            {"samples": torch.zeros(1, 4, 8, 8)}, 0.1, {"samples": torch.zeros(1, 4, 16, 16)}, False, False
        )
        assert False, "Expected ValueError on mismatched shapes"
    except ValueError:
        pass

    # CreateFadeMaskAdvanced 正常生成遮罩
    fm = N["CreateFadeMaskAdvanced"]().createfademask(4, 32, 32, False, "0:(0.0),\n3:(1.0)", "linear")[0]
    assert fm.shape == (4, 32, 32) and abs(fm[0, 0, 0].item() - 0.0) < 1e-5 and abs(fm[3, 0, 0].item() - 1.0) < 1e-5
    print("[PASS] bug_fixes_and_core_ops")


def test_oom_preflight_guards():
    pkg = _load_pkg()
    N = pkg.NODE_CLASS_MAPPINGS
    oom_excs = _oom_exc_types(pkg)
    tiny = torch.zeros(4, 32, 32, 3)

    cases = [
        (
            "ImageResizeKJv2 16K×16K×4",
            lambda: N["ImageResizeKJv2"]().resize(
                tiny, 16384, 16384, "stretch", "bilinear", 2, "0, 0, 0", "center", unique_id=None, device="cpu"
            ),
        ),
        (
            "ImageBatchRepeatInterleaving 50000×",
            lambda: N["ImageBatchRepeatInterleaving"]().repeat(torch.zeros(1, 128, 128, 3), 50000),
        ),
        (
            "ImageBatchTestPattern 4096×2048×2048",
            lambda: N["ImageBatchTestPattern"].execute(4096, "FreeMono.ttf", 32, 0, 2048, 2048, 10, 10),
        ),
        (
            "ImagePadKJ 16K×16K×4",
            lambda: N["ImagePadKJ"]().pad(tiny, 8192, 8192, 8192, 8192, 0, "0, 0, 0", "color"),
        ),
        (
            "CreateFadeMask 4096×4096×4096",
            lambda: N["CreateFadeMask"]().createfademask(4096, 4096, 4096, False, "linear", 1.0, 0.5, 0.0, 0),
        ),
        (
            "CreateShapeMask 4096×4096×4096",
            lambda: N["CreateShapeMask"]().createshapemask(4096, 4096, 4096, 100, 100, 64, 64, 0, "circle"),
        ),
        (
            "GenerateNoise 4096×4096×4096×16ch",
            lambda: N["GenerateNoise"]().generatenoise(4096, 4096, 4096, 1, 1.0, False, False, latent_channels="16"),
        ),
    ]

    for label, fn in cases:
        t0 = time.perf_counter()
        try:
            fn()
            raise AssertionError(f"{label} did not trigger OOM guard!")
        except oom_excs as exc:
            ms = (time.perf_counter() - t0) * 1000
            print(f"  [GUARDED in {ms:.1f} ms] {label} -> {type(exc).__name__}: {str(exc)[:110]}")
    print("[PASS] oom_preflight_guards")


if __name__ == "__main__":
    test_import_and_inventory()
    test_offline_fallbacks()
    test_bug_fixes_and_core_ops()
    test_oom_preflight_guards()
    print("ALL TESTS PASSED")
