"""Reel 09_02: Đường thẳng và mặt phẳng trong không gian 3D."""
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


class LinesPlanes3D(Scene):
    def construct(self):
        stars = make_starfield(85, seed=902)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HÌNH HỌC KHÔNG GIAN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đường Thẳng\n& Mặt Phẳng 3D", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Parametric line r(t) = r0 + t*u
        act_chip(self, "1 · Đường thẳng 3D: Điểm đi qua r₀ + tham số t · chỉ phương u", CYAN, hold=1.2)
        t_val = ValueTracker(-1.5)

        def build_act1():
            tv = t_val.get_value()
            g = VGroup()
            p0 = np.array([-0.5, -0.8, 0.0])
            u = np.array([1.2, 0.7, 0.0])
            g.add(Line(p0 - 2.1 * u, p0 + 2.4 * u, color=CYAN, stroke_width=3.2))
            g.add(Dot(p0, radius=0.10, color=GOLD))
            g.add(Text("P₀", font=SANS, font_size=22, color=GOLD).move_to(p0 + [-0.35, 0.32, 0]))
            g.add(Arrow(p0, p0 + u, color=MINT, stroke_width=4.0, buff=0))
            g.add(Text("u", font=SANS, font_size=22, color=MINT).move_to(p0 + u * 0.5 + [0.28, -0.30, 0]))
            pt = p0 + tv * u
            g.add(Dot(pt, radius=0.12, color=PINK))
            g.add(Text(f"r(t)", font=SANS, font_size=22, color=PINK).move_to(pt + [0, 0.36, 0]))
            lbl = fit_lbl(Text(f"t = {tv:+.2f}  |  r(t) = r₀ + t·u  (t chạy dọc theo phương u)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Phương trình tham số: x = x₀ + at,  y = y₀ + bt,  z = z₀ + ct", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(t_val.animate.set_value(1.8), run_time=22.0, rate_func=smooth)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Plane n . (r - r0) = 0
        act_chip(self, "2 · Mặt phẳng: Vectơ pháp tuyến n vuông góc với mọi vectơ trong mặt", TEAL, hold=1.2)
        ang_t = ValueTracker(0.0)

        def build_act2():
            ang = ang_t.get_value()
            g = VGroup()
            center = np.array([0.0, -1.0, 0.0])
            # Isometric parallelogram plane
            plane_pts = [
                center + [-2.8, -0.7, 0], center + [1.8, -0.9, 0],
                center + [2.8, 0.7, 0], center + [-1.8, 0.9, 0]
            ]
            g.add(Polygon(*plane_pts, color=TEAL, fill_color=TEAL, fill_opacity=0.18, stroke_width=2.4))
            p0 = center + [-0.3, -0.1, 0]
            g.add(Dot(p0, radius=0.10, color=GOLD))
            # Normal vector n pointing straight up
            n_tip = p0 + [0, 2.1, 0]
            g.add(Arrow(p0, n_tip, color=CORAL, stroke_width=4.2, buff=0))
            g.add(Text("n = (A, B, C)", font=SANS, font_size=22, color=CORAL).move_to(n_tip + [0.95, -0.15, 0]))
            # Rotating vector (P - P0) inside plane
            v_in = np.array([1.35 * math.cos(ang), 0.42 * math.sin(ang), 0.0])
            g.add(Arrow(p0, p0 + v_in, color=CYAN, stroke_width=3.6, buff=0))
            g.add(Dot(p0 + v_in, radius=0.09, color=PINK))
            # Right angle marker
            g.add(Square(side_length=0.24, color=GOLD, stroke_width=2.0).move_to(p0 + [0.12, 0.12, 0]))
            lbl = fit_lbl(Text("n · (r − r₀) = 0  (tích vô hướng luôn bằng 0!)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Ax + By + Cz + D = 0  với pháp tuyến n = (A, B, C)", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(ang_t.animate.set_value(2 * math.pi), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Angle & intersection line between two planes
        act_chip(self, "3 · Giao tuyến 2 mặt phẳng: Chỉ phương u = n₁ × n₂", LAVENDER, hold=1.2)
        rot_t = ValueTracker(0.45)

        def build_act3():
            a = rot_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.8, 0.0])
            # Plane 1 (horizontal-ish)
            p1 = [c + [-2.8, -0.5, 0], c + [2.2, -0.7, 0], c + [2.8, 0.5, 0], c + [-2.2, 0.7, 0]]
            g.add(Polygon(*p1, color=CYAN, fill_color=CYAN, fill_opacity=0.14, stroke_width=2.2))
            # Plane 2 tilted by a
            dy = 1.6 * math.sin(a)
            dx = 1.6 * math.cos(a)
            p2 = [c + [-2.4, -0.1, 0], c + [2.4, -0.1, 0], c + [2.4 + dx * 0.3, -0.1 + dy, 0], c + [-2.4 + dx * 0.3, -0.1 + dy, 0]]
            g.add(Polygon(*p2, color=PINK, fill_color=PINK, fill_opacity=0.14, stroke_width=2.2))
            # Intersection line
            g.add(Line(c + [-2.6, -0.1, 0], c + [2.6, -0.1, 0], color=GOLD, stroke_width=4.5))
            g.add(Arrow(c + [0, -0.1, 0], c + [0, 1.5, 0], color=CYAN, stroke_width=3.2, buff=0))
            g.add(Arrow(c + [0, -0.1, 0], c + [-1.1 * math.sin(a), -0.1 + 1.1 * math.cos(a), 0], color=PINK, stroke_width=3.2, buff=0))
            deg = math.degrees(a)
            lbl = fit_lbl(Text(f"Góc giữa 2 mặt θ = {deg:.1f}°  |  cos θ = |n₁·n₂| / (‖n₁‖‖n₂‖)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Giao tuyến vuông góc cả n₁ lẫn n₂ ⇒ chỉ phương u = n₁ × n₂!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(rot_t.animate.set_value(1.25), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Point-to-plane distance by projection onto n
        act_chip(self, "4 · Khoảng cách từ điểm Q đến mặt phẳng: Chiếu lên pháp tuyến n", PINK, hold=1.2)
        proj_t = ValueTracker(0.0)

        def build_act4():
            pv = proj_t.get_value()
            g = VGroup()
            c = np.array([0.0, -1.3, 0.0])
            plane_pts = [c + [-2.8, -0.5, 0], c + [2.2, -0.7, 0], c + [2.8, 0.5, 0], c + [-2.2, 0.7, 0]]
            g.add(Polygon(*plane_pts, color=TEAL, fill_color=TEAL, fill_opacity=0.16, stroke_width=2.2))
            p0 = c + [-1.2, 0.0, 0]
            q = c + [1.2, 2.1, 0]
            h_pt = c + [1.2, 0.0, 0]
            g.add(Dot(p0, radius=0.09, color=GOLD))
            g.add(Text("P₀", font=SANS, font_size=20, color=GOLD).move_to(p0 + [-0.3, -0.3, 0]))
            g.add(Dot(q, radius=0.11, color=PINK))
            g.add(Text("Q", font=SANS, font_size=22, color=PINK).move_to(q + [0.3, 0.2, 0]))
            g.add(Arrow(p0, q, color=CYAN, stroke_width=3.2, buff=0))
            g.add(Arrow(p0, p0 + [0, 1.8, 0], color=CORAL, stroke_width=3.2, buff=0))
            # Animated drop from Q to h_pt
            cur_drop = q + pv * (h_pt - q)
            g.add(DashedLine(q, cur_drop, color=GOLD, stroke_width=3.0))
            g.add(Dot(cur_drop, radius=0.09, color=GOLD))
            lbl = fit_lbl(Text("d(Q, P) = |n · (Q − P₀)| / ‖n‖ = |Ax₀+By₀+Cz₀+D| / √(A²+B²+C²)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Bản chất khoảng cách: độ dài hình chiếu vectơ P₀Q lên pháp tuyến n!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(proj_t.animate.set_value(1.0), run_time=18.0, rate_func=smooth)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Skew lines & 3D Graphics Ray-Plane intersection
        act_chip(self, "5 · Hai đường chéo nhau & Ray-Tracing trong đồ họa 3D", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Khoảng cách 2 đường thẳng chéo nhau", "d = |(P₂ − P₁) · (u₁ × u₂)| / ‖u₁ × u₂‖ (chiếu lên pháp tuyến chung)", CYAN),
            ("Ray-Plane Intersection (Đồ họa 3D)", "Thay r(t) = r₀ + td vào n·r = D ⇒ t = (D − n·r₀)/(n·d)", TEAL),
            ("Back-face Culling trong GPU", "Kiểm tra dấu n · v_camera để bỏ qua mặt khuất phía sau vật thể!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Tích vô hướng & tích có hướng là ngôn ngữ hình học của mọi engine 3D!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(21.0)
