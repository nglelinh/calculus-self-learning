"""Reel 08_01: Công thức Taylor, hệ số k!, phần dư Lagrange & Peano."""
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


class TaylorFormulaRemainder(Scene):
    def construct(self):
        stars = make_starfield(85, seed=801)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐA THỨC TAYLOR", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Công Thức Taylor\n& Phần Dư Lagrange", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Taylor polynomials hugging sin(x)
        act_chip(self, "1 · Đa thức Taylor ôm sát sin x từ bậc 1 đến bậc 7", CYAN, hold=1.2)
        deg_t = ValueTracker(1.0)

        def build_act1():
            dv = int(round(deg_t.get_value()))
            if dv % 2 == 0:
                dv = max(1, dv - 1)
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            sx, sy = 0.72, 1.4
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.2, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-4.2, 4.2, 85)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.sin(x) * sy, 0] for x in xs]))

            def taylor_sin(x, order):
                val = 0.0
                for k in range(1, order + 1, 2):
                    sign = 1 if ((k - 1) // 2) % 2 == 0 else -1
                    val += sign * (x ** k) / math.factorial(k)
                return val

            pts_t = [orig + [x * sx, np.clip(taylor_sin(x, dv) * sy, -2.1, 2.3), 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.0).set_points_smoothly(pts_t))
            lbl = fit_lbl(Text(f"Bậc n = {dv}  |  Đa thức Taylor đang ôm chặt sin x!", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("sin x ≈ x − x³/3! + x⁵/5! − x⁷/7!  (khớp vị trí, dốc, độ cong...)", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(deg_t.animate.set_value(7.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Why divide by k!? (Matching k-th derivative at 0)
        act_chip(self, "2 · Vì sao phải chia k!? Vì đạo hàm cấp k của xᵏ là k!", TEAL, hold=1.2)
        cards = VGroup()
        items = [
            ("Khớp đạo hàm cấp 1: (c₁ x)' = c₁", "Ép c₁ = f'(0) / 1!", CYAN, 1.5),
            ("Khớp đạo hàm cấp 2: (c₂ x²)'' = 2! c₂", "Ép c₂ = f''(0) / 2!", MINT, -0.35),
            ("Tổng quát cấp k: (c_k xᵏ)⁽ᵏ⁾ = k! c_k", "⇒ c_k = f⁽ᵏ⁾(a) / k!  (khử sạch hệ số k! rơi ra!)", GOLD, -2.2),
        ]
        for h, b, col, y in items:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.35, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f2 = pill("e^x = 1 + x + x²/2! + x³/3! + ...  ⇒  đạo hàm vẫn ra chính nó!", color=TEAL, size=20)
        self.play(FadeIn(f2), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(7.0)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~36s): Lagrange Remainder bound |R_n(x)| <= M |x-a|^(n+1)/(n+1)!
        act_chip(self, "3 · Phần dư Lagrange: sai số không vượt quá M|x−a|ⁿ⁺¹/(n+1)!", LAVENDER, hold=1.2)
        x3_t = ValueTracker(0.1)

        def build_act3():
            xv = x3_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 4.6, 3.0
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 1.0, 50)
            g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly([orig + [x * sx, np.sin(x) * sy, 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=2.8).set_points_smoothly([orig + [x * sx, (x - (x ** 3) / 6.0) * sy, 0] for x in xs]))
            err = abs(np.sin(xv) - (xv - (xv ** 3) / 6.0))
            bound = (xv ** 5) / 120.0
            g.add(Dot(orig + [xv * sx, np.sin(xv) * sy, 0], color=GOLD, radius=0.09))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  Sai số thật = {err:.6f} ≤ Chặn x⁵/120 = {bound:.6f}", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("R_n(x) = f⁽ⁿ⁺¹⁾(c)(x−a)ⁿ⁺¹ / (n+1)!  (tại x=1: sin 1 ≈ 0.8333, lệch < 0.0083)", color=LAVENDER, size=18)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(x3_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Peano Remainder o(x^n) for instant limits
        act_chip(self, "4 · Phần dư Peano o(xⁿ): tính giới hạn 0/0 trong 3 giây!", PINK, hold=1.2)
        z_t = ValueTracker(1.2)

        def build_act4():
            xv = z_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.7, 0.0])
            sx, sy = 4.0, 4.0
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.6, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.04, 1.25, 50)
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly([orig + [x * sx, ((np.exp(x) - 1 - x - 0.5 * x ** 2) / (x ** 3)) * sy, 0] for x in xs]))
            val = (np.exp(xv) - 1 - xv - 0.5 * xv ** 2) / (xv ** 3)
            g.add(Dot(orig + [xv * sx, val * sy, 0], color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"x = {xv:.2f}  |  (e^x−1−x−x²/2)/x³ = {val:.4f} → 1/6 ≈ 0.1667", font=SANS, font_size=19, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Thay e^x = 1 + x + x²/2 + x³/6 + o(x³) ⇒ khử sạch 0/0 khỏi L'Hôpital!", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(z_t.animate.set_value(0.05), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Pendulum small-angle & Newton second-order optimization
        act_chip(self, "5 · Ứng dụng: Con lắc nhỏ & xấp xỉ bậc 2 trong Học máy", GOLD, hold=1.2)
        pend_t = ValueTracker(0.0)

        def build_act5():
            tv = pend_t.get_value()
            g = VGroup()
            piv = np.array([0.0, 1.4, 0.0])
            th = 0.25 * np.cos(3.0 * tv)
            L = 2.8
            bob = piv + [L * np.sin(th), -L * np.cos(th), 0]
            g.add(Line(piv, bob, color=CYAN, stroke_width=3.2))
            g.add(Dot(piv, color=WHITE, radius=0.08), Dot(bob, color=GOLD, radius=0.18))
            lbl = fit_lbl(Text(f"Góc nhỏ θ = {th:+.3f} rad  |  sin θ ≈ θ (lệch < 0.3%!)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Vật lý: sinθ ≈ θ | Tối ưu: f(x+Δx) ≈ f + ∇f·Δx + ½Δxᵀ H Δx (Newton!)", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(pend_t.animate.set_value(4.5), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
