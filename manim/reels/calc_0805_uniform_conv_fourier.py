"""Reel 08_05: Hội tụ đều và chuỗi Fourier."""
import math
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


class UniformConvFourier(Scene):
    def construct(self):
        stars = make_starfield(85, seed=805)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · CHUỖI HÀM & FOURIER", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hội Tụ Đều\n& Chuỗi Fourier", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Pointwise vs Uniform convergence (x^n on [0, 1])
        act_chip(self, "1 · Hội tụ điểm vs Hội tụ đều: Cái ống 2ε quanh hàm giới hạn", CYAN, hold=1.2)
        n_t = ValueTracker(1.0)

        def build_act1():
            nv = int(round(n_t.get_value()))
            g = VGroup()
            orig = np.array([-2.1, -1.6, 0.0])
            sx, sy = 4.2, 2.8
            g.add(Arrow(orig - [0.3, 0, 0], orig + [4.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Epsilon tube around y = 0 on [0, 1]
            eps_h = 0.22 * sy
            tube = Rectangle(width=sx, height=2 * eps_h, color=TEAL, fill_color=TEAL, fill_opacity=0.18, stroke_width=1.4).move_to(orig + [sx / 2, 0, 0])
            g.add(tube)

            xs = np.linspace(0, 1.0, 70)
            g.add(VMobject(color=PINK, stroke_width=3.5).set_points_smoothly([orig + [x * sx, (x ** nv) * sy, 0] for x in xs]))
            g.add(Dot(orig + [sx, sy, 0], radius=0.09, color=CORAL))
            lbl = fit_lbl(Text(f"f_n(x) = x^{nv} trên [0, 1]  |  Chui không lọt ống ε ở gần x = 1!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("sup |f_n(x) − f(x)| → 0 là hội tụ đều; xⁿ trên [0, 1] có sup = 1 nên KHÔNG đều!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(n_t.animate.set_value(20.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): 3 Preservation theorems & Weierstrass M-test
        act_chip(self, "2 · Ba định lý bảo toàn & Tiêu chuẩn Weierstrass M-test", TEAL, hold=1.2)
        cards = VGroup()
        specs = [
            ("Bảo toàn tính liên tục", "f_n liên tục & hội tụ đều ⇒ hàm giới hạn f cũng liên tục!", CYAN),
            ("Đổi chỗ giới hạn & tích phân", "Hội tụ đều ⇒ lim ∫ f_n(x) dx = ∫ (lim f_n(x)) dx", TEAL),
            ("Tiêu chuẩn Weierstrass M-test", "|u_n(x)| ≤ M_n và ∑ M_n hội tụ ⇒ ∑ u_n(x) hội tụ đều!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Hội tụ đều giữ nguyên liên tục và cho phép hoán đổi lim với tích phân!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Fourier series building a square wave
        act_chip(self, "3 · Chuỗi Fourier: Ghép sóng sin tạo thành sóng vuông", LAVENDER, hold=1.2)
        harm_t = ValueTracker(1.0)

        def build_act3():
            nh = int(round(harm_t.get_value()))
            if nh % 2 == 0:
                nh = max(1, nh - 1)
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 0.88, 1.45
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.0, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Ideal square wave
            sq_pts = [
                orig + [-math.pi * sx, -sy, 0], orig + [0, -sy, 0],
                orig + [0, sy, 0], orig + [math.pi * sx, sy, 0]
            ]
            g.add(VMobject(color=CYAN, stroke_width=2.4).set_points_as_corners(sq_pts))

            xs = np.linspace(-math.pi, math.pi, 140)
            pts_f = []
            for x in xs:
                val = (4.0 / math.pi) * sum(math.sin(k * x) / k for k in range(1, nh + 1, 2))
                pts_f.append(orig + [x * sx, val * sy, 0])
            g.add(VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(pts_f))
            lbl = fit_lbl(Text(f"Tổng sóng sin lẻ đến bậc k = {nh}  |  4/π (sin x + sin 3x/3 + ...)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Mọi hàm tuần hoàn đều phân tích được thành tổng sóng sin & cos!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(harm_t.animate.set_value(19.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Gibbs Phenomenon (~9% overshoot)
        act_chip(self, "4 · Hiện tượng Gibbs: Vọt lố ~9% tại bước nhảy gián đoạn", PINK, hold=1.2)
        gibbs_t = ValueTracker(5.0)

        def build_act4():
            nh = int(round(gibbs_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 2.4, 1.5
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.8, 0], orig + [0, 2.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [-2.5, 1.18 * sy, 0], orig + [2.5, 1.18 * sy, 0], color=CORAL, stroke_width=1.8))

            xs = np.linspace(-1.1, 1.1, 140)
            pts_g = []
            max_y = 0.0
            for x in xs:
                val = (4.0 / math.pi) * sum(math.sin(k * x) / k for k in range(1, 2 * nh, 2))
                if val > max_y:
                    max_y = val
                pts_g.append(orig + [x * sx, val * sy, 0])
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly(pts_g))
            lbl = fit_lbl(Text(f"N = {nh} sóng  |  Đỉnh vọt lố vẫn giữ ~1.179 (vượt 9% không tắt!)", font=SANS, font_size=21, color=CORAL).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Tại điểm gián đoạn, chuỗi Fourier hội tụ điểm nhưng KHÔNG hội tụ đều (Gibbs)!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(gibbs_t.animate.set_value(25.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications MP3, JPEG, Heat equation
        act_chip(self, "5 · Ứng dụng: Nén MP3, ảnh JPEG và truyền nhiệt", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Âm thanh & Nén MP3", "Biến đổi Fourier tách tần số nghe được để bỏ bớt dữ liệu thừa.", CYAN),
            ("Nén ảnh JPEG (DCT)", "Giữ hệ số tần số thấp, cắt hệ số tần số cao không thấy bằng mắt.", TEAL),
            ("Phương trình truyền nhiệt", "Nghiệm tự nhiên là tổng các mode Fourier tắt dần theo hàm mũ!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Chuỗi Fourier biến tín hiệu phức tạp thành phổ tần số đơn giản!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
