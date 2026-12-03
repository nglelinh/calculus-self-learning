"""reel_bg.py - nền chung cho reel của khoá: navy tối dạng gradient tròn, vignette,
và vài dải cầu vồng (bảng SPECTRAL_STOPS của fx_glow) rất mờ chạy chéo khung.

    from reel_bg import add_bg, TITLE_FONT
    add_bg(self)              # gọi đầu construct(); ảnh tĩnh, không tốn thời gian dựng
"""
import numpy as np
from manim import ImageMobject, config, ManimColor
from fx_glow import SPECTRAL_STOPS

TITLE_FONT = "Liberation Serif"
_CACHE = {}


def bg_array(w=1080, h=1920, band_opacity=0.075, seed=0):
    key = (w, h, band_opacity, seed)
    if key in _CACHE:
        return _CACHE[key]
    y, x = np.mgrid[0:h, 0:w].astype(float)
    u = (x - w / 2) / (h / 2)          # chiều ngang theo đơn vị nửa chiều cao
    v = (y - h * 0.42) / (h / 2)
    r = np.sqrt(u ** 2 + v ** 2)
    centre = np.array([0x16, 0x1e, 0x3d], float)
    edge = np.array([0x03, 0x04, 0x0a], float)
    a = np.clip(r / 1.15, 0, 1) ** 1.3
    img = centre[None, None, :] * (1 - a[..., None]) + edge[None, None, :] * a[..., None]
    # dải cầu vồng: các dải cong chéo, mỗi dải một màu phổ, biên Gauss rất mềm
    cols = [np.array(ManimColor(c).to_rgb()) * 255 for c in SPECTRAL_STOPS]
    s = (x / w) * 0.55 + (y / h) + 0.035 * np.sin(2 * np.pi * x / w * 1.3)
    for i, c in enumerate(cols):
        for base in (0.08, 0.80):                  # một bó ở trên, một bó ở dưới
            c0 = base + i * 0.028
            g = np.exp(-((s - c0) / 0.012) ** 2) * band_opacity
            img = img * (1 - g[..., None]) + c[None, None, :] * g[..., None]
    vig = 1 - 0.55 * np.clip((r - 0.55) / 0.9, 0, 1) ** 2
    img = np.clip(img * vig[..., None], 0, 255).astype(np.uint8)
    rgba = np.dstack([img, np.full((h, w), 255, np.uint8)])
    _CACHE[key] = rgba
    return rgba


def add_bg(scene, **kw):
    im = ImageMobject(bg_array(**kw))
    im.height = config.frame_height
    im.width = config.frame_width
    im.set_z_index(-100)
    scene.add(im)
    return im
