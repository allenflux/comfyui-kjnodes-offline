"""无 matplotlib / cv2 环境下的轻量级离线 PIL / SciPy 绘图与几何辅助模块。"""

import colorsys
import math
import numpy as np
from PIL import Image, ImageDraw


def rainbow_rgba(t: float):
    """兼容 matplotlib.cm.rainbow(t) 的 [0, 1] -> (r, g, b, 1.0) 彩虹色映射。"""
    t = max(0.0, min(1.0, float(t)))
    # 从蓝紫 (0.75) 渐变到红 (0.0)，与 rainbow colormap 视觉一致
    h = (1.0 - t) * 0.78
    r, g, b = colorsys.hsv_to_rgb(h, 0.9, 0.95)
    return (r, g, b, 1.0)


def render_sigmas_plot_pil(sigmas_list, width=800, height=500, title="Sigmas"):
    """纯 PIL 绘制 Sigma 曲线折线图（在无 matplotlib 环境下替代 VisualizeSigmasKJ 绘图）。"""
    img = Image.new("RGB", (width, height), (20, 22, 28))
    draw = ImageDraw.Draw(img)

    pad_l, pad_r, pad_t, pad_b = 64, 24, 36, 48
    plot_w = max(1, width - pad_l - pad_r)
    plot_h = max(1, height - pad_t - pad_b)

    # 绘制网格与坐标轴
    for i in range(5):
        gy = pad_t + int(plot_h * i / 4)
        draw.line([(pad_l, gy), (pad_l + plot_w, gy)], fill=(45, 50, 62), width=1)
    draw.rectangle([pad_l, pad_t, pad_l + plot_w, pad_t + plot_h], outline=(120, 130, 150), width=1)
    draw.text((pad_l, 10), str(title), fill=(230, 235, 245))

    vals = [float(v) for v in sigmas_list]
    if not vals:
        return img

    v_min = min(vals)
    v_max = max(vals)
    span = max(v_max - v_min, 1e-8)
    n = len(vals)

    pts = []
    for idx, val in enumerate(vals):
        px = pad_l + (plot_w * idx / max(1, n - 1))
        py = pad_t + plot_h * (1.0 - (val - v_min) / span)
        pts.append((px, py))

    if len(pts) >= 2:
        draw.line(pts, fill=(80, 200, 255), width=2)
    for px, py in pts:
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 190, 80))

    draw.text((8, pad_t), f"{v_max:.3g}", fill=(190, 200, 215))
    draw.text((8, pad_t + plot_h - 10), f"{v_min:.3g}", fill=(190, 200, 215))
    draw.text((pad_l, pad_t + plot_h + 10), f"steps={n}", fill=(190, 200, 215))
    return img


def render_voronoi_frame_pil(width, height, points, line_width=2):
    """纯 NumPy / SciPy / PIL 绘制 Voronoi 边界掩码帧（在无 matplotlib 环境下替代 CreateVoronoiMask）。"""
    from scipy.spatial import cKDTree

    pts = np.asarray(points, dtype=np.float32)
    if pts.ndim != 2 or pts.shape[0] < 2:
        return np.zeros((height, width), dtype=np.float32)

    tree = cKDTree(pts)
    yy, xx = np.mgrid[0:height, 0:width]
    grid = np.stack([xx.ravel(), yy.ravel()], axis=-1).astype(np.float32)
    dists, _ = tree.query(grid, k=2)
    # 距离最近两个种子点之差接近 0 的像素即 Voronoi 边界
    edge_dist = (dists[:, 1] - dists[:, 0]).reshape(height, width)
    thresh = max(1.0, float(line_width))
    mask = np.clip(1.0 - edge_dist / thresh, 0.0, 1.0)
    return mask.astype(np.float32)


def inpaint_scipy_fallback(img_rgb_u8: np.ndarray, mask_u8: np.ndarray) -> np.ndarray:
    """无 cv2 时的纯 SciPy 距离变换就近像素填充 + 边缘平滑修复（替代 cv2.inpaint）。"""
    from scipy.ndimage import distance_transform_edt, gaussian_filter

    hole = mask_u8 > 0
    if not np.any(hole) or np.all(hole):
        return img_rgb_u8.copy()

    # 将每个空洞像素映射到最近的有效背景像素
    _, indices = distance_transform_edt(hole, return_indices=True)
    filled = img_rgb_u8.copy()
    filled[hole] = img_rgb_u8[indices[0][hole], indices[1][hole]]

    # 对填充区域做轻度高斯平滑以消除条纹接缝
    smoothed = np.empty_like(filled, dtype=np.float32)
    if filled.ndim == 3:
        for c in range(filled.shape[2]):
            smoothed[..., c] = gaussian_filter(filled[..., c].astype(np.float32), sigma=2.0)
    else:
        smoothed = gaussian_filter(filled.astype(np.float32), sigma=2.0)

    out = img_rgb_u8.copy()
    out[hole] = np.clip(smoothed[hole], 0, 255).astype(np.uint8)
    return out


def mask_convex_polygon_scipy(mask_u8: np.ndarray, max_points: int):
    """无 cv2 时利用 SciPy ConvexHull + 顶点抽稀提取遮罩凸多边形。"""
    from scipy.spatial import ConvexHull

    ys, xs = np.nonzero(mask_u8 > 0)
    if xs.size < 3:
        return None
    pts = np.stack([xs, ys], axis=-1).astype(np.float32)
    try:
        hull = ConvexHull(pts)
        poly = pts[hull.vertices]
    except Exception:
        # 共线点退化为外接矩形
        x0, x1 = float(xs.min()), float(xs.max())
        y0, y1 = float(ys.min()), float(ys.max())
        poly = np.array([[x0, y0], [x1, y0], [x1, y1], [x0, y1]], dtype=np.float32)

    # 若顶点数超过 max_points，按周长等距采样保留 max_points 个顶点
    if len(poly) > max_points and max_points >= 3:
        idx = np.linspace(0, len(poly) - 1, max_points, endpoint=False).round().astype(int)
        poly = poly[np.unique(idx)]
    return poly.astype(np.int32)


def fill_polygon_pil(polygon: np.ndarray, shape) -> np.ndarray:
    """无 cv2 时使用 PIL ImageDraw.polygon 填充多边形二值遮罩。"""
    h, w = int(shape[0]), int(shape[1])
    img = Image.new("L", (w, h), 0)
    if polygon is not None and len(polygon.shape) == 2 and len(polygon) >= 3:
        pts = [(int(p[0]), int(p[1])) for p in polygon]
        ImageDraw.Draw(img).polygon(pts, fill=1)
    return np.array(img, dtype=np.uint8)
