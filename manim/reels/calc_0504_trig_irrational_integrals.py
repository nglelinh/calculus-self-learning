"""Reel 05_04: Tích phân hàm lượng giác và hàm vô tỷ — tam giác vuông & lượng giác hóa."""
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


class TrigIrrationalIntegrals(Scene):
    def construct(self):
        stars = make_starfield(85, seed=504)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · LƯỢNG GIÁC & VÔ TỶ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Lượng Giác\n& Phép Thế Tam Giác", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Odd vs even powers of sin^m x cos^n x
        act_chip(self, "1 · Lũy thừa sinᵐx cosⁿx: mũ lẻ tách 1, mũ chẵn hạ bậc", CYAN, hold=1.2)
        k_t = ValueTracker(1.0)

        def build_act1():
            kv = k_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.5, 0.0])
            sx, sy = 0.90, 2.2
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 2.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 2 * np.pi, 70)
            pts_s = [orig + [x * sx, (np.sin(x) ** 2) * sy, 0] for x in xs]
            poly = [orig] + pts_s + [orig + [2 * np.pi * sx, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.28, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts_s))
            g.add(DashedLine(orig + [0, 0.5 * sy, 0], orig + [2 * np.pi * sx, 0.5 * sy, 0], color=GOLD, stroke_width=2.0))
            lbl = fit_lbl(Text(f"sin²x = ½(1 − cos 2x)  |  trung bình đúng = 0.50 (tín hiệu AC!)", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Mũ lẻ: tách sin x dx = −d(cos x)  |  Mũ chẵn: sin²x = ½(1 − cos 2x)", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(k_t.animate.set_value(2.0), run_time=19.0, rate_func=smooth)
        self.wait(13.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Trigonometric substitution x = a sin(theta) on right triangle
        act_chip(self, "2 · Phép thế tam giác: √(a²−x²) → x = a sinθ", TEAL, hold=1.2)
        th_t = ValueTracker(0.35)

        def build_act2():
            th = th_t.get_value()
            g = VGroup()
            A = np.array([-2.2, -1.6, 0.0])
            r = 3.8
            B = A + [r * np.cos(th), 0, 0]
            C = A + [r * np.cos(th), r * np.sin(th), 0]
            g.add(Polygon(A, B, C, color=CYAN, fill_color=CYAN, fill_opacity=0.18, stroke_width=3.2))
            g.add(Arc(radius=0.7, start_angle=0, angle=th, arc_center=A, color=GOLD, stroke_width=2.5))
            g.add(Text("a", font=SANS, font_size=22, color=GOLD).move_to(0.5 * (A + C) + [-0.35, 0.25, 0]))
            g.add(Text("x", font=SANS, font_size=22, color=PINK).move_to(0.5 * (B + C) + [0.35, 0, 0]))
            g.add(Text("√(a²−x²)", font=SANS, font_size=20, color=MINT).move_to(0.5 * (A + B) + [0, -0.35, 0]))
            lbl = fit_lbl(Text(f"θ = {np.rad2deg(th):.1f}°  |  x = a sinθ ⇒ √(a²−x²) = a cosθ!", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("√(a²−x²): x=a sinθ | √(a²+x²): x=a tanθ | √(x²−a²): x=a secθ", color=TEAL, size=19)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(th_t.animate.set_value(1.15), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Area of circle segment / semicircle via x = R sin(theta)
        act_chip(self, "3 · Tính diện tích hình tròn bằng phép thế x = R sinθ", LAVENDER, hold=1.2)
        ang3_t = ValueTracker(0.1)

        def build_act3():
            th = ang3_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.6, 0.0])
            sc = 1.45
            g.add(Arrow(orig - [3.4, 0, 0], orig + [3.4, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 3.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Sector(radius=2 * sc, angle=th, start_angle=0, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.35, stroke_width=2.2).move_arc_center_to(orig))
            g.add(Arc(radius=2 * sc, start_angle=0, angle=np.pi, color=GOLD, stroke_width=3.6, arc_center=orig))
            lbl = fit_lbl(Text(f"∫ √(R²−x²) dx = R²∫ cos²θ dθ = ½πR² (tại θ = {th:.2f} rad)", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("√(R²−x²) dx → R² cos²θ dθ = ½R²(θ + sinθ cosθ) + C", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(ang3_t.animate.set_value(np.pi), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Weierstrass universal tangent half-angle t = tan(x/2)
        act_chip(self, "4 · Phép thế vạn năng Weierstrass: t = tan(x/2)", PINK, hold=1.2)
        t4_t = ValueTracker(-1.8)

        def build_act4():
            tv = t4_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.7, 0.0])
            r = 1.8
            g.add(Circle(radius=r, color=CYAN, stroke_width=2.8).move_to(c))
            g.add(Arrow(c - [2.8, 0, 0], c + [2.8, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(c - [0, 2.4, 0], c + [0, 2.4, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            p_left = c + [-r, 0, 0]
            px = (1 - tv ** 2) / (1 + tv ** 2)
            py = (2 * tv) / (1 + tv ** 2)
            p_circ = c + [px * r, py * r, 0]
            p_y = c + [0, tv * r, 0]
            g.add(Line(p_left, p_circ, color=GOLD, stroke_width=2.4))
            g.add(Dot(p_left, color=GOLD, radius=0.08), Dot(p_circ, color=PINK, radius=0.10), Dot(p_y, color=MINT, radius=0.08))
            lbl = fit_lbl(Text(f"t = {tv:+.2f}  ⇒  cos x = (1−t²)/(1+t²) = {px:+.2f}, sin x = {py:+.2f}", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("t = tan(x/2) biến mọi hàm lượng giác thành hàm hữu tỷ: dx = 2dt/(1+t²)", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(t4_t.animate.set_value(1.8), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Euler substitution & AC RMS power
        act_chip(self, "5 · Giá trị hiệu dụng RMS & phép thế Euler cho √(ax²+bx+c)", GOLD, hold=1.2)
        cards = VGroup()
        items = [
            ("Kỹ thuật điện AC: giá trị hiệu dụng RMS", "V_rms = √(1/T ∫₀ᵀ V₀² sin²(ωt) dt) = V₀ / √2 ≈ 0.707 V₀", CYAN, 1.3),
            ("Phép thế Euler cho √(x² + k)", "Đặt √(x² + k) = t − x ⇒ khử sạch căn thức thành hữu tỷ!", GOLD, -0.65),
        ]
        for h, b, col, y in items:
            box = RoundedRectangle(width=7.8, height=1.65, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.36, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f5 = pill("Điện lưới 220V là RMS; đỉnh thực tế đạt 220√2 ≈ 311V!", color=GOLD, size=20)
        self.play(FadeIn(f5), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(9.0)
        self.wait(14.0)
