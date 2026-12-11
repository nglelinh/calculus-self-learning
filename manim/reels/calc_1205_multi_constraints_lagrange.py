"""Reel 12_05: Nhiều ràng buộc và ý nghĩa nhân tử Lagrange."""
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


class MultiConstraintsLagrange(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1205)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · LAGRANGE MỞ RỘNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Nhiều Ràng Buộc\n& Ý Nghĩa Nhân Tử λ", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Two constraints -> ∇f in span(∇g1, ∇g2)
        act_chip(self, "1 · Hai ràng buộc g₁ = 0, g₂ = 0: ∇f = λ₁∇g₁ + λ₂∇g₂", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Giao tuyến 2 mặt ràng buộc trong ℝ³", "g₁(x, y, z) = 0 và g₂(x, y, z) = 0 cắt nhau thành một đường cong C!", CYAN),
            ("Không gian pháp tuyến sinh bởi ∇g₁ và ∇g₂", "Mọi hướng trượt dọc theo đường cong C đều vuông góc cả ∇g₁ lẫn ∇g₂!", TEAL),
            ("Điều kiện dừng tại cực trị", "∇f phải vuông góc đường cong ⇒ ∇f = λ₁∇g₁ + λ₂∇g₂!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Với k ràng buộc, điều kiện chính quy là ∇g₁, ..., ∇g_k độc lập tuyến tính!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Meaning of lambda - Envelope Theorem
        act_chip(self, "2 · λ KHÔNG vô nghĩa! Định lý Bao: df*(c)/dc = λ", TEAL, hold=1.2)
        c_t = ValueTracker(1.0)

        def build_act2():
            cv = c_t.get_value()
            g = VGroup()
            orig = np.array([-2.0, -1.5, 0.0])
            sx, sy = 1.6, 1.0
            g.add(Arrow(orig - [0.3, 0, 0], orig + [4.5, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.3, 0], orig + [0, 3.0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            cs = np.linspace(0.5, 2.5, 60)
            # f*(c) = 1.1 * sqrt(c) -> concave increasing
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [c * sx, 1.45 * math.sqrt(c) * sy, 0] for c in cs]))
            val = 1.45 * math.sqrt(cv)
            slope = 1.45 / (2 * math.sqrt(cv))
            pt = orig + [cv * sx, val * sy, 0]
            g.add(Dot(pt, radius=0.12, color=PINK))
            # Tangent line of slope lambda
            g.add(Line(pt - [0.8 * sx, 0.8 * slope * sy, 0], pt + [0.8 * sx, 0.8 * slope * sy, 0], color=GOLD, stroke_width=3.0))
            lbl = fit_lbl(Text(f"Ngân sách c = {cv:.2f}  |  Độ dốc df*/dc = λ = {slope:.3f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("λ chính là giá trị tăng thêm của mục tiêu tối ưu khi nới ràng buộc 1 đơn vị!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(c_t.animate.set_value(2.3), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Shadow Price intuitive example
        act_chip(self, "3 · Giá bóng (Shadow Price) trong Kinh tế & Phân bổ nguồn lực", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Bài toán nhà máy: tối đa lợi nhuận f(x, y)", "Ràng buộc ngân sách:  g(x, y) = 2x + 3y = B", CYAN),
            ("Giải ra nhân tử Lagrange  λ = 4.5 triệu / triệu đồng", "Nghĩa là: bơm thêm 1 triệu ngân sách B ⇒ lợi nhuận tăng 4.5 triệu!", GOLD),
            ("Quyết định đầu tư thông minh", "Nếu lãi suất vay < λ ⇒ VAY THÊM để mở rộng sản xuất ngay!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("λ đo mức độ khan hiếm (độ nhạy) của ràng buộc tại điểm tối ưu!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Inequality constraints & KKT conditions
        act_chip(self, "4 · Ràng buộc bất đẳng thức g(x) ≤ 0 & Điều kiện KKT", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("1. Dừng tổng quát:  ∇f(x*) + ∑ μ_i ∇g_i(x*) = 0", "Giống Lagrange nhưng áp dụng cho cả bất đẳng thức!", CYAN),
            ("2. Đối ngẫu không âm:  μ_i ≥ 0   (cho bài toán Min)", "Ràng buộc chỉ đẩy vào trong miền hợp lệ, không kéo ngược ra ngoài.", TEAL),
            ("3. Bù trừ lỏng (Complementary Slackness):  μ_i · g_i(x*) = 0", "Ràng buộc chưa chạm trần (g_i < 0) ⇒ μ_i = 0 (bằng không ngay!)", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=21, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("KKT là phiên bản tổng quát của Lagrange cho mọi bài toán tối ưu có biên!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Mechanics, Economics, SVM)
        act_chip(self, "5 · Ứng dụng: Phản lực Cơ học, Kinh tế & Support Vector Machine", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Cơ học giải tích (Lực pháp tuyến)", "Nhân tử λ chính là ĐỘ LỚN LỰC PHẢN LỰC giữ vật trượt trên mặt cong!", CYAN),
            ("Support Vector Machine (SVM) trong AI", "Chỉ các điểm chạm biên lề (μ_i > 0) mới là Support Vectors quyết định ranh giới!", TEAL),
            ("Vận hành lưới điện (Optimal Power Flow)", "λ tại mỗi nút mạng lưới chính là giá điện biên theo thời gian thực!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Nhân tử Lagrange biến ràng buộc hình học thành giá trị vật lý & kinh tế thực!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
