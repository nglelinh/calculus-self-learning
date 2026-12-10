"""Reel 15_03: Tích phân mặt loại hai và thông lượng."""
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


class SurfaceFlux(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1503)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN MẶT", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Mặt Loại Hai\n& Thông Lượng Dòng Chảy", size=44, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~35s): Flux F · n through a surface
        act_chip(self, "1 · Thông lượng: lượng dòng F xuyên qua mặt theo pháp tuyến n", CYAN, hold=1.2)
        ang_t = ValueTracker(0.0)

        def build_act1():
            av = ang_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.5, 0.0])
            # Tilted surface patch
            p1 = c + [-2.0, -0.9, 0]
            p2 = c + [2.0, 0.9, 0]
            g.add(Line(p1, p2, color=TEAL, stroke_width=6))
            # Normal vector n
            n_dir = np.array([-0.41, 0.91, 0.0])
            g.add(Arrow(c, c + n_dir * 2.1, buff=0, color=PINK, stroke_width=5))
            g.add(Text("n", font=SANS, font_size=24, color=PINK).next_to(c + n_dir * 2.1, LEFT, buff=0.15))
            # Flow vector F rotating from perpendicular to parallel
            f_dir = np.array([math.sin(av), math.cos(av), 0.0])
            g.add(Arrow(c, c + f_dir * 2.3, buff=0, color=GOLD, stroke_width=5))
            g.add(Text("F", font=SANS, font_size=24, color=GOLD).next_to(c + f_dir * 2.3, RIGHT, buff=0.15))
            dot_val = float(np.dot(f_dir, n_dir))
            lbl = fit_lbl(Text(f"Thành phần xuyên qua:  F · n = {dot_val:+.2f}   (song song ⇒ 0)", font=SANS, font_size=23, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Thông lượng:  ∬_S F · dS = ∬_S (F · n) dS", CYAN)
        self.add(vis1)
        self.play(FadeIn(f1), run_time=0.8)
        self.play(ang_t.animate.set_value(1.3), run_time=10.0, rate_func=smooth)
        self.wait(10.0)
        self.play(ang_t.animate.set_value(-0.42), run_time=6.0, rate_func=smooth)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 2 (~35s): Orientable vs Mobius strip
        act_chip(self, "2 · Mặt định hướng được vs Dải Möbius một mặt", TEAL, hold=1.2)
        loop_t = ValueTracker(0.0)

        def build_act2():
            lv = loop_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.35, 0.0])
            # Draw figure-8 twisted loop representing Mobius path
            ts = np.linspace(0, 2 * math.pi, 100)
            pts = [c + [2.2 * math.sin(t), 1.15 * math.sin(2 * t), 0] for t in ts]
            g.add(VMobject(color=LAVENDER, stroke_width=4.0).set_points_smoothly(pts))
            # Moving normal arrow that flips sign after 2*pi
            ang = lv * math.pi
            px = 2.2 * math.sin(ang)
            py = 1.15 * math.sin(2 * ang)
            pos = c + [px, py, 0]
            flip = math.cos(ang * 0.5)
            n_vec = np.array([0.0, 1.3 * flip, 0.0])
            col = MINT if flip >= 0 else CORAL
            g.add(Dot(pos, color=GOLD, radius=0.10))
            if np.linalg.norm(n_vec) > 0.08:
                g.add(Arrow(pos, pos + n_vec, buff=0, color=col, stroke_width=5))
            lbl1 = fit_lbl(Text("Đi hết 1 vòng dải Möbius: pháp tuyến n ĐẢO CHIỀU (−n)!", font=SANS, font_size=22, color=CORAL)).move_to([0, 2.35, 0])
            lbl2 = fit_lbl(Text("Chỉ mặt định hướng được mới tính được thông lượng", font=SANS, font_size=22, color=MINT)).move_to([0, -2.55, 0])
            g.add(lbl1, lbl2)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Đổi hướng n → −n thì thông lượng ĐỔI DẤU", TEAL)
        self.add(vis2)
        self.play(FadeIn(f2), run_time=0.8)
        self.play(loop_t.animate.set_value(2.0), run_time=12.0, rate_func=linear)
        self.wait(10.0)
        self.play(loop_t.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.wait(4.0)
        clear_except(self, keep)

        # ACT 3 (~35s): Rain falling on dome = shadow disk area
        act_chip(self, "3 · Mưa rơi thẳng đứng trên mái vòm = diện tích cái bóng!", GOLD, hold=1.2)
        rain_t = ValueTracker(0.0)

        def build_act3():
            rv = rain_t.get_value()
            g = VGroup()
            c = np.array([0.0, -1.35, 0.0])
            R = 2.2
            g.add(Arc(radius=R, start_angle=0, angle=math.pi, color=CYAN, stroke_width=4.0).shift(c))
            g.add(Ellipse(width=2 * R, height=0.65, color=GOLD, fill_color=GOLD, fill_opacity=0.22, stroke_width=2.5).move_to(c))
            # Falling raindrops F = (0, 0, -1)
            for idx, x in enumerate([-1.6, -0.8, 0.0, 0.8, 1.6]):
                y_drop = 2.1 - ((rv * 3.2 + idx * 0.45) % 3.2)
                g.add(Arrow(c + [x, y_drop + 0.55, 0], c + [x, y_drop, 0], buff=0, color=SKY, stroke_width=3.5))
            lbl = fit_lbl(Text("F = (0, 0, −1)   ⇒   Thông lượng vào vòm = πR² (đúng bằng cái bóng!)", font=SANS, font_size=21, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("∬_vòm (0, 0, −1) · dS = ∫₀²π ∫₀^(π/2) cos φ R² sin φ dφ dθ = πR²", GOLD)
        self.add(vis3)
        self.play(FadeIn(f3), run_time=0.8)
        self.play(rain_t.animate.set_value(2.5), run_time=12.0, rate_func=linear)
        self.wait(12.0)
        self.play(rain_t.animate.set_value(4.0), run_time=8.0, rate_func=linear)
        clear_except(self, keep)

        # ACT 4 (~35s): Radial field F = (x,y,z) & Point charge Electric Flux (Gauss preview)
        act_chip(self, "4 · Điện tích điểm q: Thông lượng q/ε₀ không đổi theo bán kính R!", LAVENDER, hold=1.2)
        rad_t = ValueTracker(0.9)

        def build_act4():
            rv = rad_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.45, 0.0])
            g.add(Dot(c, color=GOLD, radius=0.14))
            g.add(Text("+q", font=SANS, font_size=20, color=GOLD).next_to(c, DOWN, buff=0.18))
            g.add(Circle(radius=rv, color=CYAN, stroke_width=3.0, fill_color=CYAN, fill_opacity=0.08).move_to(c))
            for k in range(8):
                th = k * math.pi / 4
                p_in = c + np.array([0.35 * math.cos(th), 0.35 * math.sin(th), 0])
                p_out = c + np.array([(rv + 0.45) * math.cos(th), (rv + 0.45) * math.sin(th), 0])
                g.add(Arrow(p_in, p_out, buff=0, color=PINK, stroke_width=3.0))
            lbl1 = fit_lbl(Text(f"Bán kính R = {rv:.2f}   ⇒   E ∝ 1/R²,  Diện tích = 4πR²", font=SANS, font_size=23, color=GOLD)).move_to([0, 2.35, 0])
            lbl2 = fit_lbl(Text("Tích lại: Φ_E = (q / 4πε₀R²) · 4πR² = q / ε₀ (triệt tiêu R²!)", font=SANS, font_size=22, color=MINT)).move_to([0, -3.15, 0])
            g.add(lbl1, lbl2)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Định luật Gauss: Tổng đường sức thoát ra chỉ phụ thuộc điện tích q!", LAVENDER)
        self.add(vis4)
        self.play(FadeIn(f4), run_time=0.8)
        self.play(rad_t.animate.set_value(2.15), run_time=12.0, rate_func=smooth)
        self.wait(12.0)
        self.play(rad_t.animate.set_value(1.2), run_time=8.0, rate_func=smooth)
        clear_except(self, keep)

        # ACT 5 (~38s): Graph flux formula & Fourier heat flux
        act_chip(self, "5 · Công thức đồ thị z = g(x, y) & Truyền nhiệt Fourier", MINT, hold=1.2)
        cards5 = VGroup()
        specs5 = [
            ("Mặt đồ thị z = g(x, y), hướng lên trên", "∬_S F · dS = ∬_D (−P g_x − Q g_y + R) dA", CYAN),
            ("Truyền nhiệt (Định luật Fourier)", "Mật độ dòng nhiệt q = −k ∇T  ⇒  Công suất thoát = ∬ q · n dS (W)", GOLD),
            ("Mặt cầu trong F = (x, y, z)", "F · n = R không đổi  ⇒  Thông lượng = R · 4πR² = 4πR³", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs5):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards5.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Thông lượng = công suất dòng chảy hoặc nhiệt xuyên qua mặt!", MINT)
        self.play(FadeIn(f5), run_time=0.8)
        for c in cards5:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(5.0)
        self.wait(25.0)
        clear_except(self, keep)
