"""Reel 11_05: Lan truyền ngược là quy tắc chuỗi."""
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


class BackpropChainRule(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1105)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · MẠNG NƠ-RON", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Lan Truyền Ngược\nLà Quy Tắc Chuỗi", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Why naive partial derivatives fail for 10^8 weights
        act_chip(self, "1 · Bài toán: Tính gradient cho hàng triệu tham số w cùng lúc", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Mạng nơ-ron có N = 10⁸ trọng số w", "Nếu tính ∂L/∂w_i bằng sai phân (L(w+ε) − L(w))/ε:", CORAL),
            ("Phải chạy xuôi mạng 100 triệu lần mỗi bước!", "Tốn hàng năm trời cho 1 bước cập nhật Gradient Descent!", CORAL),
            ("Phép màu Backpropagation (Lan truyền ngược)", "Chỉ cần 1 lượt xuôi + 1 lượt ngược ⇒ ra HẾT 10⁸ đạo hàm!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Bí mật: Tái sử dụng kết quả trung gian từ ngõ ra ngược về ngõ vào!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Computational graph forward pass
        act_chip(self, "2 · Đồ thị tính toán: Lượt xuôi (Forward) lưu giá trị trung gian", TEAL, hold=1.2)
        prog_t = ValueTracker(0.0)

        def build_act2():
            pv = prog_t.get_value()
            g = VGroup()
            xs = [-2.5, -0.85, 0.85, 2.5]
            labels = ["x, w, b", "z = wx+b", "a = σ(z)", "L = (a−y)²"]
            for i, (px, txt) in enumerate(zip(xs, labels)):
                active = pv >= i * 0.3
                col = CYAN if active else GRAY_D
                c = Circle(radius=0.58, color=col, fill_color="#0a1622", fill_opacity=0.95, stroke_width=3.0).move_to([px, -0.8, 0])
                t = fit_lbl(Text(txt, font=SANS, font_size=18, color=WHITE if active else GRAY_B), max_w=1.05).move_to([px, -0.8, 0])
                g.add(c, t)
                if i < 3:
                    g.add(Arrow([px + 0.62, -0.8, 0], [xs[i + 1] - 0.62, -0.8, 0], color=col, stroke_width=2.8, buff=0))
            lbl = fit_lbl(Text("Lượt xuôi: tính từ trái sang phải và ghi nhớ các giá trị z, a!", font=SANS, font_size=21, color=GOLD).move_to([0, 1.4, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Forward pass: mỗi nút tính giá trị cục bộ và lưu lại cho lượt ngược!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(prog_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Backward pass (Reverse-mode AD = Chain Rule)
        act_chip(self, "3 · Lượt ngược (Backward): Nhân dần đạo hàm cục bộ từ phải qua trái", LAVENDER, hold=1.2)
        back_t = ValueTracker(0.0)

        def build_act3():
            bv = back_t.get_value()
            g = VGroup()
            xs = [-2.5, -0.85, 0.85, 2.5]
            labels = ["∂L/∂w", "∂L/∂z", "∂L/∂a", "∂L/∂L = 1"]
            for i, (px, txt) in enumerate(zip(xs, labels)):
                step_idx = 3 - i
                active = bv >= step_idx * 0.3
                col = PINK if active else GRAY_D
                c = Circle(radius=0.58, color=col, fill_color="#0a1622", fill_opacity=0.95, stroke_width=3.0).move_to([px, -0.8, 0])
                t = fit_lbl(Text(txt, font=SANS, font_size=18, color=GOLD if active else GRAY_B), max_w=1.05).move_to([px, -0.8, 0])
                g.add(c, t)
                if i < 3:
                    g.add(Arrow([xs[i + 1] - 0.62, -0.8, 0], [px + 0.62, -0.8, 0], color=col, stroke_width=2.8, buff=0))
            lbl = fit_lbl(Text("Quy tắc chuỗi:  ∂L/∂w = (∂L/∂a) · (∂a/∂z) · (∂z/∂w)", font=SANS, font_size=21, color=GOLD).move_to([0, 1.4, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Mỗi nút nhận gradient từ sau rồi nhân với đạo hàm cục bộ truyền ra trước!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(back_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Concrete hand calculation L = (w*x + b - y)^2
        act_chip(self, "4 · Ví dụ số: x = 2, w = 3, b = 1, y = 5 ⇒ L = (2·3 + 1 − 5)²", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Lượt xuôi:  z = 3·2 + 1 = 7,   e = 7 − 5 = 2,   L = 2² = 4", "Lưu sẵn x = 2 và e = 2 trong bộ nhớ.", CYAN),
            ("Lượt ngược bước 1:  ∂L/∂e = 2e = 4,   ∂L/∂z = 4 · 1 = 4", "Tín hiệu lỗi truyền về nút z là 4.", PINK),
            ("Lượt ngược bước 2:  ∂L/∂w = 4 · x = 8,   ∂L/∂b = 4 · 1 = 4", "Ra đồng thời cả ∂L/∂w và ∂L/∂b chỉ trong 1 lượt!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=21, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.6)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Nếu một nút chia nhiều nhánh, gradient tổng = TỔNG gradient từ các nhánh!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Gradient checking & Deep Learning
        act_chip(self, "5 · Ứng dụng: Kiểm tra Gradient (Gradcheck) & Deep Learning", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Gradient Checking bằng sai phân trung tâm", "So sánh backprop với (L(w+ε) − L(w−ε))/(2ε) sai số < 10⁻⁷!", CYAN),
            ("PyTorch / JAX Autograd", "Tự động dựng đồ thị tính toán & chạy quy tắc chuỗi ngược trên GPU!", TEAL),
            ("Huấn luyện LLM & AI tạo sinh", "Hàng tỷ tham số cập nhật đồng thời nhờ một lần lan truyền ngược!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Lan truyền ngược thực chất là vi phân tự động chế độ ngược của quy tắc chuỗi!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
