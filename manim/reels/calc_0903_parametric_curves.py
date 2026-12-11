"""Reel 09_03: Đường cong tham số và độ dài cung."""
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


class ParametricCurves(Scene):
    def construct(self):
        stars = make_starfield(85, seed=903)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐƯỜNG CONG THAM SỐ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đường Cong Tham Số\n& Độ Dài Cung", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Lissajous curve (x(t), y(t)) that y = f(x) cannot express
        act_chip(self, "1 · Tại sao y = f(x) không đủ? Quỹ đạo (x(t), y(t)) tự cắt nhau", CYAN, hold=1.2)
        t_tr = ValueTracker(0.1)

        def build_act1():
            tmax = t_tr.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 2.3, 1.85
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.1, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0, tmax, max(10, int(tmax * 25)))
            pts = [orig + [math.sin(2 * t) * sx, math.sin(3 * t) * sy, 0] for t in ts]
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(pts))
            cur = pts[-1]
            g.add(Dot(cur, radius=0.12, color=PINK))
            lbl = fit_lbl(Text(f"t = {tmax:.2f} rad  |  x(t) = sin 2t,  y(t) = sin 3t  (tự cắt & uốn vòng!)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Tham số t là thời gian: một x có thể ứng nhiều y (đường tròn, vòng lặp)!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(t_tr.animate.set_value(2 * math.pi), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Velocity vector r'(t) and smoothness r'(t) != 0 (cusp at t=0)
        act_chip(self, "2 · Vectơ tiếp tuyến r'(t) và điều kiện trơn r'(t) ≠ 0", TEAL, hold=1.2)
        c_t = ValueTracker(-1.2)

        def build_act2():
            tv = c_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sx, sy = 1.5, 2.0
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 3.2, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(-1.25, 1.25, 90)
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [(t ** 3) * sx, (t ** 2) * sy, 0] for t in ts]))
            pt = orig + [(tv ** 3) * sx, (tv ** 2) * sy, 0]
            vel = np.array([3 * (tv ** 2) * sx, 2 * tv * sy, 0.0]) * 0.35
            g.add(Dot(pt, radius=0.11, color=PINK))
            if np.linalg.norm(vel) > 0.08:
                g.add(Arrow(pt, pt + vel, color=GOLD, stroke_width=3.8, buff=0))
            lbl = fit_lbl(Text(f"t = {tv:+.2f}  |  (t³, t²): tại t = 0, r'(0) = (0,0) ⇒ tạo MŨI NHỌN!", font=SANS, font_size=21, color=CORAL if abs(tv) < 0.2 else GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Đường cong trơn khi r'(t) ≠ 0; tại r'(t) = 0 vận tốc dừng, có thể gãy góc!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(c_t.animate.set_value(1.2), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Arc length polygonal approximation
        act_chip(self, "3 · Độ dài cung: Cộng vi phân ds = √(x'(t)² + y'(t)²) dt", LAVENDER, hold=1.2)
        n_seg = ValueTracker(3.0)

        def build_act3():
            ns = int(round(n_seg.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 2.2, 1.7
            ts_smooth = np.linspace(0, math.pi, 80)
            g.add(VMobject(color=CYAN, stroke_width=2.6).set_points_smoothly([orig + [math.cos(t) * sx * (-1), math.sin(t) * sy, 0] for t in ts_smooth]))

            ts_poly = np.linspace(0, math.pi, ns + 1)
            pts_poly = [orig + [-math.cos(t) * sx, math.sin(t) * sy, 0] for t in ts_poly]
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_as_corners(pts_poly))
            for p in pts_poly:
                g.add(Dot(p, radius=0.07, color=PINK))
            length_est = sum(np.linalg.norm((pts_poly[i + 1] - pts_poly[i]) / [sx, sy, 1]) for i in range(ns))
            lbl = fit_lbl(Text(f"N = {ns} đoạn thẳng  |  Tổng dây cung ≈ {length_est:.4f} → π ≈ 3.1416", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("L = ∫ₐᵇ √(x'(t)² + y'(t)²) dt = ∫ₐᵇ ‖r'(t)‖ dt (tích phân tốc độ!)", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(n_seg.animate.set_value(24.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Arc-length parameterization (constant speed = 1)
        act_chip(self, "4 · Tham số hóa độ dài cung s: Tốc độ luôn bằng 1", PINK, hold=1.2)
        u_t = ValueTracker(0.0)

        def build_act4():
            uv = u_t.get_value()
            g = VGroup()
            # Compare two tracks: top = non-uniform t^2, bottom = uniform s
            y_top, y_bot = 0.7, -1.2
            g.add(Line([-2.8, y_top, 0], [2.8, y_top, 0], color=CORAL, stroke_width=3.0))
            g.add(Line([-2.8, y_bot, 0], [2.8, y_bot, 0], color=MINT, stroke_width=3.0))
            x_non = -2.8 + 5.6 * (uv ** 2)
            x_uni = -2.8 + 5.6 * uv
            g.add(Dot([x_non, y_top, 0], radius=0.14, color=CORAL))
            g.add(Dot([x_uni, y_bot, 0], radius=0.14, color=MINT))
            g.add(fit_lbl(Text("Tham số t thường: x(t) = t² (lúc chậm, lúc vọt nhanh!)", font=SANS, font_size=21, color=CORAL).move_to([0, y_top + 0.55, 0])))
            g.add(fit_lbl(Text("Tham số độ dài cung s: ‖r'(s)‖ = 1 (chạy ĐỀU tăm tắp!)", font=SANS, font_size=21, color=MINT).move_to([0, y_bot + 0.55, 0])))
            lbl = fit_lbl(Text(f"Tiến độ u = {uv:.2f}  |  Đều tốc độ cực kỳ quan trọng cho robot & animation!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Tham số hóa theo độ dài cung s giúp tách hình dạng khỏi tốc độ chạy!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(u_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications Bezier, Fonts, Robotics
        act_chip(self, "5 · Ứng dụng: Đường cong Bézier, Font chữ và Quỹ đạo Robot", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Đường cong Bézier & Vector Font", "Mọi chữ cái trên màn hình đều là các đoạn cong tham số bậc 3!", CYAN),
            ("Lập trình quỹ đạo Robot & CNC", "Tham số độ dài cung giúp đầu cắt di chuyển đều, không giật cục!", TEAL),
            ("Đường Cycloid (đường trượt nhanh nhất)", "Viên bi trượt theo cycloid tới đích nhanh hơn cả đường thẳng!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Đường cong tham số mở khóa mọi quỹ đạo tự do trong mặt phẳng và 3D!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(21.0)
