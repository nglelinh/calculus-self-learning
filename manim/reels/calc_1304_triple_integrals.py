"""Reel 13_04: Tích phân ba trong không gian 3D."""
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


class TripleIntegrals(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1304)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN BỘI", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Ba\nTrong Không Gian 3D", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Non-homogeneous solid -> sum of tiny cubes dV = dx dy dz
        act_chip(self, "1 · Khối 3D không đồng chất: M = ∭_E ρ(x, y, z) dV", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Chia khối E thành vô số hộp nhỏ ΔV = Δx Δy Δz", "Mỗi hộp có mật độ gần như không đổi ρ(x, y, z)!", CYAN),
            ("Tổng khối lượng:  M = lim ∑ ρ(x_i, y_j, z_k) ΔV", "Khi hộp co về 0 ⇒ Tích phân ba: ∭_E ρ(x, y, z) dV!", TEAL),
            ("6 thứ tự lấy tích phân (Fubini 3D)", "dx dy dz,  dz dy dx,  dy dx dz... — chọn thứ tự dễ nhất!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Khi f(x, y, z) = 1 thì ∭_E 1 dV chính là THỂ TÍCH khối E!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Strategy 1 - Projection 2D + 1D along z
        act_chip(self, "2 · Chiến lược 1: Chiếu xuống sàn D (2D) + Bắn tia z (1D)", TEAL, hold=1.2)
        ray_t = ValueTracker(-1.2)

        def build_act2():
            rv = ray_t.get_value()
            g = VGroup()
            c = np.array([0.0, -1.0, 0.0])
            # Floor shadow D
            g.add(Ellipse(width=4.4, height=1.2, color=TEAL, fill_color=TEAL, fill_opacity=0.22, stroke_width=2.4).move_to(c + [0, -1.0, 0]))
            # Top dome surface
            xs = np.linspace(-2.2, 2.2, 70)
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([c + [x, 1.4 - 0.28 * x * x, 0] for x in xs]))
            g.add(VMobject(color=CYAN, stroke_width=2.2).set_points_smoothly([c + [x, -0.3 + 0.1 * x * x, 0] for x in xs]))
            # Vertical ray at x = rv
            zb = -0.3 + 0.1 * rv * rv
            zt = 1.4 - 0.28 * rv * rv
            g.add(Arrow(c + [rv, zb, 0], c + [rv, zt, 0], color=PINK, stroke_width=4.2, buff=0))
            g.add(Dot(c + [rv, -1.0, 0], radius=0.09, color=GOLD))
            lbl = fit_lbl(Text(f"Tia z đi từ đáy u₁(x,y) lên nắp u₂(x,y), rồi quét (x, y) trên bóng D!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("∭_E f dV = ∬_D [ ∫_{u₁(x,y)}^{u₂(x,y)} f(x, y, z) dz ] dA", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(ray_t.animate.set_value(1.2), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Strategy 2 - Slicing 1D + 2D
        act_chip(self, "3 · Chiến lược 2: Cắt lát ngang 2D tại mỗi cao độ z", LAVENDER, hold=1.2)
        z_t = ValueTracker(-1.1)

        def build_act3():
            zv = z_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            # Cone / paraboloid outline
            g.add(Line(c + [-2.0, 1.3, 0], c + [0, -1.5, 0], color=CYAN, stroke_width=2.6))
            g.add(Line(c + [2.0, 1.3, 0], c + [0, -1.5, 0], color=CYAN, stroke_width=2.6))
            g.add(Ellipse(width=4.0, height=0.9, color=CYAN, stroke_width=2.4).move_to(c + [0, 1.3, 0]))
            frac = (zv + 1.5) / 2.8
            g.add(Ellipse(width=4.0 * frac, height=0.9 * frac, color=PINK, fill_color=PINK, fill_opacity=0.25, stroke_width=3.6).move_to(c + [0, zv, 0]))
            lbl = fit_lbl(Text(f"Lát cắt D(z) tại z = {zv:+.2f}:  V = ∫_a^b Area(D(z)) dz!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Cắt lát 1D + 2D cực mạnh khi diện tích lát cắt Area(D(z)) có công thức gọn!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(z_t.animate.set_value(1.2), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Tetrahedron example x,y,z >= 0, x+y+z <= 1
        act_chip(self, "4 · Ví dụ chuẩn: Tứ diện x, y, z ≥ 0 và x + y + z ≤ 1", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("1. Chiếu xuống mặt Oxy (z = 0)", "Đáy là tam giác:  0 ≤ x ≤ 1,   0 ≤ y ≤ 1 − x", CYAN),
            ("2. Bắn tia z từ đáy lên mặt phẳng x + y + z = 1", "Cận z chạy từ  0  đến  1 − x − y!", TEAL),
            ("3. Tính lần lượt từng lớp", "∫₀¹ ∫₀^{1−x} (1 − x − y) dy dx = ∫₀¹ ½(1 − x)² dx = 1/6!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Thể tích tứ diện đơn vị đúng bằng 1/6 = 1/3! (trong n chiều là 1/n!)", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Mass & Center of mass of non-uniform cube
        act_chip(self, "5 · Ứng dụng: Khối lượng & Trọng tâm khối không đồng chất", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Tổng khối lượng:  M = ∭_E ρ(x, y, z) dV", "Với lập phương [0, 1]³ có ρ = x + y + z ⇒ M = 3/2.", CYAN),
            ("Tọa độ trọng tâm:  x̄ = (1/M) ∭_E x ρ dV", "Tương tự cho ȳ và z̄: trọng tâm bị kéo về phía đặc hơn!", TEAL),
            ("Kết quả bài toán mở đầu", "M = 1.5,   x̄ = ȳ = z̄ = 5/9 ≈ 0.556 (lệch khỏi tâm 0.5)!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Tích phân ba biến mật độ 3D thành khối lượng, trọng tâm & mômen quán tính!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
