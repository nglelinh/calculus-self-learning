"""Reel 07_04: Chuỗi đan dấu, hội tụ tuyệt đối, bán hội tụ và định lý Riemann."""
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


class AlternatingAbsoluteSeries(Scene):
    def construct(self):
        stars = make_starfield(85, seed=704)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · CHUỖI ĐAN DẤU", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Chuỗi Đan Dấu &\nHội Tụ Tuyệt Đối", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Shrinking pendulum on number line (Leibniz criterion)
        act_chip(self, "1 · Con lắc thu hẹp: 1 − 1/2 + 1/3 − 1/4 + ... → ln 2", CYAN, hold=1.2)
        n1_t = ValueTracker(1.0)

        def build_act1():
            nv = int(round(n1_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.28, 3.0
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [0, np.log(2) * sy, 0], orig + [5.8, np.log(2) * sy, 0], color=GOLD, stroke_width=2.0))

            s = 0.0
            pts = []
            for k in range(1, nv + 1):
                s += ((-1) ** (k - 1)) / k
                pts.append(orig + [k * sx, s * sy, 0])
            if len(pts) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=2.8).set_points_as_corners(pts))
            for p in pts:
                g.add(Dot(p, color=PINK, radius=0.065))
            lbl = fit_lbl(Text(f"N = {nv}  |  S_N = {s:.4f}  (ln 2 ≈ 0.6931, sai số ≤ 1/{nv+1})", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Leibniz: b_n giảm đơn điệu về 0 ⇒ Σ (−1)ⁿ⁻¹ b_n hội tụ & |R_N| ≤ b_{N+1}!", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(n1_t.animate.set_value(18.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Absolute vs Conditional convergence
        act_chip(self, "2 · Hội tụ tuyệt đối (Σ|a_n| < ∞) vs Bán hội tụ", TEAL, hold=1.2)
        n2_t = ValueTracker(1.0)

        def build_act2():
            nv = int(round(n2_t.get_value()))
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.25, 0.95
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            s_alt, s_abs = 0.0, 0.0
            pts_alt, pts_abs = [], []
            for k in range(1, nv + 1):
                s_alt += ((-1) ** (k - 1)) / k
                s_abs += 1.0 / k
                pts_alt.append(orig + [k * sx, s_alt * sy, 0])
                pts_abs.append(orig + [k * sx, min(s_abs * sy, 3.7), 0])
            if len(pts_alt) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly(pts_alt))
                g.add(VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly(pts_abs))
            lbl = fit_lbl(Text(f"n = {nv}  |  Σ(−1)ⁿ⁻¹/n = {s_alt:.2f} (hội tụ)  vs  Σ1/n = {s_abs:.2f} → +∞", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Σ|a_n| hội tụ ⇒ Σa_n hội tụ!  |  Đảo lại KHÔNG đúng (bán hội tụ)!", color=TEAL, size=19)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(n2_t.animate.set_value(20.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Riemann Rearrangement Theorem!
        act_chip(self, "3 · Nghịch lý Riemann: đổi thứ tự cộng làm đổi tổng bán hội tụ!", LAVENDER, hold=1.2)
        r_t = ValueTracker(0.0)

        def build_act3():
            rv = r_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -1.9, 0.0])
            sx, sy = 0.35, 2.5
            g.add(Arrow(orig - [0.1, 0, 0], orig + [6.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Compare standard ln 2 vs rearranged (1 + 1/3 - 1/2 + ...) -> 1.5 ln 2
            g.add(DashedLine(orig + [0, np.log(2) * sy, 0], orig + [5.8, np.log(2) * sy, 0], color=CYAN, stroke_width=1.8))
            g.add(DashedLine(orig + [0, 1.5 * np.log(2) * sy, 0], orig + [5.8, 1.5 * np.log(2) * sy, 0], color=PINK, stroke_width=1.8))

            s1, s2 = 0.0, 0.0
            pts1, pts2 = [], []
            k_max = max(2, int(round(1 + rv * 14)))
            pos_idx, neg_idx = 1, 2
            for step in range(1, k_max + 1):
                s1 += ((-1) ** (step - 1)) / step
                if step % 3 == 0:
                    s2 -= 1.0 / neg_idx
                    neg_idx += 2
                else:
                    s2 += 1.0 / pos_idx
                    pos_idx += 2
                pts1.append(orig + [step * sx, s1 * sy, 0])
                pts2.append(orig + [step * sx, min(s2 * sy, 3.7), 0])
            g.add(VMobject(color=CYAN, stroke_width=3.0).set_points_as_corners(pts1))
            g.add(VMobject(color=PINK, stroke_width=3.0).set_points_as_corners(pts2))
            lbl = fit_lbl(Text(f"Gốc: {s1:.3f} → ln 2  |  Đảo (+,+,−): {s2:.3f} → (3/2)ln 2!", font=SANS, font_size=19, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Bán hội tụ: đổi thứ tự cộng có thể ra BẤT KỲ số thực nào (kể cả ±∞)!", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(r_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Free error bound |S - S_N| <= b_{N+1}
        act_chip(self, "4 · Ước lượng sai số miễn phí: |S − S_N| ≤ b_{N+1}", PINK, hold=1.2)
        cards = VGroup()
        items = [
            ("Chuỗi Σ (−1)ⁿ / n!", "N = 5: |sai số| ≤ 1/6! = 1/720 ≈ 0.00139 (chỉ cần 6 số hạng!)", CYAN, 1.3),
            ("Chuỗi Σ (−1)ⁿ⁻¹ / n", "Muốn sai số < 0.001 cần N = 999 số hạng (hội tụ chậm!)", GOLD, -0.65),
        ]
        for h, b, col, y in items:
            box = RoundedRectangle(width=7.8, height=1.65, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=22, color=col).move_to([0, y + 0.36, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f4 = pill("Phần dư chuỗi đan dấu luôn bị kẹp bởi đúng số hạng đầu tiên bị bỏ qua!", color=PINK, size=19)
        self.play(FadeIn(f4), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(10.0)
        self.wait(11.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Madelung constant in solid-state crystal lattice
        act_chip(self, "5 · Ứng dụng Vật lý chất rắn: Hằng số Madelung tinh thể NaCl", GOLD, hold=1.2)
        lat_t = ValueTracker(1.0)

        def build_act5():
            lv = int(round(lat_t.get_value()))
            g = VGroup()
            c = np.array([0.0, -0.7, 0.0])
            sp = 0.68
            for i in range(-lv, lv + 1):
                for j in range(-lv, lv + 1):
                    col = GOLD if (i + j) % 2 == 0 else CYAN
                    g.add(Dot(c + [i * sp, j * sp, 0], color=col, radius=0.11))
            lbl = fit_lbl(Text(f"Bán kính mạng {lv}×{lv}: ion Na⁺ (+) và Cl⁻ (−) đan xen → α ≈ 1.7476!", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Năng lượng tinh thể là chuỗi đan dấu 3D: thứ tự cộng theo lớp cầu!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(lat_t.animate.set_value(3.0), run_time=18.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
