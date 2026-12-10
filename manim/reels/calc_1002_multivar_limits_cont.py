"""Reel 10_02: Giới hạn và liên tục của hàm nhiều biến."""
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


class MultivarLimitsCont(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1002)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · HÀM NHIỀU BIẾN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giới Hạn & Liên Tục\nHàm Nhiều Biến", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): 1D (2 directions) vs 2D (infinitely many paths to origin)
        act_chip(self, "1 · Trên ℝ² có VÔ SỐ đường tiến về (0, 0), không chỉ trái & phải!", CYAN, hold=1.2)
        ang_t = ValueTracker(0.0)

        def build_act1():
            av = ang_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            g.add(Arrow(orig - [2.9, 0, 0], orig + [2.9, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 2.2, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Circle(radius=1.9, color=TEAL, stroke_width=1.8).move_to(orig))
            for k in range(8):
                th = k * math.pi / 4
                g.add(Line(orig + [1.85 * math.cos(th), 1.85 * math.sin(th), 0], orig, color=TEAL, stroke_width=1.5))
            # Sweeping path + parabola path
            xs = np.linspace(-1.7, 1.7, 60)
            g.add(VMobject(color=PINK, stroke_width=2.6).set_points_smoothly([orig + [x, 0.55 * x * x, 0] for x in xs]))
            px = 1.85 * math.cos(av)
            py = 1.85 * math.sin(av)
            g.add(Arrow(orig + [px, py, 0], orig, color=GOLD, stroke_width=4.0, buff=0.1))
            g.add(Dot(orig, radius=0.12, color=CORAL))
            lbl = fit_lbl(Text("Đường thẳng, parabol, xoắn ốc... mọi đường phải cho CÙNG giới hạn L!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("1D chỉ cần xét x → a⁺ và x → a⁻;  2D phải đúng trên MỌI đường tiến về (a, b)!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(ang_t.animate.set_value(2 * math.pi), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): xy / (x^2 + y^2) depends on slope k
        act_chip(self, "2 · Bất đồng đường tiến: f(x, y) = xy / (x² + y²) theo đường y = kx", TEAL, hold=1.2)
        k_t = ValueTracker(-2.0)

        def build_act2():
            kv = k_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 1.1, 2.2
            g.add(Arrow(orig - [2.9, 0, 0], orig + [2.9, 0, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.6, 0], orig + [0, 2.2, 0], color=WHITE, stroke_width=1.6, buff=0, max_tip_length_to_length_ratio=0.04))

            ks = np.linspace(-2.2, 2.2, 80)
            g.add(VMobject(color=CYAN, stroke_width=3.5).set_points_smoothly([orig + [k * sx, (k / (1 + k * k)) * sy, 0] for k in ks]))
            val = kv / (1 + kv * kv)
            g.add(Dot(orig + [kv * sx, val * sy, 0], radius=0.12, color=PINK))
            lbl = fit_lbl(Text(f"Đường y = {kv:+.2f}x  ⇒  f(x, kx) = k/(1+k²) = {val:+.3f} (KHÁC NHAU!)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Hai đường tiến cho 2 kết quả khác nhau ⇒ KHÔNG TỒN TẠI giới hạn!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(k_t.animate.set_value(2.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Classic trap x^2 y / (x^4 + y^2)
        act_chip(self, "3 · Cạm bẫy kinh điển: Mọi đường thẳng đều ra 0, nhưng y = x² ra 1/2!", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Hàm thử thách:  f(x, y) = x²y / (x⁴ + y²)", "Thử mọi đường thẳng y = kx:  x³k / (x⁴ + k²x²) = kx / (x² + k²) → 0!", CYAN),
            ("Đừng vội kết luận giới hạn bằng 0!", "Thử đường cong parabol y = x²:  f(x, x²) = x⁴ / (x⁴ + x⁴) = 1/2 ≠ 0!", CORAL),
            ("Bài học xương máu", "Thử đường thẳng chỉ bác bỏ được giới hạn, KHÔNG BAO GIỜ chứng minh được!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Muốn chứng minh giới hạn TỒN TẠI, phải chặn được trên MỌI hướng!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Polar coordinates + Squeeze theorem
        act_chip(self, "4 · Vũ khí chứng minh: Tọa độ cực r → 0 & Nguyên lý kẹp", PINK, hold=1.2)
        r_t = ValueTracker(1.8)

        def build_act4():
            rv = r_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -0.9, 0.0])
            g.add(Circle(radius=rv, color=MINT, fill_color=MINT, fill_opacity=0.16, stroke_width=3.2).move_to(orig))
            g.add(Dot(orig, radius=0.10, color=GOLD))
            g.add(Line(orig, orig + [rv * 0.8, rv * 0.6, 0], color=CYAN, stroke_width=2.8))
            lbl = fit_lbl(Text(f"Bán kính r = {rv:.2f} → 0  |  |x²y/(x²+y²)| ≤ r|cos²θ sin θ| ≤ r → 0!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Nếu |f(r cos θ, r sin θ) − L| ≤ g(r) → 0 độc lập với θ ⇒ lim = L!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(r_t.animate.set_value(0.12), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Continuity & Applications
        act_chip(self, "5 · Tính liên tục & Ứng dụng trong Tối ưu hóa đa biến", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Định nghĩa liên tục tại (a, b)", "lim_{(x,y)→(a,b)} f(x, y) = f(a, b) (không lỗ thủng, không bước nhảy!)", CYAN),
            ("Định lý Weierstrass trên tập đóng bị chặn", "Hàm liên tục trên miền đóng bị chặn luôn đạt GTLN & GTNN!", TEAL),
            ("Hàm mất mát trong Machine Learning", "Tính liên tục đảm bảo Gradient Descent không bị rơi vào vách gãy!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Đa thức, phân thức (mẫu ≠ 0), sin, cos, exp nhiều biến đều liên tục trên TXĐ!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
