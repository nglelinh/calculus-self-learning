"""Reel: Quy tắc tính giới hạn, định lý kẹp và vô cực — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 01_03)
# (x^3 - 8)/(x^2 - 4) -> 3 as x -> 2
assert np.isclose((2.001 ** 3 - 8) / (2.001 ** 2 - 4), 3.0, atol=2e-3)
# sqrt(x^2 + x) - x -> 1/2 as x -> +inf
assert np.isclose(np.sqrt(10000 ** 2 + 10000) - 10000, 0.5, atol=1e-4)
# sqrt(9x^2 + 1)/(2x + 5) -> -3/2 as x -> -inf
x_neg = -10000.0
assert np.isclose(np.sqrt(9 * x_neg ** 2 + 1) / (2 * x_neg + 5), -1.5, atol=1e-3)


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


class LimitLawsSqueeze(Scene):
    def construct(self):
        stars = make_starfield(85, seed=103)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · QUY TẮC & ĐỊNH LÝ KẸP", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Quy Tắc Giới Hạn\n& Định Lý Kẹp", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Factoring 0/0: (x^3 - 8)/(x^2 - 4) -> 3
        # =====================================================================
        act_chip(self, "1 · Khử dạng 0/0 bằng phân tích nhân tử", CYAN, hold=1.2)
        t1 = ValueTracker(0.0)

        def build_act1():
            u = t1.get_value()
            g = VGroup()
            b1 = RoundedRectangle(width=7.4, height=1.3, corner_radius=0.2, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, 1.5, 0])
            g.add(b1, Text("Thay x = 2 vào (x³ − 8)/(x² − 4) → 0 / 0 (vô định)", font=SANS, font_size=21, color=CORAL).move_to([0, 1.5, 0]))

            if u > 0.3:
                b2 = RoundedRectangle(width=7.4, height=1.45, corner_radius=0.2, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, -0.2, 0])
                g.add(b2, Text("Rút gọn (x − 2) với x ≠ 2:  (x² + 2x + 4)/(x + 2)", font=SANS, font_size=21, color=CYAN).move_to([0, -0.2, 0]))
            if u > 0.65:
                b3 = RoundedRectangle(width=7.4, height=1.3, corner_radius=0.2, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.9, 0])
                g.add(b3, Text("Thay x → 2:  (4 + 4 + 4) / (2 + 2) = 12 / 4 = 3", font=SANS, font_size=23, color=MINT).move_to([0, -1.9, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Chỉ tách lim tổng/tích/thương khi từng giới hạn đều hữu hạn", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(t1.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Squeeze Theorem -x^2 <= x^2 sin(1/x) <= x^2
        # =====================================================================
        act_chip(self, "2 · Định lý kẹp: −x² ≤ x² sin(1/x) ≤ x²", MINT, hold=1.2)
        sq_t = ValueTracker(1.2)

        def build_act2():
            xm = sq_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.3, 0.0])
            sx, sy = 2.4, 1.5
            g.add(Arrow(orig + [-3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig + [0, -2.2, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-1.25, 1.25, 160)
            pts_hi = [orig + [x * sx, (x ** 2) * sy, 0] for x in xs]
            pts_lo = [orig + [x * sx, -(x ** 2) * sy, 0] for x in xs]
            pts_mid = [orig + [x * sx, (x ** 2 * np.sin(1.0 / (abs(x) + 0.04))) * sy, 0] for x in xs]
            g.add(VMobject(color=GOLD, stroke_width=3.0).set_points_smoothly(pts_hi))
            g.add(VMobject(color=GOLD, stroke_width=3.0).set_points_smoothly(pts_lo))
            g.add(VMobject(color=CYAN, stroke_width=2.8).set_points_smoothly(pts_mid))

            px = orig + [xm * sx, (xm ** 2 * np.sin(1.0 / (abs(xm) + 0.04))) * sy, 0]
            g.add(Dot(px, color=PINK, radius=0.11))
            g.add(Text(f"x = {xm:.2f}  ⇒  ±x² = ±{xm**2:.3f}", font=SANS, font_size=22, color=MINT).move_to([0, 2.45, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Hàm bị chặn × hàm tiến về 0 ⇒ luôn tiến về 0", color=MINT)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(sq_t.animate.set_value(0.02), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Asymptotes & Skydiver terminal velocity
        # =====================================================================
        act_chip(self, "3 · Tiệm cận đứng, tiệm cận ngang & vận tốc giới hạn", LAVENDER, hold=1.2)
        t3 = ValueTracker(0.0)

        def build_act3():
            u = t3.get_value()
            g = VGroup()
            orig = np.array([-2.8, -2.2, 0.0])
            g.add(Arrow(orig, orig + [6.0, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.4, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            y_asym = orig[1] + 3.4
            g.add(DashedLine([orig[0], y_asym, 0], [orig[0] + 5.6, y_asym, 0], color=GOLD, stroke_width=2.2))
            g.add(Text("v_max = mg/k = 49 m/s (tiệm cận ngang)", font=SANS, font_size=20, color=GOLD).move_to([0.2, y_asym + 0.35, 0]))

            t_max = max(0.2, 12.0 * u)
            ts = np.linspace(0, t_max, 50)
            pts = [orig + [tt * 0.45, 3.4 * (1.0 - np.exp(-0.35 * tt)), 0] for tt in ts]
            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(pts))
            g.add(Dot(pts[-1], color=PINK, radius=0.10))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("v(t) = 49(1 − e⁻⁰·²ᵗ) → 49 m/s khi t → +∞", color=LAVENDER)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(t3.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): sqrt(x^2) = |x| trap as x -> -inf & Conjugate
        # =====================================================================
        act_chip(self, "4 · Bẫy √(x²) = |x| khi x → −∞ & Nhân liên hợp", CORAL, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t_c1 = Text("Khi x < 0 (x → −∞):  √(x²) = −x  (KHÔNG phải +x!)", font=SANS, font_size=22, color=CORAL).move_to([0, 1.55, 0])
        t_c1b = Text("√(9x² + 1) / (2x + 5)  →  −3 / 2  (dấu âm rất hay quên!)", font=SANS, font_size=20, color=WHITE).move_to([0, 0.85, 0])

        c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        t_c2 = Text("Dạng ∞ − ∞: √(x² + x) − x  (x → +∞)", font=SANS, font_size=22, color=CYAN).move_to([0, -1.15, 0])
        t_c2b = Text("Nhân liên hợp → x / (√(x² + x) + x) → 1 / 2", font=SANS, font_size=20, color=WHITE).move_to([0, -1.85, 0])

        f4 = pill("Kiểm tra dấu x khi rút ra ngoài căn bậc hai!", color=CORAL)
        self.play(FadeIn(c1), FadeIn(t_c1), FadeIn(t_c1b), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c2), FadeIn(t_c2), FadeIn(t_c2b), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Degree race summary
        # =====================================================================
        act_chip(self, "5 · Cuộc đua bậc tử và bậc mẫu khi x → ∞", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.3, corner_radius=0.25, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.85, 0])
        st1 = Text("Bậc tử < Bậc mẫu → 0   |   Bằng nhau → tỉ số hệ số đầu", font=SANS, font_size=21, color=GOLD).move_to([0, 1.25, 0])
        st1b = Text("Bậc tử > Bậc mẫu → ±∞   (lũy thừa cao nhất thắng cuộc)", font=SANS, font_size=20, color=WHITE).move_to([0, 0.45, 0])
        f5 = pill("Chia cho bậc cao nhất — làm chủ mọi giới hạn ở vô cực", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
