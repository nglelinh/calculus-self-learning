"""Reel 14_03: Tích phân đường loại hai và công cơ học."""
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


class LineIntegralVector(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1403)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · GIẢI TÍCH VECTƠ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Đường Loại 2\n& Công Cơ Học", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Going with vs against wind -> work W = int F . dr
        act_chip(self, "1 · Đi xuôi gió vs ngược gió: Công W = ∫_C F · dr", CYAN, hold=1.2)
        t_tr = ValueTracker(-1.4)

        def build_act1():
            tv = t_tr.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            # Vector field arrows (rightward wind F = (1, 0.3))
            for gx in [-2.2, -0.7, 0.8, 2.3]:
                for gy in [-1.5, -0.4, 0.7]:
                    p = orig + [gx, gy, 0]
                    g.add(Arrow(p, p + [0.65, 0.18, 0], color=TEAL, stroke_width=1.8, buff=0))
            ts = np.linspace(-1.5, 1.5, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([orig + [1.6 * t, 1.1 * math.sin(1.3 * t), 0] for t in ts]))
            pt = orig + [1.6 * tv, 1.1 * math.sin(1.3 * tv), 0]
            vel = np.array([1.6, 1.1 * 1.3 * math.cos(1.3 * tv), 0.0])
            T = vel / np.linalg.norm(vel)
            F = np.array([1.0, 0.28, 0.0])
            g.add(Dot(pt, radius=0.11, color=PINK))
            g.add(Arrow(pt, pt + 1.1 * T, color=GOLD, stroke_width=3.8, buff=0))
            g.add(Arrow(pt, pt + 1.0 * F, color=CORAL, stroke_width=3.4, buff=0))
            dot_p = float(np.dot(F, T))
            lbl = fit_lbl(Text(f"F · T = {dot_p:+.2f}  |  Xuôi gió (dương) giúp ích, ngược gió (âm) cản trở!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("∫_C F · dr = ∫_C (P dx + Q dy) = ∫_a^b F(r(t)) · r'(t) dt", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(t_tr.animate.set_value(1.4), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Projecting F onto tangent T
        act_chip(self, "2 · Cộng thành phần tiếp tuyến F · T ds dọc đường cong", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("F cùng chiều T  (góc < 90°)", "F · T > 0  ⇒  Trường lực sinh CÔNG DƯƠNG đẩy vật đi!", MINT),
            ("F vuông góc T  (góc = 90°)", "F · T = 0  ⇒  Lực hướng tâm không sinh công!", CYAN),
            ("F ngược chiều T  (góc > 90°)", "F · T < 0  ⇒  Lực ma sát / cản trở sinh CÔNG ÂM!", CORAL),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Loại 2 chỉ tính phần lực chiếu dọc theo tiếp tuyến T của đường đi!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Orientation dependence (-C reverses sign!)
        act_chip(self, "3 · Tính chất ĐỊNH HƯỚNG: Đảo chiều đường đi ⇒ Đổi dấu tích phân!", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Loại 1 (vô hướng):  ∫_{−C} f ds = + ∫_C f ds", "Độ dài ds luôn dương nên đi xuôi hay ngược đều ra giống nhau!", CYAN),
            ("Loại 2 (vectơ):  ∫_{−C} F · dr = − ∫_C F · dr", "Đảo chiều đường đi ⇒ vectơ T đảo thành −T ⇒ công ĐỔI DẤU!", PINK),
            ("Độc lập với cách tham số hóa cùng hướng", "Đi nhanh hay đi chậm từ A đến B cùng hướng đều cho cùng 1 giá trị!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Luôn ghi rõ mũi tên hướng đi khi làm tích phân đường loại hai!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Path dependence in vortex field F = (-y, x)
        act_chip(self, "4 · Hai đường cùng điểm đầu cuối nhưng cho công KHÁC nhau!", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Trường xoáy:  F(x, y) = (−y, x)  từ (1, 0) đến (0, 1)", "Cung tròn đơn vị C₁: đi xuôi dòng xoáy ⇒ ∫_{C₁} F · dr = +π/2!", CYAN),
            ("Đoạn thẳng C₂ nối (1, 0) → (0, 1): x = 1−t, y = t", "Tính ra  ∫_{C₂} (−t)(−1) + (1−t)(1) dt = ∫₀¹ 1 dt = 1!", GOLD),
            ("Kết luận:  π/2 ≈ 1.571  ≠  1.000!", "Cùng điểm đầu & cuối nhưng công KHÁC nhau vì trường F có xoáy!", CORAL),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Khi trường lực có xoáy (không bảo toàn), tích phân phụ thuộc đường đi!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Circulation, Electromagnetism, Wing lift)
        act_chip(self, "5 · Ứng dụng: Lưu thông dòng chảy, Lực nâng & Điện từ học", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Lưu thông (Circulation) quanh vòng kín ∮_C F · dr", "Đo độ xoáy tổng cộng của dòng chất lỏng quanh một vật cản!", CYAN),
            ("Lực nâng cánh máy bay (Kutta–Joukowski)", "Lực nâng tỷ lệ trực tiếp với lưu thông Γ = ∮ v · dr quanh biên dạng cánh!", TEAL),
            ("Định luật Faraday & Ampere", "Suất điện động cảm ứng = tích phân đường của điện trường ∮ E · dr!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Tích phân đường loại hai đo tổng tác dụng có hướng dọc theo đường đi!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
