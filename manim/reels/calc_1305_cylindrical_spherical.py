"""Reel 13_05: Tọa độ trụ và tọa độ cầu."""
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


class CylindricalSpherical(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1305)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HỆ TỌA ĐỘ 3D", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tọa Độ Trụ\n& Tọa Độ Cầu", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Cylindrical coordinates (r, theta, z)
        act_chip(self, "1 · Tọa độ Trụ (r, θ, z): Tọa độ cực + trục cao z", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("x = r cos θ,   y = r sin θ,   z = z", "Cực kỳ lý tưởng cho hình trụ, hình nón, paraboloid tròn xoay!", CYAN),
            ("Thể tích vi phân:  dV = r dz dr dθ", "Nhân tử r xuất hiện từ tọa độ cực trên đáy Oxy!", GOLD),
            ("Lợi ích tức thì", "Biểu thức √(x² + y²) biến thành r gọn nhẹ, xóa sạch căn thức!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Tọa độ trụ biến hình tròn/trụ thành hình hộp chữ nhật [0,R]×[0,2π]×[0,H]!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Spherical coordinates (rho, phi, theta)
        act_chip(self, "2 · Tọa độ Cầu (ρ, φ, θ): Bán kính ρ, góc cực φ & góc phương vị θ", TEAL, hold=1.2)
        phi_t = ValueTracker(0.2)

        def build_act2():
            pv = phi_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            R = 2.0
            g.add(Circle(radius=R, color=TEAL, stroke_width=2.2).move_to(c))
            g.add(Ellipse(width=2 * R, height=0.65, color=TEAL, stroke_width=1.4).move_to(c))
            g.add(Arrow(c - [0, 2.2, 0], c + [0, 2.4, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            pt = c + [R * math.sin(pv), R * math.cos(pv), 0]
            g.add(Arrow(c, pt, color=GOLD, stroke_width=3.8, buff=0))
            g.add(Dot(pt, radius=0.11, color=PINK))
            g.add(DashedLine(pt, c + [R * math.sin(pv), 0, 0], color=CYAN, stroke_width=1.8))
            lbl = fit_lbl(Text(f"Góc thiên đỉnh φ = {math.degrees(pv):.0f}° (0° ở Bắc cực → 180° Nam cực)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("x = ρ sin φ cos θ,  y = ρ sin φ sin θ,  z = ρ cos φ  (r = ρ sin φ)", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(phi_t.animate.set_value(2.6), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Geometric intuition of Jacobian dV = rho^2 sin(phi)
        act_chip(self, "3 · Vì sao dV = ρ² sin φ dρ dφ dθ? Hộp cong 3 cạnh vuông góc!", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Cạnh 1 (theo tia bán kính):  dρ", "Độ dày vỏ cầu.", CYAN),
            ("Cạnh 2 (theo kinh tuyến góc φ):  ρ dφ", "Cung tròn bán kính ρ.", TEAL),
            ("Cạnh 3 (theo vĩ tuyến góc θ):  (ρ sin φ) dθ", "Bán kính vòng vĩ tuyến là r = ρ sin φ ⇒ dV = ρ² sin φ dρ dφ dθ!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Nhân 3 cạnh vuông góc của hộp cong ra ngay Jacobian ρ² sin φ!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Sphere volume & Ice-cream cone
        act_chip(self, "4 · Tính thể tích Khối cầu & Khối nón kem trong 3 dòng!", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Khối cầu bán kính R:  0 ≤ ρ ≤ R,  0 ≤ φ ≤ π,  0 ≤ θ ≤ 2π", "V = (∫₀^{2π} dθ)(∫₀^π sin φ dφ)(∫₀^R ρ² dρ) = 2π · 2 · R³/3 = 4/3 πR³!", CYAN),
            ("Khối nón kem:  0 ≤ ρ ≤ R,  0 ≤ φ ≤ α,  0 ≤ θ ≤ 2π", "Mặt nón φ = α + chỏm cầu ρ = R biến thành hình hộp phẳng!", PINK),
            ("Tích phân tách thành tích 3 tích phân 1 biến", "V_nón_kem = 2/3 π R³ (1 − cos α) — gọn không tì vết!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=21, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.6)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Đổi sang tọa độ cầu xóa sạch căn thức √(R² − x² − y²)!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Moment of inertia race (Solid sphere vs Hollow hoop)
        act_chip(self, "5 · Ứng dụng: Quả cầu đặc lăn nhanh hơn Bánh xe rỗng!", GOLD, hold=1.2)
        race_t = ValueTracker(0.0)

        def build_act5():
            rv = race_t.get_value()
            g = VGroup()
            # Inclined plane top-left to bottom-right
            p_start = np.array([-2.6, 1.3, 0.0])
            p_end = np.array([2.6, -1.6, 0.0])
            g.add(Line(p_start, p_end, color=TEAL, stroke_width=3.2))
            # Solid sphere faster (a = 5/7 g sin theta) vs hoop (a = 1/2 g sin theta)
            s_pos = p_start + min(1.0, rv * 1.0) * (p_end - p_start) + [0, 0.35, 0]
            h_pos = p_start + min(1.0, rv * 0.72) * (p_end - p_start) + [0, 0.35, 0]
            g.add(Circle(radius=0.28, color=CORAL, stroke_width=4.5).move_to(h_pos))
            g.add(Circle(radius=0.28, color=CYAN, fill_color=CYAN, fill_opacity=0.85, stroke_width=2.0).move_to(s_pos))
            g.add(Text("Quả cầu đặc: I = 2/5 mR² (NHANH HƠN!)", font=SANS, font_size=21, color=CYAN).move_to([0, -2.5, 0]))
            g.add(Text("Bánh xe rỗng: I = mR² (khối lượng tập trung ở vành)", font=SANS, font_size=21, color=CORAL).move_to([0, -3.1, 0]))
            return g

        vis5 = always_redraw(build_act5)
        f5 = pill("Mômen quán tính I = ∭ r² dm nhỏ hơn ⇒ ít tốn năng lượng quay ⇒ lăn nhanh hơn!", GOLD)
        self.play(FadeIn(vis5), FadeIn(f5), run_time=1.0)
        self.play(race_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(13.0)
