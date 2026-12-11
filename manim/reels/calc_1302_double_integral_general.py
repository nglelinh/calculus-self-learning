"""Reel 13_02: Tích phân kép trên miền tổng quát."""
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


class DoubleIntegralGeneral(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1302)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN BỘI", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Kép\nTrên Miền Tổng Quát", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Impossible integral if integrated in wrong order
        act_chip(self, "1 · Tích phân 'bất khả thi' ∫₀¹ ∫_y¹ e^(x²) dx dy nếu đi sai hướng!", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Đề bài hóc búa:  ∫₀¹ (∫_y¹ e^(x²) dx) dy", "Lớp trong đòi nguyên hàm của e^(x²) theo x!", CORAL),
            ("Định lý Liouville", "e^(x²) KHÔNG có nguyên hàm sơ cấp — bế tắc hoàn toàn!", CORAL),
            ("Chìa khóa thoát hiểm: Đổi thứ tự lấy tích phân!", "Vẽ miền D ra mặt phẳng rồi đổi sang quét dy trước, dx sau!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Đừng bao giờ đổi cận máy móc — luôn vẽ hình miền D trước khi đổi thứ tự!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Type I (vertical ray) vs Type II (horizontal ray)
        act_chip(self, "2 · Quét miền D bằng tia dọc (Loại I) hay tia ngang (Loại II)", TEAL, hold=1.2)
        x_t = ValueTracker(0.15)

        def build_act2():
            xv = x_t.get_value()
            g = VGroup()
            orig = np.array([-1.5, -1.7, 0.0])
            sc = 3.0
            g.add(Arrow(orig - [0.3, 0, 0], orig + [3.6, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.4, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            # Region between y = x^2 (bottom) and y = sqrt(x) (top) on [0, 1]
            xs = np.linspace(0, 1, 50)
            pts_bot = [orig + [x * sc, (x * x) * sc, 0] for x in xs]
            pts_top = [orig + [x * sc, math.sqrt(x) * sc, 0] for x in reversed(xs)]
            g.add(Polygon(*(pts_bot + pts_top), color=TEAL, fill_color=TEAL, fill_opacity=0.18, stroke_width=2.6))

            # Vertical ray at x = xv
            yb, yt = xv * xv, math.sqrt(xv)
            g.add(Arrow(orig + [xv * sc, yb * sc, 0], orig + [xv * sc, yt * sc, 0], color=PINK, stroke_width=4.0, buff=0))
            lbl = fit_lbl(Text(f"Tia dọc x = {xv:.2f}:  y đi từ x² = {yb:.2f} lên √x = {yt:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Miền loại I: a ≤ x ≤ b,  g₁(x) ≤ y ≤ g₂(x)  ⇒  ∫ₐᵇ ∫_{g₁(x)}^{g₂(x)} f dy dx", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(x_t.animate.set_value(0.92), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Fubini & Triangle 0 <= y <= x <= 1
        act_chip(self, "3 · Vẽ miền tam giác 0 ≤ y ≤ x ≤ 1 để đổi cận tích phân", LAVENDER, hold=1.2)
        ray_t = ValueTracker(0.15)

        def build_act3():
            rv = ray_t.get_value()
            g = VGroup()
            orig = np.array([-1.5, -1.7, 0.0])
            sc = 3.0
            tri = Polygon(orig, orig + [sc, 0, 0], orig + [sc, sc, 0], color=CYAN, fill_color=CYAN, fill_opacity=0.16, stroke_width=3.0)
            g.add(tri)
            g.add(Text("y = x", font=SANS, font_size=20, color=CYAN).move_to(orig + [1.2, 1.5, 0]))
            # Vertical slice at x = rv from y=0 to y=rv
            g.add(Arrow(orig + [rv * sc, 0, 0], orig + [rv * sc, rv * sc, 0], color=GOLD, stroke_width=4.2, buff=0))
            lbl = fit_lbl(Text(f"Đổi sang tia dọc x = {rv:.2f}:  0 ≤ x ≤ 1,  0 ≤ y ≤ x!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Cận ngoài phải là HẰNG SỐ; cận trong chỉ được chứa biến ngoài!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(ray_t.animate.set_value(0.92), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Solving the opening problem in 2 lines
        act_chip(self, "4 · Giải quyết tích phân e^(x²) chỉ trong 2 dòng!", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Bước 1: Đổi thứ tự  ∫₀¹ ∫_y¹ e^(x²) dx dy = ∫₀¹ ∫₀ˣ e^(x²) dy dx", "Hàm e^(x²) không phụ thuộc y nên lấy ra ngoài lớp trong!", CYAN),
            ("Bước 2: Tích phân lớp trong  ∫₀ˣ 1 dy = x", "Tự động xuất hiện nhân tử x vàng ngọc:  ∫₀¹ x e^(x²) dx!", GOLD),
            ("Bước 3: Đổi biến u = x²  (du = 2x dx)", "Kết quả chính xác:  ½ (e¹ − e⁰) = ½ (e − 1) ≈ 0.8591!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=21, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.6)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Định lý Fubini: ∬_D f dA không đổi khi đổi thứ tự nếu f liên tục trên D!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Joint probability, Area/Volume)
        act_chip(self, "5 · Ứng dụng: Xác suất đồng thời & Thể tích khối cong", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Xác suất cặp biến ngẫu nhiên (X, Y)", "P((X, Y) ∈ D) = ∬_D f_{X,Y}(x, y) dx dy  (tính P(X < Y), thời gian chờ!)", CYAN),
            ("Diện tích miền D & Giá trị trung bình", "Area(D) = ∬_D 1 dA   |   f_tb = (1/Area(D)) ∬_D f dA", TEAL),
            ("Thể tích vật thể giữa hai mặt cong", "V = ∬_D (z_trên(x, y) − z_dưới(x, y)) dx dy", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Vẽ miền D + Chọn tia quét thông minh = Chìa khóa mọi tích phân kép!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
