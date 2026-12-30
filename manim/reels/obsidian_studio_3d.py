"""Obsidian Reflective 3D Studio Engine (9:16 vertical, 1080x1920).

Dark-studio 3D visual proof engine supporting:
- Deep obsidian background (#0D0E12) with perspective floor grid & soft mirror reflection
- Cobalt-blue translucent Lambert-shaded wireframe mesh (#2B5AA8 -> #69A3F0)
- Optional gold-tip ignition (#FACC15 -> #FEF08A) on tall pole spires
- Optional dual-sign negative trench shading (#B83B32 -> #EF534F) for z < 0 valleys (e.g. Peano surface)
- Glowing gold pearls, 3D curves, serif captions with inline highlights, Cairo ghost-free redraw
"""
from __future__ import annotations

import math
import wave
from typing import Callable, List, Tuple

import numpy as np
from manim import (
    BOLD,
    DOWN,
    RIGHT,
    Circle,
    Dot,
    Line,
    Polygon,
    Scene,
    Text,
    VGroup,
    VMobject,
    config,
)

FONT_SERIF = "DejaVu Serif"
FONT_SANS = "Inter"

OBS = {
    "bg": "#0D0E12",
    "grid": "#1E2536",
    "ink": "#F3F4F6",
    "muted": "#9CA3AF",
    "gold": "#FACC15",
    "gold_hot": "#FEF08A",
    "cyan": "#38BDF8",
    "crimson": "#EF4444",
    "blue_dark": (36, 74, 142),
    "blue_light": (106, 165, 242),
    "gold_rgb": (250, 204, 21),
    "hot_rgb": (254, 244, 168),
    "neg_dark": (148, 42, 36),
    "neg_light": (228, 86, 72),
    "wire": "#8EC5FC",
    "wire_neg": "#FCA5A5",
    "rim": "#7DD3FC",
}


def setup_obsidian_canvas(scene: Scene) -> None:
    config.pixel_width = 1080
    config.pixel_height = 1920
    config.frame_width = 9.0
    config.frame_height = 16.0
    scene.camera.background_color = OBS["bg"]


def rgb_hex(rgb: Tuple[float, float, float]) -> str:
    return "#{:02x}{:02x}{:02x}".format(
        int(max(0, min(255, round(rgb[0])))),
        int(max(0, min(255, round(rgb[1])))),
        int(max(0, min(255, round(rgb[2])))),
    )


def mix_rgb(a: Tuple[float, float, float], b: Tuple[float, float, float], t: float) -> Tuple[float, float, float]:
    t = max(0.0, min(1.0, float(t)))
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t)


def clear_vgroup_no_ghost(vg: VGroup) -> None:
    for m in list(vg.submobjects):
        for q in m.family_members_with_points():
            q.points = np.zeros((0, 3))
        vg.remove(m)


def bind_clean_redraw(vg: VGroup, builder: Callable[[], List[VMobject]]) -> None:
    def _upd(m: VGroup) -> None:
        clear_vgroup_no_ghost(m)
        items = builder()
        if items:
            m.add(*items)

    vg.add_updater(_upd)
    _upd(vg)


class ObsidianCamera:
    def __init__(
        self,
        azimuth: float = -0.62,
        elevation: float = 0.44,
        scale: float = 1.65,
        origin_2d: Tuple[float, float] = (0.0, 0.35),
    ) -> None:
        self.set_view(azimuth, elevation, scale, origin_2d)

    def set_view(
        self,
        azimuth: float,
        elevation: float,
        scale: float,
        origin_2d: Tuple[float, float],
    ) -> None:
        self.az = float(azimuth)
        self.el = float(elevation)
        self.scale = float(scale)
        self.origin_2d = np.array([origin_2d[0], origin_2d[1], 0.0], dtype=float)
        ca, sa = math.cos(self.az), math.sin(self.az)
        ce, se = math.cos(self.el), math.sin(self.el)
        self.u = np.array([-sa, ca, 0.0], dtype=float)
        self.v = np.array([-se * ca, -se * sa, ce], dtype=float)
        self.w = np.array([ce * ca, ce * sa, se], dtype=float)

    def project(self, p: np.ndarray) -> Tuple[np.ndarray, float]:
        x2 = float(np.dot(p, self.u)) * self.scale + self.origin_2d[0]
        y2 = float(np.dot(p, self.v)) * self.scale + self.origin_2d[1]
        return np.array([x2, y2, 0.0], dtype=float), float(np.dot(p, self.w))

    def project_pts(self, pts: np.ndarray) -> Tuple[np.ndarray, np.ndarray]:
        x2 = (pts @ self.u) * self.scale + self.origin_2d[0]
        y2 = (pts @ self.v) * self.scale + self.origin_2d[1]
        z_cam = pts @ self.w
        return np.column_stack([x2, y2, np.zeros(len(pts))]), z_cam


class Painter:
    def __init__(self) -> None:
        self._items: List[Tuple[float, int, VMobject]] = []

    def add(self, depth: float, mob: VMobject, bias: int = 0) -> None:
        self._items.append((float(depth), int(bias), mob))

    def sorted_mobjects(self) -> List[VMobject]:
        self._items.sort(key=lambda t: (t[0], t[1]))
        return [t[2] for t in self._items]


def add_reflective_floor_grid(
    painter: Painter,
    cam: ObsidianCamera,
    extent: float = 2.6,
    step: float = 0.52,
    z_floor: float = 0.0,
) -> None:
    vals = np.arange(-extent, extent + 1e-6, step)
    for v in vals:
        a1, _ = cam.project(np.array([-extent, float(v), z_floor]))
        b1, _ = cam.project(np.array([extent, float(v), z_floor]))
        a2, _ = cam.project(np.array([float(v), -extent, z_floor]))
        b2, _ = cam.project(np.array([float(v), extent, z_floor]))
        painter.add(-90.0, Line(a1, b1, color=OBS["grid"], stroke_width=1.2, stroke_opacity=0.55), bias=-5)
        painter.add(-90.0, Line(a2, b2, color=OBS["grid"], stroke_width=1.2, stroke_opacity=0.55), bias=-5)


def add_obsidian_mesh(
    painter: Painter,
    cam: ObsidianCamera,
    u_vals: np.ndarray,
    v_vals: np.ndarray,
    surf_fn: Callable[[float, float], np.ndarray],
    spike_threshold: float = 9.0,
    spike_max: float = 3.6,
    neg_highlight: float = 0.0,
    fill_opacity: float = 0.88,
    wire_opacity: float = 0.22,
    reflect: bool = True,
    z_floor: float = 0.0,
) -> None:
    """Render a cobalt-blue 3D surface with optional gold spires and dual-sign crimson negative trenches."""
    ldir = np.array([0.38, -0.52, 0.76], dtype=float)
    ldir /= np.linalg.norm(ldir)

    nu, nv = len(u_vals), len(v_vals)
    grid = np.zeros((nu, nv, 3), dtype=float)
    for i, u in enumerate(u_vals):
        for j, v in enumerate(v_vals):
            grid[i, j] = surf_fn(float(u), float(v))

    if reflect:
        r_grid = grid.copy()
        r_grid[:, :, 2] = z_floor - 0.48 * np.clip(r_grid[:, :, 2] - z_floor, 0.0, 2.2)
        for i in range(0, nu - 1, 2):
            i2 = min(nu - 1, i + 2)
            for j in range(0, nv - 1, 2):
                j2 = min(nv - 1, j + 2)
                q00, _ = cam.project(r_grid[i, j])
                q10, _ = cam.project(r_grid[i2, j])
                q11, _ = cam.project(r_grid[i2, j2])
                q01, _ = cam.project(r_grid[i, j2])
                painter.add(
                    -50.0,
                    Polygon(q00, q10, q11, q01, fill_color="#2A4678", fill_opacity=0.10, stroke_width=0.0),
                    bias=-3,
                )

    for i in range(nu - 1):
        for j in range(nv - 1):
            p00 = grid[i, j]
            p10 = grid[i + 1, j]
            p11 = grid[i + 1, j + 1]
            p01 = grid[i, j + 1]

            n = np.cross(p10 - p00, p01 - p00)
            nn = np.linalg.norm(n)
            if nn < 1e-9:
                continue
            n /= nn
            ndotl = abs(float(np.dot(n, ldir)))
            shade = 0.25 + 0.72 * ndotl
            base_rgb = mix_rgb(OBS["blue_dark"], OBS["blue_light"], shade)

            z_mid = 0.25 * (p00[2] + p10[2] + p11[2] + p01[2])
            if neg_highlight > 0.02 and z_mid < -0.002:
                neg_rgb = mix_rgb(OBS["neg_dark"], OBS["neg_light"], shade)
                col = rgb_hex(mix_rgb(base_rgb, neg_rgb, neg_highlight))
                w_col = OBS["wire_neg"]
                w_op = wire_opacity * 1.15
            elif z_mid > spike_threshold:
                t_gold = min(1.0, (z_mid - spike_threshold) / max(0.3, spike_max - spike_threshold))
                if t_gold < 0.65:
                    col = rgb_hex(mix_rgb(base_rgb, OBS["gold_rgb"], t_gold / 0.65))
                else:
                    col = rgb_hex(mix_rgb(OBS["gold_rgb"], OBS["hot_rgb"], (t_gold - 0.65) / 0.35))
                w_col = OBS["gold_hot"]
                w_op = wire_opacity * 0.6
            else:
                col = rgb_hex(base_rgb)
                w_col = OBS["wire"]
                w_op = wire_opacity

            q00, d00 = cam.project(p00)
            q10, d10 = cam.project(p10)
            q11, d11 = cam.project(p11)
            q01, d01 = cam.project(p01)
            depth = 0.25 * (d00 + d10 + d11 + d01)

            poly = Polygon(
                q00, q10, q11, q01,
                fill_color=col,
                fill_opacity=fill_opacity,
                stroke_color=w_col,
                stroke_width=0.65,
                stroke_opacity=w_op,
            )
            painter.add(depth, poly, bias=0)


def add_gold_pearl(painter: Painter, cam: ObsidianCamera, p3d: np.ndarray, radius: float = 0.085, color: str = OBS["gold"]) -> None:
    p2d, d = cam.project(p3d)
    halo = Circle(radius=radius * 1.9, fill_color=color, fill_opacity=0.28, stroke_width=0).move_to(p2d)
    core = Dot(p2d, radius=radius, color=OBS["gold_hot"] if color == OBS["gold"] else color)
    painter.add(d + 0.18, halo, bias=4)
    painter.add(d + 0.20, core, bias=5)


def add_curve_3d(
    painter: Painter,
    cam: ObsidianCamera,
    pts_3d: np.ndarray,
    color: str = OBS["cyan"],
    stroke_width: float = 3.2,
    depth_offset: float = 0.12,
    opacity: float = 0.95,
) -> None:
    if len(pts_3d) < 2:
        return
    p2d, depths = cam.project_pts(pts_3d)
    for k in range(len(pts_3d) - 1):
        seg = Line(p2d[k], p2d[k + 1], color=color, stroke_width=stroke_width, stroke_opacity=opacity)
        painter.add(0.5 * (float(depths[k]) + float(depths[k + 1])) + depth_offset, seg, bias=3)


def make_serif_caption(segments: List[Tuple[str, str]], y: float = -5.15, font_size: int = 31) -> VGroup:
    grp = VGroup()
    for txt, col in segments:
        t = Text(txt, font=FONT_SERIF, weight=BOLD, font_size=font_size, color=col)
        grp.add(t)
    grp.arrange(RIGHT, buff=0.16, aligned_edge=DOWN)
    grp.move_to([0.0, y, 0.0])
    if grp.width > 8.1:
        grp.scale_to_fit_width(8.1)
    return grp


def make_math_tag(text: str, y: float = -3.85, color: str = OBS["ink"], font_size: int = 26) -> Text:
    t = Text(text, font=FONT_SERIF, font_size=font_size, color=color).move_to([0.0, y, 0.0])
    if t.width > 8.0:
        t.scale_to_fit_width(8.0)
    return t


def synthesize_dark_ambient_wav(wav_path: str, duration_sec: float, sr: int = 44100) -> None:
    n = int(duration_sec * sr)
    t = np.linspace(0.0, duration_sec, n, endpoint=False)
    chords = [
        [146.83, 220.00, 261.63, 329.63, 349.23],
        [116.54, 174.61, 220.00, 293.66, 349.23],
        [196.00, 233.08, 293.66, 349.23, 440.00],
        [110.00, 164.81, 220.00, 293.66, 329.63],
    ]
    seg = max(4.5, duration_sec / 4.0)
    left = np.zeros(n, dtype=np.float64)
    right = np.zeros(n, dtype=np.float64)
    for idx, freqs in enumerate(chords):
        t0 = idx * seg
        t1 = min(duration_sec, (idx + 1) * seg)
        if t0 >= duration_sec:
            break
        mask = (t >= t0) & (t < t1)
        lt = t[mask] - t0
        env = np.minimum(1.0, lt / 1.1) * np.minimum(1.0, np.maximum(0.0, (t1 - t[mask]) / 1.2))
        sl = np.zeros_like(lt)
        sr_ = np.zeros_like(lt)
        for k, f in enumerate(freqs):
            amp = 0.06 if k < 2 else 0.035
            sl += amp * np.sin(2.0 * math.pi * (f - 0.16) * lt)
            sr_ += amp * np.sin(2.0 * math.pi * (f + 0.16) * lt)
        left[mask] += env * sl
        right[mask] += env * sr_
    fade = np.minimum(1.0, t / 0.8) * np.minimum(1.0, np.maximum(0.0, (duration_sec - t) / 1.2))
    left *= fade
    right *= fade
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    gain = 0.25 / peak
    stereo = np.column_stack([left * gain, right * gain])
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
