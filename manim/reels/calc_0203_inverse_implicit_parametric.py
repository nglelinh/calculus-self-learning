"""Reel 02_03: Hàm ngược, hàm ẩn, hàm tham số và đạo hàm logarit."""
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


class InverseImplicitParametric(Scene):
    def construct(self):
        stars = make_starfield(85, seed=203)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐẠO HÀM MỞ RỘNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hàm Ngược, Hàm Ẩn\n& Hàm Tham Số", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Inverse function reflection across y = x
        act_chip(self, "1 · Hàm ngược: đối xứng qua y = x & nghịch đảo hệ số góc", CYAN, hold=1.2)
        x_t = ValueTracker(0.5)

        def build_act1():
            xv = x_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sc = 0.95
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.8, 0], orig + [0, 3.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [-2.5 * sc, -2.5 * sc, 0], orig + [2.5 * sc, 2.5 * sc, 0], color=GOLD, stroke_width=1.8))

            ts = np.linspace(-1.42, 1.42, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [t * sc, (t ** 3 + t) * sc, 0] for t in ts]))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly([orig + [(t ** 3 + t) * sc, t * sc, 0] for t in ts]))

            yv = xv ** 3 + xv
            slope_f = 3 * xv ** 2 + 1
            slope_inv = 1.0 / slope_f
            pf = orig + [xv * sc, yv * sc, 0]
            pi = orig + [yv * sc, xv * sc, 0]
            g.add(DashedLine(pf, pi, color=TEAL, stroke_width=1.5))

            dx = 0.45
            g.add(Line(pf - [dx * sc, dx * slope_f * sc, 0], pf + [dx * sc, dx * slope_f * sc, 0], color=MINT, stroke_width=2.8))
            g.add(Line(pi - [dx * 2.2 * sc, dx * 2.2 * slope_inv * sc, 0], pi + [dx * 2.2 * sc, dx * 2.2 * slope_inv * sc, 0], color=GOLD, stroke_width=2.8))
            g.add(Dot(pf, color=CYAN, radius=0.10), Dot(pi, color=PINK, radius=0.10))

            lbl = fit_lbl(Text(f"f'({xv:.2f}) = {slope_f:.2f}  |  (f⁻¹)'({yv:.2f}) = {slope_inv:.2f}", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("(f⁻¹)'(y) = 1 / f'(x)  |  x=1 ⇒ (f⁻¹)'(2) = 1/4 = 0.25", color=GOLD, size=21)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(x_t.animate.set_value(1.2), run_time=14.0, rate_func=smooth)
        self.play(x_t.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.wait(11.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~35s): Elementary inverse derivatives (arctan)
        act_chip(self, "2 · Đạo hàm hàm ngược sơ cấp: ln x, arcsin x, arctan x", TEAL, hold=1.2)
        u_t = ValueTracker(-2.5)

        def build_act2():
            uv = u_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.2, 0.0])
            sx, sy = 0.85, 1.45
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.4, 0], orig + [0, 2.6, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-3.0, 3.0, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.arctan(x) * sy, 0] for x in xs]))
            g.add(VMobject(color=GOLD, stroke_width=2.8).set_points_smoothly([orig + [x * sx, (1.0 / (1 + x ** 2)) * sy, 0] for x in xs]))

            sl = 1.0 / (1.0 + uv ** 2)
            p1 = orig + [uv * sx, np.arctan(uv) * sy, 0]
            p2 = orig + [uv * sx, sl * sy, 0]
            g.add(DashedLine(p1, p2, color=TEAL, stroke_width=1.5))
            g.add(Line(p1 - [0.6 * sx, 0.6 * sl * sy, 0], p1 + [0.6 * sx, 0.6 * sl * sy, 0], color=PINK, stroke_width=2.8))
            g.add(Dot(p1, color=CYAN, radius=0.09), Dot(p2, color=GOLD, radius=0.09))
            lbl = fit_lbl(Text(f"arctan({uv:.2f})  ⇒  (arctan)' = {sl:.3f}", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("(ln x)'=1/x  |  (arcsin x)'=1/√(1−x²)  |  (arctan x)'=1/(1+x²)", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(u_t.animate.set_value(2.5), run_time=20.0, rate_func=smooth)
        self.wait(11.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Implicit differentiation on Folium of Descartes x^3 + y^3 = 3xy
        act_chip(self, "3 · Đạo hàm hàm ẩn: lá Descartes x³ + y³ = 3xy", LAVENDER, hold=1.2)
        p_t = ValueTracker(0.45)

        def build_act3():
            tv = p_t.get_value()
            g = VGroup()
            orig = np.array([-0.5, -1.1, 0.0])
            sc = 1.15
            g.add(Arrow(orig - [2.4, 0, 0], orig + [3.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.2, 0], orig + [0, 3.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0.05, 4.5, 90)
            pts = [orig + [(3 * t / (1 + t ** 3)) * sc, (3 * t ** 2 / (1 + t ** 3)) * sc, 0] for t in ts]
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))

            xv = 3 * tv / (1 + tv ** 3)
            yv = 3 * tv ** 2 / (1 + tv ** 3)
            denom = yv ** 2 - xv
            slope = (yv - xv ** 2) / denom if abs(denom) > 0.08 else 0.0
            pt = orig + [xv * sc, yv * sc, 0]
            if abs(denom) > 0.08:
                dx = 0.65 / max(1.0, abs(slope))
                g.add(Line(pt - [dx * sc, dx * slope * sc, 0], pt + [dx * sc, dx * slope * sc, 0], color=PINK, stroke_width=3.0))
            g.add(Dot(pt, color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"x={xv:.2f}, y={yv:.2f}  |  dy/dx = (y−x²)/(y²−x) = {slope:+.2f}", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Đạo hàm 2 vế theo x: 3x² + 3y²y' = 3y + 3xy'  ⇒  y' tại (3/2, 3/2) = −1", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(p_t.animate.set_value(1.5), run_time=14.0, rate_func=smooth)
        self.play(p_t.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        self.wait(11.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Parametric cycloid & velocity vector
        act_chip(self, "4 · Hàm tham số: đường xicloit & vectơ vận tốc", PINK, hold=1.2)
        cyc_t = ValueTracker(0.2)

        def build_act4():
            th = cyc_t.get_value()
            g = VGroup()
            orig = np.array([-3.0, -1.6, 0.0])
            sc = 0.92
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0, th, max(4, int(th * 20)))
            pts = [orig + [(t - np.sin(t)) * sc, (1 - np.cos(t)) * sc, 0] for t in ts]
            if len(pts) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(pts))

            center = orig + [th * sc, sc, 0]
            g.add(Circle(radius=sc, color=TEAL, stroke_width=2.2).move_to(center))
            pt = orig + [(th - np.sin(th)) * sc, (1 - np.cos(th)) * sc, 0]
            vx = 1 - np.cos(th)
            vy = np.sin(th)
            g.add(Line(center, pt, color=GOLD, stroke_width=2.0))
            g.add(Arrow(pt, pt + [vx * 0.7, vy * 0.7, 0], color=PINK, stroke_width=3.2, buff=0, max_tip_length_to_length_ratio=0.22))
            g.add(Dot(pt, color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"θ = {th:.2f}  |  v = (1−cosθ, sinθ) = ({vx:.2f}, {vy:.2f})", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("x = r(θ−sinθ), y = r(1−cosθ)  ⇒  dy/dx = sinθ / (1−cosθ)", color=PINK, size=20)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(cyc_t.animate.set_value(2 * np.pi), run_time=20.0, rate_func=linear)
        self.wait(11.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Logarithmic differentiation y = x^x
        act_chip(self, "5 · Đạo hàm logarit: y = x^x & độ co giãn", GOLD, hold=1.2)
        xx_t = ValueTracker(0.15)

        def build_act5():
            xv = xx_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -2.0, 0.0])
            sx, sy = 2.4, 0.85
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.05, 1.95, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([orig + [x * sx, (x ** x) * sy, 0] for x in xs]))
            yv = xv ** xv
            slope = yv * (np.log(xv) + 1.0)
            pt = orig + [xv * sx, yv * sy, 0]
            g.add(Dot(pt, color=GOLD, radius=0.11))
            dx = 0.35
            g.add(Line(pt - [dx * sx, dx * slope * sy, 0], pt + [dx * sx, dx * slope * sy, 0], color=PINK, stroke_width=3.0))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  (x^x)' = x^x(ln x + 1) = {slope:+.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("ln y = x ln x  ⇒  y'/y = ln x + 1  |  cực tiểu tại x = 1/e ≈ 0.368", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(xx_t.animate.set_value(1.8), run_time=18.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
