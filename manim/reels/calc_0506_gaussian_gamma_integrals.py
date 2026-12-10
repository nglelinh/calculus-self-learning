"""Reel 05_06: Tích phân Gauss và Hàm Gamma — kéo co và vòng tròn ẩn trong e^(-x^2)."""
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


class GaussianGammaIntegrals(Scene):
    def construct(self):
        stars = make_starfield(85, seed=506)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · GAUSS & GAMMA", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Gauss\n& Hàm Gamma", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): The Gaussian bell e^(-x^2) and sqrt(pi)
        act_chip(self, "1 · Bí ẩn đường cong chuông: ∫_{-∞}^{∞} e^(−x²) dx = √π", CYAN, hold=1.2)
        a_t = ValueTracker(0.2)

        def build_act1():
            av = a_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.7, 0.0])
            sx, sy = 1.0, 3.3
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs_fill = np.linspace(-av, av, 55)
            pts_f = [orig + [x * sx, np.exp(-x ** 2) * sy, 0] for x in xs_fill]
            poly = [orig + [-av * sx, 0, 0]] + pts_f + [orig + [av * sx, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=0))

            xs = np.linspace(-3.0, 3.0, 70)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.exp(-x ** 2) * sy, 0] for x in xs]))
            # Approximate integral from -av to av using Simpson/trap
            t_grid = np.linspace(-av, av, 200)
            area = float(np.trapezoid(np.exp(-t_grid ** 2), t_grid)) if hasattr(np, "trapezoid") else float(np.trapz(np.exp(-t_grid ** 2), t_grid))
            lbl = fit_lbl(Text(f"[−{av:.2f}, {av:.2f}]  ⇒  Diện tích = {area:.4f} → √π ≈ 1.7725", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("I = ∫ e^(−x²) dx ⇒ I² = ∬ e^(−r²) r dr dθ = 2π · ½ = π ⇒ I = √π!", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(a_t.animate.set_value(2.8), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Polar trick visualization (2D rings e^(-r^2))
        act_chip(self, "2 · Mẹo bình phương I²: vòng tròn ẩn trong e^(−x²−y²)", TEAL, hold=1.2)
        r_t = ValueTracker(0.2)

        def build_act2():
            rv = r_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.6, 0.0])
            for rad in np.linspace(0.3, 2.2, 7):
                op = np.exp(-rad ** 2 * 0.45) * 0.7
                g.add(Circle(radius=rad, color=CYAN, stroke_width=2.5, stroke_opacity=op).move_to(c))
            g.add(Circle(radius=rv, color=PINK, fill_color=PINK, fill_opacity=0.18, stroke_width=3.2).move_to(c))
            g.add(Arrow(c, c + [rv, 0, 0], color=GOLD, stroke_width=2.6, buff=0, max_tip_length_to_length_ratio=0.15))
            lbl = fit_lbl(Text(f"Bán kính r = {rv:.2f}  |  e^(−r²) tròn xoay ⇒ dA = r dr dθ!", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Đổi tọa độ cực x² + y² = r²: tách gọn tích phân 2 chiều thành π!", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(r_t.animate.set_value(2.2), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Gamma function tug-of-war x^(s-1) * e^(-x)
        act_chip(self, "3 · Hàm Gamma Γ(s): cuộc kéo co giữa x^(s−1) và e^(−x)", LAVENDER, hold=1.2)
        s_t = ValueTracker(1.5)

        def build_act3():
            sv = s_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.72, 2.5
            g.add(Arrow(orig - [0.2, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.05, 7.5, 65)
            vals = [(x ** (sv - 1.0)) * np.exp(-x) for x in xs]
            mx = max(vals) if max(vals) > 0 else 1.0
            pts = [orig + [x * sx, (v / mx) * sy, 0] for x, v in zip(xs, vals)]
            poly = [orig] + pts + [orig + [7.5 * sx, 0, 0]]
            g.add(Polygon(*poly, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.30, stroke_width=0))
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(pts))
            peak_x = sv - 1.0
            g.add(Dot(orig + [peak_x * sx, sy, 0], color=GOLD, radius=0.10))
            lbl = fit_lbl(Text(f"s = {sv:.2f}  |  Đỉnh tại x = s − 1 = {peak_x:.2f}  |  Γ(s+1) = s Γ(s)", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Γ(s) = ∫₀^∞ x^(s−1) e^(−x) dx  ⇒  Γ(n+1) = n!  (mở rộng giai thừa!)", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(s_t.animate.set_value(4.5), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Gamma(1/2) = sqrt(pi) connection!
        act_chip(self, "4 · Cầu nối vàng: Γ(1/2) = √π", PINK, hold=1.2)
        cards = VGroup()
        bridges = [
            ("Đặt x = t² trong Γ(1/2) = ∫₀^∞ x^(−1/2) e^(−x) dx", "dx = 2t dt ⇒ x^(−1/2) dx = 2 dt ⇒ 2 ∫₀^∞ e^(−t²) dt = √π!", CYAN, 1.3),
            ("Từ đó suy ra giai thừa bán nguyên!", "Γ(3/2) = ½√π  |  Γ(5/2) = ¾√π  |  (−½)! = √π", GOLD, -0.65),
        ]
        for h, b, col, y in bridges:
            box = RoundedRectangle(width=7.8, height=1.65, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=21, color=col).move_to([0, y + 0.36, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f4 = pill("Tích phân Gauss và Hàm Gamma là hai mặt của cùng một viên ngọc!", color=PINK, size=20)
        self.play(FadeIn(f4), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(10.0)
        self.wait(11.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications in Chi-square, Normal, Maxwell-Boltzmann
        act_chip(self, "5 · Ứng dụng: phân phối Chuẩn, Chi bình phương & Maxwell", GOLD, hold=1.2)
        apps = VGroup()
        items = [
            ("Xác suất & Thống kê", "Phân phối Chuẩn N(μ, σ²) & Chi-bình-phương χ²(k) đều chuẩn hóa bằng √π và Γ!", CYAN, 1.3),
            ("Vật lý thống kê", "Phân bố tốc độ phân tử khí Maxwell-Boltzmann dùng ∫ v² e^(−mv²/2kT) dv", MINT, -0.65),
        ]
        for h, b, col, y in items:
            box = RoundedRectangle(width=7.8, height=1.65, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.36, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            apps.add(VGroup(box, th, tb))
        f5 = pill("Công thức Stirling: n! ≈ √(2πn) (n/e)ⁿ xuất phát thẳng từ Γ(n+1)!", color=GOLD, size=19)
        self.play(FadeIn(f5), run_time=0.6)
        for c in apps:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(9.0)
        self.wait(14.0)
