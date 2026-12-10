"""Reel 06_03: Công, khối lượng, trọng tâm và Định lý Pappus."""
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


class WorkMassCentroid(Scene):
    def construct(self):
        stars = make_starfield(85, seed=603)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · VẬT LÝ & CƠ HỌC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Công, Khối Lượng\n& Trọng Tâm Vật Thể", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Work with variable force W = int F(x) dx (Hooke's law)
        act_chip(self, "1 · Công cơ học khi lực thay đổi: W = ∫ F(x) dx = ½kx²", CYAN, hold=1.2)
        x1_t = ValueTracker(0.2)

        def build_act1():
            xv = x1_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 2.0, 1.4
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            poly = [orig, orig + [xv * sx, xv * sy, 0], orig + [xv * sx, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=0))
            g.add(Line(orig, orig + [2.5 * sx, 2.5 * sy, 0], color=GOLD, stroke_width=3.6))
            g.add(Dot(orig + [xv * sx, xv * sy, 0], color=PINK, radius=0.10))
            w_val = 0.5 * 100.0 * (xv ** 2)
            lbl = fit_lbl(Text(f"Độ dãn x = {xv:.2f} m  |  F = kx  ⇒  Công W = ½kx² = {w_val:.1f} J", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("W = ∫_a^b F(x) dx  |  Lò xo k=100 N/m kéo dãn 2m cần 200 J!", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(x1_t.animate.set_value(2.4), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Pumping water out of a tank (slice by slice)
        act_chip(self, "2 · Công bơm nước khỏi bể: cắt từng lát ngang mỏng dy", TEAL, hold=1.2)
        y2_t = ValueTracker(0.1)

        def build_act2():
            yv = y2_t.get_value()
            g = VGroup()
            # Cone/cylinder tank centered at [0, -0.4]
            bot = np.array([0.0, -2.0, 0.0])
            w, h = 3.6, 3.4
            g.add(Line(bot + [-w / 2, 0, 0], bot + [w / 2, 0, 0], color=WHITE, stroke_width=2.8))
            g.add(Line(bot + [-w / 2, 0, 0], bot + [-w / 2, h, 0], color=WHITE, stroke_width=2.8))
            g.add(Line(bot + [w / 2, 0, 0], bot + [w / 2, h, 0], color=WHITE, stroke_width=2.8))

            water_h = max(0.05, (1.0 - yv) * h)
            g.add(Rectangle(width=w - 0.08, height=water_h, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=0).move_to(bot + [0, 0.5 * water_h, 0]))
            slice_y = water_h
            g.add(Rectangle(width=w - 0.08, height=0.16, color=GOLD, fill_color=GOLD, fill_opacity=0.7, stroke_width=0).move_to(bot + [0, slice_y, 0]))
            g.add(Arrow(bot + [0, slice_y, 0], bot + [0, h + 0.3, 0], color=PINK, stroke_width=2.8, buff=0, max_tip_length_to_length_ratio=0.12))
            lbl = fit_lbl(Text(f"Lát nước cách miệng d = {yv*3.0:.2f} m  |  dW = ρg · A(y) · d · dy", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Mỗi lát nước ở độ sâu khác nhau đi quãng đường nâng khác nhau!", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(y2_t.animate.set_value(0.92), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Variable density mass M = int rho(x) dx
        act_chip(self, "3 · Khối lượng thanh không đồng chất: M = ∫ ρ(x) dx", LAVENDER, hold=1.2)
        x3_t = ValueTracker(0.2)

        def build_act3():
            xv = x3_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.3, 0.0])
            sx = 5.6
            n_seg = 24
            for i in range(n_seg):
                t0 = i / n_seg
                if t0 <= xv:
                    op = 0.25 + 0.70 * t0
                    g.add(Rectangle(width=sx / n_seg, height=0.65, color=LAVENDER, fill_color=LAVENDER, fill_opacity=op, stroke_width=0.5).move_to(orig + [(t0 + 0.5 / n_seg) * sx, 0.35, 0]))
            g.add(Rectangle(width=sx, height=0.65, color=WHITE, stroke_width=2.0).move_to(orig + [0.5 * sx, 0.35, 0]))
            mass = 2.0 * xv + 1.5 * (xv ** 2)
            lbl = fit_lbl(Text(f"Chiều dài x = {xv:.2f} m  |  ρ(x) = 2 + 3x  ⇒  M = {mass:.2f} kg", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("M = ∫₀ᴸ ρ(x) dx  |  x̄ = (∫₀ᴸ x ρ(x) dx) / M  (lệch về phía nặng!)", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(x3_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): 2D Planar lamina centroid (x_bar, y_bar)
        act_chip(self, "4 · Trọng tâm bản phẳng: vì sao ȳ lại có ½ f(x)²?", PINK, hold=1.2)
        s4_t = ValueTracker(0.1)

        def build_act4():
            sv = s4_t.get_value()
            g = VGroup()
            orig = np.array([-2.4, -1.8, 0.0])
            sx, sy = 4.6, 2.8
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 1.0, 50)
            pts = [orig + [x * sx, (1 - x ** 2) * sy, 0] for x in xs]
            poly = [orig] + pts + [orig + [sx, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly(pts))

            h = (1 - sv ** 2) * sy
            g.add(Rectangle(width=0.16, height=max(0.05, h), color=GOLD, fill_color=GOLD, fill_opacity=0.6, stroke_width=1.0).move_to(orig + [sv * sx, 0.5 * h, 0]))
            g.add(Dot(orig + [sv * sx, 0.5 * h, 0], color=PINK, radius=0.10))
            # Exact centroid of (1 - x^2) on [0, 1]: xbar = 3/8 = 0.375, ybar = 2/5 = 0.4
            g.add(Dot(orig + [0.375 * sx, 0.4 * sy, 0], color=GOLD, radius=0.12))
            lbl = fit_lbl(Text(f"Tâm dải dọc ở ½f(x) ⇒ M_x = ∫ ½f(x)² dx  |  (x̄, ȳ) = (0.375, 0.400)", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("M_y = ∫ x f(x) dx  |  M_x = ∫ ½f(x)² dx  ⇒  (x̄, ȳ) = (M_y/A, M_x/A)", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(s4_t.animate.set_value(0.90), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Pappus Centroid Theorem V = 2*pi*R_bar * A
        act_chip(self, "5 · Định lý Pappus: V = (quãng đường trọng tâm) × diện tích", GOLD, hold=1.2)
        p_t = ValueTracker(0.2)

        def build_act5():
            pv = p_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.7, 0.0])
            R = 1.65
            r = 0.55
            g.add(Circle(radius=R, color=GOLD, stroke_width=2.2).move_to(c))
            ang = pv * 2 * np.pi
            for a in np.linspace(0, ang, max(4, int(pv * 36))):
                pos = c + [R * np.cos(a), R * np.sin(a), 0]
                g.add(Circle(radius=r, color=CYAN, stroke_width=1.4, stroke_opacity=0.45).move_to(pos))
            cur_pos = c + [R * np.cos(ang), R * np.sin(ang), 0]
            g.add(Circle(radius=r, color=PINK, fill_color=PINK, fill_opacity=0.30, stroke_width=2.8).move_to(cur_pos))
            g.add(Dot(cur_pos, color=GOLD, radius=0.09))
            lbl = fit_lbl(Text(f"Quay {int(pv*360)}°  |  V_torus = 2πR · (πr²) = 2π²Rr²!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Pappus: V = 2π r̄ · A  (tính thể tích bánh xuyến trong 1 dòng!)", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(p_t.animate.set_value(1.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
