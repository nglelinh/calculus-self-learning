"""Reel 04_04: Nguyên hàm, họ đường cong song song, miền rời rạc và bài toán giá trị đầu."""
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


class AntiderivativeFamily(Scene):
    def construct(self):
        stars = make_starfield(85, seed=404)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · NGUYÊN HÀM", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Nguyên Hàm &\nHọ Đường Cong Song Song", size=44, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Inverse kinematics - vertical throw v(0) = 20 m/s
        act_chip(self, "1 · Bài toán ngược chuyển động: ném thẳng đứng v(0) = 20 m/s", CYAN, hold=1.2)
        t_t = ValueTracker(0.0)

        def build_act1():
            tv = t_t.get_value()
            g = VGroup()
            orig = np.array([-2.2, -1.9, 0.0])
            sx, sy = 1.35, 0.17
            g.add(Arrow(orig - [0.1, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.1, 0], orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0, 4.08, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [t * sx, (20 * t - 4.9 * t ** 2) * sy, 0] for t in ts]))
            s_val = max(0.0, 20 * tv - 4.9 * tv ** 2)
            v_val = 20 - 9.8 * tv
            g.add(Line(orig - [0.6, 0, 0], orig - [0.6, -3.6, 0], color=TEAL, stroke_width=1.8))
            g.add(Dot(orig + [-0.6, s_val * sy, 0], color=PINK, radius=0.12))
            g.add(Dot(orig + [tv * sx, s_val * sy, 0], color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"t = {tv:.2f} s  |  s = {s_val:.1f} m  |  v = {v_val:+.1f} m/s", font=SANS, font_size=21, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("a = −9.8 ⇒ v(t) = 20 − 9.8t ⇒ s(t) = 20t − 4.9t²  (đỉnh 20.4 m)", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(t_t.animate.set_value(4.05), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Constant C shifts vertically while preserving slope
        act_chip(self, "2 · Hằng số C: dịch chuyển dọc giữ nguyên độ dốc 2x", TEAL, hold=1.2)
        c_t = ValueTracker(-1.5)

        def build_act2():
            cv = c_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 1.25, 0.72
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.4, 0], orig + [0, 2.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-2.0, 2.0, 60)
            for c_bg in [-1.5, 0.0, 1.5]:
                g.add(VMobject(color=TEAL, stroke_width=1.8, stroke_opacity=0.45).set_points_smoothly([orig + [x * sx, (x ** 2 + c_bg) * sy, 0] for x in xs]))

            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([orig + [x * sx, (x ** 2 + cv) * sy, 0] for x in xs]))
            xp = 1.0
            pt = orig + [xp * sx, (xp ** 2 + cv) * sy, 0]
            g.add(DashedLine([pt[0], orig[1] - 2.2, 0], [pt[0], orig[1] + 2.6, 0], color=GOLD, stroke_width=1.4))
            dx = 0.65
            g.add(Line(pt - [dx * sx, dx * 2 * xp * sy, 0], pt + [dx * sx, dx * 2 * xp * sy, 0], color=PINK, stroke_width=3.2))
            g.add(Dot(pt, color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"C = {cv:+.2f}  |  Tại x = 1, mọi tiếp tuyến có dốc f'(1) = 2", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("∫ f(x)dx = F(x) + C  (mỗi nguyên hàm chỉ sai khác nhau hằng số C)", color=MINT, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(c_t.animate.set_value(1.8), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Disconnected domain trap on 1/x
        act_chip(self, "3 · Cạm bẫy miền rời rạc: g(x) = 1/x trên ℝ \\ {0}", LAVENDER, hold=1.2)
        c2_t = ValueTracker(0.0)

        def build_act3():
            c2 = c2_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 0.95, 0.68
            g.add(Arrow(orig - [3.4, 0, 0], orig + [3.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.4, 0], orig + [0, 2.8, 0], color=CORAL, stroke_width=2.2, buff=0, max_tip_length_to_length_ratio=0.04))

            xs_r = np.linspace(0.15, 3.2, 55)
            xs_l = np.linspace(-3.2, -0.15, 55)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.log(x) * sy, 0] for x in xs_r]))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.clip((np.log(-x) + c2) * sy, -2.3, 2.7), 0] for x in xs_l]))
            lbl = fit_lbl(Text(f"x < 0: ln(−x) + {c2:.1f}  |  Đạo hàm 2 nhánh vẫn là 1/x", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("ℝ \\ {0} có 2 khoảng rời nên cần 2 hằng số: ln|x| + C₁ (x>0), C₂ (x<0)", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(c2_t.animate.set_value(2.5), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Linear scaling rule int cos(ax+b) dx
        act_chip(self, "4 · Quy tắc co giãn tuyến tính: ∫ cos(ax+b) dx = (1/a) sin(ax+b)", PINK, hold=1.2)
        a_t = ValueTracker(1.0)

        def build_act4():
            av = a_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -0.8, 0.0])
            sx, sy = 1.4, 1.35
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.2, 0], orig + [0, 2.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 4.0, 95)
            g.add(VMobject(color=CYAN, stroke_width=3.0).set_points_smoothly([orig + [x * sx, np.cos(av * x + 1.0) * sy, 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (np.sin(av * x + 1.0) / av) * sy, 0] for x in xs]))
            lbl = fit_lbl(Text(f"a = {av:.2f}  ⇒  Tần số {av:.2f}×  |  Biên độ còn 1/{av:.2f}", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("∫ f(ax+b)dx = (1/a)F(ax+b) + C  |  ∫ cos(3x+1)dx = ⅓ sin(3x+1) + C", color=PINK, size=20)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(a_t.animate.set_value(3.0), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Initial value problem f'(x) = 6x - 2, f(1) = 4
        act_chip(self, "5 · Chốt hằng số C bằng điều kiện đầu f(1) = 4", GOLD, hold=1.2)
        c3_t = ValueTracker(-1.5)

        def build_act5():
            cv = c3_t.get_value()
            g = VGroup()
            orig = np.array([-0.5, -1.6, 0.0])
            sx, sy = 1.25, 0.55
            g.add(Arrow(orig - [2.8, 0, 0], orig + [3.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-1.4, 2.0, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly([orig + [x * sx, np.clip((3 * x ** 2 - 2 * x + cv) * sy, -1.1, 3.7), 0] for x in xs]))
            g.add(Dot(orig + [1.0 * sx, 4.0 * sy, 0], color=GOLD, radius=0.13))
            val1 = 3 - 2 + cv
            g.add(Dot(orig + [1.0 * sx, val1 * sy, 0], color=PINK, radius=0.09))
            lbl = fit_lbl(Text(f"C = {cv:.2f}  |  f(1) = {val1:.2f}  (mục tiêu: 4.00)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("f'(x) = 6x − 2, f(1) = 4 ⇒ C = 3 ⇒ f(x) = 3x² − 2x + 3", color=GOLD, size=21)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(c3_t.animate.set_value(3.0), run_time=19.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
