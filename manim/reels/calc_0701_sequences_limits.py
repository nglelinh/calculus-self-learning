"""Reel 07_01: Dãy số, ống epsilon, định lý kẹp và tính đơn điệu bị chặn."""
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


class SequencesLimits(Scene):
    def construct(self):
        stars = make_starfield(85, seed=701)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · DÃY SỐ & GIỚI HẠN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Dãy Số & Giới Hạn\nQua Ống Epsilon", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Epsilon tube around limit L
        act_chip(self, "1 · Ống ε quanh giới hạn L: từ n > N mọi chấm đều chui vào ống", CYAN, hold=1.2)
        eps_t = ValueTracker(0.50)

        def build_act1():
            ev = eps_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.8, 0.0])
            sx, sy = 0.22, 2.2
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            L = 1.0
            g.add(Rectangle(width=5.8, height=2 * ev * sy, color=TEAL, fill_color=TEAL, fill_opacity=0.20, stroke_width=1.6).move_to(orig + [2.9, L * sy, 0]))
            g.add(DashedLine(orig + [0, L * sy, 0], orig + [5.8, L * sy, 0], color=GOLD, stroke_width=2.0))

            N_req = int(np.ceil(1.0 / ev))
            for n in range(1, 26):
                an = 1.0 + ((-1) ** n) / n
                col = MINT if n > N_req else CORAL
                g.add(Dot(orig + [n * sx, an * sy, 0], color=col, radius=0.065))
            lbl = fit_lbl(Text(f"ε = {ev:.2f}  ⇒  Chọn N = {N_req}  (từ n > {N_req} toàn bộ nằm trong ống!)", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("lim a_n = L ⇔ ∀ε > 0, ∃N: n > N ⇒ |a_n − L| < ε", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(eps_t.animate.set_value(0.10), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Three sequence behaviors
        act_chip(self, "2 · Ba kiểu hành vi: hội tụ, phân kỳ ra ∞, dao động", TEAL, hold=1.2)
        n2_t = ValueTracker(2.0)

        def build_act2():
            nv = int(round(n2_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -0.8, 0.0])
            sx, sy = 0.25, 1.3
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.8, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            for n in range(1, nv + 1):
                g.add(Dot(orig + [n * sx, (0.7 ** n) * sy, 0], color=CYAN, radius=0.06))
                g.add(Dot(orig + [n * sx, ((-1) ** n) * sy, 0], color=PINK, radius=0.06))
                if 0.1 * n <= 1.8:
                    g.add(Dot(orig + [n * sx, (0.1 * n) * sy, 0], color=GOLD, radius=0.06))
            lbl = fit_lbl(Text(f"n = {nv}: 0.7ⁿ → 0 (hội tụ) | (−1)ⁿ dao động | 0.1n → +∞", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("|q| < 1 ⇒ qⁿ → 0  |  (−1)ⁿ không có giới hạn dù bị chặn!", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(n2_t.animate.set_value(22.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Squeeze Theorem for sin(n)/n -> 0
        act_chip(self, "3 · Định lý kẹp cho dãy: −1/n ≤ (sin n)/n ≤ 1/n → 0", LAVENDER, hold=1.2)
        n3_t = ValueTracker(2.0)

        def build_act3():
            nv = int(round(n3_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -0.8, 0.0])
            sx, sy = 0.22, 1.8
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.9, 0], orig + [0, 2.1, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ns = np.linspace(1.0, 25.0, 60)
            g.add(VMobject(color=TEAL, stroke_width=2.2).set_points_smoothly([orig + [x * sx, (1.0 / x) * sy, 0] for x in ns]))
            g.add(VMobject(color=TEAL, stroke_width=2.2).set_points_smoothly([orig + [x * sx, (-1.0 / x) * sy, 0] for x in ns]))
            for n in range(1, nv + 1):
                g.add(Dot(orig + [n * sx, (np.sin(n) / n) * sy, 0], color=LAVENDER, radius=0.065))
            lbl = fit_lbl(Text(f"n = {nv}  |  (sin {nv})/{nv} = {np.sin(nv)/nv:+.4f}  (bị ép chặt về 0!)", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("b_n ≤ a_n ≤ c_n và b_n, c_n → L ⇒ a_n → L  (kẹp n!/nⁿ → 0!)", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(n3_t.animate.set_value(25.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Monotone Convergence Theorem
        act_chip(self, "4 · Đơn điệu tăng + bị chặn trên ⇒ Chắc chắn hội tụ!", PINK, hold=1.2)
        k4_t = ValueTracker(1.0)

        def build_act4():
            kv = int(round(k4_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.45, 1.4
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [0, 2.0 * sy, 0], orig + [5.8, 2.0 * sy, 0], color=GOLD, stroke_width=2.0))

            a = 1.0
            for n in range(1, kv + 1):
                g.add(Dot(orig + [n * sx, a * sy, 0], color=PINK, radius=0.08))
                a = np.sqrt(2.0 + a)
            lbl = fit_lbl(Text(f"a_{{n+1}} = √(2 + a_n)  |  Bước {kv}: a = {a:.5f} → 2.00000", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Định lý Weierstrass: dãy tăng và bị chặn trên luôn hội tụ về sup!", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(k4_t.animate.set_value(12.0), run_time=19.0, rate_func=linear)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Gradient Descent & Compound Interest
        act_chip(self, "5 · Ứng dụng: Lãi kép liên tục (1+r/n)ⁿ & Gradient Descent", GOLD, hold=1.2)
        gd_t = ValueTracker(0.0)

        def build_act5():
            kv = int(round(gd_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.7, 0.0])
            sx, sy = 1.1, 0.85
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-2.0, 2.0, 50)
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([orig + [x * sx, (x ** 2) * sy, 0] for x in xs]))
            x_cur = 1.9 * ((1 - 2 * 0.22) ** kv)
            g.add(Dot(orig + [x_cur * sx, (x_cur ** 2) * sy, 0], color=GOLD, radius=0.11))
            lbl = fit_lbl(Text(f"Bước lặp k = {kv}  |  x_k = {x_cur:+.4f} → 0 (hội tụ hình học!)", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("x_{k+1} = (1 − 2η)x_k: chọn tốc độ học 0 < η < 1 ⇒ hội tụ về đáy!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(gd_t.animate.set_value(12.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
