"""Reel 13_06: Ứng dụng tích phân bội và tích phân Gauss."""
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


class MultipleIntegralApps(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1306)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ỨNG DỤNG BỘI", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Ứng Dụng Tích Phân Bội\n& Tích Phân Gauss", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Bell curve e^(-x^2) has no elementary antiderivative
        act_chip(self, "1 · Tích phân bất khả thi: I = ∫_{−∞}^{∞} e^(−x²) dx", CYAN, hold=1.2)
        x_t = ValueTracker(0.2)

        def build_act1():
            xv = x_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.5, 0.0])
            sx, sy = 1.2, 2.5
            g.add(Arrow(orig - [3.1, 0, 0], orig + [3.1, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 2.9, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-2.4, 2.4, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, math.exp(-x * x) * sy, 0] for x in xs]))
            xs_fill = np.linspace(-xv, xv, 60)
            pts_f = [orig + [-xv * sx, 0, 0]] + [orig + [x * sx, math.exp(-x * x) * sy, 0] for x in xs_fill] + [orig + [xv * sx, 0, 0]]
            g.add(Polygon(*pts_f, color=TEAL, fill_color=TEAL, fill_opacity=0.25, stroke_width=0))
            lbl = fit_lbl(Text("e^(−x²) KHÔNG có nguyên hàm sơ cấp — làm sao tính diện tích dưới chuông?", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Bí quyết thiên tài của Poisson & Gauss: nâng bài toán 1D lên 2D!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(x_t.animate.set_value(2.3), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Squaring I -> 2D integral over R^2
        act_chip(self, "2 · Bình phương I để biến tích thành tích phân kép trên ℝ²!", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("Gọi  I = ∫_{−∞}^{∞} e^(−x²) dx = ∫_{−∞}^{∞} e^(−y²) dy", "Tên biến tích phân là gì không quan trọng!", CYAN),
            ("Nhân hai bản sao lại:  I² = ∬_{ℝ²} e^(−x²) e^(−y²) dx dy", "Gộp số mũ:  I² = ∬_{ℝ²} e^(−(x² + y²)) dx dy!", GOLD),
            ("Xuất hiện cụm đối xứng tròn  x² + y² = r²!", "Sẵn sàng chuyển sang tọa độ cực (r, θ)!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=21, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.6)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("1D bế tắc ⇒ bình phương lên 2D để mở khóa đối xứng xoay tròn!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Polar coordinates rescue -> I^2 = pi -> I = sqrt(pi)
        act_chip(self, "3 · Tọa độ cực cứu nguy: dx dy = r dr dθ ⇒ I = √π!", LAVENDER, hold=1.2)
        r_t = ValueTracker(0.2)

        def build_act3():
            rv = r_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            for rr in [0.6, 1.2, 1.8]:
                g.add(Circle(radius=rr, color=TEAL, stroke_width=1.4).move_to(c))
            g.add(Circle(radius=rv, color=PINK, fill_color=PINK, fill_opacity=0.18, stroke_width=3.2).move_to(c))
            g.add(Dot(c, radius=0.09, color=GOLD))
            lbl = fit_lbl(Text("I² = ∫₀^{2π} dθ ∫₀^∞ e^(−r²) r dr = 2π · ½ = π  ⇒  I = √π ≈ 1.7725!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Nhân tử Jacobian r đi kèm e^(−r²) giúp đặt u = r² ra ngay kết quả √π!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(r_t.animate.set_value(2.0), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Mechanics & Joint Probability
        act_chip(self, "4 · Ứng dụng Cơ học & Xác suất đồng thời (X, Y)", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Cơ học: Khối lượng, Trọng tâm & Mômen quán tính", "M = ∬ ρ dA,   x̄ = (1/M)∬ x ρ dA,   I_z = ∬ (x² + y²) ρ dA", CYAN),
            ("Mật độ xác suất đồng thời f(x, y) ≥ 0", "Điều kiện chuẩn hóa tổng xác suất:  ∬_{ℝ²} f(x, y) dx dy = 1!", TEAL),
            ("Kỳ vọng & Hiệp phương sai", "E[g(X, Y)] = ∬ g(x, y) f(x, y) dx dy", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Mọi khái niệm vật lý và xác suất liên tục đều quy về tích phân bội!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Normal Distribution & AI / Quantum Mechanics
        act_chip(self, "5 · Chuẩn hóa Phân phối Chuẩn trong AI & Cơ học lượng tử", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Phân phối Chuẩn N(μ, σ²)", "Hằng số 1/√(2πσ²) sinh ra trực tiếp từ tích phân Gauss √π!", CYAN),
            ("Sinh số ngẫu nhiên Box-Muller", "Dùng chính (r, θ) của tích phân Gauss 2D để tạo nhiễu chuẩn cho AI!", TEAL),
            ("Cơ học lượng tử & Hàm sóng", "Chuẩn hóa trạng thái dao động tử điều hòa dựa vào ∫ |ψ|² dx = 1!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Tích phân Gauss √π là viên gạch nền tảng của Thống kê và Học máy!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
