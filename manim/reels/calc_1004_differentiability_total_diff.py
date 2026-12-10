"""Reel 10_04: Khả vi và vi phân toàn phần."""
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


class DifferentiabilityTotalDiff(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1004)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HÀM NHIỀU BIẾN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Khả Vi & Vi Phân\nToàn Phần", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Partial derivatives exist != Differentiable
        act_chip(self, "1 · Tồn tại f_x, f_y chưa chắc Khả vi! (Ví dụ f(x, y) = √|xy|)", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Dọc trục Ox (y = 0) & Oy (x = 0)", "f(x, 0) = 0, f(0, y) = 0  ⇒  f_x(0,0) = 0, f_y(0,0) = 0!", CYAN),
            ("Nhưng dọc đường chéo y = x", "f(x, x) = |x|  ⇒  có góc nhọn V tại (0, 0), không có mặt phẳng tiếp xúc!", CORAL),
            ("Kết luận cốt lõi", "Đạo hàm riêng chỉ nhìn theo 2 trục; Khả vi đòi hỏi phẳng theo MỌI hướng!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Khả vi mạnh hơn hẳn tồn tại đạo hàm riêng!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Zooming into a differentiable point -> flattens into tangent plane
        act_chip(self, "2 · Phóng to tại điểm khả vi: Mặt cong phẳng dần thành mặt tiếp xúc", TEAL, hold=1.2)
        zoom_t = ValueTracker(1.0)

        def build_act2():
            zv = zoom_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            # Curve y = 0.5 x + 0.45 x^2 / zv (as zoom increases, curvature shrinks!)
            xs = np.linspace(-2.5, 2.5, 80)
            pts_curve = [orig + [x, 0.55 * x + (0.42 / zv) * x * x, 0] for x in xs]
            pts_tan = [orig + [x, 0.55 * x, 0] for x in xs]
            g.add(VMobject(color=GOLD, stroke_width=2.6).set_points_smoothly(pts_tan))
            g.add(VMobject(color=CYAN, stroke_width=3.8).set_points_smoothly(pts_curve))
            g.add(Dot(orig, radius=0.11, color=PINK))
            lbl = fit_lbl(Text(f"Độ phóng đại ×{zv:.1f}  |  Sai số o(‖Δx‖) tan biến nhanh hơn Δx!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Δf = f_x Δx + f_y Δy + o(√(Δx² + Δy²)): xấp xỉ mặt phẳng tiếp xúc!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(zoom_t.animate.set_value(12.0), run_time=22.0, rate_func=smooth)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Sufficient condition C^1
        act_chip(self, "3 · Điều kiện đủ cực tiện: Đạo hàm riêng liên tục (C¹) ⇒ Khả vi!", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Tháp quan hệ chuẩn xác", "f ∈ C¹ (f_x, f_y liên tục)  ⇒  f khả vi  ⇒  f liên tục & có f_x, f_y", CYAN),
            ("Kiểm tra thực chiến nhanh", "Chỉ cần tính f_x, f_y xem có liên tục tại (x₀, y₀) không!", TEAL),
            ("Phương trình mặt phẳng tiếp xúc", "z − z₀ = f_x(x₀, y₀)(x − x₀) + f_y(x₀, y₀)(y − y₀)", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Đạo hàm riêng liên tục là chiếc vé đảm bảo hàm khả vi & có mặt tiếp xúc!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Total differential & Error propagation
        act_chip(self, "4 · Vi phân toàn phần dz = f_x dx + f_y dy & Lan truyền sai số", PINK, hold=1.2)
        err_t = ValueTracker(0.02)

        def build_act4():
            ev = err_t.get_value()
            g = VGroup()
            # Cylinder V = pi r^2 h, r=10, h=20, dr = ev*10, dh = ev*20
            rel_v = 2 * ev + ev
            box = RoundedRectangle(width=6.6, height=3.2, corner_radius=0.26, color=TEAL, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.6).move_to([0, -0.7, 0])
            t1 = fit_lbl(Text("Thể tích hình trụ:  V = π r² h", font=SANS, font_size=24, color=CYAN).move_to([0, 0.25, 0]))
            t2 = fit_lbl(Text("dV = 2πrh dr + πr² dh  ⇒  dV/V = 2(dr/r) + dh/h", font=SANS, font_size=22, color=WHITE).move_to([0, -0.55, 0]))
            t3 = fit_lbl(Text(f"Sai số đo r, h là ±{ev*100:.1f}%  ⇒  Sai số V tối đa = ±{rel_v*100:.1f}%!", font=SANS, font_size=22, color=GOLD).move_to([0, -1.35, 0]))
            g.add(box, t1, t2, t3)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Sai số bán kính ảnh hưởng GẤP ĐÔI sai số chiều cao vì có mũ r²!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(err_t.animate.set_value(0.05), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications
        act_chip(self, "5 · Ứng dụng: Xấp xỉ nhanh, Thí nghiệm Vật lý & Kỹ thuật", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Tính nhẩm giá trị hàm nhiều biến", "f(x₀+Δx, y₀+Δy) ≈ f(x₀, y₀) + f_x Δx + f_y Δy", CYAN),
            ("Ước lượng sai số đo đạc phòng Lab", "Biết biến nào nhạy nhất để đầu tư thiết bị đo chính xác hơn!", TEAL),
            ("Nền tảng của Gradient & Backpropagation", "Khả vi đảm bảo tồn tại vectơ dốc nhất ∇f = (f_x, f_y)!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Vi phân toàn phần là cầu nối từ đạo hàm riêng sang xấp xỉ tuyến tính!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
