"""Reel 11_04: Công thức Taylor hàm nhiều biến."""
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


class MultivarTaylor(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1104)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TAYLOR NHIỀU BIẾN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Công Thức Taylor\nHàm Nhiều Biến", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Tangent plane is flat at ∇f=0, cannot tell min/max/saddle apart
        act_chip(self, "1 · Tại ∇f = 0, mặt phẳng tiếp xúc nằm ngang như nhau!", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Đáy thung lũng:  z = x² + y²", "Tại (0, 0): ∇f = (0, 0), mặt tiếp xúc z = 0 nằm ngang!", MINT),
            ("Đỉnh đồi:  z = −x² − y²", "Tại (0, 0): ∇f = (0, 0), mặt tiếp xúc cũng là z = 0!", CORAL),
            ("Yên ngựa:  z = x² − y²", "Tại (0, 0): ∇f = (0, 0), mặt bậc 1 vẫn mù tịt — cần bậc 2!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Bậc 1 chỉ biết độ dốc ∇f; muốn biết độ cong lồi/lõm phải lên Taylor bậc 2!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Directional slice g(t) = f(a + th) -> f(a+h) ≈ f(a) + ∇f·h + ½ h^T H h
        act_chip(self, "2 · Cắt theo hướng h: g(t) = f(a + th) ⇒ Taylor bậc 2", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("g(0) = f(a),   g'(0) = ∇f(a) · h", "Đạo hàm bậc 1 theo quy tắc chuỗi.", CYAN),
            ("g''(0) = hᵀ H(a) h", "Dạng toàn phương của ma trận Hessian H!", PINK),
            ("Công thức Taylor bậc 2", "f(a + h) ≈ f(a) + ∇f(a)·h + ½ hᵀ H(a) h", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("H là ma trận đối xứng các đạo hàm cấp 2: [f_xx, f_xy; f_xy, f_yy]!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Classifying stationary points via Hessian
        act_chip(self, "3 · Phân loại điểm dừng bằng dấu của D = f_xx f_yy − f_xy²", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("D > 0  và  f_xx > 0  (H xác định dương)", "Mọi hướng đều cong lên ⇒ ĐÁY THUNG LŨNG (Cực tiểu địa phương)!", MINT),
            ("D > 0  và  f_xx < 0  (H xác định âm)", "Mọi hướng đều cong xuống ⇒ ĐỈNH ĐỒI (Cực đại địa phương)!", CYAN),
            ("D < 0  (H có 2 giá trị riêng trái dấu)", "Hướng cong lên, hướng cong xuống ⇒ ĐIỂM YÊN NGỰA!", CORAL),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Khi D = 0, Taylor bậc 2 chưa đủ kết luận — phải xét tiếp bậc 3, bậc 4!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Animated comparison of Order 1 vs Order 2 hugging cos(x)
        act_chip(self, "4 · Xấp xỉ bậc 1 (phẳng) vs Bậc 2 (paraboloid ôm sát mặt cong)", PINK, hold=1.2)
        blend_t = ValueTracker(0.0)

        def build_act4():
            bv = blend_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.2, 0.0])
            sx, sy = 1.6, 1.9
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.8, 0], orig + [0, 2.6, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-1.7, 1.7, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, math.cos(x) * sy, 0] for x in xs]))
            # Interpolate between order 1 (y = 1) and order 2 (y = 1 - 0.5 x^2)
            pts_approx = [orig + [x * sx, (1.0 - bv * 0.5 * x * x) * sy, 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(pts_approx))
            g.add(Dot(orig + [0, sy, 0], radius=0.11, color=GOLD))
            lbl = fit_lbl(Text(f"Trọng số bậc 2 = {bv:.2f}  |  cos x cos y ≈ 1 − ½(x² + y²)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Thêm số hạng bậc 2 ½ hᵀHh giúp mặt xấp xỉ uốn cong ôm chặt mặt gốc!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(blend_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Newton's method, Physics small oscillations)
        act_chip(self, "5 · Ứng dụng: Phương pháp Newton & Dao động quanh cân bằng", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Phương pháp Newton nhiều biến", "Tìm đáy paraboloid bậc 2:  x_{k+1} = x_k − H⁻¹(x_k) ∇f(x_k)!", CYAN),
            ("Dao động nhỏ trong Vật lý", "Thế năng U(q) ≈ U₀ + ½ qᵀ K q ⇒ hệ phương trình dao động điều hòa!", TEAL),
            ("Phân tích độ nhạy & Rủi ro", "Ma trận Hessian đo độ cong hàm mất mát (flat vs sharp minima) trong AI!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Taylor nhiều biến biến mặt cong phức tạp thành dạng toàn phương dễ giải!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
