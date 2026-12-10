"""Reel: Hàm liên tục và các loại gián đoạn — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 01_05)
# T(50) = 2000 * 50 = 100000; 100000 + 2100*(50-50) = 100000
assert 2000 * 50 == 100000 + 2100 * (50 - 50)
# lim_{x->0} sqrt(sin(x)/x + 3) = sqrt(1 + 3) = 2
assert np.isclose(np.sqrt(np.sin(1e-5) / 1e-5 + 3), 2.0)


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


class ContinuityDiscontinuities(Scene):
    def construct(self):
        stars = make_starfield(85, seed=105)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍNH LIÊN TỤC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Hàm Liên Tục &\nCác Loại Gián Đoạn", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Electricity tiered tariff T(x) vs marginal price
        # =====================================================================
        act_chip(self, "1 · Tiền điện liên tục, nhưng giá biên nhảy bậc", CYAN, hold=1.2)
        x_t = ValueTracker(0.0)

        def build_act1():
            u = x_t.get_value()
            g = VGroup()
            orig = np.array([-2.8, -2.3, 0.0])
            g.add(Arrow(orig, orig + [6.0, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.4, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            p50 = orig + [2.8, 2.0, 0]
            g.add(Line(orig, p50, color=CYAN, stroke_width=4.0))
            g.add(Line(p50, orig + [5.4, 4.0, 0], color=MINT, stroke_width=4.0))
            g.add(Dot(p50, color=GOLD, radius=0.11))
            g.add(Text("x = 50 kWh: T = 100.000đ (không đứt!)", font=SANS, font_size=21, color=GOLD).move_to([0, 2.35, 0]))
            px = orig + [u * 5.2, (u * 5.2 * (2.0 / 2.8)) if u * 5.2 <= 2.8 else (2.0 + (u * 5.2 - 2.8) * (2.0 / 2.6)), 0]
            g.add(Dot(px, color=PINK, radius=0.10))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Liên tục tại a ⇔ lim_{x→a} f(x) = f(a)  (lời hứa khớp thực tế)", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(x_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Pushing lim inside continuous functions
        # =====================================================================
        act_chip(self, "2 · Đẩy dấu lim vào trong hàm liên tục", MINT, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t1 = Text("lim f(g(x)) = f( lim g(x) )   khi f liên tục", font=SANS, font_size=23, color=MINT).move_to([0, 1.55, 0])
        t1b = Text("Ví dụ: lim_{x→0} √(sin(x)/x + 3) = √(1 + 3) = 2", font=SANS, font_size=21, color=WHITE).move_to([0, 0.85, 0])

        c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        t2 = Text("Ghép nối liên tục: f(x) = (x² − 4)/(x − 2)  (x ≠ 2)", font=SANS, font_size=22, color=CYAN).move_to([0, -1.15, 0])
        t2b = Text("Cần đặt f(2) = lim_{x→2} (x + 2) = 4 để vá kín lỗ thủng", font=SANS, font_size=20, color=WHITE).move_to([0, -1.85, 0])

        f2 = pill("Mọi hàm sơ cấp đều liên tục trên miền xác định", color=MINT)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f2), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Three Discontinuity Types (Removable, Jump, Type II)
        # =====================================================================
        act_chip(self, "3 · Ba loại gián đoạn: Khử được · Bước nhảy · Loại 2", PINK, hold=1.2)
        d_t = ValueTracker(0.0)

        def build_act3():
            u = d_t.get_value()
            g = VGroup()
            # 1. Removable
            g.add(Text("Khử được: sin(x)/x", font=SANS, font_size=20, color=MINT).move_to([-2.1, 2.1, 0]))
            g.add(Line([-3.3, 1.3, 0], [-0.9, 1.3, 0], color=MINT, stroke_width=3.2))
            if u < 0.6:
                g.add(Circle(radius=0.10, color=GOLD, fill_color="#09151f", fill_opacity=1.0, stroke_width=2.8).move_to([-2.1, 1.3, 0]))
            else:
                g.add(Dot([-2.1, 1.3, 0], color=GOLD, radius=0.10))

            # 2. Jump (Type I)
            g.add(Text("Loại 1 (nhảy): |x|/x", font=SANS, font_size=20, color=CYAN).move_to([2.1, 2.1, 0]))
            g.add(Line([0.9, 0.9, 0], [2.1, 0.9, 0], color=CYAN, stroke_width=3.2))
            g.add(Line([2.1, 1.7, 0], [3.3, 1.7, 0], color=CYAN, stroke_width=3.2))
            g.add(Circle(radius=0.08, color=CYAN, fill_color="#09151f", fill_opacity=1.0).move_to([2.1, 0.9, 0]))
            g.add(Circle(radius=0.08, color=CYAN, fill_color="#09151f", fill_opacity=1.0).move_to([2.1, 1.7, 0]))

            # 3. Type II: 1/(1 + e^{1/x}) vs sin(1/x)
            g.add(Text("Loại 2: sin(1/x) dao động mãi hoặc 1/x² → +∞", font=SANS, font_size=21, color=CORAL).move_to([0, -0.35, 0]))
            xs = np.linspace(0.08, 2.8, 200)
            pts = [[x - 1.4, -1.75 + 0.72 * np.sin(6.0 / (x * 0.4 + 0.05)), 0] for x in xs]
            g.add(VMobject(color=CORAL, stroke_width=2.6).set_points_smoothly(pts))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Khử được: vá 1 điểm | Loại 1: nhảy hữu hạn | Loại 2: không có lim", color=PINK)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(d_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Subtle Jump: 1 / (1 + e^{1/x}) at x = 0
        # =====================================================================
        act_chip(self, "4 · Ví dụ tinh tế: f(x) = 1 / (1 + e^{1/x}) tại 0", LAVENDER, hold=1.2)
        c4a = RoundedRectangle(width=7.4, height=1.8, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t4a = Text("Khi x → 0⁻:  1/x → −∞  ⇒  e^{1/x} → 0  ⇒  f(0⁻) = 1", font=SANS, font_size=22, color=CYAN).move_to([0, 1.25, 0])
        c4b = RoundedRectangle(width=7.4, height=1.8, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.15, 0])
        t4b = Text("Khi x → 0⁺:  1/x → +∞  ⇒  e^{1/x} → +∞  ⇒  f(0⁺) = 0", font=SANS, font_size=22, color=PINK).move_to([0, -1.15, 0])
        f4 = pill("Hai giới hạn một phía hữu hạn nhưng khác nhau ⇒ Loại 1!", color=LAVENDER)
        self.play(FadeIn(c4a), FadeIn(t4a), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c4b), FadeIn(t4b), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Summary Takeaway
        # =====================================================================
        act_chip(self, "5 · Ba bước kiểm tra tính liên tục tại a", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.4, corner_radius=0.25, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.8, 0])
        st1 = Text("1. f(a) xác định   |   2. lim_{x→a} f(x) tồn tại", font=SANS, font_size=23, color=GOLD).move_to([0, 1.25, 0])
        st1b = Text("3. lim_{x→a} f(x) = f(a)  —  Thiếu 1 trong 3 là gián đoạn!", font=SANS, font_size=21, color=WHITE).move_to([0, 0.45, 0])
        f5 = pill("Tính liên tục là cầu nối sang đạo hàm và các định lý lớn", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
