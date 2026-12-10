"""Reel 02_04: Đạo hàm cấp cao, quy tắc Leibniz, vi phân và xấp xỉ tuyến tính."""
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


class HigherDerivLinearApprox(Scene):
    def construct(self):
        stars = make_starfield(85, seed=204)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · VI PHÂN & XẤP XỈ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đạo Hàm Cấp Cao &\nXấp Xỉ Tuyến Tính", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Linear approximation L(x) = f(a) + f'(a)(x - a)
        act_chip(self, "1 · Xấp xỉ tuyến tính L(x): biến đường cong thành thẳng", CYAN, hold=1.2)
        x_t = ValueTracker(4.8)

        def build_act1():
            xv = x_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -2.0, 0.0])
            sx, sy = 0.85, 1.35
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 4.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.2, 6.2, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([orig + [x * sx, np.sqrt(x) * sy, 0] for x in xs]))
            g.add(Line(orig + [1.2 * sx, (2.0 + 0.25 * (1.2 - 4.0)) * sy, 0],
                       orig + [6.2 * sx, (2.0 + 0.25 * (6.2 - 4.0)) * sy, 0], color=PINK, stroke_width=2.8))

            lx = 2.0 + 0.25 * (xv - 4.0)
            fx = np.sqrt(xv)
            p_f = orig + [xv * sx, fx * sy, 0]
            p_l = orig + [xv * sx, lx * sy, 0]
            g.add(Dot(orig + [4.0 * sx, 2.0 * sy, 0], color=GOLD, radius=0.09))
            g.add(Dot(p_f, color=CYAN, radius=0.09), Dot(p_l, color=PINK, radius=0.09))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  L = {lx:.4f}  vs  √x = {fx:.4f} (lệch {abs(lx-fx):.5f})", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("L(x) = f(a) + f'(a)(x−a)  |  L(4.1) = 2.025  vs  √4.1 ≈ 2.02485", color=GOLD, size=21)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(x_t.animate.set_value(4.10), run_time=19.0, rate_func=smooth)
        self.wait(13.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Curvature f'' determines sign & O(h^2) error
        act_chip(self, "2 · Độ cong f'' quy định dấu và tốc độ sai số O(h²)", TEAL, hold=1.2)
        h2_t = ValueTracker(1.0)

        def build_act2():
            hv = h2_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -2.2, 0.0])
            sx, sy = 4.4, 220.0
            g.add(Arrow(orig, orig + [5.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            hs = np.linspace(0.01, 1.05, 50)
            g.add(DashedLine(orig + [0.01 * sx, 0.0156 * 0.01 * sy, 0], orig + [1.05 * sx, 0.0156 * 1.05 * sy, 0], color=TEAL, stroke_width=2.0))
            g.add(VMobject(color=PINK, stroke_width=3.8).set_points_smoothly([orig + [h * sx, ((1 / 64.0) * h ** 2) * sy, 0] for h in hs]))

            err_h = (2.0 + 0.25 * hv) - np.sqrt(4.0 + hv)
            pt = orig + [hv * sx, min(err_h * sy, 4.0), 0]
            g.add(Dot(pt, color=GOLD, radius=0.11))
            lbl = fit_lbl(Text(f"h = {hv:.2f}  ⇒  sai số ≈ {err_h:.6f}  (giảm 10× bước → 100×)", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("f''(4) < 0 ⇒ L(x) > √x  |  |L − f| ≈ ½|f''(a)|h² = (1/64)h²", color=MINT, size=21)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(h2_t.animate.set_value(0.10), run_time=12.0, rate_func=smooth)
        self.play(h2_t.animate.set_value(0.01), run_time=9.0, rate_func=smooth)
        self.wait(11.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): sin(31 deg) via tangent at 30 deg
        act_chip(self, "3 · Tính nhẩm sin 31° từ tiếp tuyến tại 30° (π/6)", LAVENDER, hold=1.2)
        deg_t = ValueTracker(30.0)

        def build_act3():
            dg = deg_t.get_value()
            rad = np.deg2rad(dg)
            rad0 = np.pi / 6.0
            approx = 0.5 + (np.sqrt(3) / 2.0) * (rad - rad0)
            exact = np.sin(rad)
            g = VGroup()
            orig = np.array([-2.8, -2.0, 0.0])
            sx, sy = 3.2, 4.2
            g.add(Arrow(orig, orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.05, 1.55, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.sin(x) * sy, 0] for x in xs]))
            g.add(Line(orig + [0.1 * sx, (0.5 + np.cos(rad0) * (0.1 - rad0)) * sy, 0],
                       orig + [1.45 * sx, (0.5 + np.cos(rad0) * (1.45 - rad0)) * sy, 0], color=PINK, stroke_width=2.8))

            g.add(Dot(orig + [rad0 * sx, 0.5 * sy, 0], color=GOLD, radius=0.09))
            g.add(Dot(orig + [rad * sx, exact * sy, 0], color=PINK, radius=0.10))
            lbl = fit_lbl(Text(f"góc = {dg:.1f}°  |  L = {approx:.5f}  vs  sin = {exact:.5f}", font=SANS, font_size=21, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("sin 31° ≈ 0.5 + (√3/2)(π/180) ≈ 0.51511  (đúng: 0.51504)", color=LAVENDER, size=21)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(deg_t.animate.set_value(45.0), run_time=10.0, rate_func=smooth)
        self.play(deg_t.animate.set_value(31.0), run_time=10.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Higher-order derivatives & Leibniz rule
        act_chip(self, "4 · Đạo hàm cấp cao & quy tắc Leibniz cho (x² e^x)⁽ⁿ⁾", PINK, hold=1.2)
        n_t = ValueTracker(0.0)

        def build_act4():
            nv = int(round(n_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.8, 0.0])
            sx, sy = 1.2, 0.25
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-2.2, 1.4, 60)
            pts = [orig + [x * sx, min(((x ** 2 + 2 * nv * x + nv * (nv - 1)) * np.exp(x) / max(1, nv * 3 + 1)) * sy, 3.8), 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Cấp n = {nv}  ⇒  f⁽ⁿ⁾(x) = (x² + {2*nv}x + {nv*(nv-1)}) e^x", font=SANS, font_size=21, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Leibniz: (x²e^x)⁽¹⁰⁾ = (x² + 20x + 90)e^x  (chỉ giữ 3 số hạng!)", color=PINK, size=21)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(n_t.animate.set_value(10.0), run_time=20.0, rate_func=linear)
        self.wait(11.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~35s): Error propagation dV/V = 3 dr/r
        act_chip(self, "5 · Lan truyền sai số: hình cầu & con lắc đơn", GOLD, hold=1.2)
        dr_t = ValueTracker(0.05)

        def build_act5():
            drv = dr_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.5, 0.0])
            r0 = 1.65
            g.add(Circle(radius=r0, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=3.2).move_to(c))
            g.add(Circle(radius=r0 * (1.0 + drv * 0.45), color=PINK, stroke_width=2.4).move_to(c))
            g.add(Arrow(c, c + [r0, 0, 0], color=GOLD, stroke_width=2.6, buff=0, max_tip_length_to_length_ratio=0.12))
            rel_r = drv
            rel_v = 3.0 * rel_r
            dv = 4.0 * np.pi * 100.0 * (drv * 0.1)
            lbl1 = fit_lbl(Text(f"r = 10 cm, dr = {drv*0.1:.3f} cm ({rel_r:.2f}%)", font=SANS, font_size=21, color=CYAN).move_to([0, 2.65, 0]))
            lbl2 = fit_lbl(Text(f"dV ≈ {dv:.1f} cm³  ⇒  dV/V = 3·(dr/r) = {rel_v:.2f}%", font=SANS, font_size=21, color=PINK).move_to([0, 2.15, 0]))
            g.add(lbl1, lbl2)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("V = (4/3)πr³ ⇒ dV/V = 3(dr/r)  |  Con lắc g ∝ T⁻² ⇒ 1% T gây 2% g", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(dr_t.animate.set_value(0.20), run_time=10.0, rate_func=smooth)
        self.play(dr_t.animate.set_value(0.10), run_time=9.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
