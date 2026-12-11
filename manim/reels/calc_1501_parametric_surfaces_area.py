"""Reel 15_01: Mặt tham số và diện tích mặt."""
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


class ParametricSurfacesArea(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1501)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN MẶT", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Mặt Tham Số &\nDiện Tích Mặt Cong", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~35s): Bending 2D domain D (u,v) into 3D curved surface r(u,v)
        act_chip(self, "1 · Uốn miền phẳng (u, v) thành mặt cong r(u, v)", CYAN, hold=1.2)
        bend = ValueTracker(0.0)

        def build_act1():
            b = bend.get_value()
            g = VGroup()
            c = np.array([0.0, -0.5, 0.0])
            # Draw grid of 6x6 curves morphing from flat rectangle to curved dome
            nu, nv = 6, 6
            for i in range(nu + 1):
                u = -1.0 + 2.0 * i / nu
                pts = []
                for j in range(25):
                    v = -1.0 + 2.0 * j / 24
                    x_flat, y_flat = u * 2.1, v * 1.4
                    x_c = u * 2.3
                    y_c = v * 1.3 + b * (0.95 - 0.32 * u * u - 0.25 * v * v)
                    pts.append(c + [(1 - b) * x_flat + b * x_c, (1 - b) * y_flat + b * y_c, 0])
                g.add(VMobject(color=CYAN if i % 2 == 0 else TEAL, stroke_width=2.2, stroke_opacity=0.85).set_points_smoothly(pts))
            for j in range(nv + 1):
                v = -1.0 + 2.0 * j / nv
                pts = []
                for i in range(25):
                    u = -1.0 + 2.0 * i / 24
                    x_flat, y_flat = u * 2.1, v * 1.4
                    x_c = u * 2.3
                    y_c = v * 1.3 + b * (0.95 - 0.32 * u * u - 0.25 * v * v)
                    pts.append(c + [(1 - b) * x_flat + b * x_c, (1 - b) * y_flat + b * y_c, 0])
                g.add(VMobject(color=LAVENDER if j % 2 == 0 else SKY, stroke_width=2.0, stroke_opacity=0.78).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Độ uốn mặt cong: {int(b * 100)}%", font=SANS, font_size=24, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("r(u, v) = (x(u, v), y(u, v), z(u, v)) trên miền phẳng D", CYAN)
        self.add(vis1)
        self.play(FadeIn(f1), run_time=0.8)
        self.play(bend.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(6.0)
        self.play(bend.animate.set_value(0.25), run_time=6.0, rate_func=smooth)
        self.play(bend.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(5.0)
        clear_except(self, keep)

        # ACT 2 (~35s): Tangent parallelogram r_u x r_v
        act_chip(self, "2 · Hình bình hành tiếp xúc & Pháp tuyến r_u × r_v", TEAL, hold=1.2)
        ang = ValueTracker(0.25)

        def build_act2():
            a = ang.get_value()
            g = VGroup()
            p0 = np.array([-1.2, -1.5, 0.0])
            ru = np.array([2.2, 0.7 + 0.3 * math.sin(a), 0.0])
            rv = np.array([0.8 * math.cos(a), 1.7, 0.0])
            para = Polygon(p0, p0 + ru, p0 + ru + rv, p0 + rv, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.8)
            arr_u = Arrow(p0, p0 + ru, buff=0, color=CYAN, stroke_width=5)
            arr_v = Arrow(p0, p0 + rv, buff=0, color=MINT, stroke_width=5)
            norm = Arrow(p0, p0 + np.array([-0.35, 2.7, 0.0]), buff=0, color=PINK, stroke_width=6)
            lu = Text("r_u Δu", font=SANS, font_size=22, color=CYAN).next_to(p0 + ru * 0.55, DOWN, buff=0.18)
            lv = Text("r_v Δv", font=SANS, font_size=22, color=MINT).next_to(p0 + rv * 0.55, LEFT, buff=0.18)
            ln = Text("r_u × r_v (pháp tuyến)", font=SANS, font_size=22, color=PINK).next_to(p0 + np.array([-0.35, 2.7, 0]), RIGHT, buff=0.18)
            area_val = abs(ru[0] * rv[1] - ru[1] * rv[0])
            read = fit_lbl(Text(f"Diện tích mảnh ΔS ≈ ‖r_u × r_v‖ Δu Δv  (tỉ lệ {area_val:.2f})", font=SANS, font_size=23, color=GOLD)).move_to([0, 2.35, 0])
            g.add(para, arr_u, arr_v, norm, lu, lv, ln, read)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("A(S) = ∬_D ‖r_u × r_v‖ du dv   |   Đồ thị: √(1 + g_x² + g_y²)", TEAL)
        self.add(vis2)
        self.play(FadeIn(f2), run_time=0.8)
        self.play(ang.animate.set_value(1.1), run_time=10.0, rate_func=there_and_back)
        self.wait(10.0)
        self.play(ang.animate.set_value(0.85), run_time=6.0)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 3 (~35s): Classic surfaces: Sphere & Torus
        act_chip(self, "3 · Diện tích các mặt kinh điển: Mặt cầu & Mặt xuyến", GOLD, hold=1.2)
        phi_t = ValueTracker(0.15)

        def build_act3():
            ph = phi_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.4, 0.0])
            R = 1.95
            g.add(Circle(radius=R, color=CYAN, stroke_width=2.6, fill_color=CYAN, fill_opacity=0.10).move_to(c))
            # Sweeping latitude ring
            y_ring = R * math.cos(ph)
            r_ring = R * math.sin(ph)
            g.add(Ellipse(width=max(2 * r_ring, 0.08), height=max(0.45 * r_ring, 0.04), color=GOLD, stroke_width=3.2).move_to(c + [0, y_ring, 0]))
            g.add(Line(c, c + [r_ring, y_ring, 0], color=PINK, stroke_width=3.5))
            g.add(Dot(c + [r_ring, y_ring, 0], color=GOLD, radius=0.09))
            lbl1 = fit_lbl(Text(f"Góc cực φ = {math.degrees(ph):.0f}°   |   ‖r_φ × r_θ‖ = R² sin φ", font=SANS, font_size=23, color=GOLD)).move_to([0, 2.35, 0])
            lbl2 = fit_lbl(Text("Mặt cầu: A = 4πR²   |   Mặt xuyến (torus): A = 4π²ab", font=SANS, font_size=22, color=MINT)).move_to([0, -3.15, 0])
            g.add(lbl1, lbl2)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Mặt xuyến:  2πb (chu vi nhỏ) × 2πa (quãng đường tâm) = 4π²ab", GOLD)
        self.add(vis3)
        self.play(FadeIn(f3), run_time=0.8)
        self.play(phi_t.animate.set_value(math.pi - 0.15), run_time=12.0, rate_func=smooth)
        self.wait(8.0)
        self.play(phi_t.animate.set_value(math.pi / 3), run_time=6.0, rate_func=smooth)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 4 (~35s): Paraboloid z = x^2 + y^2 example
        act_chip(self, "4 · Ví dụ: Diện tích chỏm Paraboloid z = x² + y² (z ≤ 1)", LAVENDER, hold=1.2)
        rad_t = ValueTracker(0.15)

        def build_act4():
            rv = rad_t.get_value()
            g = VGroup()
            c = np.array([0.0, -1.2, 0.0])
            xs = np.linspace(-1.8, 1.8, 80)
            g.add(VMobject(color=LAVENDER, stroke_width=3.2).set_points_smoothly([c + [x, 1.1 * (x / 1.8) ** 2 * 2.2, 0] for x in xs]))
            # Filled up to rv
            xs_fill = np.linspace(-1.8 * rv, 1.8 * rv, 60)
            g.add(VMobject(color=GOLD, stroke_width=4.5).set_points_smoothly([c + [x, 1.1 * (x / 1.8) ** 2 * 2.2, 0] for x in xs_fill]))
            y_rim = 1.1 * (rv ** 2) * 2.2
            g.add(Ellipse(width=max(3.6 * rv, 0.1), height=max(0.75 * rv, 0.05), color=CYAN, stroke_width=2.6, fill_color=CYAN, fill_opacity=0.16).move_to(c + [0, y_rim, 0]))
            area_so_far = (math.pi / 6) * ((1 + 4 * rv * rv) ** 1.5 - 1)
            lbl1 = fit_lbl(Text(f"Bán kính r = {rv:.2f}   ⇒   Diện tích ≈ {area_so_far:.2f}", font=SANS, font_size=24, color=GOLD)).move_to([0, 2.35, 0])
            lbl2 = fit_lbl(Text("Đặt cực: ∫₀²π ∫₀¹ √(1 + 4r²) r dr dθ = (π/6)(5√5 − 1) ≈ 5.33", font=SANS, font_size=21, color=CYAN)).move_to([0, -2.55, 0])
            g.add(lbl1, lbl2)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Đồ thị z = x² + y²:  √(1 + g_x² + g_y²) = √(1 + 4r²)", LAVENDER)
        self.add(vis4)
        self.play(FadeIn(f4), run_time=0.8)
        self.play(rad_t.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(10.0)
        self.play(rad_t.animate.set_value(0.65), run_time=5.0)
        self.play(rad_t.animate.set_value(1.0), run_time=4.0)
        clear_except(self, keep)

        # ACT 5 (~38s): Archimedes Hat-Box Theorem & Equal-Area Maps
        act_chip(self, "5 · Định lý Archimedes: Chiếc mũ cầu & Hình trụ ngoại tiếp", MINT, hold=1.2)
        h_t = ValueTracker(0.35)

        def build_act5():
            hv = h_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.45, 0.0])
            R = 1.9
            # Cylinder outline + Sphere
            g.add(Rectangle(width=2 * R, height=2 * R, color=TEAL, stroke_width=2.2, stroke_opacity=0.65).move_to(c))
            g.add(Circle(radius=R, color=CYAN, stroke_width=2.8).move_to(c))
            # Highlighted band of height hv*R
            band_h = hv * R
            g.add(Rectangle(width=2 * R, height=band_h, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.8).move_to(c + [0, 0.35, 0]))
            g.add(Line(c + [-R, 0.35 + band_h / 2, 0], c + [R, 0.35 + band_h / 2, 0], color=PINK, stroke_width=2.5))
            g.add(Line(c + [-R, 0.35 - band_h / 2, 0], c + [R, 0.35 - band_h / 2, 0], color=PINK, stroke_width=2.5))
            lbl1 = fit_lbl(Text(f"Chiều cao đới cầu h = {hv:.2f}R   ⇒   A_đới = 2πRh", font=SANS, font_size=24, color=GOLD)).move_to([0, 2.35, 0])
            lbl2 = fit_lbl(Text("Chiếu ngang ra hình trụ: giữ nguyên 100% DIỆN TÍCH!", font=SANS, font_size=22, color=MINT)).move_to([0, -3.15, 0])
            g.add(lbl1, lbl2)
            return g

        vis5 = always_redraw(build_act5)
        f5 = pill("Diện tích đới cầu 2πRh = diện tích hình trụ chiếu ngang!", MINT)
        self.add(vis5)
        self.play(FadeIn(f5), run_time=0.8)
        self.play(h_t.animate.set_value(1.25), run_time=10.0, rate_func=smooth)
        self.wait(25.0)
        clear_except(self, keep)
