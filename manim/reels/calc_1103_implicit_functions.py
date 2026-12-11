"""Reel 11_03: Định lý hàm ẩn và tiếp tuyến đứng."""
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


class ImplicitFunctions(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1103)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HÀM ẨN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Định Lý Hàm Ẩn\n& Tiếp Tuyến Đứng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Implicit equations that cannot be solved explicitly
        act_chip(self, "1 · Phương trình F(x, y) = 0 khi không giải nổi y = f(x)", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Ví dụ đơn giản:  x² + y² − 1 = 0", "Toàn bộ đường tròn không phải hàm, nhưng từng cung nhỏ lại là y(x)!", CYAN),
            ("Ví dụ phức tạp:  y⁵ + y + x = 0  hay  x³ + y³ − 3xy = 0", "Không có công thức căn thức nào giải nổi y theo x!", CORAL),
            ("Câu hỏi cốt lõi", "Không cần giải y(x) ra công thức, ta vẫn tìm được y'(x)!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Định lý hàm ẩn cho phép tính đạo hàm trực tiếp từ F(x, y) = 0!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Vertical tangent breakdown on unit circle (F_y = 0)
        act_chip(self, "2 · Ranh giới đổ vỡ: Tiếp tuyến đứng nơi F_y = 0", TEAL, hold=1.2)
        th_t = ValueTracker(0.75)

        def build_act2():
            tv = th_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            r = 1.9
            g.add(Circle(radius=r, color=CYAN, stroke_width=3.2).move_to(orig))
            g.add(Dot(orig + [r, 0, 0], radius=0.11, color=CORAL))
            g.add(Dot(orig - [r, 0, 0], radius=0.11, color=CORAL))
            g.add(DashedLine(orig + [r, -2.1, 0], orig + [r, 2.1, 0], color=CORAL, stroke_width=2.0))

            pt = orig + [r * math.cos(tv), r * math.sin(tv), 0]
            g.add(Dot(pt, radius=0.12, color=PINK))
            # Tangent line vector (-sin tv, cos tv)
            tdir = np.array([-math.sin(tv), math.cos(tv), 0.0])
            g.add(Line(pt - 1.1 * tdir, pt + 1.1 * tdir, color=GOLD, stroke_width=3.4))
            fy = 2 * math.sin(tv)
            status = "Tiếp tuyến ĐỨNG (F_y = 0) → ĐỔ VỠ!" if abs(fy) < 0.25 else f"F_y = 2y = {fy:+.2f} ≠ 0 (tách hàm OK)"
            lbl = fit_lbl(Text(status, font=SANS, font_size=21, color=CORAL if abs(fy) < 0.25 else GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Tại (1, 0), F_y = 2y = 0 ⇒ tiếp tuyến thẳng đứng, không tách được y(x)!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(th_t.animate.set_value(0.0), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Implicit Function Theorem & golden formula y' = -F_x / F_y
        act_chip(self, "3 · Định lý Hàm ẩn 2 biến & Công thức vàng y' = −F_x / F_y", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Giả thiết: F ∈ C¹,  F(x₀, y₀) = 0  và  F_y(x₀, y₀) ≠ 0", "Tồn tại duy nhất hàm y = y(x) khả vi trong lân cận (x₀, y₀)!", CYAN),
            ("Lấy vi phân toàn phần:  dF = F_x dx + F_y dy = 0", "Rút ngay ra hệ số góc tiếp tuyến:  y'(x) = − F_x / F_y!", GOLD),
            ("Ví dụ: x³ + y³ − 3xy = 0 tại (3/2, 3/2)", "F_x = 3x² − 3y,  F_y = 3y² − 3x  ⇒  y' = −1 ngay lập tức!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Dấu trừ xuất hiện do chuyển vế từ F_x + F_y y' = 0!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): 3 variables & Systems (Jacobian != 0)
        act_chip(self, "4 · Mở rộng 3 biến & Hệ phương trình (Định thức Jacobian ≠ 0)", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Mặt cong 3 biến F(x, y, z) = 0  (F_z ≠ 0)", "∂z/∂x = − F_x / F_z   và   ∂z/∂y = − F_y / F_z", CYAN),
            ("Hệ 2 phương trình:  F(x, y, u, v) = 0,  G(x, y, u, v) = 0", "Điều kiện tách được (u, v) theo (x, y):  det ∂(F, G)/∂(u, v) ≠ 0!", GOLD),
            ("Liên hệ với quy tắc Cramer", "Giải hệ tuyến tính hóa J_(u,v) · d[u,v] = −J_(x,y) · d[x,y]!", TEAL),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Ma trận Jacobian khác 0 chính là phiên bản nhiều biến của F_y ≠ 0!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications
        act_chip(self, "5 · Ứng dụng: Đường đồng mức, Kinh tế & Cơ học ràng buộc", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Đường đồng mức (Level Curves)", "Tiếp tuyến đường mức F(x, y) = c luôn vuông góc với Gradient ∇F!", CYAN),
            ("Kinh tế học: Tỷ lệ thay thế cận biên", "MRS = − dy/dx = U_x / U_y trên đường bàng quan U(x, y) = const.", TEAL),
            ("Cơ học & Khâu khớp Robot", "Giải độ nhạy vị trí khớp theo góc quay từ phương trình ràng buộc!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Định lý hàm ẩn mở khóa đạo hàm của mọi đường và mặt ràng buộc!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
