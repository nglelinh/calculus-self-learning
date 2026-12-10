"""Reel: Số thực, giá trị tuyệt đối, bất đẳng thức tam giác và sup — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 00_01)
assert abs(19.96 - 20.0) <= 0.05 and abs(20.07 - 20.0) > 0.05
# |2x - 3| <= 5 -> -1 <= x <= 4
for x_t in [-1.0, 0.0, 4.0]:
    assert abs(2 * x_t - 3) <= 5
assert abs(2 * 5.0 - 3) > 5
# |x - 1| + |x + 2| = 5 -> x = -3 or x = 2
assert abs(-3 - 1) + abs(-3 + 2) == 5
assert abs(2 - 1) + abs(2 + 2) == 5


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class AbsInequalitySup(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · NỀN TẢNG SỐ THỰC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giá Trị Tuyệt Đối\n& Cận Trên Đúng", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): |x - a| < r as distance on the number line
        # =====================================================================
        act_chip(self, "1 · |x − a| < r là khoảng cách quanh tâm a", CYAN, hold=1.2)
        r_t = ValueTracker(0.02)

        def build_act1():
            r = r_t.get_value()
            g = VGroup()
            # Number line centered at 20.0 (map 19.90..20.10 to -3.2..3.2)
            g.add(Arrow([-3.4, 0.2, 0], [3.4, 0.2, 0], color=WHITE, stroke_width=2.4, buff=0, max_tip_length_to_length_ratio=0.04))
            def mx(val):
                return (val - 20.0) * 32.0
            for v in [19.95, 20.00, 20.05]:
                px = mx(v)
                g.add(Line([px, 0.05, 0], [px, 0.35, 0], color=GOLD, stroke_width=2.2))
                g.add(Text(f"{v:.2f}", font=SANS, font_size=19, color=GOLD).move_to([px, -0.30, 0]))

            # Tolerance interval [20 - r, 20 + r]
            w_bar = max(0.1, 2 * r * 32.0)
            g.add(Rectangle(width=w_bar, height=0.42, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.5).move_to([0, 0.2, 0]))
            g.add(Dot([mx(19.96), 0.2, 0], color=MINT, radius=0.09))
            g.add(Dot([mx(20.07), 0.2, 0], color=CORAL, radius=0.09))
            g.add(Text("19.96 (đạt)", font=SANS, font_size=18, color=MINT).move_to([mx(19.96) - 0.6, 0.85, 0]))
            g.add(Text("20.07 (lỗi)", font=SANS, font_size=18, color=CORAL).move_to([mx(20.07), 0.85, 0]))
            g.add(Text(f"Bán kính r = {r:.3f} mm", font=SANS, font_size=24, color=CYAN).move_to([0, -1.35, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("|d − 20| ≤ 0.05  ⇔  19.95 ≤ d ≤ 20.05", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(r_t.animate.set_value(0.05), run_time=20.0, rate_func=smooth)
        self.wait(13.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Interval splitting |x - 1| + |x + 2| = 5
        # =====================================================================
        act_chip(self, "2 · Giải |x − 1| + |x + 2| = 5 bằng khoảng cách", LAVENDER, hold=1.2)
        x_probe = ValueTracker(-3.5)

        def build_act2():
            xp = x_probe.get_value()
            g = VGroup()
            def mx(v):
                return (v + 0.5) * 0.85
            g.add(Arrow([-3.5, 0.3, 0], [3.5, 0.3, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))
            for v, col in [(-3, MINT), (-2, GOLD), (1, GOLD), (2, MINT)]:
                px = mx(v)
                g.add(Line([px, 0.15, 0], [px, 0.45, 0], color=col, stroke_width=2.2))
                g.add(Text(str(v), font=SANS, font_size=20, color=col).move_to([px, -0.15, 0]))

            # Probe point x
            px = mx(xp)
            g.add(Dot([px, 0.3, 0], color=CYAN, radius=0.11))
            g.add(Line([px, 0.9, 0], [mx(-2), 0.9, 0], color=PINK, stroke_width=3.5))
            g.add(Line([px, 1.35, 0], [mx(1), 1.35, 0], color=CYAN, stroke_width=3.5))
            dist_sum = abs(xp - 1) + abs(xp + 2)
            col_s = MINT if abs(dist_sum - 5.0) < 0.15 else WHITE
            g.add(Text(f"x = {xp:.2f}   ⇒   Tổng khoảng cách = {dist_sum:.2f}", font=SANS, font_size=23, color=col_s).move_to([0, -1.25, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Nghiệm x = −3 và x = 2 (cách đoạn [−2, 1] mỗi bên 1 đơn vị)", color=LAVENDER)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(x_probe.animate.set_value(-3.0), run_time=5.0, rate_func=smooth)
        self.wait(3.0)
        self.play(x_probe.animate.set_value(0.0), run_time=6.0, rate_func=linear)
        self.play(x_probe.animate.set_value(2.0), run_time=6.0, rate_func=smooth)
        self.wait(13.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Triangle Inequality |x - z| <= |x - y| + |y - z|
        # =====================================================================
        act_chip(self, "3 · Bất đẳng thức tam giác: đường thẳng vs đi vòng", PINK, hold=1.2)
        bend_t = ValueTracker(0.0)

        def build_act3():
            u = bend_t.get_value()
            g = VGroup()
            px = np.array([-2.5, -0.5, 0.0])
            pz = np.array([2.5, -0.5, 0.0])
            py = np.array([0.0, -0.5 + 2.2 * u, 0.0])
            g.add(Line(px, pz, color=CYAN, stroke_width=4.5))
            g.add(Line(px, py, color=PINK, stroke_width=3.8))
            g.add(Line(py, pz, color=GOLD, stroke_width=3.8))
            for pt, lbl, col, sh in [(px, "x", CYAN, DOWN * 0.35), (pz, "z", CYAN, DOWN * 0.35), (py, "y", PINK, UP * 0.35)]:
                g.add(Dot(pt, color=col, radius=0.10))
                g.add(Text(lbl, font=SANS, font_size=22, color=col).move_to(pt + sh))
            d_direct = np.linalg.norm(pz - px)
            d_detour = np.linalg.norm(py - px) + np.linalg.norm(pz - py)
            g.add(Text(f"|x − z| = {d_direct:.2f}  ≤  |x − y| + |y − z| = {d_detour:.2f}", font=SANS, font_size=22, color=WHITE).move_to([0, -1.85, 0]))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("|a + b| ≤ |a| + |b|  (dấu '=' khi cùng hướng)", color=PINK)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(bend_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(13.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Supremum sup S = 1 not in S = {1 - 1/n}
        # =====================================================================
        act_chip(self, "4 · Cận trên đúng sup A và tiêu chuẩn ε", MINT, hold=1.2)
        n_t = ValueTracker(1.0)

        def build_act4():
            n_max = int(n_t.get_value())
            g = VGroup()
            def mx(v):
                return -2.8 + v * 5.2
            g.add(Arrow([-3.2, 0.2, 0], [3.2, 0.2, 0], color=WHITE, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))
            x_sup = mx(1.0)
            g.add(DashedLine([x_sup, -0.8, 0], [x_sup, 1.8, 0], color=GOLD, stroke_width=2.6))
            g.add(Text("sup A = 1 ∉ A", font=SANS, font_size=22, color=GOLD).move_to([x_sup - 0.1, 2.15, 0]))
            # Epsilon band (1 - eps, 1)
            eps_x = mx(0.85)
            g.add(Rectangle(width=x_sup - eps_x, height=1.2, color=MINT, fill_color=MINT, fill_opacity=0.22, stroke_width=1.5).move_to([(eps_x + x_sup) / 2, 0.2, 0]))
            g.add(Text("1 − ε", font=SANS, font_size=18, color=MINT).move_to([eps_x, -0.65, 0]))

            for nn in range(1, n_max + 1):
                val = 1.0 - 1.0 / nn
                g.add(Dot([mx(val), 0.2, 0], color=CYAN, radius=0.08))
            g.add(Text(f"n = {n_max}   ⇒   x_n = {1 - 1/n_max:.4f} < 1", font=SANS, font_size=22, color=CYAN).move_to([0, -1.65, 0]))
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("∀ε > 0, ∃x ∈ A : x > s − ε  (rào chắn sát nhất)", color=MINT)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(n_t.animate.set_value(18.0), run_time=24.0, rate_func=linear)
        self.wait(9.8)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Completeness of R vs Q (sqrt(2) hole)
        # =====================================================================
        act_chip(self, "5 · Tính đầy đủ của ℝ lấp mọi lỗ thủng như √2", GOLD, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 1.1, 0])
        t1 = Text("Trên ℚ: {q ∈ ℚ | q² < 2} bị chặn trên nhưng mất √2", font=SANS, font_size=22, color=CYAN).move_to([0, 1.4, 0])
        t1b = Text("Trục số hữu tỉ bị thủng lỗ tại các số vô tỉ", font=SANS, font_size=20, color=WHITE).move_to([0, 0.7, 0])

        c2 = RoundedRectangle(width=7.4, height=2.0, corner_radius=0.22, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, -1.45, 0])
        t2 = Text("Tiên đề cận trên đúng: ℝ liên tục, không lỗ thủng", font=SANS, font_size=22, color=GOLD).move_to([0, -1.15, 0])
        t2b = Text("Nền tảng của giới hạn, IVT và định lý Weierstrass", font=SANS, font_size=20, color=MINT).move_to([0, -1.85, 0])

        f5 = pill("Khoảng cách · Tam giác · Cận trên đúng = Trụ cột Giải tích", color=GOLD)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(10.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f5), run_time=1.0)
        self.wait(18.6)
