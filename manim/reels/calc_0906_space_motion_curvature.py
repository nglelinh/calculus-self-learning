"""Reel 09_06: Chuyển động không gian, độ cong và phân tách gia tốc."""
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


class SpaceMotionCurvature(Scene):
    def construct(self):
        stars = make_starfield(85, seed=906)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐỘNG HỌC 3D", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Chuyển Động 3D\n& Độ Cong Quỹ Đạo", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Moving Frenet T, N frame along a curve
        act_chip(self, "1 · Khung động T, N: Tiếp tuyến tiến tới & Pháp tuyến hướng tâm cua", CYAN, hold=1.2)
        t_tr = ValueTracker(-1.4)

        def build_act1():
            tv = t_tr.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 1.65, 1.35
            ts = np.linspace(-1.6, 1.6, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([orig + [t * sx, math.sin(1.4 * t) * sy, 0] for t in ts]))

            pt = orig + [tv * sx, math.sin(1.4 * tv) * sy, 0]
            vel = np.array([sx, 1.4 * math.cos(1.4 * tv) * sy, 0.0])
            T = vel / np.linalg.norm(vel)
            # N points toward curvature center
            acc = np.array([0.0, -1.96 * math.sin(1.4 * tv) * sy, 0.0])
            acc_perp = acc - np.dot(acc, T) * T
            N = acc_perp / np.linalg.norm(acc_perp) if np.linalg.norm(acc_perp) > 1e-4 else np.array([-T[1], T[0], 0.0])

            g.add(Dot(pt, radius=0.11, color=PINK))
            g.add(Arrow(pt, pt + 1.15 * T, color=MINT, stroke_width=4.0, buff=0))
            g.add(Arrow(pt, pt + 1.05 * N, color=GOLD, stroke_width=4.0, buff=0))
            g.add(Text("T", font=SANS, font_size=22, color=MINT).move_to(pt + 1.35 * T))
            g.add(Text("N", font=SANS, font_size=22, color=GOLD).move_to(pt + 1.25 * N))
            lbl = fit_lbl(Text("T = r'(t)/‖r'(t)‖ (hướng đi)  |  N = T'(t)/‖T'(t)‖ (hướng bẻ lái)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Vectơ T luôn tiếp tuyến quỹ đạo; vectơ N luôn vuông góc T và chỉ vào tâm cua!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(t_tr.animate.set_value(1.4), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Curvature kappa & Osculating circle on parabola y = 0.7 x^2
        act_chip(self, "2 · Độ cong κ = 1/R và Đường tròn mật tiếp ôm sát khúc cua", TEAL, hold=1.2)
        x_t = ValueTracker(-1.4)

        def build_act2():
            xv = x_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sc = 1.5
            xs = np.linspace(-1.7, 1.7, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [x * sc, 0.65 * x * x * sc, 0] for x in xs]))

            # y = 0.65 x^2 -> y' = 1.3 x, y'' = 1.3
            yp = 1.3 * xv
            ypp = 1.3
            kappa = abs(ypp) / ((1.0 + yp * yp) ** 1.5)
            R = 1.0 / kappa
            # Normal unit vector inward
            T = np.array([1.0, yp, 0.0]) / math.sqrt(1.0 + yp * yp)
            N = np.array([-T[1], T[0], 0.0])
            pt = orig + np.array([xv, 0.65 * xv * xv, 0.0]) * sc
            center = pt + min(R, 3.2) * sc * N

            g.add(Circle(radius=min(R, 3.2) * sc, color=PINK, stroke_width=2.6).move_to(center))
            g.add(Dot(pt, radius=0.11, color=GOLD))
            g.add(Dot(center, radius=0.08, color=PINK))
            g.add(Line(pt, center, color=PINK, stroke_width=1.8))
            lbl = fit_lbl(Text(f"x = {xv:+.2f}  |  Độ cong κ = {kappa:.2f}  |  Bán kính R = {R:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("κ = ‖r' × r''‖ / ‖r'‖³: cua càng gắt thì bán kính R càng nhỏ, κ càng lớn!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(x_t.animate.set_value(0.0), run_time=14.0, rate_func=smooth)
        self.play(x_t.animate.set_value(1.2), run_time=8.0, rate_func=smooth)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Acceleration decomposition a = a_T T + a_N N
        act_chip(self, "3 · Phân tách gia tốc: a = a_T T (tăng ga) + a_N N (lực ép cua)", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Gia tốc tiếp tuyến:  a_T = d‖v‖/dt = (r' · r'') / ‖r'‖", "Quyết định xe TĂNG TỐC hay PHANH GẤP dọc đường đi!", CYAN),
            ("Gia tốc pháp tuyến:  a_N = κ v² = v² / R = ‖r' × r''‖ / ‖r'‖", "Gây ra LỰC LY TÂM ép bạn vào thành xe khi ôm cua!", CORAL),
            ("Định lý Pytago gia tốc:  ‖a‖² = a_T² + a_N²", "Cua gấp (R nhỏ) với tốc độ cao v ⇒ a_N tăng theo bình phương v²!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("a = a_T T + κv² N: tách riêng phần đổi tốc độ và phần đổi hướng!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Helix in 3D (constant curvature & torsion)
        act_chip(self, "4 · Đường xoắn ốc 3D: Độ cong κ và Độ xoắn τ đều là hằng số", PINK, hold=1.2)
        h_t = ValueTracker(0.2)

        def build_act4():
            tmax = h_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -2.0, 0.0])
            ts = np.linspace(0, tmax, max(12, int(tmax * 18)))
            pts = [orig + [1.7 * math.cos(2.5 * t), 0.35 * t + 0.35 * math.sin(2.5 * t), 0] for t in ts]
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(pts))
            g.add(Dot(pts[-1], radius=0.11, color=PINK))
            lbl = fit_lbl(Text("r(t) = (R cos t, R sin t, c t)  |  κ = R/(R²+c²),  τ = c/(R²+c²)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Độ xoắn τ đo tốc độ đường cong bứt ra khỏi mặt phẳng mật tiếp!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(h_t.animate.set_value(9.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Highway banking, Rollercoaster clothoid, Space orbit)
        act_chip(self, "5 · Ứng dụng: Nghiêng mặt đường, Tàu lượn & Quỹ đạo vệ tinh", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Đường cong chuyển tiếp Clothoid", "Độ cong κ tăng tuyến tính theo chiều dài để xe vào cua không bị giật!", CYAN),
            ("Thiết kế độ nghiêng mặt đường", "Cân bằng trọng lực với gia tốc hướng tâm a_N = v²/R.", TEAL),
            ("Định luật Kepler & Cơ học quỹ đạo", "Phân tách a_T, a_N tính chính xác lực đẩy tên lửa chuyển quỹ đạo!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Khung Frenet T, N, B mô tả trọn vẹn mọi chuyển động trong không gian!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
