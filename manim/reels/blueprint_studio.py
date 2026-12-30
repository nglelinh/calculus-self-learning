"""Engineering Blueprint Technical Drawing Studio Engine (9:16 vertical, 1080x1920).

Inspired by live cyanotype / architectural engineering blueprint math videos:
- Deep Prussian blueprint paper (#0F2B4C) with subtle drafting grid & mottled vignette
- Double architectural white border frame with alignment crosshairs & title-block tag
- Crisp chalk-white (#E8F1FA) & ice-cyan (#7DD3FC) technical diagrams drawn live
- Warm blueprint amber (#FBBF24) accents for highlighted paths, loops & key takeaways
- Boxed equation plates, schematic flowcharts, and calm stereo synth ambient audio
"""
from __future__ import annotations

import math
import wave
import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Dot,
    Line,
    MarkupText,
    Rectangle,
    RoundedRectangle,
    Scene,
    Text,
    VGroup,
    config,
)

FONT_MONO = "DejaVu Sans Mono"
FONT_SANS = "Inter"
FONT_SERIF = "DejaVu Serif"

BP = {
    "bg": "#0F2B4C",
    "bg_deep": "#0A1E38",
    "grid_minor": "#1B426E",
    "grid_major": "#265588",
    "frame": "#CFE3F7",
    "ink": "#EEF6FF",
    "muted": "#94B8DC",
    "cyan": "#7DD3FC",
    "amber": "#FBBF24",
    "coral": "#F87171",
    "box_fill": "#12345B",
}


def setup_blueprint_canvas(scene: Scene, tag: str = "GIẢI TÍCH VECTƠ") -> VGroup:
    """Configure 9:16 canvas and add the architectural blueprint background & double border."""
    config.pixel_width = 1080
    config.pixel_height = 1920
    config.frame_width = 9.0
    config.frame_height = 16.0
    scene.camera.background_color = BP["bg"]

    bg = VGroup()

    # Subtle drafting grid
    for x in np.arange(-4.0, 4.01, 0.5):
        is_maj = abs(x - round(x)) < 1e-6
        bg.add(
            Line(
                [float(x), -7.5, 0.0],
                [float(x), 7.5, 0.0],
                color=BP["grid_major"] if is_maj else BP["grid_minor"],
                stroke_width=0.9 if is_maj else 0.45,
                stroke_opacity=0.45 if is_maj else 0.28,
            )
        )
    for y in np.arange(-7.5, 7.51, 0.5):
        is_maj = abs(y - round(y)) < 1e-6
        bg.add(
            Line(
                [-4.2, float(y), 0.0],
                [4.2, float(y), 0.0],
                color=BP["grid_major"] if is_maj else BP["grid_minor"],
                stroke_width=0.9 if is_maj else 0.45,
                stroke_opacity=0.45 if is_maj else 0.28,
            )
        )

    # Double architectural border frame
    outer = Rectangle(width=8.45, height=15.35, stroke_color=BP["frame"], stroke_width=1.6, stroke_opacity=0.72, fill_opacity=0)
    inner = Rectangle(width=8.25, height=15.15, stroke_color=BP["frame"], stroke_width=0.8, stroke_opacity=0.42, fill_opacity=0)
    bg.add(outer, inner)

    # Mid-edge alignment crosshairs
    for cx, cy in [(-4.125, 0.0), (4.125, 0.0), (0.0, 7.575), (0.0, -7.575)]:
        bg.add(Circle(radius=0.11, stroke_color=BP["frame"], stroke_width=0.9, stroke_opacity=0.55).move_to([cx, cy, 0]))
        bg.add(Line([cx - 0.18, cy, 0], [cx + 0.18, cy, 0], stroke_color=BP["frame"], stroke_width=0.8, stroke_opacity=0.55))
        bg.add(Line([cx, cy - 0.18, 0], [cx, cy + 0.18, 0], stroke_color=BP["frame"], stroke_width=0.8, stroke_opacity=0.55))

    # Bottom-left blueprint stamp plate
    stamp_txt = Text(tag, font=FONT_MONO, font_size=16, color=BP["muted"])
    stamp_box = Rectangle(
        width=stamp_txt.width + 0.36,
        height=0.40,
        stroke_color=BP["frame"],
        stroke_width=0.9,
        stroke_opacity=0.6,
        fill_color=BP["bg_deep"],
        fill_opacity=0.75,
    )
    stamp = VGroup(stamp_box, stamp_txt).move_to([-4.05 + stamp_box.width / 2.0, -7.28, 0.0])
    bg.add(stamp)

    scene.add(bg)
    return bg


def make_blueprint_header(kicker: str, title: str, y: float = 6.35) -> VGroup:
    k = Text(kicker, font=FONT_MONO, font_size=20, color=BP["cyan"])
    t = Text(title, font=FONT_SANS, weight=BOLD, font_size=36, color=BP["ink"])
    if t.width > 7.6:
        t.scale_to_fit_width(7.6)
    rule = Line([-3.6, 0, 0], [3.6, 0, 0], stroke_color=BP["frame"], stroke_width=1.0, stroke_opacity=0.55)
    grp = VGroup(k, t, rule).arrange(DOWN, buff=0.14).move_to([0.0, y, 0.0])
    return grp


def make_equation_plate(eq_text: str, sub_text: str = "", y: float = -4.2, accent: str = BP["amber"], use_markup: bool = True) -> VGroup:
    if use_markup:
        eq = MarkupText(eq_text, font=FONT_SERIF, font_size=30, color=BP["ink"])
    else:
        eq = Text(eq_text, font=FONT_SERIF, weight=BOLD, font_size=30, color=BP["ink"])
    if eq.width > 7.2:
        eq.scale_to_fit_width(7.2)
    items = [eq]
    if sub_text:
        sub = Text(sub_text, font=FONT_SANS, font_size=20, color=BP["muted"])
        if sub.width > 7.2:
            sub.scale_to_fit_width(7.2)
        items.append(sub)
    inner = VGroup(*items).arrange(DOWN, buff=0.12)
    box = RoundedRectangle(
        corner_radius=0.08,
        width=max(inner.width + 0.65, 5.6),
        height=inner.height + 0.42,
        stroke_color=accent,
        stroke_width=1.8,
        fill_color=BP["bg_deep"],
        fill_opacity=0.82,
    )
    return VGroup(box, inner).move_to([0.0, y, 0.0])


def make_blueprint_caption(text: str, y: float = -6.15, color: str = BP["ink"]) -> Text:
    t = Text(text, font=FONT_SANS, weight=BOLD, font_size=26, color=color).move_to([0.0, y, 0.0])
    if t.width > 7.7:
        t.scale_to_fit_width(7.7)
    return t


def make_vector_arrow(start: np.ndarray, vec: np.ndarray, color: str = BP["ink"], stroke_width: float = 1.6, opacity: float = 0.85) -> VGroup:
    """Lightweight crisp blueprint arrow with chevron tip."""
    end = start + vec
    L = float(np.linalg.norm(vec))
    if L < 1e-4:
        return VGroup()
    u = vec / L
    perp = np.array([-u[1], u[0], 0.0])
    hl = min(0.11, 0.35 * L)
    hw = hl * 0.55
    shaft = Line(start, end, color=color, stroke_width=stroke_width, stroke_opacity=opacity)
    p1 = end - u * hl + perp * hw
    p2 = end - u * hl - perp * hw
    head = VGroup(
        Line(p1, end, color=color, stroke_width=stroke_width, stroke_opacity=opacity),
        Line(p2, end, color=color, stroke_width=stroke_width, stroke_opacity=opacity),
    )
    return VGroup(shaft, head)


def synthesize_blueprint_ambient_wav(wav_path: str, duration_sec: float, sr: int = 44100) -> None:
    """Synthesize a clean, calm technical-studio stereo pad (Cadd9 -> Am7 -> Fmaj7 -> G6)."""
    n = int(duration_sec * sr)
    t = np.linspace(0.0, duration_sec, n, endpoint=False)
    chords = [
        [130.81, 196.00, 246.94, 293.66, 329.63],  # Cadd9
        [110.00, 164.81, 196.00, 261.63, 329.63],  # Am7
        [174.61, 220.00, 261.63, 329.63, 392.00],  # Fmaj7
        [196.00, 246.94, 293.66, 329.63, 392.00],  # G6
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
        env = np.minimum(1.0, lt / 1.0) * np.minimum(1.0, np.maximum(0.0, (t1 - t[mask]) / 1.1))
        sl = np.zeros_like(lt)
        sr_ = np.zeros_like(lt)
        for k, f in enumerate(freqs):
            amp = 0.055 if k < 2 else 0.032
            sl += amp * np.sin(2.0 * math.pi * (f - 0.14) * lt)
            sr_ += amp * np.sin(2.0 * math.pi * (f + 0.14) * lt)
        left[mask] += env * sl
        right[mask] += env * sr_

    fade = np.minimum(1.0, t / 0.8) * np.minimum(1.0, np.maximum(0.0, (duration_sec - t) / 1.2))
    left *= fade
    right *= fade
    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-6)
    gain = 0.24 / peak
    stereo = np.column_stack([left * gain, right * gain])
    pcm = np.clip(stereo * 32767.0, -32768, 32767).astype(np.int16)
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())
