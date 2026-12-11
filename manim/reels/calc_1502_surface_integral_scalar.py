"""Reel 15_02: Tích phân mặt loại một."""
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


class SurfaceIntegralScalar(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1502)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN MẶT", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Mặt\nLoại Một (Vô Hướng)", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~35s): Accumulating scalar f(x,y,z) * dS over a shell
        act_chip(self, "1 · Cộng đại lượng vô hướng f trên từng mảnh dS", CYAN, hold=1.2)
        lat_t = ValueTracker(0.2)

        def build_act1():
            lv = lat_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.45, 0.0])
            R = 1.95
            # Colored temperature bands on sphere: equator warm (GOLD/CORAL), poles cool (SKY)
            for k in range(10):
                p1 = 0.08 + k * (math.pi - 0.16) / 10
                p2 = p1 + (math.pi - 0.16) / 10
                pm = 0.5 * (p1 + p2)
                heat = math.sin(pm) ** 2
                col = interpolate_color(ManimColor(SKY), ManimColor(CORAL), heat)
                y1, y2 = R * math.cos(p1), R * math.cos(p2)
                w1, w2 = R * math.sin(p1), R * math.sin(p2)
                poly = Polygon(
                    c + [-w1, y1, 0], c + [w1, y1, 0],
                    c + [w2, y2, 0], c + [-w2, y2, 0],
                    color=col, fill_color=col, fill_opacity=0.35 if pm <= lv * math.pi else 0.10, stroke_width=1.4
                )
                g.add(poly)
            g.add(Circle(radius=R, color=CYAN, stroke_width=2.6).move_to(c))
            lbl = fit_lbl(Text("Xích đạo rộng & ấm hơn cực → Phải lấy trọng số theo dS!", font=SANS, font_size=22, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("∬_S f dS = ∬_D f(r(u, v)) ‖r_u × r_v‖ du dv", CYAN)
        self.add(vis1)
        self.play(FadeIn(f1), run_time=0.8)
        self.play(lat_t.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(10.0)
        self.play(lat_t.animate.set_value(0.55), run_time=6.0)
        self.play(lat_t.animate.set_value(1.0), run_time=4.0)
        clear_except(self, keep)

        # ACT 2 (~35s): Symmetry trick on unit sphere
        act_chip(self, "2 · Mẹo đối xứng 10 giây trên mặt cầu đơn vị", TEAL, hold=1.2)
        rot_t = ValueTracker(0.0)

        def build_act2():
            rv = rot_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.35, 0.0])
            R = 1.85
            g.add(Circle(radius=R, color=TEAL, stroke_width=2.6, fill_color=TEAL, fill_opacity=0.10).move_to(c))
            # 3 symmetric axes x, y, z
            dirs = [
                ("x²", np.array([2.1, -0.5, 0.0]), CYAN),
                ("y²", np.array([-2.1, -0.5, 0.0]), MINT),
                ("z²", np.array([0.0, 2.25, 0.0]), GOLD),
            ]
            idx_hi = int(rv * 3) % 3
            for idx, (name, vec, col) in enumerate(dirs):
                sw = 6 if idx == idx_hi else 3
                g.add(Arrow(c, c + vec, buff=0, color=col, stroke_width=sw))
                g.add(Text(f"∬ {name} dS", font=SANS, font_size=22, color=col).next_to(c + vec, UP if idx == 2 else DOWN, buff=0.18))
            lbl = fit_lbl(Text("∬ x² dS = ∬ y² dS = ∬ z² dS   ⇒   3 ∬ z² dS = ∬ 1 dS = 4π", font=SANS, font_size=22, color=GOLD)).move_to([0, 2.45, 0])
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Đáp số ngay lập tức:  ∬_S z² dS = 4π / 3  (không cần tính!)", TEAL)
        self.add(vis2)
        self.play(FadeIn(f2), run_time=0.8)
        self.play(rot_t.animate.set_value(2.9), run_time=12.0, rate_func=linear)
        self.wait(10.0)
        self.play(rot_t.animate.set_value(5.0), run_time=8.0, rate_func=linear)
        self.wait(2.0)
        clear_except(self, keep)

        # ACT 3 (~35s): Centroid of hemispherical shell vs solid hemisphere
        act_chip(self, "3 · Trọng tâm vỏ bán cầu (R/2) vs bán cầu đặc (3R/8)", GOLD, hold=1.2)
        z_t = ValueTracker(0.0)

        def build_act3():
            zv = z_t.get_value()
            g = VGroup()
            c = np.array([0.0, -1.35, 0.0])
            R = 2.25
            arc = Arc(radius=R, start_angle=0, angle=math.pi, color=GOLD, stroke_width=4.0).shift(c)
            base = Line(c + [-R, 0, 0], c + [R, 0, 0], color=TEAL, stroke_width=2.5)
            g.add(arc, base)
            # Solid centroid 3/8 R vs Shell centroid 1/2 R
            y_solid = 3 / 8 * R
            y_shell = 0.5 * R
            p_cur = c + [0, zv * y_shell, 0]
            g.add(Dot(c + [0, y_solid, 0], color=SKY, radius=0.10))
            g.add(Text("Đặc: 3R/8 = 0.375R", font=SANS, font_size=20, color=SKY).next_to(c + [0, y_solid, 0], LEFT, buff=0.22))
            g.add(Dot(p_cur, color=PINK, radius=0.12))
            g.add(Text("Vỏ rỗng: R/2 = 0.50R", font=SANS, font_size=21, color=PINK).next_to(c + [0, y_shell, 0], RIGHT, buff=0.22))
            lbl = fit_lbl(Text("Vỏ rỗng dồn khối lượng ra biên nên trọng tâm CAO hơn!", font=SANS, font_size=23, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("z̄_vỏ = (∬ z dS) / (2πR²) = πR³ / (2πR²) = R / 2", GOLD)
        self.add(vis3)
        self.play(FadeIn(f3), run_time=0.8)
        self.play(z_t.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(12.0)
        self.play(z_t.animate.set_value(0.5), run_time=5.0)
        self.play(z_t.animate.set_value(1.0), run_time=5.0)
        clear_except(self, keep)

        # ACT 4 (~35s): Moment of inertia hollow shell 2/3 MR^2 vs solid 2/5 MR^2
        act_chip(self, "4 · Mômen quán tính: Vỏ cầu 2/3 MR² vs Cầu đặc 2/5 MR²", LAVENDER, hold=1.2)
        roll_t = ValueTracker(0.0)

        def build_act4():
            rv = roll_t.get_value()
            g = VGroup()
            # Two slopes/lanes comparing rolling speed
            x_solid = -2.4 + 4.8 * rv
            x_hollow = -2.4 + 3.6 * rv
            g.add(Line([-2.8, 0.85, 0], [2.8, 0.85, 0], color=TEAL, stroke_width=2.5))
            g.add(Line([-2.8, -1.15, 0], [2.8, -1.15, 0], color=CORAL, stroke_width=2.5))
            g.add(Circle(radius=0.42, color=CYAN, fill_color=CYAN, fill_opacity=0.65, stroke_width=3).move_to([x_solid, 1.32, 0]))
            g.add(Text("Cầu đặc (2/5 MR²) — lăn NHANH hơn", font=SANS, font_size=21, color=CYAN).move_to([0, 1.95, 0]))
            g.add(Circle(radius=0.42, color=CORAL, stroke_width=5).move_to([x_hollow, -0.68, 0]))
            g.add(Text("Vỏ rỗng (2/3 MR²) — lăn CHẬM hơn", font=SANS, font_size=21, color=CORAL).move_to([0, -0.05, 0]))
            lbl = fit_lbl(Text("I_z = σ ∬ (x² + y²) dS = (2/3) MR²  >  (2/5) MR²", font=SANS, font_size=23, color=GOLD)).move_to([0, -2.55, 0])
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Khối lượng nằm xa trục quay hơn ⇒ Mômen quán tính lớn hơn!", LAVENDER)
        self.add(vis4)
        self.play(FadeIn(f4), run_time=0.8)
        self.play(roll_t.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(10.0)
        self.play(roll_t.animate.set_value(0.2), run_time=4.0)
        self.play(roll_t.animate.set_value(1.0), run_time=6.0)
        clear_except(self, keep)

        # ACT 5 (~38s): Planetary average temperature T_0 - 1/3 T_1
        act_chip(self, "5 · Giải bài toán mở đầu: Nhiệt độ trung bình hành tinh", MINT, hold=1.2)
        bar_t = ValueTracker(0.0)

        def build_act5():
            bv = bar_t.get_value()
            g = VGroup()
            specs = [
                ("Cực (φ = 0, π):  T = T₀ − T₁", 0.35, SKY),
                ("Trung bình hành tinh:  T̄ = T₀ − (1/3) T₁", 0.72, GOLD),
                ("Xích đạo (φ = π/2):  T = T₀", 1.00, CORAL),
            ]
            for idx, (label, frac, col) in enumerate(specs):
                y = 1.2 - idx * 1.45
                g.add(Text(label, font=SANS, font_size=22, color=col).move_to([0, y + 0.42, 0]))
                g.add(Rectangle(width=5.4, height=0.38, color=col, stroke_width=2.0).move_to([0, y, 0]))
                w_fill = max(5.4 * frac * bv, 0.05)
                g.add(Rectangle(width=w_fill, height=0.38, color=col, fill_color=col, fill_opacity=0.65, stroke_width=0).move_to([-2.7 + w_fill / 2, y, 0]))
            return g

        vis5 = always_redraw(build_act5)
        f5 = pill("T̄ = (1 / 4πR²) ∬ (T₀ − T₁ z²/R²) dS = T₀ − T₁ / 3", MINT)
        self.add(vis5)
        self.play(FadeIn(f5), run_time=0.8)
        self.play(bar_t.animate.set_value(1.0), run_time=10.0, rate_func=smooth)
        self.wait(25.0)
        clear_except(self, keep)
