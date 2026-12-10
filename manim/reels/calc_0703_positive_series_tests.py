"""Reel 07_03: Các tiêu chuẩn hội tụ chuỗi số dương — tích phân, so sánh, d'Alembert & Cauchy."""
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


class PositiveSeriesTests(Scene):
    def construct(self):
        stars = make_starfield(85, seed=703)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · CHUỖI SỐ DƯƠNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tiêu Chuẩn Hội Tụ\nChuỗi Số Dương", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Integral Test & p-series (1/n^2 converges vs 1/n diverges)
        act_chip(self, "1 · Tiêu chuẩn tích phân & chuỗi p: 1/n² hội tụ, 1/n phân kỳ", CYAN, hold=1.2)
        p_t = ValueTracker(0.8)

        def build_act1():
            pv = p_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.55, 3.2
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            col = MINT if pv > 1.0 else CORAL
            for n in range(1, 10):
                h = 1.0 / (n ** pv)
                g.add(Rectangle(width=sx, height=h * sy, color=col, fill_color=col, fill_opacity=0.35, stroke_width=1.2).move_to(orig + [(n - 0.5) * sx, 0.5 * h * sy, 0]))
            xs = np.linspace(1.0, 10.0, 50)
            g.add(VMobject(color=GOLD, stroke_width=3.2).set_points_smoothly([orig + [(x - 1) * sx, (1.0 / (x ** pv)) * sy, 0] for x in xs]))
            st = "HỘI TỤ (p > 1)" if pv > 1.0 else "PHÂN KỲ (p ≤ 1)"
            lbl = fit_lbl(Text(f"Chuỗi Σ 1/n^{pv:.2f}  ⇒  {st}", font=SANS, font_size=21, color=col).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Σ 1/nᵖ hội tụ ⇔ p > 1  (chuỗi điều hòa p=1 phân kỳ chậm như ln N!)", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(p_t.animate.set_value(2.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Comparison Test (bounded above by geometric or 1/n^2)
        act_chip(self, "2 · Tiêu chuẩn so sánh: có trần hữu hạn là hội tụ!", TEAL, hold=1.2)
        n2_t = ValueTracker(2.0)

        def build_act2():
            nv = int(round(n2_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.25, 1.8
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            s_a, s_b = 0.0, 0.0
            pts_a, pts_b = [], []
            for n in range(1, nv + 1):
                s_a += 1.0 / (n ** 2 + n)
                s_b += 1.0 / (n ** 2)
                pts_a.append(orig + [n * sx, s_a * sy, 0])
                pts_b.append(orig + [n * sx, s_b * sy, 0])
            if len(pts_a) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts_a))
                g.add(VMobject(color=GOLD, stroke_width=2.8).set_points_smoothly(pts_b))
            lbl = fit_lbl(Text(f"n = {nv}  |  Σ 1/(n²+n) = {s_a:.3f}  ≤  Σ 1/n² = {s_b:.3f}", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("0 ≤ a_n ≤ b_n và Σb_n hội tụ ⇒ Σa_n hội tụ  (chuẩn bậc lớn nhất!)", color=TEAL, size=19)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(n2_t.animate.set_value(20.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): d'Alembert Ratio Test & Cauchy Root Test
        act_chip(self, "3 · Tiêu chuẩn d'Alembert & Cauchy: so sánh tốc độ cấp số nhân", LAVENDER, hold=1.2)
        n3_t = ValueTracker(1.0)

        def build_act3():
            nv = int(round(n3_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.50, 1.3
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            s = 0.0
            import math
            for n in range(1, nv + 1):
                s += (2.0 ** n) / math.factorial(n)
                g.add(Dot(orig + [n * sx, min(s * 0.45 * sy, 3.6), 0], color=LAVENDER, radius=0.09))
            g.add(DashedLine(orig + [0, (np.exp(2) - 1) * 0.45 * sy, 0], orig + [5.8, (np.exp(2) - 1) * 0.45 * sy, 0], color=GOLD, stroke_width=1.8))
            ratio = 2.0 / (nv + 1)
            lbl = fit_lbl(Text(f"Σ 2ⁿ/n!  |  n={nv}: tỷ số a_{{n+1}}/a_n = 2/{nv+1} = {ratio:.3f} → 0 < 1!", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("L = lim a_{n+1}/a_n (hay ⁿ√a_n): L < 1 ⇒ hội tụ | L > 1 ⇒ phân kỳ!", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(n3_t.animate.set_value(10.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Decision flowchart for positive series
        act_chip(self, "4 · Sơ đồ chọn tiêu chuẩn nhanh trong 5 giây", PINK, hold=1.2)
        cards = VGroup()
        flow = [
            ("Bước 1: Kiểm tra a_n → 0?", "Nếu a_n không tiến về 0 ⇒ PHÂN KỲ NGAY (không cần xét thêm!)", CORAL, 1.5),
            ("Bước 2: Có giai thừa n! hay mũ aⁿ?", "Dùng d'Alembert (tỷ số) hoặc Cauchy (căn bậc n)", CYAN, -0.35),
            ("Bước 3: Có phân thức đa thức hay căn n?", "So sánh với chuỗi p = (bậc mẫu − bậc tử)", GOLD, -2.2),
        ]
        for h, b, col, y in flow:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.35, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f4 = pill("Khi L = 1 (như 1/n và 1/n²): d'Alembert bất lực ⇒ dùng chuỗi p!", color=PINK, size=19)
        self.play(FadeIn(f4), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(7.0)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications in PageRank & Randomized Algorithms
        act_chip(self, "5 · Ứng dụng: Chuỗi PageRank & kỳ vọng thuật toán ngẫu nhiên", GOLD, hold=1.2)
        pr_t = ValueTracker(1.0)

        def build_act5():
            kv = int(round(pr_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.45, 0.55
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            s = 0.0
            for k in range(1, kv + 1):
                s += k * (0.5 ** k)
                g.add(Dot(orig + [k * sx, s * sy, 0], color=GOLD, radius=0.09))
            g.add(DashedLine(orig + [0, 2.0 * sy, 0], orig + [5.8, 2.0 * sy, 0], color=MINT, stroke_width=1.8))
            lbl = fit_lbl(Text(f"Kỳ vọng số lần tung xu: Σ k·(0.5)ᵏ = {s:.4f} → 2.000", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Damping factor d = 0.85 trong PageRank đảm bảo chuỗi Σ dⁿ hội tụ!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(pr_t.animate.set_value(11.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
