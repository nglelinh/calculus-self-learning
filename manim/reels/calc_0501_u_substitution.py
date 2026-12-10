"""Reel 05_01: Phép đổi biến u — co giãn trục hoành và bảo toàn diện tích."""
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


class USubstitution(Scene):
    def construct(self):
        stars = make_starfield(85, seed=501)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · KỸ THUẬT TÍCH PHÂN", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Phép Đổi Biến u\n& Bảo Toàn Diện Tích", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Area preservation under u = x^2 (stretch x -> u, compress height by du/dx = 2x)
        act_chip(self, "1 · Co giãn trục hoành: dãn bề rộng 2x, nén chiều cao 1/(2x)", CYAN, hold=1.2)
        morph_t = ValueTracker(0.0)

        def build_act1():
            mv = morph_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 2.4, 2.8
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Morph between f(x) = 2x * cos(x^2) (or 2x e^(-x^2)) on [0, 1.4] and e^(-u) on [0, 1.96]
            xs = np.linspace(0.02, 1.35, 50)
            pts = []
            for x in xs:
                u = x ** 2
                coord_x = (1 - mv) * x + mv * u
                val_y = (1 - mv) * (2 * x * np.exp(-x ** 2)) + mv * np.exp(-u)
                pts.append(orig + [coord_x * sx, val_y * sy, 0])
            poly_pts = [orig] + pts + [orig + [((1 - mv) * 1.35 + mv * (1.35 ** 2)) * sx, 0, 0]]
            g.add(Polygon(*poly_pts, color=CYAN, fill_color=CYAN, fill_opacity=0.32, stroke_width=0))
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Biến hình x → u = x² ({int(mv*100)}%)  |  Diện tích vẫn = 1 − e⁻¹·⁸²", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("∫ f(g(x)) g'(x) dx = ∫ f(u) du  (vi phân du = g'(x)dx là hệ số co giãn)", color=GOLD, size=19)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(morph_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Pattern recognition: spot inner u and du
        act_chip(self, "2 · Nhận dạng cặp u & du: hàm bọc ngoài nhân đạo hàm bên trong", TEAL, hold=1.2)
        cards = VGroup()
        pats = [
            ("∫ 2x · cos(x²) dx", "u = x²  ⇒  du = 2x dx  ⇒  sin(x²) + C", CYAN, 1.4),
            ("∫ (ln x)/x dx", "u = ln x  ⇒  du = (1/x) dx  ⇒  ½(ln x)² + C", MINT, -0.45),
            ("∫ tan x dx = ∫ (sin x / cos x) dx", "u = cos x  ⇒  du = −sin x dx  ⇒  −ln|cos x| + C", GOLD, -2.3),
        ]
        for h, b, col, y in pats:
            box = RoundedRectangle(width=7.8, height=1.55, corner_radius=0.22, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y, 0])
            th = fit_lbl(Text(h, font=SANS, font_size=23, color=col).move_to([0, y + 0.35, 0]), 7.2)
            tb = fit_lbl(Text(b, font=SANS, font_size=20, color=WHITE).move_to([0, y - 0.30, 0]), 7.2)
            cards.add(VGroup(box, th, tb))
        f2 = pill("Quy tắc vàng: thiếu hằng số nhân được, thiếu biến x thì không!", color=TEAL, size=20)
        self.play(FadeIn(f2), run_time=0.6)
        for c in cards:
            self.play(FadeIn(c, shift=UP * 0.15), run_time=0.9)
            self.wait(7.0)
        self.wait(9.0)
        clear_except(self, keep)

        # ACT 3 (~36s): Definite integral limit-change rule (never forget!)
        act_chip(self, "3 · Đổi cận tích phân xác định: đổi biến là PHẢI đổi cận!", LAVENDER, hold=1.2)
        lim_t = ValueTracker(0.0)

        def build_act3():
            lv = lim_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.0, 2.2
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            # Integrate x / sqrt(x^2 + 1) from 0 to sqrt(3): u = x^2 + 1 from 1 to 4
            a_cur = (1 - lv) * 0.0 + lv * 1.0
            b_cur = (1 - lv) * np.sqrt(3) + lv * 4.0
            xs = np.linspace(a_cur, b_cur, 50)
            pts = []
            for v in xs:
                yv = (1 - lv) * (v / np.sqrt(v ** 2 + 1)) + lv * (0.5 / np.sqrt(max(0.2, v)))
                pts.append(orig + [v * sx, yv * sy, 0])
            poly_pts = [orig + [a_cur * sx, 0, 0]] + pts + [orig + [b_cur * sx, 0, 0]]
            g.add(Polygon(*poly_pts, color=LAVENDER, fill_color=LAVENDER, fill_opacity=0.35, stroke_width=0))
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Cận [{a_cur:.2f}, {b_cur:.2f}]  |  Diện tích không đổi = √4 − √1 = 1.00", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("x ∈ [0, √3]  ⇒  u = x² + 1 ∈ [1, 4]:  ½∫₁⁴ u⁻¹/² du = [√u]₁⁴ = 1", color=LAVENDER, size=20)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(lim_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Back-substitution x = u - 1 when x remains
        act_chip(self, "4 · Đổi biến ngược x = u − 1 cho ∫ x√(x+1) dx", PINK, hold=1.2)
        u4_t = ValueTracker(0.0)

        def build_act4():
            uv = u4_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.1, 0.55
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0.0, 3.0, 55)
            pts = [orig + [((1 - uv) * x + uv * (x + 1)) * sx, ((x + 1 - uv * 1) * np.sqrt(x + 1) - (1 - uv) * np.sqrt(x + 1)) * sy, 0] for x in xs]
            # Smoothly show x*sqrt(x+1) -> (u-1)*sqrt(u)
            pts = [orig + [((1 - uv) * x + uv * (x + 1)) * sx, (x * np.sqrt(x + 1)) * sy, 0] for x in xs]
            g.add(VMobject(color=PINK, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"Đặt u = x + 1 ⇒ tách (u − 1)√u = u³/² − u¹/² (dịch {uv:.2f})", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("∫ x√(x+1) dx = ∫ (u³/² − u¹/²) du = (2/5)(x+1)⁵/² − (2/3)(x+1)³/² + C", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(u4_t.animate.set_value(1.0), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Softmax / Log-Sum-Exp & Gaussian normalization
        act_chip(self, "5 · Ứng dụng: chuẩn hóa phân phối & hàm mật độ xác suất", GOLD, hold=1.2)
        s_t = ValueTracker(0.5)

        def build_act5():
            sv = s_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.7, 0.0])
            sx, sy = 1.0, 3.2
            g.add(Arrow(orig - [3.2, 0, 0], orig + [3.2, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-3.0, 3.0, 70)
            pts = [orig + [x * sx, (np.exp(-0.5 * (x / sv) ** 2) / (sv * np.sqrt(2 * np.pi))) * sy, 0] for x in xs]
            poly = [orig + [-3.0 * sx, 0, 0]] + pts + [orig + [3.0 * sx, 0, 0]]
            g.add(Polygon(*poly, color=GOLD, fill_color=GOLD, fill_opacity=0.28, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"σ = {sv:.2f}  |  Đổi biến z = (x−μ)/σ ⇒ Tổng xác suất luôn = 1.00", font=SANS, font_size=19, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Chuẩn hóa z = (x − μ)/σ: mọi đường cong chuông quy về 1 chuẩn duy nhất!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(s_t.animate.set_value(1.6), run_time=18.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
