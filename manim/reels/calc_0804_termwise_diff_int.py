"""Reel 08_04: Đạo hàm và tích phân từng số hạng."""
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


class TermwiseDiffInt(Scene):
    def construct(self):
        stars = make_starfield(85, seed=804)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · CHUỖI LŨY THỪA", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đạo Hàm & Tích Phân\nTừng Số Hạng", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Same radius R under termwise diff & int
        act_chip(self, "1 · Bên trong (−R, R), chuỗi hành xử như đa thức khổng lồ", CYAN, hold=1.2)
        cards = VGroup()
        rows = [
            ("Chuỗi gốc:  f(x) = ∑ c_n (x − a)ⁿ", "Bán kính hội tụ = R", CYAN),
            ("Đạo hàm từng số hạng:  f'(x) = ∑ n c_n (x − a)ⁿ⁻¹", "Bán kính hội tụ vẫn là R!", TEAL),
            ("Tích phân từng số hạng:  ∫ f(t)dt = C + ∑ c_n/(n+1) (x − a)ⁿ⁺¹", "Bán kính hội tụ vẫn là R (có thể thêm đầu mút)!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(rows):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.6)
            cards.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Định lý: Đạo hàm hay tích phân từng số hạng KHÔNG đổi bán kính R!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Integrating 1/(1+t^2) -> arctan(x)
        act_chip(self, "2 · Tích phân 1/(1 + t²) ra ngay chuỗi arctan x", TEAL, hold=1.2)
        deg_t = ValueTracker(1.0)

        def build_act2():
            k_max = int(round(deg_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 2.0, 1.8
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.0, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            xs = np.linspace(-1.25, 1.25, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, math.atan(x) * sy, 0] for x in xs]))

            pts = []
            for x in xs:
                s = sum(((-1) ** m) * (x ** (2 * m + 1)) / (2 * m + 1) for m in range(k_max))
                pts.append(orig + [x * sx, np.clip(s, -1.4, 1.4) * sy, 0])
            g.add(VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Số hạng = {k_max}  |  arctan x = x − x³/3 + x⁵/5 − ... trên [−1, 1]", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("1/(1+t²) = ∑ (−1)ⁿ t²ⁿ  ⇒  ∫ ra arctan x = ∑ (−1)ⁿ x²ⁿ⁺¹/(2n+1)", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(deg_t.animate.set_value(9.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Computing integral of e^{-x^2} from 0 to 1
        act_chip(self, "3 · Tính ∫₀¹ e^(−x²) dx mà không cần nguyên hàm sơ cấp!", LAVENDER, hold=1.2)
        terms_t = ValueTracker(1.0)

        def build_act3():
            nt = int(round(terms_t.get_value()))
            g = VGroup()
            orig = np.array([-1.8, -1.6, 0.0])
            sx, sy = 3.6, 2.8
            g.add(Arrow(orig - [0.4, 0, 0], orig + [4.3, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.4, 0], orig + [0, 3.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 1.0, 60)
            pts_true = [orig + [x * sx, math.exp(-x * x) * sy, 0] for x in xs]
            poly_pts = [orig] + pts_true + [orig + [sx, 0, 0]]
            g.add(Polygon(*poly_pts, color=TEAL, fill_color=TEAL, fill_opacity=0.22, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts_true))

            pts_approx = []
            for x in xs:
                val = sum(((-1) ** k) * (x ** (2 * k)) / math.factorial(k) for k in range(nt))
                pts_approx.append(orig + [x * sx, np.clip(val, 0, 1.2) * sy, 0])
            g.add(VMobject(color=GOLD, stroke_width=3.2).set_points_smoothly(pts_approx))

            approx_int = sum(((-1) ** k) / ((2 * k + 1) * math.factorial(k)) for k in range(nt))
            lbl = fit_lbl(Text(f"{nt} số hạng  |  ∫₀¹ e^(−x²) dx ≈ {approx_int:.6f}  (chuẩn: 0.746824)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Thay e^(−x²) = ∑ (−1)ⁿ x²ⁿ / n! rồi tích phân từng số hạng!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(terms_t.animate.set_value(6.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Reverse trick - summing numerical series
        act_chip(self, "4 · Tính tổng chuỗi số ngược dòng bằng đạo hàm chuỗi hình học", PINK, hold=1.2)
        rev_cards = VGroup()
        rev_specs = [
            ("Bước 1: Xuất phát từ  1/(1 − x) = ∑ xⁿ  (|x| < 1)", "Đạo hàm hai vế:  1/(1 − x)² = ∑ n xⁿ⁻¹", CYAN),
            ("Bước 2: Nhân thêm x  ⇒  x/(1 − x)² = ∑ n xⁿ", "Thay x = 1/2:  ∑ n / 2ⁿ = (1/2) / (1/4) = 2!", GOLD),
            ("Bước 3: Tích phân ra  −ln(1 − x) = ∑ xⁿ / n", "Thay x = 1/2:  ∑ 1 / (n · 2ⁿ) = ln 2 ≈ 0.6931!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(rev_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.6)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=21, color=WHITE), max_w=6.6)
            rev_cards.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Đạo hàm & tích phân biến chuỗi hình học thành máy tính tổng!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in rev_cards:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Leibniz pi/4 vs Machin fast pi
        act_chip(self, "5 · Tính số π: Từ Leibniz chậm chạp đến công thức Machin", GOLD, hold=1.2)
        pi_t = ValueTracker(1.0)

        def build_act5():
            n_cur = int(round(pi_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.1, 0.0])
            sy = 1.6
            g.add(Arrow(orig - [3.1, 0, 0], orig + [3.1, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.5, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Plot error on log-like scale: Leibniz ~ 1/(2n+1) vs Machin ~ (1/25)^n
            pts_leib, pts_mach = [], []
            for k in range(1, n_cur + 1):
                px = -2.4 + (k / 16.0) * 4.8
                e_l = 4.0 / (2 * k + 1)
                e_m = 4.0 * ((1.0 / 25.0) ** k) / (2 * k + 1)
                pts_leib.append(orig + [px, min(e_l, 2.0) * sy, 0])
                pts_mach.append(orig + [px, min(e_m * 10.0, 2.0) * sy, 0])

            if len(pts_leib) >= 2:
                g.add(VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly(pts_leib))
                g.add(VMobject(color=MINT, stroke_width=3.6).set_points_smoothly(pts_mach))
            lbl = fit_lbl(Text(f"n = {n_cur}  |  Leibniz (x=1): chậm  vs  Machin (x=1/5): trúng ngay 10 chữ số!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis5 = always_redraw(build_act5)
        f5 = pill("π/4 = 4 arctan(1/5) − arctan(1/239): chuỗi hội tụ siêu tốc!", GOLD)
        self.play(FadeIn(vis5), FadeIn(f5), run_time=1.0)
        self.play(pi_t.animate.set_value(16.0), run_time=20.0, rate_func=linear)
        self.wait(16.0)
