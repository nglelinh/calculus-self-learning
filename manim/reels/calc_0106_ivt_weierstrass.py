"""Reel: Định lý giá trị trung gian, chia đôi, Weierstrass và liên tục đều — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 01_06)
# f(x) = x^3 + x - 1 on [0, 1]: f(0)=-1, f(1)=1, root ~ 0.682328
def f_cub(x):
    return x ** 3 + x - 1.0


assert f_cub(0.0) == -1.0 and f_cub(1.0) == 1.0
assert np.isclose(f_cub(0.682328), 0.0, atol=1e-5)
assert 2 ** 20 == 1048576  # n=20 bisection steps for < 1e-6


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class IVTWeierstrass(Scene):
    def construct(self):
        stars = make_starfield(85, seed=106)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐỊNH LÝ TRÊN ĐOẠN ĐÓNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giá Trị Trung Gian\n& Định Lý Weierstrass", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): IVT "crossing the river without jumping"
        # =====================================================================
        act_chip(self, "1 · Định lý Giá trị trung gian (IVT): qua sông không nhảy", CYAN, hold=1.2)
        p_t = ValueTracker(0.0)

        def build_act1():
            u = p_t.get_value()
            g = VGroup()
            orig = np.array([-2.5, -0.3, 0.0])
            sx, sy = 5.0, 1.8
            g.add(Arrow(orig + [-0.4, 0, 0], orig + [5.6, 0, 0], color=TEAL, stroke_width=2.4, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Text("Dòng sông y = 0", font=SANS, font_size=19, color=TEAL).move_to(orig + [4.6, -0.35, 0]))

            xs = np.linspace(0, max(0.02, u), 40)
            pts = [orig + [x * sx, f_cub(x) * sy, 0] for x in xs]
            g.add(VMobject(color=CYAN, stroke_width=4.0).set_points_smoothly(pts))
            g.add(Dot(orig + [0, f_cub(0) * sy, 0], color=CORAL, radius=0.10))
            g.add(Text("f(0) = −1", font=SANS, font_size=19, color=CORAL).move_to(orig + [0.4, -2.15, 0]))
            if u > 0.68:
                xr = 0.682328
                g.add(Dot(orig + [xr * sx, 0, 0], color=GOLD, radius=0.12))
                g.add(Text("f(c) = 0", font=SANS, font_size=21, color=GOLD).move_to(orig + [xr * sx, 0.42, 0]))
            if u > 0.95:
                g.add(Dot(orig + [sx, f_cub(1) * sy, 0], color=MINT, radius=0.10))
                g.add(Text("f(1) = +1", font=SANS, font_size=19, color=MINT).move_to(orig + [sx - 0.3, 2.15, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("f liên tục trên [a, b] và f(a)f(b) < 0  ⇒  ∃c ∈ (a, b): f(c) = 0", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(p_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Bisection Method on [0, 1]
        # =====================================================================
        act_chip(self, "2 · Phương pháp chia đôi: khoanh nghiệm sau 20 bước", MINT, hold=1.2)
        step_b = ValueTracker(0.0)

        def build_act2():
            k = int(step_b.get_value())
            a, b = 0.0, 1.0
            for _ in range(k):
                mid = 0.5 * (a + b)
                if f_cub(a) * f_cub(mid) <= 0:
                    b = mid
                else:
                    a = mid
            g = VGroup()
            g.add(Line([-3.0, 0.2, 0], [3.0, 0.2, 0], color=WHITE, stroke_width=2.0))
            pa = -3.0 + a * 6.0
            pb = -3.0 + b * 6.0
            g.add(Rectangle(width=max(0.08, pb - pa), height=0.55, color=MINT, fill_color=MINT, fill_opacity=0.45, stroke_width=2.5).move_to([(pa + pb) / 2, 0.2, 0]))
            g.add(Text(f"Bước {k}: [{a:.4f}, {b:.4f}]", font=SANS, font_size=25, color=MINT).move_to([0, 1.45, 0]))
            g.add(Text(f"Độ dài = 2⁻{k} = {b - a:.4f}", font=SANS, font_size=22, color=GOLD).move_to([0, -0.95, 0]))
            g.add(Text("Đạt sai số < 10⁻⁶ chỉ cần n = 20 bước (2²⁰ > 10⁶)", font=SANS, font_size=20, color=WHITE).move_to([0, -1.85, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Nghiệm x³ + x − 1 = 0 hội tụ chắc chắn về x ≈ 0.6823", color=MINT)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(step_b.animate.set_value(6.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Weierstrass & 3 Counterexamples when hypotheses fail
        # =====================================================================
        act_chip(self, "3 · Weierstrass: thiếu 1 trong 3 giả thiết là mất max/min", CORAL, hold=1.2)
        cards = [
            ("1. Thiếu đóng: f(x) = x trên (0, 1)", "Tiến sát 1 nhưng không chạm tới → mất max, min", CYAN, 1.55),
            ("2. Thiếu bị chặn: f(x) = x trên [0, +∞)", "Tăng mãi không dừng → không có max", GOLD, -0.05),
            ("3. Thiếu liên tục: 1/x trên (0, 1], f(0)=0", "Vọt ra +∞ gần 0 → không bị chặn trên [0, 1]", CORAL, -1.65),
        ]
        f3 = pill("f liên tục trên đoạn đóng [a, b]  ⇒  ảnh là [m, M]", color=CORAL)
        self.play(FadeIn(f3), run_time=0.6)
        for h, b, col, y_c in cards:
            box = RoundedRectangle(width=7.4, height=1.35, corner_radius=0.20, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y_c, 0])
            th = Text(h, font=SANS, font_size=22, color=col).move_to([0, y_c + 0.30, 0])
            tb = Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y_c - 0.25, 0])
            self.play(FadeIn(box), FadeIn(th), FadeIn(tb), run_time=1.0)
            self.wait(8.5)
        self.wait(5.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Uniform continuity (Cantor): x^2 on [0,1] vs 1/x on (0,1]
        # =====================================================================
        act_chip(self, "4 · Liên tục đều (Cantor): 1 δ dùng chung trên [a, b]", LAVENDER, hold=1.2)
        c4a = RoundedRectangle(width=7.4, height=1.9, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t4a = Text("f(x) = x² trên [0, 1]:  |x² − y²| ≤ 2|x − y|", font=SANS, font_size=23, color=MINT).move_to([0, 1.55, 0])
        t4ab = Text("Chọn δ = ε / 2 dùng chung cho mọi điểm ⇒ Liên tục đều!", font=SANS, font_size=20, color=WHITE).move_to([0, 0.85, 0])

        c4b = RoundedRectangle(width=7.4, height=1.9, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.35, 0])
        t4b = Text("f(x) = 1/x trên (0, 1]:  càng gần 0 càng dựng đứng", font=SANS, font_size=22, color=PINK).move_to([0, -1.05, 0])
        t4bb = Text("1/n − 1/(n+1) → 0 nhưng |f(x) − f(y)| = 1 ⇒ Không đều!", font=SANS, font_size=20, color=WHITE).move_to([0, -1.75, 0])

        f4 = pill("Định lý Cantor: Liên tục trên [a, b] ⇒ Liên tục đều", color=LAVENDER)
        self.play(FadeIn(c4a), FadeIn(t4a), FadeIn(t4ab), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c4b), FadeIn(t4b), FadeIn(t4bb), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Summary Takeaway
        # =====================================================================
        act_chip(self, "5 · Ba định lý trụ cột trên đoạn đóng [a, b]", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.25, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.9, 0])
        st1 = Text("IVT: chắc chắn có nghiệm   |   Weierstrass: chắc chắn có max, min", font=SANS, font_size=21, color=GOLD).move_to([0, 1.25, 0])
        st1b = Text("Cantor: liên tục đều ⇒ nền tảng cho tích phân Riemann", font=SANS, font_size=20, color=WHITE).move_to([0, 0.55, 0])
        f5 = pill("Đoạn đóng + tính liên tục = sự đảm bảo tuyệt đối trong Giải tích", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
