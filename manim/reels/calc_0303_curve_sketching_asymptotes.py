"""Reel 03_03: Khảo sát hàm số, tiệm cận đứng, tiệm cận xiên và điểm uốn."""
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


class CurveSketchingAsymptotes(Scene):
    def construct(self):
        stars = make_starfield(85, seed=303)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · KHẢO SÁT HÀM SỐ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Khảo Sát Hàm Số\n& Tiệm Cận Đồ Thị", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Viewing window trap on f(x) = x^2 / (x - 1)
        act_chip(self, "1 · Bẫy khung nhìn: f(x) = x²/(x − 1) khi phóng to hay thu nhỏ", CYAN, hold=1.2)
        span_t = ValueTracker(25.0)

        def build_act1():
            sp = span_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.8, 0.0])
            sx, sy = 3.0 / sp, 3.0 / sp
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.4, 0], orig + [0, 2.6, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [1.0 * sx, -2.3, 0], orig + [1.0 * sx, 2.5, 0], color=CORAL, stroke_width=1.8))
            g.add(DashedLine(orig + [-sp * 0.9 * sx, (-sp * 0.9 + 1) * sy, 0], orig + [sp * 0.9 * sx, (sp * 0.9 + 1) * sy, 0], color=GOLD, stroke_width=1.8))

            xs1 = np.linspace(-sp * 0.9, 0.85, 45)
            xs2 = np.linspace(1.15, sp * 0.9, 45)
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [x * sx, np.clip((x ** 2 / (x - 1)) * sy, -2.3, 2.5), 0] for x in xs1]))
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [x * sx, np.clip((x ** 2 / (x - 1)) * sy, -2.3, 2.5), 0] for x in xs2]))
            g.add(Dot(orig, color=MINT, radius=0.09), Dot(orig + [2.0 * sx, 4.0 * sy, 0], color=PINK, radius=0.09))
            lbl = fit_lbl(Text(f"Khung nhìn [−{sp:.1f}, {sp:.1f}]  |  Cực trị: (0,0) & (2,4)", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("TCĐ x = 1, TCX y = x + 1  (khung quá rộng làm mất hố cực trị!)", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(span_t.animate.set_value(5.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): 4-layer survey on f(x) = x + 1/x
        act_chip(self, "2 · Khảo sát 4 lớp trên f(x) = x + 1/x", TEAL, hold=1.2)
        x2_t = ValueTracker(-2.5)

        def build_act2():
            xv = x2_t.get_value()
            if abs(xv) < 0.25:
                xv = 0.28 if xv >= 0 else -0.28
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 0.85, 0.65
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.3, 0], orig + [0, 2.6, 0], color=CORAL, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [-3.0 * sx, -3.0 * sy, 0], orig + [3.0 * sx, 3.0 * sy, 0], color=GOLD, stroke_width=1.8))

            for xs in [np.linspace(-3.0, -0.32, 45), np.linspace(0.32, 3.0, 45)]:
                g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.clip((x + 1 / x) * sy, -2.2, 2.5), 0] for x in xs]))

            g.add(Dot(orig + [1.0 * sx, 2.0 * sy, 0], color=MINT, radius=0.09))
            g.add(Dot(orig + [-1.0 * sx, -2.0 * sy, 0], color=MINT, radius=0.09))
            yv = xv + 1.0 / xv
            sl = 1.0 - 1.0 / (xv ** 2)
            pt = orig + [xv * sx, np.clip(yv * sy, -2.2, 2.5), 0]
            g.add(Dot(pt, color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  f'(x) = 1 − 1/x² = {sl:+.2f}", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("TCĐ x=0, TCX y=x  |  Cực tiểu (1, 2), cực đại (−1, −2)", color=TEAL, size=21)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(x2_t.animate.set_value(-0.35), run_time=8.0, rate_func=smooth)
        self.play(x2_t.animate.set_value(3.4), run_time=12.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~35s): Two distinct slant asymptotes sqrt(x^2 + 2x)
        act_chip(self, "3 · Hai tiệm cận xiên khác nhau ở +∞ và −∞", LAVENDER, hold=1.2)
        xr_t = ValueTracker(-5.5)

        def build_act3():
            xv = xr_t.get_value()
            if -2.0 < xv < 0.0:
                xv = 0.05
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sx, sy = 0.45, 0.45
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs_l = np.linspace(-6.0, -2.02, 45)
            xs_r = np.linspace(0.02, 5.5, 45)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.sqrt(x ** 2 + 2 * x) * sy, 0] for x in xs_l]))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.sqrt(x ** 2 + 2 * x) * sy, 0] for x in xs_r]))
            g.add(DashedLine(orig + [-1.0 * sx, 0, 0], orig + [5.5 * sx, 6.5 * sy, 0], color=GOLD, stroke_width=1.8))
            g.add(DashedLine(orig + [-1.0 * sx, 0, 0], orig + [-6.0 * sx, 5.0 * sy, 0], color=PINK, stroke_width=1.8))

            yv = np.sqrt(max(0.0, xv ** 2 + 2 * xv))
            asym = (xv + 1.0) if xv >= 0 else (-xv - 1.0)
            g.add(Dot(orig + [xv * sx, yv * sy, 0], color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  √(x²+2x) = {yv:.2f}  vs  TCX = {asym:.2f}", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("f(x)=√(x²+2x): x→+∞ ⇒ y=x+1  |  x→−∞ ⇒ y=−x−1", color=LAVENDER, size=21)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(xr_t.animate.set_value(5.5), run_time=20.0, rate_func=smooth)
        self.wait(11.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Inflection points & concavity of x e^(-x^2 / 2)
        act_chip(self, "4 · Điểm uốn & độ lõm trên f(x) = x e^(−x²/2)", PINK, hold=1.2)
        xi_t = ValueTracker(-2.8)

        def build_act4():
            xv = xi_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.8, 0.0])
            sx, sy = 1.0, 2.4
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.0, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-3.0, 3.0, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (x * np.exp(-0.5 * x ** 2)) * sy, 0] for x in xs]))
            for x_ext in [-1.0, 1.0]:
                g.add(Dot(orig + [x_ext * sx, (x_ext * np.exp(-0.5)) * sy, 0], color=GOLD, radius=0.09))
            for x_inf in [-np.sqrt(3), 0.0, np.sqrt(3)]:
                g.add(Dot(orig + [x_inf * sx, (x_inf * np.exp(-0.5 * x_inf ** 2)) * sy, 0], color=PINK, radius=0.09))

            f2v = xv * (xv ** 2 - 3.0) * np.exp(-0.5 * xv ** 2)
            conc = "lõm lên (f'' > 0)" if f2v > 0 else "lõm xuống (f'' < 0)"
            g.add(Dot(orig + [xv * sx, (xv * np.exp(-0.5 * xv ** 2)) * sy, 0], color=MINT, radius=0.11))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  f'' = {f2v:+.2f} ({conc})", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Cực trị tại x = ±1  |  3 điểm uốn đổi dấu f'' tại x = 0, ±√3", color=PINK, size=20)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(xi_t.animate.set_value(2.8), run_time=20.0, rate_func=smooth)
        self.wait(11.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~35s): Lennard-Jones & Logistic curve applications
        act_chip(self, "5 · Ứng dụng: Thế năng Lennard-Jones & đường cong Logistic", GOLD, hold=1.2)
        rlj_t = ValueTracker(1.03)

        def build_act5():
            rv = rlj_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -0.8, 0.0])
            sx, sy = 2.0, 1.3
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.6, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            rs = np.linspace(0.97, 2.5, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [(r - 0.8) * sx, np.clip((4 * ((1 / r) ** 12 - (1 / r) ** 6)) * sy, -1.5, 2.2), 0] for r in rs]))
            r_eq = 2 ** (1 / 6)
            g.add(Dot(orig + [(r_eq - 0.8) * sx, -1.0 * sy, 0], color=GOLD, radius=0.10))
            uval = 4 * ((1 / rv) ** 12 - (1 / rv) ** 6)
            g.add(Dot(orig + [(rv - 0.8) * sx, np.clip(uval * sy, -1.5, 2.2), 0], color=PINK, radius=0.10))
            lbl = fit_lbl(Text(f"r/σ = {rv:.2f}  |  U/ε = {uval:+.2f}  (cực tiểu cân bằng r = 2^(1/6)σ)", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Lennard-Jones: TCĐ r=0, TCN U=0, cực tiểu r₀=2^(1/6)σ, uốn (26/7)^(1/6)σ", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(rlj_t.animate.set_value(2.3), run_time=19.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
