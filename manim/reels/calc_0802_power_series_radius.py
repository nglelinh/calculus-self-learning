"""Reel 08_02: Chuỗi lũy thừa và bán kính hội tụ."""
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


class PowerSeriesRadius(Scene):
    def construct(self):
        stars = make_starfield(85, seed=802)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · CHUỖI LŨY THỪA", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Chuỗi Lũy Thừa\n& Bán Kính Hội Tụ", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): 1/(1-x) vs partial sums inside (-1, 1)
        act_chip(self, "1 · Cuộc đua giữa c_n và (x − a)ⁿ trên (−R, R)", CYAN, hold=1.2)
        deg_t = ValueTracker(2.0)

        def build_act1():
            n_max = int(round(deg_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 1.65, 0.72
            g.add(Arrow(orig - [3.3, 0, 0], orig + [3.3, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.0, 0], orig + [0, 2.5, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Shaded convergence zone (-1, 1)
            zone = Rectangle(width=2 * sx, height=4.1, color=TEAL, fill_color=TEAL, fill_opacity=0.10, stroke_width=0).move_to(orig + [0, 0.2, 0])
            g.add(zone)
            g.add(DashedLine(orig + [-sx, -1.85, 0], orig + [-sx, 2.25, 0], color=TEAL, stroke_width=1.6))
            g.add(DashedLine(orig + [sx, -1.85, 0], orig + [sx, 2.25, 0], color=CORAL, stroke_width=1.6))

            xs_true = np.linspace(-1.7, 0.76, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly(
                [orig + [x * sx, np.clip(1.0 / (1.0 - x), -2.4, 3.1) * sy, 0] for x in xs_true]
            ))

            xs_poly = np.linspace(-1.45, 1.32, 90)
            pts_poly = []
            for x in xs_poly:
                s = sum(x ** k for k in range(n_max + 1))
                pts_poly.append(orig + [x * sx, np.clip(s, -2.4, 3.1) * sy, 0])
            g.add(VMobject(color=PINK, stroke_width=3.2).set_points_smoothly(pts_poly))

            lbl = fit_lbl(Text(f"Bậc N = {n_max}  |  Ôm sát 1/(1−x) trên (−1, 1), bung ngoài |x| > 1", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("∑ c_n (x − a)ⁿ hội tụ khi |x − a| < R, phân kỳ khi |x − a| > R", GOLD)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(deg_t.animate.set_value(18.0), run_time=24.0, rate_func=linear)
        self.wait(6.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Why 1/(1+x^2) has R = 1 (complex poles ±i)
        act_chip(self, "2 · Bí ẩn 1/(1 + x²): trơn trên ℝ nhưng R = 1 vì cực ±i", TEAL, hold=1.2)
        rad_t = ValueTracker(0.15)

        def build_act2():
            r = rad_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.8, 0.0])
            sc = 1.9
            g.add(Arrow(orig - [3.1, 0, 0], orig + [3.1, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.3, 0], orig + [0, 2.5, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Text("Re(z)", font=SANS, font_size=18, color=GRAY_B).move_to(orig + [2.85, -0.28, 0]))
            g.add(Text("Im(z)", font=SANS, font_size=18, color=GRAY_B).move_to(orig + [0.48, 2.25, 0]))

            # Complex poles at +i and -i
            for sgn, txt in [(1, "+i"), (-1, "−i")]:
                p = orig + [0, sgn * sc, 0]
                g.add(Dot(p, radius=0.11, color=CORAL))
                g.add(Text(txt, font=SANS, font_size=22, color=CORAL).move_to(p + [0.38, 0, 0]))

            disk = Circle(radius=r * sc, color=CYAN if r <= 1.0 else CORAL, fill_color=CYAN if r <= 1.0 else CORAL, fill_opacity=0.16, stroke_width=3.2).move_to(orig)
            g.add(disk)
            # Real interval highlight
            seg_r = min(r, 1.0) * sc
            g.add(Line(orig - [seg_r, 0, 0], orig + [seg_r, 0, 0], color=GOLD, stroke_width=6.0))
            lbl = fit_lbl(Text(f"Bán kính mở rộng r = {r:.2f}  |  Chạm cực ±i tại r = 1.00!", font=SANS, font_size=21, color=GOLD if r < 0.99 else CORAL).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Đĩa hội tụ trong ℂ dừng lại ngay khi chạm điểm kỳ dị gần nhất!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(rad_t.animate.set_value(1.0), run_time=18.0, rate_func=smooth)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Three radius regimes & Cauchy-Hadamard / Ratio formula
        act_chip(self, "3 · Công thức tính R và 3 kịch bản miền hội tụ", LAVENDER, hold=1.2)
        cards = VGroup()
        specs = [
            ("R = 0  (chỉ hội tụ tại tâm x = a)", "Ví dụ: ∑ n! xⁿ  →  hệ số tăng quá nhanh!", CORAL),
            ("0 < R < ∞  (hội tụ trên khoảng hữu hạn)", "R = lim |c_n / c_{n+1}| = 1 / limsup |c_n|^(1/n)", CYAN),
            ("R = ∞  (hội tụ trên toàn trục ℝ)", "Ví dụ: eˣ = ∑ xⁿ / n!  →  n! thắng mọi xⁿ!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            grp = VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0])
            cards.add(grp)

        f3 = pill("Cốt lõi: tìm R bằng tỷ số |c_n / c_{n+1}| hoặc căn bậc n |c_n|^(1/n)", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Endpoint check for sum x^n / n
        act_chip(self, "4 · Đừng quên kiểm tra riêng 2 đầu mút x = a ± R!", PINK, hold=1.2)
        ep_t = ValueTracker(1.0)

        def build_act4():
            n_cur = int(round(ep_t.get_value()))
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 1.9, 1.0
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.8, 0], orig + [0, 2.3, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Plot x = -1 partial sums (converges to -ln 2) vs x = +1 partial sums (diverges)
            xs_n = np.arange(1, n_cur + 1)
            pts_neg = []
            pts_pos = []
            s_neg, s_pos = 0.0, 0.0
            for k in xs_n:
                s_neg += ((-1) ** k) / k
                s_pos += 1.0 / k
                px = -2.2 + (k / 24.0) * 4.4
                pts_neg.append(orig + [px, s_neg * sy, 0])
                pts_pos.append(orig + [px, min(s_pos, 2.2) * sy, 0])

            if len(pts_neg) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly(pts_neg))
                g.add(VMobject(color=CORAL, stroke_width=3.4).set_points_smoothly(pts_pos))
            elif pts_neg:
                g.add(Dot(pts_neg[0], color=CYAN))
                g.add(Dot(pts_pos[0], color=CORAL))

            g.add(DashedLine(orig + [-2.3, -math.log(2) * sy, 0], orig + [2.3, -math.log(2) * sy, 0], color=CYAN, stroke_width=1.5))
            lbl = fit_lbl(Text(f"N = {n_cur}  |  x=−1: {s_neg:.3f} → −ln 2 (HỘI TỤ)  |  x=+1: {s_pos:.2f} → +∞", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Chuỗi ∑ xⁿ/n có R = 1, miền hội tụ là [−1, 1): đóng ở −1, mở ở +1!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(ep_t.animate.set_value(24.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Summary & Engineering/Math applications
        act_chip(self, "5 · Ứng dụng: Biến đổi Z và giải phương trình vi phân", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Đa thức vô hạn an toàn", "Mọi phép tính giải tích đều hợp lệ bên trong đĩa |x − a| < R.", CYAN),
            ("Giải PTVP bằng chuỗi (Frobenius)", "Nghiệm chuỗi lũy thừa tồn tại tối thiểu tới điểm kỳ dị gần nhất.", TEAL),
            ("Xử lý tín hiệu số (Z-transform)", "Miền hội tụ ROC quyết định hệ thống lọc số có ổn định hay không!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))

        f5 = pill("Bổ đề Abel: hội tụ tại một điểm ⇒ hội tụ tuyệt đối bên trong bán kính!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
