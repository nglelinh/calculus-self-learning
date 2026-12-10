"""Reel 14_04: Trường bảo toàn và hàm thế năng."""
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


class ConservativeFields(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1404)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TRƯỜNG BẢO TOÀN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Trường Bảo Toàn\n& Hàm Thế Năng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Gravity work is path-independent!
        act_chip(self, "1 · Đi đường thẳng hay zíc-zắc: Công trọng lực ĐỀU BẰNG NHAU!", CYAN, hold=1.2)
        p_t = ValueTracker(0.0)

        def build_act1():
            pv = p_t.get_value()
            g = VGroup()
            A = np.array([-2.0, -1.6, 0.0])
            B = np.array([2.0, 1.3, 0.0])
            g.add(Line(A, B, color=CYAN, stroke_width=3.2))
            ts = np.linspace(0, 1, 70)
            pts_zig = [A + t * (B - A) + [0, 0.75 * math.sin(2 * math.pi * t), 0] for t in ts]
            g.add(VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(pts_zig))
            g.add(Dot(A, radius=0.11, color=GOLD))
            g.add(Dot(B, radius=0.11, color=GOLD))
            g.add(Text("A", font=SANS, font_size=22, color=GOLD).move_to(A + [-0.35, -0.25, 0]))
            g.add(Text("B", font=SANS, font_size=22, color=GOLD).move_to(B + [0.35, 0.25, 0]))
            g.add(Dot(A + pv * (B - A), radius=0.11, color=CYAN))
            g.add(Dot(A + pv * (B - A) + [0, 0.75 * math.sin(2 * math.pi * pv), 0], radius=0.11, color=PINK))
            lbl = fit_lbl(Text("Đường thẳng hay đường cong uốn lượn: ∫_C F · dr chỉ phụ thuộc A, B!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Trường bảo toàn (Conservative Field): tích phân ĐỘC LẬP với đường đi!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(p_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Fundamental Theorem for Line Integrals & 3 Equivalences
        act_chip(self, "2 · Định lý cơ bản & Bộ ba tương đương của Trường bảo toàn", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("1. Tồn tại hàm thế f:  F = ∇f", "Trường lực là gradient của một hàm thế năng vô hướng f!", CYAN),
            ("2. Độc lập đường đi:  ∫_C ∇f · dr = f(B) − f(A)", "Giống hệt công thức Newton-Leibniz ∫ₐᵇ f'(x)dx = f(b) − f(a)!", GOLD),
            ("3. Mọi vòng kín đều bằng 0:  ∮_C F · dr = 0", "Đi từ A một vòng rồi về lại A ⇒ f(A) − f(A) = 0!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Ba tính chất trên TƯƠNG ĐƯƠNG HOÀN TOÀN trên miền liên thông!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Curl test ∂Q/∂x = ∂P/∂y
        act_chip(self, "3 · Phép thử nhanh: ∂Q/∂x = ∂P/∂y (hay curl F = ∇ × F = 0)", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Nếu F = (P, Q) = (f_x, f_y) thì theo Schwarz:", "∂Q/∂x = f_yx = f_xy = ∂P/∂y  (điều kiện CẦN bắt buộc!)", CYAN),
            ("Nếu ∂Q/∂x ≠ ∂P/∂y tại một điểm nào đó", "Kết luận NGAY LẬP TỨC: F KHÔNG bảo toàn!", CORAL),
            ("Trên miền ĐƠN LIÊN (không bị thủng lỗ)", "∂Q/∂x = ∂P/∂y đủ để khẳng định 100% có hàm thế f!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Kiểm tra ∂Q/∂x = ∂P/∂y chỉ mất 3 giây trước khi tìm hàm thế f!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): The puncture-hole trap! (-y/r^2, x/r^2)
        act_chip(self, "4 · Bẫy 'lỗ hổng' trên miền không đơn liên!", PINK, hold=1.2)
        hole_t = ValueTracker(0.0)

        def build_act4():
            hv = hole_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            g.add(Circle(radius=1.8, color=CYAN, stroke_width=3.2).move_to(c))
            g.add(Dot(c, radius=0.16, color=CORAL))
            g.add(Text("Lỗ thủng (0,0)", font=SANS, font_size=19, color=CORAL).move_to(c + [0, -0.42, 0]))
            ang = hv * 2 * math.pi
            pt = c + [1.8 * math.cos(ang), 1.8 * math.sin(ang), 0]
            g.add(Dot(pt, radius=0.12, color=GOLD))
            lbl = fit_lbl(Text("F = (−y/(x²+y²), x/(x²+y²)):  ∂Q/∂x = ∂P/∂y nhưng ∮ F·dr = 2π ≠ 0!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Lỗ thủng tại gốc (0, 0) phá vỡ tính đơn liên — ∂Q/∂x = ∂P/∂y chưa đủ!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(hole_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Conservation of Energy & Gradient Flow
        act_chip(self, "5 · Ứng dụng: Bảo toàn cơ năng & Gradient Flow trong AI", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Định luật Bảo toàn Cơ năng", "F = −∇U ⇒ Công W = K_B − K_A = U_A − U_B  ⇒  K + U = const!", CYAN),
            ("Trường Tĩnh điện & Hấp dẫn", "Lực Coulomb & Newton tỷ lệ 1/r² đều là trường bảo toàn có thế năng −k/r!", TEAL),
            ("Gradient Flow trong Tối ưu hóa", "Đi ngược −∇f luôn giảm giá trị hàm mất mát mà không bị kẹt vòng lặp!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Trường bảo toàn biến tích phân đường phức tạp thành hiệu hai điểm f(B) − f(A)!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
