"""Reel 06_05: Ứng dụng tích phân trong Kinh tế, Y sinh và Khoa học."""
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


class EconomicsScienceApps(Scene):
    def construct(self):
        stars = make_starfield(85, seed=605)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · KINH TẾ & KHOA HỌC", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Tích Phân Trong Kinh Tế,\nY Sinh & Học Máy", size=44, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~36s): Consumer & Producer Surplus
        act_chip(self, "1 · Thặng dư tiêu dùng (CS) & thặng dư sản xuất (PS)", CYAN, hold=1.2)
        q_t = ValueTracker(0.2)

        def build_act1():
            qv = q_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 1.1, 0.72
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.6, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            xs = np.linspace(0, min(qv, 2.0), 30)
            cs_poly = [orig + [0, 3 * sy, 0]] + [orig + [x * sx, (5 - x) * sy, 0] for x in xs] + [orig + [min(qv, 2.0) * sx, 3 * sy, 0]]
            ps_poly = [orig + [0, 3 * sy, 0]] + [orig + [x * sx, (1 + x) * sy, 0] for x in xs] + [orig + [min(qv, 2.0) * sx, 3 * sy, 0]]
            g.add(Polygon(*cs_poly, color=CYAN, fill_color=CYAN, fill_opacity=0.35, stroke_width=0))
            g.add(Polygon(*ps_poly, color=PINK, fill_color=PINK, fill_opacity=0.35, stroke_width=0))
            g.add(Line(orig + [0, 5 * sy, 0], orig + [4.5 * sx, 0.5 * sy, 0], color=CYAN, stroke_width=3.2))
            g.add(Line(orig + [0, 1 * sy, 0], orig + [4.0 * sx, 5 * sy, 0], color=PINK, stroke_width=3.2))
            g.add(DashedLine(orig + [0, 3 * sy, 0], orig + [2.0 * sx, 3 * sy, 0], color=GOLD, stroke_width=2.0))
            g.add(Dot(orig + [2.0 * sx, 3 * sy, 0], color=GOLD, radius=0.10))
            lbl = fit_lbl(Text("Cân bằng (q*=2, p*=3)  |  CS = ∫(D − p*)dq  &  PS = ∫(p* − S)dq", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("Tổng phúc lợi xã hội = CS + PS đạt cực đại tại điểm cân bằng!", color=GOLD, size=20)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(q_t.animate.set_value(2.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # ACT 2 (~36s): Gini coefficient from Lorenz curve
        act_chip(self, "2 · Đường cong Lorenz & hệ số bất bình đẳng Gini", TEAL, hold=1.2)
        p2_t = ValueTracker(1.2)

        def build_act2():
            pv = p2_t.get_value()
            g = VGroup()
            orig = np.array([-2.0, -1.9, 0.0])
            sc = 3.6
            g.add(Rectangle(width=sc, height=sc, color=WHITE, stroke_width=1.8).move_to(orig + [0.5 * sc, 0.5 * sc, 0]))
            g.add(Line(orig, orig + [sc, sc, 0], color=GOLD, stroke_width=2.6))

            xs = np.linspace(0, 1.0, 50)
            pts = [orig + [x * sc, (x ** pv) * sc, 0] for x in xs]
            poly = [orig] + pts + [orig + [sc, sc, 0]]
            g.add(Polygon(*poly, color=CORAL, fill_color=CORAL, fill_opacity=0.32, stroke_width=0))
            g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))
            gini = (pv - 1.0) / (pv + 1.0)
            lbl = fit_lbl(Text(f"L(x) = x^{pv:.1f}  ⇒  Hệ số Gini = 2 ∫₀¹ (x − L(x)) dx = {gini:.3f}", font=SANS, font_size=19, color=MINT).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("Gini = 0: bình đẳng tuyệt đối  |  Gini → 1: bất bình đẳng cực đại!", color=TEAL, size=20)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(p2_t.animate.set_value(4.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # ACT 3 (~36s): Poiseuille's Law Q proportional to R^4
        act_chip(self, "3 · Y sinh học: Định luật Poiseuille lưu lượng máu Q ∝ R⁴!", LAVENDER, hold=1.2)
        r_t = ValueTracker(0.5)

        def build_act3():
            rv = r_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.7, 0.0])
            for rad in np.linspace(0.2, rv * 2.0, 6):
                g.add(Circle(radius=rad, color=CORAL, stroke_width=2.2, stroke_opacity=0.65).move_to(c))
            g.add(Circle(radius=rv * 2.0, color=CYAN, fill_color=CORAL, fill_opacity=0.22, stroke_width=3.2).move_to(c))
            q_rel = (rv / 0.5) ** 4
            lbl = fit_lbl(Text(f"Bán kính mạch R = {rv:.2f}  ⇒  Lưu lượng Q tăng {q_rel:.1f}×!", font=SANS, font_size=20, color=LAVENDER).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn3 = always_redraw(build_act3)
        f3 = pill("∫₀ᴿ 2πr · v(r) dr = πΔP R⁴ / (8ηL)  (nghẽn 50% bán kính ⇒ Q còn 6.25%!)", color=LAVENDER, size=19)
        self.play(FadeIn(dyn3), FadeIn(f3), run_time=0.8)
        self.play(r_t.animate.set_value(1.0), run_time=20.0, rate_func=smooth)
        self.wait(12.0)
        dyn3.clear_updaters()
        clear_except(self, keep)

        # ACT 4 (~35s): Continuous cash flow & present value
        act_chip(self, "4 · Tài chính: Giá trị hiện tại dòng tiền liên tục PV", PINK, hold=1.2)
        t4_t = ValueTracker(1.0)

        def build_act4():
            tv = t4_t.get_value()
            g = VGroup()
            orig = np.array([-2.6, -1.9, 0.0])
            sx, sy = 0.55, 2.8
            g.add(Arrow(orig - [0.2, 0, 0], orig + [5.8, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 0.2, 0], orig + [0, 3.8, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            ts = np.linspace(0, tv, 50)
            pts = [orig + [t * sx, np.exp(-0.25 * t) * sy, 0] for t in ts]
            poly = [orig] + pts + [orig + [tv * sx, 0, 0]]
            g.add(Polygon(*poly, color=PINK, fill_color=PINK, fill_opacity=0.30, stroke_width=0))
            if len(pts) >= 2:
                g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts))
            pv_val = (1 - np.exp(-0.25 * tv)) / 0.25
            lbl = fit_lbl(Text(f"T = {tv:.1f} năm  |  PV = ∫₀ᵀ C·e^(−rt) dt = {pv_val:.2f} C", font=SANS, font_size=20, color=PINK).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Lãi kép liên tục chiết khấu e^(−rt): tương lai xa đóng góp nhỏ dần!", color=PINK, size=19)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(t4_t.animate.set_value(9.5), run_time=19.0, rate_func=smooth)
        self.wait(12.0)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # ACT 5 (~34s): ROC-AUC in Machine Learning
        act_chip(self, "5 · Học máy: Diện tích dưới đường cong ROC (AUC)", GOLD, hold=1.2)
        auc_t = ValueTracker(0.1)

        def build_act5():
            av = auc_t.get_value()
            g = VGroup()
            orig = np.array([-2.0, -1.9, 0.0])
            sc = 3.6
            g.add(Rectangle(width=sc, height=sc, color=WHITE, stroke_width=1.8).move_to(orig + [0.5 * sc, 0.5 * sc, 0]))
            g.add(DashedLine(orig, orig + [sc, sc, 0], color=GOLD, stroke_width=2.0))

            xs = np.linspace(0, av, 45)
            pts = [orig + [x * sc, (x ** 0.28) * sc, 0] for x in xs]
            poly = [orig] + pts + [orig + [av * sc, 0, 0]]
            g.add(Polygon(*poly, color=CYAN, fill_color=CYAN, fill_opacity=0.32, stroke_width=0))
            if len(pts) >= 2:
                g.add(VMobject(color=CYAN, stroke_width=3.6).set_points_smoothly(pts))
            lbl = fit_lbl(Text(f"FPR = {av:.2f}  |  AUC = ∫₀¹ TPR(FPR) d(FPR) ≈ 0.781", font=SANS, font_size=20, color=GOLD).move_to([0, 2.50, 0]))
            g.add(lbl)
            return g

        dyn5 = always_redraw(build_act5)
        f5 = pill("AUC = 0.5: đoán ngẫu nhiên  |  AUC = 1.0: phân loại hoàn hảo!", color=GOLD, size=20)
        self.play(FadeIn(dyn5), FadeIn(f5), run_time=0.8)
        self.play(auc_t.animate.set_value(1.0), run_time=18.0, rate_func=smooth)
        self.wait(11.0)
        dyn5.clear_updaters()
        self.wait(6.0)
