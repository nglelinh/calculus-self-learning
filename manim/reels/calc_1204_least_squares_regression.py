"""Reel 12_04: Bình phương tối thiểu và hồi quy tuyến tính."""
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


class LeastSquaresRegression(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1204)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TỐI ƯU & DỮ LIỆU", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Bình Phương Tối Thiểu\n& Hồi Quy Tuyến Tính", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Minimizing vertical squared residuals
        act_chip(self, "1 · Tìm đường thẳng khớp nhất: Tối thiểu tổng bình phương sai số", CYAN, hold=1.2)
        m_t = ValueTracker(0.1)
        pts_data = [(-2.0, -1.1), (-1.2, -0.3), (-0.4, -0.4), (0.5, 0.7), (1.3, 0.8), (2.1, 1.5)]

        def build_act1():
            mv = m_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.9, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            g.add(Line(orig + [-2.5, -2.5 * mv, 0], orig + [2.5, 2.5 * mv, 0], color=GOLD, stroke_width=3.4))
            sse = 0.0
            for x, y in pts_data:
                yhat = mv * x
                sse += (y - yhat) ** 2
                p = orig + [x, y, 0]
                ph = orig + [x, yhat, 0]
                g.add(Line(p, ph, color=CORAL, stroke_width=2.6))
                g.add(Dot(p, radius=0.09, color=CYAN))
            lbl = fit_lbl(Text(f"Hệ số góc a = {mv:.2f}  |  Tổng bình phương sai số S = {sse:.3f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("S(a, b) = ∑ (y_i − ax_i − b)²: bình phương giúp hàm trơn & phạt nặng lỗi lớn!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(m_t.animate.set_value(0.62), run_time=22.0, rate_func=smooth)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Two perspectives (Calculus ∇S = 0 vs Orthogonal Projection)
        act_chip(self, "2 · Hai góc nhìn: Giải tích (∇S = 0) & Hình học (Chiếu vuông góc)", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("Góc nhìn Giải tích:  ∂S/∂a = 0  và  ∂S/∂b = 0", "S(a, b) là paraboloid lồi ⇒ điểm dừng là cực tiểu toàn cục!", CYAN),
            ("Góc nhìn Đại số tuyến tính:  Chiếu y lên Col(X)", "Vectơ sai số (y − Xβ) vuông góc với mọi cột của ma trận X!", MINT),
            ("Hai con đường gặp nhau tại 1 phương trình!", "Xᵀ (y − Xβ) = 0   ⇔   Xᵀ X β = Xᵀ y!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Đường hồi quy là hình chiếu vuông góc của dữ liệu y lên không gian tuyến tính!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Normal equations & Closed-form solution
        act_chip(self, "3 · Phương trình chuẩn & Nghiệm đóng β* = (XᵀX)⁻¹ Xᵀy", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Hệ số góc & Tung độ gốc cho đường thẳng y = ax + b", "a = Cov(x, y) / Var(x),   b = ȳ − a x̄  (luôn đi qua tâm (x̄, ȳ)!)", CYAN),
            ("Dạng ma trận tổng quát cho d biến", "β* = (Xᵀ X)⁻¹ Xᵀ y  (khả nghịch khi các cột X độc lập tuyến tính)", GOLD),
            ("Tại sao chắc chắn là Cực tiểu toàn cục?", "Ma trận Hessian H = 2 Xᵀ X luôn nửa xác định dương!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Hồi quy tuyến tính là bài toán tối ưu lồi có nghiệm đóng tuyệt đẹp!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Nonlinear in x, still linear in parameters!
        act_chip(self, "4 · Mở rộng: Khớp parabol y = β₀ + β₁x + β₂x² vẫn dùng chuẩn!", PINK, hold=1.2)
        p_t = ValueTracker(0.0)

        def build_act4():
            pv = p_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.2, 0.0])
            pts = [(-2.0, 1.6), (-1.2, 0.5), (-0.4, 0.1), (0.4, 0.2), (1.2, 0.7), (2.0, 1.7)]
            for x, y in pts:
                g.add(Dot(orig + [x, y, 0], radius=0.09, color=CYAN))
            xs = np.linspace(-2.2, 2.2, 80)
            # Blend from straight line y = 0.8 to parabola y = 0.1 + 0.4 x^2
            pts_c = [orig + [x, (1 - pv) * 0.8 + pv * (0.1 + 0.38 * x * x), 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.5).set_points_smoothly(pts_c))
            lbl = fit_lbl(Text("Tuyến tính theo tham số β₀, β₁, β₂ ⇒ vẫn giải (XᵀX)⁻¹ Xᵀy!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Đưa x², sin x, eˣ vào cột ma trận X để khớp mọi đường cong phi tuyến!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(p_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Ridge Regression & ML
        act_chip(self, "5 · Ứng dụng: Hồi quy Ridge & Học máy chống quá khớp", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Hồi quy Ridge (L2 Regularization)", "Tối thiểu ∑(y_i − ŷ_i)² + λ‖β‖²  ⇒  β* = (XᵀX + λI)⁻¹ Xᵀy!", CYAN),
            ("Chữa bệnh đa cộng tuyến (XᵀX suy biến)", "Cộng thêm λI giúp ma trận luôn khả nghịch và ổn định số!", TEAL),
            ("Nền tảng của Kinh tế lượng & AI", "Từ dự báo giá nhà, tín dụng đến lớp đầu ra của mạng nơ-ron!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Bình phương tối thiểu là phép chiếu trực giao đưa dữ liệu nhiễu về mô hình!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
