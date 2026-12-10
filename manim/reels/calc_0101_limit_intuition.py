"""Reel: Giới hạn của hàm số: trực giác — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 01_01)
# s(t) = 4.9 t^2 -> v_avg(2, 2+h) = 19.6 + 4.9 h -> 19.6
assert np.isclose((4.9 * (2 + 0.001) ** 2 - 4.9 * 4) / 0.001, 19.6049)
# f(x) = (x^2 - 1)/(x - 1) = x + 1 for x != 1
assert np.isclose((0.999 ** 2 - 1) / (0.999 - 1), 1.999)
assert np.isclose((1.001 ** 2 - 1) / (1.001 - 1), 2.001)
# sin(x)/x at x=0.001 rad vs degree
assert np.isclose(np.sin(0.001) / 0.001, 0.99999983, atol=1e-6)
assert np.isclose(np.sin(np.deg2rad(0.001)) / 0.001, np.pi / 180.0, atol=1e-6)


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


class LimitIntuition(Scene):
    def construct(self):
        stars = make_starfield(85, seed=101)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · GIỚI HẠN HÀM SỐ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Giới Hạn Hàm Số\nTrực Giác & Lỗ Thủng", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Instantaneous velocity avoids 0/0
        # =====================================================================
        act_chip(self, "1 · Vận tốc tức thời: thoát bẫy 0/0 bằng h → 0", CYAN, hold=1.2)
        h_t = ValueTracker(0.5)

        def build_act1():
            h = h_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -2.3, 0.0])
            sx, sy = 1.8, 0.085
            g.add(Arrow(orig, orig + [5.6, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.5, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))

            pts = [orig + [t * sx, (4.9 * t ** 2) * sy, 0] for t in np.linspace(0, 2.7, 45)]
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))
            p2 = orig + [2.0 * sx, 19.6 * sy, 0]
            ph = orig + [(2.0 + h) * sx, (4.9 * (2.0 + h) ** 2) * sy, 0]
            g.add(Dot(p2, color=GOLD, radius=0.10))
            g.add(Dot(ph, color=PINK, radius=0.10))
            g.add(Line(p2 - (ph - p2) * 0.4, ph + (ph - p2) * 0.5, color=PINK, stroke_width=3.0))

            v_tb = 19.6 + 4.9 * h
            g.add(Text(f"h = {h:.3f} s   ⇒   v_tb = {v_tb:.3f} m/s", font=SANS, font_size=24, color=MINT).move_to([0, 2.45, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("lim_{h→0} (19.6 + 4.9h) = 19.6 m/s  (không thay h = 0 trực tiếp)", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(h_t.animate.set_value(0.005), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Hole at (1, 2) on (x^2 - 1)/(x - 1)
        # =====================================================================
        act_chip(self, "2 · Lỗ thủng (1, 2): giới hạn không phụ thuộc f(1)", MINT, hold=1.2)
        d_t = ValueTracker(0.75)

        def build_act2():
            d = d_t.get_value()
            g = VGroup()
            orig = np.array([-2.2, -2.2, 0.0])
            sc = 1.35
            g.add(Arrow(orig, orig + [5.0, 0, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.6, 0], color=WHITE, stroke_width=2.0, buff=0, max_tip_length_to_length_ratio=0.04))

            # Line y = x + 1 with hollow circle at (1, 2)
            p_hole = orig + [1.0 * sc, 2.0 * sc, 0]
            g.add(Line(orig + [0, 1.0 * sc, 0], p_hole, color=CYAN, stroke_width=3.6))
            g.add(Line(p_hole, orig + [2.5 * sc, 3.5 * sc, 0], color=CYAN, stroke_width=3.6))
            g.add(Circle(radius=0.11, color=GOLD, fill_color="#09151f", fill_opacity=1.0, stroke_width=3.0).move_to(p_hole))

            xl, xr = 1.0 - d, 1.0 + d
            pl = orig + [xl * sc, (xl + 1) * sc, 0]
            pr = orig + [xr * sc, (xr + 1) * sc, 0]
            g.add(Dot(pl, color=MINT, radius=0.09))
            g.add(Dot(pr, color=PINK, radius=0.09))
            g.add(Text(f"x⁻={xl:.3f} → {xl+1:.3f}   |   x⁺={xr:.3f} → {xr+1:.3f}", font=SANS, font_size=21, color=WHITE).move_to([0, 2.45, 0]))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("f(x) = g(x) với x ≠ 1  ⇒  cùng giới hạn L = 2", color=MINT)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(d_t.animate.set_value(0.005), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Three ways limits fail to exist
        # =====================================================================
        act_chip(self, "3 · Ba kịch bản giới hạn KHÔNG tồn tại", CORAL, hold=1.2)
        osc_t = ValueTracker(0.0)

        def build_act3():
            u = osc_t.get_value()
            g = VGroup()
            # 1. Jump |x|/x
            g.add(Text("1. Bước nhảy: |x|/x", font=SANS, font_size=20, color=CYAN).move_to([-2.3, 2.3, 0]))
            g.add(Line([-3.4, 0.8, 0], [-2.3, 0.8, 0], color=CYAN, stroke_width=3.2))
            g.add(Line([-2.3, 1.7, 0], [-1.2, 1.7, 0], color=CYAN, stroke_width=3.2))

            # 2. Blow-up 1/x^2
            g.add(Text("2. Vô cực: 1/x²", font=SANS, font_size=20, color=GOLD).move_to([2.2, 2.3, 0]))
            pts_l = [[2.2 - t, 0.7 + 0.12 / (t ** 2 + 0.12), 0] for t in np.linspace(0.15, 1.2, 25)]
            pts_r = [[2.2 + t, 0.7 + 0.12 / (t ** 2 + 0.12), 0] for t in np.linspace(0.15, 1.2, 25)]
            g.add(VMobject(color=GOLD, stroke_width=3.0).set_points_smoothly(pts_l))
            g.add(VMobject(color=GOLD, stroke_width=3.0).set_points_smoothly(pts_r))

            # 3. Oscillation sin(pi/x) at bottom
            g.add(Text("3. Dao động vô hạn: sin(π/x) — Bẫy bảng số!", font=SANS, font_size=21, color=CORAL).move_to([0, -0.35, 0]))
            xs = np.linspace(0.08, 2.8, 220)
            pts_osc = [[x - 1.4, -1.75 + 0.75 * np.sin(np.pi / (x * 0.4 + 0.04)) * min(1.0, u * 1.4 + 0.2), 0] for x in xs]
            g.add(VMobject(color=CORAL, stroke_width=2.6).set_points_smoothly(pts_osc))
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("Tại x=1/n hàm bằng 0, nhưng tại 2/(4n+1) hàm bằng 1!", color=CORAL)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(osc_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): sin(x)/x (radian vs degree) & Float cancellation
        # =====================================================================
        act_chip(self, "4 · Radian vs Độ và lỗi triệt tiêu dấu phẩy động", LAVENDER, hold=1.2)
        c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.25, 0])
        t1 = Text("sin(x)/x → 1 (Radian)   |   π/180 ≈ 0.01745 (Độ!)", font=SANS, font_size=22, color=CYAN).move_to([0, 1.55, 0])
        t1b = Text("Giải tích luôn dùng đơn vị Radian cho mọi hàm lượng giác", font=SANS, font_size=20, color=WHITE).move_to([0, 0.85, 0])

        c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=PINK, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.45, 0])
        t2 = Text("(1 − cos x)/x² → 0.5, nhưng ở x = 10⁻⁸ máy tính ra 0!", font=SANS, font_size=21, color=PINK).move_to([0, -1.15, 0])
        t2b = Text("Do 64-bit làm tròn cos(10⁻⁸) thành 1.0 → mất chữ số", font=SANS, font_size=20, color=WHITE).move_to([0, -1.85, 0])

        f4 = pill("Bảng số gợi ý trực giác, nhưng đại số mới là chân lý", color=LAVENDER)
        self.play(FadeIn(c1), FadeIn(t1), FadeIn(t1b), run_time=1.0)
        self.wait(12.0)
        self.play(FadeIn(c2), FadeIn(t2), FadeIn(t2b), FadeIn(f4), run_time=1.0)
        self.wait(20.6)
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Summary Takeaway
        # =====================================================================
        act_chip(self, "5 · Hai nguyên tắc vàng của giới hạn", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.25, color=GOLD, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.9, 0])
        st1 = Text("1. Không xét tại x = a (bỏ qua lỗ thủng)", font=SANS, font_size=24, color=GOLD).move_to([0, 1.25, 0])
        st1b = Text("2. Hai phía trái và phải phải đồng thuận cùng một số L", font=SANS, font_size=21, color=WHITE).move_to([0, 0.55, 0])
        f5 = pill("Giới hạn là ngôn ngữ của mọi phép tiến gần vô hạn", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
