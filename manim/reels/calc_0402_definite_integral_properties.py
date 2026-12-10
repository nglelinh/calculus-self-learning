"""Reel 04_02: Tích phân xác định, diện tích có dấu, hàm khả tích và đối xứng."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except


def pill(text, color=GOLD, y=-5.15, size=22):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=23)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


def fit_lbl(lbl, max_w=6.3):
    if lbl.width > max_w:
        lbl.scale_to_fit_width(max_w)
    return lbl


class DefiniteIntegralProperties(Scene):
    def construct(self):
        stars = make_starfield(85, seed=402)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN XÁC ĐỊNH", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Xác Định\n& Tính Chất Hình Học", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Fine partition ||P|| -> 0 & additivity
        act_chip(self, "1 · Phân hoạch mịn ||P|| → 0 & tính cộng tính trên đoạn", CYAN, hold=1.2)
        n_t = ValueTracker(4.0)

        def build_act1():
            nv = int(round(n_t.get_value()))
            g = VGroup()
            orig = np.array([-2.6, -2.0, 0.0])
            sx, sy = 1.65, 0.72
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 4.1, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            dx = 3.0 / nv
            rsum = 0.0
            for i in range(nv):
                x0 = i * dx
                xm = x0 + 0.5 * dx
                h = 0.5 * xm ** 2 + 0.5
                rsum += h * dx
                col = CYAN if xm < 1.5 else MINT
                g.add(Rectangle(width=dx * sx, height=h * sy, color=col, fill_color=col, fill_opacity=0.35, stroke_width=1.0).move_to(orig + [xm * sx, 0.5 * h * sy, 0]))

            xs = np.linspace(0, 3.0, 60)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (0.5 * x ** 2 + 0.5) * sy, 0] for x in xs]))
            lbl = fit_lbl(Text(f"n = {nv} hình chữ nhật  |  ||P|| = {dx:.3f}  |  Tổng ≈ {rsum:.3f}", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("∫_a^b f(x)dx = lim_{||P||→0} Σ f(x_i*)Δx_i = ∫_a^c f + ∫_c^b f", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(n_t.animate.set_value(36.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Signed area vs distance (displacement vs path length)
        act_chip(self, "2 · Diện tích có dấu: ∫ sin x = 0  nhưng  ∫ |sin x| = 4", TEAL, hold=1.2)
        b_t = ValueTracker(0.2)

        def build_act2():
            bv = b_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -0.8, 0.0])
            sx, sy = 0.90, 1.75
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.1, 0], orig + [0, 2.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            if bv > 0.15:
                xs_pos = np.linspace(0, min(bv, np.pi), 35)
                pts_p = [orig + [x * sx, np.sin(x) * sy, 0] for x in xs_pos] + [orig + [min(bv, np.pi) * sx, 0, 0], orig]
                g.add(Polygon(*pts_p, color=CYAN, fill_color=CYAN, fill_opacity=0.38, stroke_width=0))
            if bv > np.pi + 0.05:
                xs_neg = np.linspace(np.pi, bv, 35)
                pts_n = [orig + [x * sx, np.sin(x) * sy, 0] for x in xs_neg] + [orig + [bv * sx, 0, 0], orig + [np.pi * sx, 0, 0]]
                g.add(Polygon(*pts_n, color=CORAL, fill_color=CORAL, fill_opacity=0.40, stroke_width=0))

            xs = np.linspace(0, 2 * np.pi, 70)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.sin(x) * sy, 0] for x in xs]))

            signed_val = 1.0 - np.cos(bv)
            abs_val = (1.0 - np.cos(bv)) if bv <= np.pi else (2.0 + (1.0 + np.cos(bv)))
            lbl = fit_lbl(Text(f"b = {bv:.2f}  |  ∫ sin = {signed_val:.2f}  vs  ∫ |sin| = {abs_val:.2f}", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("|∫_a^b f(x)dx| ≤ ∫_a^b |f(x)|dx  (vùng dương + vùng âm tự triệt tiêu)", color=MINT, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(b_t.animate.set_value(2 * np.pi), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Integrability vs Dirichlet function
        act_chip(self, "3 · Khả tích: gián đoạn hữu hạn ✓  vs  hàm Dirichlet ✗", LAVENDER, hold=1.2)
        mode_t = ValueTracker(0.0)

        def build_act3():
            mv = mode_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.5, 0.0])
            sx, sy = 5.2, 2.5
            g.add(Arrow(orig - [0.3, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            if mv < 1.0:
                g.add(Line(orig, orig + [sx, 0, 0], color=CYAN, stroke_width=4.0))
                g.add(Dot(orig + [0.5 * sx, sy, 0], color=PINK, radius=0.11))
                lbl = fit_lbl(Text("Sửa 1 điểm g(0.5)=1 ⇒ ∫₀¹ g(x)dx vẫn = 0!", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
                g.add(lbl)
            else:
                for i in range(28):
                    x = i / 27.0
                    g.add(Dot(orig + [x * sx, sy, 0], color=CORAL, radius=0.06))
                    g.add(Dot(orig + [(x + 0.015) * sx, 0, 0], color=CYAN, radius=0.06))
                lbl = fit_lbl(Text("Dirichlet D(x): hữu tỷ=1, vô tỷ=0 ⇒ KHÔNG khả tích!", font=SANS, font_size=19, color=CORAL).move_to([0, 2.50, 0]))
                g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Liên tục, đơn điệu hoặc bị chặn với hữu hạn điểm gián đoạn ⇒ khả tích", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.wait(14.0)
        self.play(mode_t.animate.set_value(1.5), run_time=3.0)
        self.wait(15.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~36s): Odd/Even symmetry on [-a, a]
        act_chip(self, "4 · Định lý kẹp & đối xứng chẵn / lẻ trên [−a, a]", PINK, hold=1.2)
        sym_t = ValueTracker(0.1)

        def build_act4():
            av = sym_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.7, 0.0])
            sx, sy = 1.6, 1.4
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.4, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-1.25, 1.25, 65)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (x ** 3) * sy, 0] for x in xs]))

            for x in np.linspace(-av, av, 24):
                col = CYAN if x >= 0 else CORAL
                h = (x ** 3) * sy
                g.add(Rectangle(width=(2 * av / 24) * sx, height=max(abs(h), 0.01), color=col, fill_color=col, fill_opacity=0.38, stroke_width=0).move_to(orig + [x * sx, 0.5 * h, 0]))

            lbl = fit_lbl(Text(f"∫_{{−{av:.2f}}}^{{{av:.2f}}} x³ dx = 0  (dương & âm triệt tiêu)", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Hàm lẻ: ∫_{-a}^a f = 0  |  Hàm chẵn: ∫_{-a}^a f = 2∫₀^a f  |  ∫_{-2}^2 (x³+5) = 20", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(sym_t.animate.set_value(1.15), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Geometric shortcut sqrt(4 - x^2) semicircle
        act_chip(self, "5 · Mẹo hình học: ∫_{-2}^2 √(4−x²) dx = nửa hình tròn = 2π", GOLD, hold=1.2)
        ang_t = ValueTracker(0.05)

        def build_act5():
            th = ang_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sc = 1.45
            g.add(Arrow(orig - [3.4, 0, 0], orig + [3.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 3.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            g.add(Sector(radius=2 * sc, angle=th, start_angle=0, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.5).move_arc_center_to(orig))
            g.add(Arc(radius=2 * sc, start_angle=0, angle=np.pi, color=GOLD, stroke_width=3.8, arc_center=orig))
            area = 0.5 * (2.0 ** 2) * th
            lbl = fit_lbl(Text(f"Góc quét = {th:.2f} rad  ⇒  Diện tích = ½·R²·θ = {area:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("∫_{-2}^2 √(4−x²) dx = ½π(2)² = 2π  |  m(b−a) ≤ ∫_a^b f ≤ M(b−a)", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(ang_t.animate.set_value(np.pi), run_time=19.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
