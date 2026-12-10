"""Reel 05_03: Tích phân hàm hữu tỷ — phân tích nhân tử và đường cong Logistic."""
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


class PartialFractions(Scene):
    def construct(self):
        stars = make_starfield(85, seed=503)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HÀM HỮU TỶ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Hàm Hữu Tỷ\n& Phân Tích Nhân Tử", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Reading common denominator backwards 1/(x^2 - 1)
        act_chip(self, "1 · Quy đồng mẫu số đọc ngược: 2/(x²−1) = 1/(x−1) − 1/(x+1)", CYAN, hold=1.2)
        split_t = ValueTracker(0.0)

        def build_act1():
            sv = split_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 0.85, 0.65
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.2, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            for xs in [np.linspace(-3.2, -1.25, 35), np.linspace(-0.75, 0.75, 35), np.linspace(1.25, 3.2, 35)]:
                g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([orig + [x * sx, np.clip((2 / (x ** 2 - 1)) * sy, -2.1, 2.3), 0] for x in xs]))
            if sv > 0.1:
                for xs in [np.linspace(-3.2, 0.75, 35), np.linspace(1.25, 3.2, 35)]:
                    g.add(VMobject(color=GOLD, stroke_width=2.2, stroke_opacity=sv).set_points_smoothly([orig + [x * sx, np.clip((1 / (x - 1)) * sy, -2.1, 2.3), 0] for x in xs]))
                for xs in [np.linspace(-3.2, -1.25, 35), np.linspace(-0.75, 3.2, 35)]:
                    g.add(VMobject(color=PINK, stroke_width=2.2, stroke_opacity=sv).set_points_smoothly([orig + [x * sx, np.clip((-1 / (x + 1)) * sy, -2.1, 2.3), 0] for x in xs]))
            lbl = fit_lbl(Text(f"Tách thành tổng các phân thức đơn ({int(sv*100)}%) ⇒ tích phân ngay ra ln!", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("∫ 2/(x²−1) dx = ∫ [1/(x−1) − 1/(x+1)] dx = ln|(x−1)/(x+1)| + C", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(split_t.animate.set_value(1.0), run_time=19.0, rate_func=smooth)
        self.wait(13.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): 4-step pipeline + Cover-up trick
        act_chip(self, "2 · Quy trình 4 bước & mẹo che tay Heaviside", TEAL, hold=1.2)
        cards = VGroup()
        steps = [
            ("Bước 1: Chia đa thức nếu bậc tử ≥ bậc mẫu", "Đưa về Đa thức + Phần dư có bậc tử < bậc mẫu", CYAN, 1.5),
            ("Bước 2: Phân tích mẫu số trên ℝ", "Tích các bậc nhất (x−a)ᵏ và tam thức vô nghiệm (x²+px+q)", MINT, -0.35),
            ("Bước 3: Mẹo che tay Heaviside tìm hệ số cực nhanh", "Che (x−a) ở mẫu rồi thay x = a vào phần còn lại!", GOLD, -2.2),
        ]
        for h, b, col, y in steps:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.35, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f2 = pill("1/[(x−1)(x−2)(x−3)]: che từng nghiệm ⇒ A=½, B=−1, C=½ trong 5 giây!", color=TEAL, size=19)
        self.play(FadeIn(f2), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(7.0)
        self.wait(9.0)
        clear_except(self, keep)

        # ACT 3 (~36s): Repeated factors & irreducible quadratics
        act_chip(self, "3 · Nghiệm bội (x−a)ᵏ & tam thức bất khả quy x² + a²", LAVENDER, hold=1.2)
        c3_t = ValueTracker(0.5)

        def build_act3():
            av = c3_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sx, sy = 0.9, 2.2
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.6, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-3.2, 3.2, 70)
            g.add(VMobject(color=LAVENDER, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (1.0 / (x ** 2 + av ** 2)) * sy, 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=2.8).set_points_smoothly([orig + [x * sx, (x / (x ** 2 + av ** 2)) * sy, 0] for x in xs]))
            lbl = fit_lbl(Text(f"a = {av:.2f}  |  1/(x²+a²) → (1/a)arctan(x/a)  &  x/(x²+a²) → ½ln(x²+a²)", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Nghiệm bội k cần k phân thức | Tam thức vô nghiệm: tử là Ax + B", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(c3_t.animate.set_value(1.6), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Logistic growth equation dP/dt = rP(1 - P/K)
        act_chip(self, "4 · Ứng dụng kinh điển: Đường cong tăng trưởng Logistic", PINK, hold=1.2)
        t4_t = ValueTracker(0.0)

        def build_act4():
            tv = t4_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.72, 3.3
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [0, sy, 0], orig + [5.8, sy, 0], color=GOLD, stroke_width=1.8))

            ts = np.linspace(0, max(0.05, tv), 60)
            pts = [orig + [t * sx, (1.0 / (1.0 + 9.0 * np.exp(-0.9 * t))) * sy, 0] for t in ts]
            if len(pts) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(pts))
            p_cur = 1.0 / (1.0 + 9.0 * np.exp(-0.9 * tv))
            g.add(Dot(orig + [tv * sx, p_cur * sy, 0], color=PINK, radius=0.10))
            lbl = fit_lbl(Text(f"t = {tv:.1f}  |  P(t)/K = {p_cur:.3f}  (tách 1/[P(K−P)] → chữ S!)", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("dP/[P(1−P/K)] = r dt  ⇒  P(t) = K / (1 + Ae^(−rt))  (hàm sigmoid!)", color=PINK, size=20)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(t4_t.animate.set_value(7.5), run_time=19.0, rate_func=linear)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Ostrogradsky / Chemical reaction second-order kinetics
        act_chip(self, "5 · Phản ứng hóa học bậc 2 & mạch điều khiển RLC", GOLD, hold=1.2)
        c5_t = ValueTracker(0.0)

        def build_act5():
            tv = c5_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 1.1, 3.3
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0, max(0.05, tv), 55)
            # Second-order reaction x(t) = (1 - e^(-t)) / (2 - e^(-t)) scaled
            pts = [orig + [t * sx, ((1 - np.exp(-0.8 * t)) / (1.3 - 0.3 * np.exp(-0.8 * t))) * sy, 0] for t in ts]
            if len(pts) >= 2:
                g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"t = {tv:.1f}s  |  Tách phân thức 1/[(a−x)(b−x)] giải chính xác phản ứng!", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Mọi phân thức hữu tỷ đều giải được tường minh bằng ln & arctan!", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(c5_t.animate.set_value(5.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
