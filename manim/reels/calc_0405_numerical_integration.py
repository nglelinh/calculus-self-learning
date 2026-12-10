"""Reel 04_05: Tích phân gần đúng — Hình thang, Trung điểm, Simpson và bậc hội tụ."""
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


class NumericalIntegration(Scene):
    def construct(self):
        stars = make_starfield(85, seed=405)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TÍCH PHÂN GẦN ĐÚNG", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Gần Đúng:\nHình Thang & Simpson", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Why numerical integration? e^(-x^2) has no elementary antiderivative
        act_chip(self, "1 · Hàm không có nguyên hàm sơ cấp: ∫₀¹ e^(−x²) dx", CYAN, hold=1.2)
        n1_t = ValueTracker(2.0)

        def build_act1():
            nv = int(round(n1_t.get_value()))
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 5.0, 3.2
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            dx = 1.0 / nv
            trap_sum = 0.0
            for i in range(nv):
                x0, x1 = i * dx, (i + 1) * dx
                y0, y1 = np.exp(-x0 ** 2), np.exp(-x1 ** 2)
                trap_sum += 0.5 * (y0 + y1) * dx
                pts = [orig + [x0 * sx, 0, 0], orig + [x0 * sx, y0 * sy, 0], orig + [x1 * sx, y1 * sy, 0], orig + [x1 * sx, 0, 0]]
                g.add(Polygon(*pts, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=1.2))

            xs = np.linspace(0, 1.0, 50)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, np.exp(-x ** 2) * sy, 0] for x in xs]))
            lbl = fit_lbl(Text(f"n = {nv} hình thang  |  T_{nv} = {trap_sum:.5f}  (đúng ≈ 0.74682)", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("e^(−x²) không có nguyên hàm sơ cấp ⇒ phải tính xấp xỉ số!", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(n1_t.animate.set_value(16.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Midpoint vs Trapezoid opposite error cancellation
        act_chip(self, "2 · Trung điểm vs Hình thang: sai số ngược dấu tự triệt tiêu", TEAL, hold=1.2)
        m_t = ValueTracker(0.0)

        def build_act2():
            mv = m_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 2.6, 0.85
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, 2.0, 60)
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (x ** 2 + 0.5) * sy, 0] for x in xs]))

            if mv < 1.0:
                pts = [orig, orig + [0, 0.5 * sy, 0], orig + [2.0 * sx, 4.5 * sy, 0], orig + [2.0 * sx, 0, 0]]
                g.add(Polygon(*pts, color=CORAL, fill_color=CORAL, fill_opacity=0.35, stroke_width=2.0))
                lbl = fit_lbl(Text("Hình thang (dây cung): dư +1.333 trên hàm lõm lên!", font=SANS, font_size=20, color=CORAL).move_to([0, 2.50, 0]))
                g.add(lbl)
            else:
                xm = 1.0
                ym = xm ** 2 + 0.5
                pts = [orig, orig + [0, (ym - 2.0) * sy, 0], orig + [2.0 * sx, (ym + 2.0) * sy, 0], orig + [2.0 * sx, 0, 0]]
                g.add(Polygon(*pts, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=2.0))
                g.add(Dot(orig + [xm * sx, ym * sy, 0], color=GOLD, radius=0.10))
                lbl = fit_lbl(Text("Trung điểm (tiếp tuyến): thiếu −0.667 (bằng đúng nửa!)", font=SANS, font_size=20, color=MINT).move_to([0, 2.50, 0]))
                g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Simpson = (2·M_n + T_n)/3  ⇒  triệt tiêu hoàn toàn sai số bậc 2!", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.wait(14.0)
        self.play(m_t.animate.set_value(1.5), run_time=3.0)
        self.wait(15.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Simpson's parabolic interpolation exact up to degree 3
        act_chip(self, "3 · Quy tắc Simpson: ghép parabol chuẩn xác tới bậc 3!", LAVENDER, hold=1.2)
        deg_t = ValueTracker(0.0)

        def build_act3():
            dv = deg_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            sx, sy = 2.0, 1.1
            g.add(Arrow(orig - [3.0, 0, 0], orig + [3.0, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.8, 0], orig + [0, 2.6, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(-1.2, 1.2, 60)
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [x * sx, (x ** 3 + 0.8 * x ** 2 + 0.5) * sy, 0] for x in xs]))
            g.add(VMobject(color=PINK, stroke_width=2.8).set_points_smoothly([orig + [x * sx, ((0.8 * x ** 2 + 0.5) + dv * 0.0) * sy, 0] for x in xs]))
            for xp in [-1.0, 0.0, 1.0]:
                g.add(Dot(orig + [xp * sx, (xp ** 3 + 0.8 * xp ** 2 + 0.5) * sy, 0], color=GOLD, radius=0.09))
            lbl = fit_lbl(Text("Phần lệch x³ đối xứng lẻ trên [−h, h] tự triệt tiêu = 0!", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("S_n = (h/3)[y₀ + 4y₁ + 2y₂ + 4y₃ + ... + y_n]  (n chẵn, sai số O(h⁴))", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(deg_t.animate.set_value(1.0), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Convergence order O(h^2) vs O(h^4)
        act_chip(self, "4 · Tốc độ hội tụ: gấp 10× số đoạn → Simpson giảm 10.000× sai số!", PINK, hold=1.2)
        n4_t = ValueTracker(2.0)

        def build_act4():
            nv = n4_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -2.0, 0.0])
            sx, sy = 0.25, 3.8
            g.add(Arrow(orig, orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig, orig + [0, 4.0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ns = np.linspace(2.0, nv, 50)
            g.add(VMobject(color=CORAL, stroke_width=3.2).set_points_smoothly([orig + [n * sx, min((4.0 / (n ** 2)) * sy, 3.8), 0] for n in ns]))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly([orig + [n * sx, min((16.0 / (n ** 4)) * sy, 3.8), 0] for n in ns]))
            e_t = 4.0 / (nv ** 2)
            e_s = 16.0 / (nv ** 4)
            lbl = fit_lbl(Text(f"n = {int(round(nv))}  |  E_trap ≈ {e_t:.4f}  vs  E_Simp ≈ {e_s:.6f}", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("10× đoạn: Hình thang giảm 100× sai số  |  Simpson giảm 10.000× sai số!", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(n4_t.animate.set_value(20.0), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): Practical discrete data (water flow / velocity table)
        act_chip(self, "5 · Ứng dụng: tính tổng lưu lượng nước từ bảng đo rời rạc", GOLD, hold=1.2)
        t5_t = ValueTracker(0.0)

        def build_act5():
            tv = t5_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 0.85, 0.72
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            pts_data = [(0, 2.0), (1, 2.8), (2, 3.9), (3, 4.4), (4, 3.8), (5, 2.7), (6, 2.1)]
            k_max = max(1, int(round(tv)))
            for i in range(k_max):
                x0, y0 = pts_data[i]
                x1, y1 = pts_data[i + 1]
                poly = [orig + [x0 * sx, 0, 0], orig + [x0 * sx, y0 * sy, 0], orig + [x1 * sx, y1 * sy, 0], orig + [x1 * sx, 0, 0]]
                g.add(Polygon(*poly, color=TEAL, fill_color=TEAL, fill_opacity=0.35, stroke_width=1.6))
            for x, y in pts_data:
                g.add(Dot(orig + [x * sx, y * sy, 0], color=GOLD, radius=0.09))
            lbl = fit_lbl(Text(f"Đo {k_max} khoảng Δt = 1h ⇒ Tổng thể tích ≈ 19.6 m³", font=SANS, font_size=20, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("Dữ liệu cảm biến rời rạc: trọng số Simpson 1-4-2-4-1 cho kết quả cực nét!", color=GOLD, size=19)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(t5_t.animate.set_value(6.0), run_time=18.0, rate_func=linear)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
