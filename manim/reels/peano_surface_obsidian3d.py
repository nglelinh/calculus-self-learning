"""The Peano Surface f(x, y) = (y - x^2)(y - 3x^2) — Obsidian Reflective 3D Proof (9:16, 1080x1920).

Visual proof inspired by the 3D Peano surface counterexample:
  Act 1: 3D Peano landscape with cyan straight-line rays radiating uphill from (0, 0)
  Act 2: 2D cross-section slice along straight line y = 0.6x showing local minimum at 0
  Act 3: Reveal the hidden crimson negative channel (x^2 < y < 3x^2) & curve y = 2x^2 plunging downhill
  Act 4: Top-down orbital view of the crimson channel + numerical comparison at x = 0.1
  Act 5: 1899 Giuseppe Peano tribute & Hessian-inconclusive takeaway
"""
from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    Scene,
    Text,
    VGroup,
    VMobject,
    ValueTracker,
    smooth,
)

from obsidian_studio_3d import (
    FONT_SERIF,
    OBS,
    ObsidianCamera,
    Painter,
    add_curve_3d,
    add_gold_pearl,
    add_obsidian_mesh,
    add_reflective_floor_grid,
    bind_clean_redraw,
    make_math_tag,
    make_serif_caption,
    setup_obsidian_canvas,
)

# ==================== MATH SELF-VERIFICATION ====================
def peano_raw(x: float, y: float) -> float:
    return (y - x * x) * (y - 3.0 * x * x)

assert abs(peano_raw(0.0, 0.0)) < 1e-12
# Along straight line y = x at x = 0.1: (0.09)(0.07) = +0.0063
assert abs(peano_raw(0.1, 0.1) - 0.0063) < 1e-12
# Along parabolic channel y = 2x^2 at x = 0.1: (0.01)(-0.01) = -0.0001
assert abs(peano_raw(0.1, 0.02) - (-0.0001)) < 1e-12
# Along y = 2x^2 for any x != 0: f(x, 2x^2) = -x^4 < 0
for xv in (0.05, 0.2, 0.5):
    assert abs(peano_raw(xv, 2.0 * xv * xv) - (-(xv ** 4))) < 1e-12


def peano_display_z(x: float, y: float) -> float:
    """Sign-preserving compressed vertical scale so the shallow negative channel is clearly visible."""
    val = peano_raw(x, y)
    # Preserve sign: 0 stays 0, higher stays higher, shallow negative trench is amplified cleanly
    if val >= 0.0:
        return 1.35 * math.tanh(0.85 * (val ** 0.55))
    return -1.05 * math.tanh(2.1 * ((-val) ** 0.45))


class PeanoSurfaceObsidian3D(Scene):
    def construct(self) -> None:
        setup_obsidian_canvas(self)

        cam = ObsidianCamera(azimuth=-0.72, elevation=0.46, scale=1.78, origin_2d=(0.0, 1.05))
        az_t = ValueTracker(-0.72)
        el_t = ValueTracker(0.46)
        show_rays = ValueTracker(1.0)
        neg_hl = ValueTracker(0.0)
        show_parabola = ValueTracker(0.0)
        world_op = ValueTracker(1.0)

        R_DOM = 1.15
        u_vals = np.linspace(0.03, R_DOM, 18)
        v_vals = np.linspace(0.0, 2.0 * math.pi, 48)

        world = VGroup()

        def build_world():
            if float(world_op.get_value()) < 0.03:
                return []
            cam.set_view(
                azimuth=float(az_t.get_value()),
                elevation=float(el_t.get_value()),
                scale=1.78,
                origin_2d=(0.0, 1.05),
            )
            painter = Painter()
            add_reflective_floor_grid(painter, cam, extent=1.9, step=0.48, z_floor=-0.95)

            def surf_fn(r: float, th: float) -> np.ndarray:
                x, y = r * math.cos(th), r * math.sin(th)
                return np.array([x, y, peano_display_z(x, y)], dtype=float)

            add_obsidian_mesh(
                painter,
                cam,
                u_vals=u_vals,
                v_vals=v_vals,
                surf_fn=surf_fn,
                neg_highlight=float(neg_hl.get_value()),
                fill_opacity=0.88,
                wire_opacity=0.22,
                reflect=True,
                z_floor=-0.95,
            )

            # Cyan straight-line rays radiating uphill out of (0, 0)
            sr = float(show_rays.get_value())
            if sr > 0.04:
                for ang in np.linspace(0.0, 2.0 * math.pi, 10, endpoint=False):
                    rs = np.linspace(0.0, 0.78, 22)
                    pts = np.array(
                        [[r * math.cos(ang), r * math.sin(ang), peano_display_z(r * math.cos(ang), r * math.sin(ang)) + 0.03]
                         for r in rs]
                    )
                    add_curve_3d(painter, cam, pts, color=OBS["cyan"], stroke_width=2.6, depth_offset=0.14, opacity=0.90 * sr)

            # Hidden parabolic valley y = 2x^2 + boundary parabolas y = x^2, y = 3x^2
            sp = float(show_parabola.get_value())
            if sp > 0.04:
                xs = np.linspace(-0.74, 0.74, 44)
                # Center downhill curve y = 2x^2 (crimson/amber glowing)
                pts_mid = np.array([[x, 2.0 * x * x, peano_display_z(x, 2.0 * x * x) + 0.04] for x in xs if (x * x + (2 * x * x) ** 2) <= R_DOM * R_DOM])
                add_curve_3d(painter, cam, pts_mid, color=OBS["gold"], stroke_width=4.0, depth_offset=0.20, opacity=sp)
                # Boundary zero-level parabolas y = x^2 and y = 3x^2
                for k_par in (1.0, 3.0):
                    pts_b = np.array([[x, k_par * x * x, 0.025] for x in xs if (x * x + (k_par * x * x) ** 2) <= R_DOM * R_DOM])
                    add_curve_3d(painter, cam, pts_b, color="#FCA5A5", stroke_width=2.2, depth_offset=0.16, opacity=0.85 * sp)

            # Gold pearl at origin (0, 0, 0)
            add_gold_pearl(painter, cam, np.array([0.0, 0.0, 0.02]), radius=0.085)

            return painter.sorted_mobjects()

        bind_clean_redraw(world, build_world)
        self.add(world)

        cur_tag = make_math_tag("f(x, y)  =  (y − x²)(y − 3x²)", y=-2.85, color=OBS["ink"], font_size=28)
        cur_cap = make_serif_caption(
            [("Mọi tia thẳng từ (0, 0) đều ", OBS["ink"]), ("đi lên dốc.", OBS["cyan"])],
            y=-5.55,
        )
        self.add(cur_tag, cur_cap)

        def swap_caption(segs):
            nonlocal cur_cap
            nxt = make_serif_caption(segs, y=-5.55)
            self.play(FadeOut(cur_cap, run_time=0.25), FadeIn(nxt, run_time=0.30))
            cur_cap = nxt

        # ==================== ACT 1: 3D Peano landscape + straight uphill rays ====================
        self.play(az_t.animate.set_value(-0.22), run_time=3.6, rate_func=smooth)

        # ==================== ACT 2: 2D Cross-Section Slice along y = 0.6x ====================
        swap_caption([("Cắt theo mọi đường thẳng y = mx: ", OBS["ink"]), ("đều là cực tiểu!", OBS["cyan"])])
        world_op.set_value(0.0)

        # Build crisp 2D cross-section graph (white on obsidian, matching reference)
        ax_origin = np.array([0.0, 0.65, 0.0])
        x_ax = Line(ax_origin + LEFT * 3.2, ax_origin + RIGHT * 3.2, color=OBS["muted"], stroke_width=1.8)
        y_ax = Line(ax_origin + DOWN * 0.65, ax_origin + UP * 3.7, color=OBS["muted"], stroke_width=1.8)
        y_lbl = Text("độ cao f", font=FONT_SERIF, font_size=20, color=OBS["muted"]).next_to(y_ax.get_end(), RIGHT, buff=0.14)
        x_lbl = Text("dọc theo đường thẳng y = 0,6x", font=FONT_SERIF, font_size=19, color=OBS["muted"]).next_to(x_ax, DOWN, buff=0.24)

        # Mini top-left direction inset
        inset_c = np.array([-2.95, 4.15, 0.0])
        inset_ring = Circle(radius=0.58, stroke_color=OBS["grid"], stroke_width=1.6).move_to(inset_c)
        inset_line = Line(inset_c + np.array([-0.48, -0.29, 0]), inset_c + np.array([0.48, 0.29, 0]), color=OBS["cyan"], stroke_width=2.6)
        inset_lbl = Text("y = 0,6x", font=FONT_SERIF, font_size=22, color=OBS["cyan"]).next_to(inset_ring, RIGHT, buff=0.18)

        # Plot true values of f(x, 0.6x) = (0.6x - x^2)(0.6x - 3x^2) for x in [-0.22, 0.22] (all >= 0 near 0!)
        xs2 = np.linspace(-0.18, 0.18, 80)
        pts2 = []
        for x in xs2:
            yv = peano_raw(x, 0.6 * x)
            sx = ax_origin[0] + (x / 0.18) * 2.8
            sy = ax_origin[1] + min(3.3, yv * 90.0)
            pts2.append([sx, sy, 0.0])
        curve2d = VMobject(stroke_color="#FFFFFF", stroke_width=3.6)
        curve2d.set_points_smoothly(pts2)
        dot0 = Dot(ax_origin, radius=0.08, color=OBS["gold"])

        eq_slice = VGroup(
            Text("f(0, y) = y²  ≥  0        f(x, 0) = 3x⁴  ≥  0", font=FONT_SERIF, font_size=22, color=OBS["ink"]),
            Text("f(x, mx) = (mx − x²)(mx − 3x²) > 0   gần 0", font=FONT_SERIF, weight=BOLD, font_size=23, color=OBS["cyan"]),
        ).arrange(DOWN, buff=0.18).move_to([0.0, -4.05, 0.0])

        slice_grp = VGroup(x_ax, y_ax, y_lbl, x_lbl, inset_ring, inset_line, inset_lbl, curve2d, dot0, eq_slice)
        self.play(FadeIn(VGroup(x_ax, y_ax, y_lbl, x_lbl, inset_ring, inset_line, inset_lbl)), run_time=0.7)
        self.play(Create(curve2d), FadeIn(dot0), FadeIn(eq_slice), run_time=1.6)
        self.wait(1.6)
        self.play(FadeOut(slice_grp), run_time=0.5)

        # ==================== ACT 3: Reveal Hidden Crimson Negative Channel ====================
        world_op.set_value(1.0)
        swap_caption([("Nhưng ẩn giữa hai parabol là ", OBS["ink"]), ("rãnh đỏ đi xuống!", OBS["crimson"])])
        eq_neg = Text("f(x, 2x²)  =  (x²)(−x²)  =  −x⁴  <  0", font=FONT_SERIF, weight=BOLD, font_size=27, color=OBS["crimson"]).move_to([0.0, -3.75, 0.0])

        self.play(
            show_rays.animate.set_value(0.0),
            neg_hl.animate.set_value(1.0),
            show_parabola.animate.set_value(1.0),
            az_t.animate.set_value(0.45),
            el_t.animate.set_value(0.58),
            FadeIn(eq_neg),
            run_time=3.8,
            rate_func=smooth,
        )
        self.wait(0.8)

        # ==================== ACT 4: Top-down orbital view + numerical comparison ====================
        swap_caption([("Đi theo y = 2x²: ", OBS["ink"]), ("tụt dốc ngay từ bước đầu!", OBS["gold"])])
        num_card = VGroup(
            Text("Tại x = 0,1:", font=FONT_SERIF, font_size=21, color=OBS["muted"]),
            Text("đường thẳng y = x  →  +0,0063", font=FONT_SERIF, font_size=22, color=OBS["cyan"]),
            Text("đường cong y = 2x²  →  −0,0001", font=FONT_SERIF, weight=BOLD, font_size=22, color=OBS["gold"]),
        ).arrange(DOWN, buff=0.11).move_to([0.0, -4.55, 0.0])

        self.play(
            el_t.animate.set_value(1.02),
            az_t.animate.set_value(1.15),
            FadeIn(num_card),
            run_time=3.8,
            rate_func=smooth,
        )
        self.wait(1.2)

        # ==================== ACT 5: 1899 Giuseppe Peano Tribute ====================
        self.play(FadeOut(VGroup(eq_neg, num_card, cur_tag)), run_time=0.4)
        tribute = VGroup(
            Text("1899", font=FONT_SERIF, font_size=26, color=OBS["gold"]),
            Text("Giuseppe Peano", font=FONT_SERIF, weight=BOLD, font_size=38, color=OBS["ink"]),
            Text("Phản ví dụ kinh điển khi det H(0, 0) = 0", font=FONT_SERIF, font_size=22, color=OBS["muted"]),
        ).arrange(DOWN, buff=0.16).move_to([0.0, -3.75, 0.0])

        swap_caption([("Mọi tia thẳng đều đi lên — nhưng (0, 0) ", OBS["ink"]), ("KHÔNG là cực tiểu!", OBS["gold"])])
        self.play(
            el_t.animate.set_value(0.48),
            az_t.animate.set_value(1.72),
            FadeIn(tribute),
            run_time=3.4,
            rate_func=smooth,
        )
        self.wait(1.6)
