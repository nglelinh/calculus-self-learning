"""Reel fundamental-theorem (chương 4, bài 04_03): diện tích tích luỹ dưới đồ thị vận tốc vẽ thành đồ thị quãng đường.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching fundamental_theorem.py FundamentalTheorem
v(t) = 0.8 + 1.5 sin(1.1t), S(t) = ∫₀ᵗ v = 0.8t + (1.5/1.1)(1 − cos 1.1t). Độ dốc của S tại t bằng chiều cao v(t);
v âm trên (3.37, 5.20) nên S giảm ở đó. Lời dẫn và mốc giây: vo_scripts_fundamental_theorem.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

T1 = 6.0
TX0, TX1 = -3.3, 3.6
VY0, VS = 2.35, 0.8          # v = 0 → y 2.35
SY0, SS = -4.8, 0.75         # S = 0 → y −4.8
V_C, POS_C, NEG_C, S_C = spectral(0.55), spectral(0.35), RED, GOLD


def v(t):
    return 0.8 + 1.5 * np.sin(1.1 * t)


def S(t):
    return 0.8 * t + 1.5 / 1.1 * (1 - np.cos(1.1 * t))


T_NEG0 = (np.pi + np.arcsin(0.8 / 1.5)) / 1.1
T_NEG1 = (2 * np.pi - np.arcsin(0.8 / 1.5)) / 1.1
# kiểm tra số liệu
ts = np.linspace(0, T1, 6001)
num = np.concatenate([[0], np.cumsum((v(ts[1:]) + v(ts[:-1])) / 2 * np.diff(ts))])
assert np.allclose(num, S(ts), atol=1e-5)                                   # S = ∫ v
assert abs(T_NEG0 - 3.367) < 1e-3 and abs(T_NEG1 - 5.2006) < 1e-3
assert abs(v(T_NEG0)) < 1e-12 and abs(v(T_NEG1)) < 1e-12
assert S(T_NEG1) < S(T_NEG0)
# câu đố: v = 2t → S = t²


def X(t):
    return TX0 + t / T1 * (TX1 - TX0)


def PV(t, y):
    return np.array([X(t), VY0 + y * VS, 0.0])


def PS(t, y):
    return np.array([X(t), SY0 + y * SS, 0.0])


def area_poly(t0, t1, sign):
    """Miền giữa v và trục trên [t0, t1], chỉ phần cùng dấu `sign`."""
    if t1 - t0 < 1e-3:
        return VGroup()
    us = np.linspace(t0, t1, 120)
    ys = np.where(np.sign(v(us)) == sign, v(us), 0.0)
    pts = [PV(t0, 0)] + [PV(u, y) for u, y in zip(us, ys)] + [PV(t1, 0)]
    return Polygon(*pts, stroke_width=0, fill_color=POS_C if sign > 0 else NEG_C, fill_opacity=0.45)


class FundamentalTheorem(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Định lý cơ bản của giải tích", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Hộp đen của xe ghi lại vận tốc v(t).\nTừ đó tính được quãng đường không?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axV = VGroup(Line(PV(0, 0), PV(T1 + 0.2, 0), color=DIM, stroke_width=1.4), Line(PV(0, -1.0), PV(0, 2.6), color=DIM, stroke_width=1.4),
                     Text("vận tốc v(t)", font=FONT, font_size=22, color=V_C).move_to(PV(0, 2.6) + RIGHT * 1.0))
        axS = VGroup(Line(PS(0, 0), PS(T1 + 0.2, 0), color=DIM, stroke_width=1.4), Line(PS(0, 0), PS(0, 5.6), color=DIM, stroke_width=1.4),
                     Text("quãng đường S(t)", font=FONT, font_size=22, color=S_C).move_to(PS(0, 5.6) + RIGHT * 1.3))
        for k in (2, 4, 6):
            axV.add(Text(str(k), font=FONT, font_size=17, color=DIM).move_to(PV(k, 0) + DOWN * 0.22 + RIGHT * 0.1))
            axS.add(Text(str(k), font=FONT, font_size=17, color=DIM).move_to(PS(k, 0) + DOWN * 0.22))
        self.play(FadeIn(axV), run_time=0.6)
        t = ValueTracker(0.0)
        pen_v = always_redraw(lambda: ParametricFunction(lambda u: PV(u, v(u)), t_range=[0, max(t.get_value(), 1e-3)], color=V_C, stroke_width=3.2))
        pen = always_redraw(lambda: glow_dot(PV(t.get_value(), v(t.get_value())), color=V_C, radius=0.05))
        self.add(pen_v, pen)
        self.play(t.animate.set_value(T1), run_time=6.0, rate_func=linear)
        pen_v.clear_updaters()
        self.remove(pen)
        self.wait(2.5)

        # ---------- diện tích tích luỹ ----------
        self.beat("area")
        self.swap("Quãng đường đi được tới lúc t chính là\ndiện tích dưới đồ thị vận tốc, từ 0 tới t", color=POS_C)
        t.set_value(0.0)
        ar = always_redraw(lambda: VGroup(area_poly(0, t.get_value(), 1), area_poly(0, t.get_value(), -1)))
        edge = always_redraw(lambda: Line(PV(t.get_value(), 0), PV(t.get_value(), v(t.get_value())), color=WHITE, stroke_width=2.5))
        self.add(ar, edge)
        self.play(t.animate.set_value(1.5), run_time=5.0, rate_func=linear)
        self.wait(2.5)
        self.swap("Ghi diện tích đó xuống đồ thị dưới:\nmỗi lúc t một điểm, nối lại thành S(t)", color=S_C)
        self.play(FadeIn(axS), run_time=0.6)
        trS = always_redraw(lambda: ParametricFunction(lambda u: PS(u, S(u)), t_range=[0, max(t.get_value(), 1e-3)], color=S_C, stroke_width=3.2))
        sd = always_redraw(lambda: glow_dot(PS(t.get_value(), S(t.get_value())), color=S_C, radius=0.05))
        link = always_redraw(lambda: DashedLine(PV(t.get_value(), min(v(t.get_value()), 0)), PS(t.get_value(), S(t.get_value())), dash_length=0.07,
                                                color=WHITE, stroke_width=1.2).set_opacity(0.35))
        ro = always_redraw(lambda: Text(f"t = {t.get_value():.2f}    diện tích = S(t) = {S(t.get_value()):.2f}", font=FONT, font_size=24,
                                        color=S_C).move_to([0, 0.75, 0]))
        self.add(trS, sd, link, ro)
        self.play(t.animate.set_value(3.0), run_time=7.0, rate_func=linear)
        self.wait(2.0)

        # ---------- độ dốc ----------
        self.beat("slope")
        self.swap("Nhìn độ dốc của S: tiếp tuyến hồng.\nSo với chiều cao của v cùng lúc", color=spectral(0.95))

        def tang():
            a = t.get_value()
            p = PS(a, S(a))
            d = PS(a + 0.01, S(a) + v(a) * 0.01) - p
            d = d / np.linalg.norm(d)
            return Line(p - 0.9 * d, p + 0.9 * d, color=spectral(0.95), stroke_width=2.8)
        tg = always_redraw(tang)
        ro2 = always_redraw(lambda: Text(f"độ dốc của S = {v(t.get_value()):+.2f}  =  chiều cao v(t)", font=FONT, font_size=24,
                                         color=spectral(0.95)).move_to([0, 0.3, 0]))
        self.play(FadeIn(tg), FadeIn(ro2), t.animate.set_value(0.4), run_time=1.5)
        self.play(t.animate.set_value(1.4), run_time=3.0, rate_func=linear)
        self.swap("v cao thì diện tích lớn nhanh, S dốc.\nv thấp thì S thoải", color=spectral(0.95))
        self.play(t.animate.set_value(3.2), run_time=6.0, rate_func=linear)
        self.wait(2.5)

        # ---------- dải mỏng ----------
        self.beat("strip")
        self.swap("Vì sao? Thêm một khoảng nhỏ dt,\ndiện tích thêm một dải mỏng cao v, rộng dt", color=POS_C)
        a0 = 1.0
        self.play(t.animate.set_value(a0), run_time=1.5)
        dt = ValueTracker(0.8)
        strip = always_redraw(lambda: Polygon(PV(a0, 0), PV(a0, v(a0)), PV(a0 + dt.get_value(), v(a0 + dt.get_value())), PV(a0 + dt.get_value(), 0),
                                              stroke_color=WHITE, stroke_width=2, fill_color=WHITE, fill_opacity=0.35))
        rise = always_redraw(lambda: VGroup(
            Line(PS(a0, S(a0)), PS(a0 + dt.get_value(), S(a0)), color=WHITE, stroke_width=2),
            Line(PS(a0 + dt.get_value(), S(a0)), PS(a0 + dt.get_value(), S(a0 + dt.get_value())), color=WHITE, stroke_width=3)))
        sro = always_redraw(lambda: Text(f"dt = {dt.get_value():.2f}:  ΔS / dt = {(S(a0 + dt.get_value()) - S(a0)) / dt.get_value():.3f},  v = {v(a0):.3f}",
                                         font=FONT, font_size=23, color=WHITE).move_to([0, -0.15, 0]))
        self.play(FadeIn(strip), FadeIn(rise), FadeIn(sro), run_time=0.8)
        self.wait(2.0)
        self.play(dt.animate.set_value(0.02), run_time=6.0, rate_func=smooth)
        self.swap("dt càng nhỏ, dải càng giống hình chữ nhật:\nΔS ≈ v · dt, nên S' = v", color=POS_C)
        self.wait(4.0)
        strip.clear_updaters()
        rise.clear_updaters()
        sro.clear_updaters()
        self.play(FadeOut(VGroup(strip, rise, sro)), run_time=0.5)

        # ---------- vận tốc âm ----------
        self.beat("negative")
        self.swap("Khi v âm (xe lùi), diện tích nằm dưới trục\nđược tính là âm: S đi xuống", color=NEG_C)
        self.play(t.animate.set_value(T_NEG0), run_time=4.0, rate_func=linear)
        self.play(flash(PS(T_NEG0, S(T_NEG0)), color=S_C), run_time=0.9)
        self.play(t.animate.set_value(T_NEG1), run_time=4.0, rate_func=linear)
        self.play(flash(PS(T_NEG1, S(T_NEG1)), color=NEG_C), run_time=0.9)
        self.swap("v = 0 đúng lúc S đổi chiều: tiếp tuyến\nnằm ngang ở đỉnh và ở đáy của S", color=NEG_C)
        self.wait(2.0)
        self.play(t.animate.set_value(T1), run_time=3.0, rate_func=linear)
        self.wait(2.0)

        # ---------- diện tích trên một đoạn ----------
        self.beat("interval")
        self.swap("Diện tích từ a tới b? Không cần đếm lại:\nlấy S(b) − S(a), hiệu hai độ cao", color=WHITE)
        ia, ib = ValueTracker(1.0), ValueTracker(2.5)

        def iv():
            a_, b_ = ia.get_value(), ib.get_value()
            us = np.linspace(a_, b_, 80)
            reg = Polygon(PV(a_, 0), *[PV(u, v(u)) for u in us], PV(b_, 0), stroke_color=WHITE, stroke_width=2, fill_color=WHITE, fill_opacity=0.3)
            br = VGroup(DashedLine(PS(a_, S(a_)), PS(b_ + 0.15, S(a_)), dash_length=0.06, color=WHITE, stroke_width=1.5),
                        DoubleArrow(PS(b_ + 0.15, S(a_)), PS(b_ + 0.15, S(b_)), buff=0, color=WHITE, stroke_width=2.5, tip_length=0.14))
            txt = Text(f"∫ từ {a_:.1f} tới {b_:.1f} = S({b_:.1f}) − S({a_:.1f}) = {S(b_) - S(a_):.2f}", font=FONT, font_size=24,
                       color=WHITE).move_to([0, -0.15, 0])
            return VGroup(reg, br, txt)
        ivm = always_redraw(iv)
        self.play(FadeIn(ivm), run_time=0.8)
        self.wait(3.0)
        self.play(ia.animate.set_value(2.0), ib.animate.set_value(4.5), run_time=4.0)
        self.swap("Đoạn có phần âm thì phần đó trừ đi:\nS(b) − S(a) tự lo việc đó", color=NEG_C)
        self.play(ia.animate.set_value(3.5), ib.animate.set_value(5.2), run_time=3.0)
        self.wait(3.0)
        ivm.clear_updaters()
        self.play(FadeOut(ivm), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (ar, edge, trS, sd, link, ro, tg, ro2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(link, ro, ro2, tg, edge)), run_time=0.5)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("S(t) = ∫₀ᵗ v(u) du  (diện tích có dấu)", S_C),
            ("S'(t) = v(t)", spectral(0.95)),
            ("∫ₐᵇ v dt = S(b) − S(a)", POS_C),
            ("tích phân và đạo hàm là hai phép ngược nhau", WHITE)]]).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        bg = BackgroundRectangle(lines, color="#0e0e10", fill_opacity=0.85, buff=0.25)
        fitw(VGroup(bg, lines), 8.3).move_to([0, 0.35, 0])
        self.play(FadeIn(bg), LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: vận tốc v(t) = 2t.\nQuãng đường S(t) từ 0 tới t là gì?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
