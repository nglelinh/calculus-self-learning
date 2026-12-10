"""Reel 02_06: Quy tắc L'Hôpital, thang tốc độ tăng trưởng và các dạng vô định."""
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


class LHopitalIndeterminate(Scene):
    def construct(self):
        stars = make_starfield(85, seed=206)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · QUY TẮC L'HÔPITAL", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Quy tắc L'Hôpital\n& Dạng Vô Định", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Zooming into a shared root
        act_chip(self, "1 · Phóng đại nghiệm chung: tỷ số đường cong → tỷ số tiếp tuyến", CYAN, hold=1.2)
        zoom_t = ValueTracker(1.0)

        def build_act1():
            zv = zoom_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            g.add(Arrow(orig - [3.1, 0, 0], orig + [3.1, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.3, 0], orig + [0, 2.5, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            span = 2.4 / zv
            xs = np.linspace(-span, span, 60)
            pts_f = [orig + [x * zv * 1.1, np.clip((np.exp(3 * x) - 1) * zv * 0.55, -2.1, 2.3), 0] for x in xs]
            pts_g = [orig + [x * zv * 1.1, np.clip(np.sin(2 * x) * zv * 0.55, -2.1, 2.3), 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.4).set_points_smoothly(pts_f))
            g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly(pts_g))
            g.add(Dot(orig, color=GOLD, radius=0.10))

            x_probe = 0.25 / zv
            ratio = (np.exp(3 * x_probe) - 1) / np.sin(2 * x_probe)
            lbl = fit_lbl(Text(f"Phóng đại ×{zv:.1f}  |  f(x)/g(x) = {ratio:.3f} → f'(0)/g'(0) = 1.500", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("f(a)=g(a)=0 ⇒ f(x)/g(x) ≈ f'(a)(x−a) / g'(a)(x−a) = f'(a)/g'(a)", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(zoom_t.animate.set_value(12.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Growth hierarchy ln x << x^a << e^x
        act_chip(self, "2 · Thang tốc độ tăng trưởng: ln x ≪ xᵃ ≪ e^x", TEAL, hold=1.2)
        xg_t = ValueTracker(2.0)

        def build_act2():
            xv = xg_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -2.1, 0.0])
            sx, sy = 0.38, 0.28
            g.add(Arrow(orig, orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.1, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(1.1, xv, 55)
            g.add(VMobject(color=TEAL, stroke_width=3.2).set_points_smoothly([orig + [x * sx, np.log(x) * sy, 0] for x in xs]))
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly([orig + [x * sx, np.sqrt(x) * sy, 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly([orig + [x * sx, min(np.exp(0.28 * x) * sy, 3.9), 0] for x in xs]))
            lbl = fit_lbl(Text(f"x={xv:.1f}: ln x={np.log(xv):.2f} < √x={np.sqrt(xv):.2f} ≪ e^(0.28x)={np.exp(0.28*xv):.1f}", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Tương đối tính: ((1−u)⁻¹/² − 1)/(u/2) → 1  |  x=1000: e^(0.1x) ≈ 2.69×10⁴³", color=TEAL, size=19)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(xg_t.animate.set_value(13.5), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~35s): Iterated L'Hopital (e^x - 1 - x)/x^2 -> 1/2 & (x - sin x)/x^3 -> 1/6
        act_chip(self, "3 · L'Hôpital liên tiếp: (e^x − 1 − x)/x² → 1/2 & (x − sin x)/x³ → 1/6", LAVENDER, hold=1.2)
        xr_t = ValueTracker(2.0)

        def build_act3():
            xv = xr_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 2.4, 3.0
            g.add(Arrow(orig, orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 3.9, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.05, 2.0, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly([orig + [x * sx, min(((np.exp(x) - 1 - x) / (x ** 2)) * sy, 3.7), 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=3.4).set_points_smoothly([orig + [x * sx, ((x - np.sin(x)) / (x ** 3)) * sy, 0] for x in xs]))
            v1 = (np.exp(xv) - 1 - xv) / (xv ** 2)
            v2 = (xv - np.sin(xv)) / (xv ** 3)
            g.add(Dot(orig + [xv * sx, min(v1 * sy, 3.7), 0], color=CYAN, radius=0.09))
            g.add(Dot(orig + [xv * sx, v2 * sy, 0], color=PINK, radius=0.09))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  (e^x−1−x)/x² = {v1:.3f}  |  (x−sin x)/x³ = {v2:.4f}", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Áp dụng 3 lần cho (x − sin x)/x³: → (1−cos x)/3x² → sin x/6x → 1/6", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(xr_t.animate.set_value(0.05), run_time=20.0, rate_func=smooth)
        self.wait(11.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Exponential indeterminate forms 0^0, 1^inf, inf^0
        act_chip(self, "4 · Dạng mũ 0⁰, 1^∞, ∞⁰: lấy ln rồi kéo về 0/0", PINK, hold=1.2)
        n_t = ValueTracker(1.0)

        def build_act4():
            nv = n_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.25, 0.9
            g.add(Arrow(orig, orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 3.9, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(1.0, nv, 55)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, ((1 + 1 / x) ** x) * sy, 0] for x in xs]))
            g.add(DashedLine(orig + [0, np.e * sy, 0], orig + [5.8, np.e * sy, 0], color=GOLD, stroke_width=2.0))
            val = (1 + 1 / nv) ** nv
            g.add(Dot(orig + [nv * sx, val * sy, 0], color=PINK, radius=0.10))
            lbl = fit_lbl(Text(f"n = {nv:.1f}  |  (1 + 1/n)ⁿ = {val:.4f} → e ≈ 2.7183", font=SANS, font_size=21, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("y = (1+1/x)^x  ⇒  ln y = ln(1+1/x)/(1/x) → 1  ⇒  y → e¹ = e", color=PINK, size=20)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(n_t.animate.set_value(22.0), run_time=20.0, rate_func=smooth)
        self.wait(11.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~35s): Three traps where L'Hopital fails
        act_chip(self, "5 · Ba cạm bẫy tuyệt đối không dùng L'Hôpital", GOLD, hold=1.2)
        cards = VGroup()
        traps = [
            ("Bẫy 1: Không phải dạng 0/0 hay ∞/∞", "(x² + 1)/(x + 1) tại x = 0 bằng 1 (L'Hôpital cho sai = 0!)", CORAL, 1.5),
            ("Bẫy 2: Đạo hàm quay vòng vô tận", "(x + sin x)/x → 1, nhưng L'Hôpital tách thành 1 + cos x dao động", GOLD, -0.35),
            ("Bẫy 3: Lặp vô hạn cho √(x²+1)/x", "Đạo hàm 2 lần quay lại chính nó! Hãy chia tử mẫu cho x", TEAL, -2.2),
        ]
        for h, b, col, y in traps:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.36, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))

        f5 = pill("Luôn kiểm tra dạng vô định & ưu tiên rút gọn đại số trước!", color=GOLD, size=21)
        self.play(FadeIn(f5), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(6.5)
        self.wait(14.0)
