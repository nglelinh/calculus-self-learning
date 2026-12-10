"""Reel 06_04: Giá trị trung bình, định lý giá trị trung bình tích phân và RMS."""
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


class AverageRmsValue(Scene):
    def construct(self):
        stars = make_starfield(85, seed=604)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TRUNG BÌNH & RMS", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giá Trị Trung Bình\n& Giá Trị Hiệu Dụng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Mean value rectangle of same area
        act_chip(self, "1 · San phẳng đường cong thành hình chữ nhật cùng diện tích", CYAN, hold=1.2)
        h_t = ValueTracker(0.3)

        def build_act1():
            hv = h_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.65, 0.72
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 3.0, 60)
            pts = [orig + [x * sx, (0.4 * x ** 2 + 0.6) * sy, 0] for x in xs]
            poly = [orig] + pts + [orig + [3.0 * sx, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))

            g.add(Rectangle(width=3.0 * sx, height=hv * sy, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.6).move_to(orig + [1.5 * sx, 0.5 * hv * sy, 0]))
            lbl = fit_lbl(Text(f"Chiều cao thanh = {hv:.2f}  |  f̄ = (1/(b−a)) ∫ f(x)dx = 1.80", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("f̄ = (1/(b−a)) ∫_a^b f(x) dx  (độ cao trung bình của vô hạn điểm)", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(h_t.animate.set_value(1.80), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Integral Mean Value Theorem f(c) = f_bar
        act_chip(self, "2 · Định lý giá trị trung bình tích phân: luôn có điểm c để f(c) = f̄", TEAL, hold=1.2)
        c_t = ValueTracker(0.2)

        def build_act2():
            cv = c_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.65, 0.72
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 3.0, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (0.4 * x ** 2 + 0.6) * sy, 0] for x in xs]))
            g.add(DashedLine(orig + [0, 1.8 * sy, 0], orig + [3.0 * sx, 1.8 * sy, 0], color=GOLD, stroke_width=2.2))

            fcv = 0.4 * cv ** 2 + 0.6
            g.add(Dot(orig + [cv * sx, fcv * sy, 0], color=PINK, radius=0.11))
            lbl = fit_lbl(Text(f"x = {cv:.2f}  |  f(x) = {fcv:.2f}  (khớp f̄ = 1.80 tại c = √3 ≈ 1.73!)", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Nếu f liên tục trên [a, b] thì ∃ c ∈ [a, b]:  f(c) = f̄", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(c_t.animate.set_value(np.sqrt(3)), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Why AC average is 0 but RMS is V0/sqrt(2)
        act_chip(self, "3 · Bí ẩn 220V: Trung bình sin = 0, nhưng RMS = V₀/√2!", LAVENDER, hold=1.2)
        p_t = ValueTracker(0.0)

        def build_act3():
            pv = p_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -0.8, 0.0])
            sx, sy = 0.90, 1.85
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.1, 0], orig + [0, 2.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 2 * np.pi, 70)
            pts = [orig + [x * sx, ((1 - pv) * np.sin(x) + pv * (np.sin(x) ** 2)) * sy, 0] for x in xs]
            g.add(VMobject(color=CYAN if pv < 0.5 else PINK, stroke_width=3.6).set_points_smoothly(pts))
            g.add(DashedLine(orig + [0, 0.5 * pv * sy, 0], orig + [2 * np.pi * sx, 0.5 * pv * sy, 0], color=GOLD, stroke_width=2.0))
            lbl = fit_lbl(Text(f"Bình phương sin²(ωt) ({int(pv*100)}%) ⇒ Trung bình = 0.5 ⇒ RMS = 1/√2!", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("f_rms = √( (1/T) ∫₀ᵀ f(t)² dt )  |  220V RMS ⇔ đỉnh 311V!", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(p_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Cauchy-Schwarz inequality f_rms >= |f_bar|
        act_chip(self, "4 · Bất đẳng thức vàng: f_rms ≥ |f̄| trên mọi dạng sóng", PINK, hold=1.2)
        cards = VGroup()
        waves = [
            ("Sóng vuông ±1", "|f̄| = 0 (nếu đối xứng)  |  f_rms = 1.000", CYAN, 1.5),
            ("Sóng sin chuẩn sin(t)", "f_rms = 1/√2 ≈ 0.707  (nhỏ hơn sóng vuông)", MINT, -0.35),
            ("Sóng tam giác tuyến tính", "f_rms = 1/√3 ≈ 0.577  (chỉ bằng 1 khi hàm hằng!)", GOLD, -2.2),
        ]
        for h, b, col, y in waves:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.35, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f4 = pill("Cauchy-Schwarz: (∫ f·1 dx)² ≤ (∫ f² dx)(∫ 1² dx) ⇒ |f̄| ≤ f_rms", color=PINK, size=19)
        self.play(FadeIn(f4), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(7.0)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 5 (~34s): ML & RMSE connection
        act_chip(self, "5 · Ứng dụng Học máy: RMSE chính là f_rms của sai số!", GOLD, hold=1.2)
        b_t = ValueTracker(0.2)

        def build_act5():
            bv = b_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.65, 2.2
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 3.0, 50)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (0.35 * x + 0.3) * sy, 0] for x in xs]))
            pts_e = [(0.5, 0.55), (1.1, 0.60), (1.7, 0.95), (2.3, 1.05), (2.7, 1.35)]
            for x, y in pts_e:
                if x <= bv * 3.0:
                    y_pred = 0.35 * x + 0.3
                    g.add(Line(orig + [x * sx, y * sy, 0], orig + [x * sx, y_pred * sy, 0], color=PINK, stroke_width=2.6))
                    g.add(Dot(orig + [x * sx, y * sy, 0], color=GOLD, radius=0.09))
            lbl = fit_lbl(Text("RMSE = √( 1/n Σ (y_i − ŷ_i)² )  ⇔  RMS của sai số!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Sai số càng lớn bị bình phương khuếch đại ⇒ RMSE phạt mạnh ngoại lai!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(b_t.animate.set_value(1.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
