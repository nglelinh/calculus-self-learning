"""Reel mean-value-theorem (chương 2, bài 02_05): xe đi 120 km trong 2 giờ thì có lúc đồng hồ chỉ đúng 60 km/h.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching mean_value_theorem.py MeanValueTheorem
Quãng đường s(t) = 60t + 12 sin(πt) + 5 sin(2πt) (km, t giờ). Vận tốc trung bình 60 km/h; v(t) = 60 tại t ≈ 0.345 và 1.655,
đúng chỗ tiếp tuyến song song cát tuyến. Trừ đi 60t thì được hàm d(t) bắt đầu và kết thúc ở 0 (định lý Rolle).
Lời dẫn và mốc giây: vo_scripts_mean_value_theorem.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

T_END, S_END, V_AVG = 2.0, 120.0, 60.0
GX0, GX1, GY0, GY1 = -3.2, 3.4, -1.45, 2.85
RD_Y = 4.05
SP_C, SP_R = np.array([0.0, -4.55, 0.0]), 1.55
S_C, SEC_C, TAN_C, V_C = spectral(0.55), GOLD, spectral(0.95), spectral(0.2)
VMAX = 140.0


def s(t):
    return 60 * t + 12 * np.sin(np.pi * t) + 5 * np.sin(2 * np.pi * t)


def v(t):
    return 60 + 12 * np.pi * np.cos(np.pi * t) + 10 * np.pi * np.cos(2 * np.pi * t)


def bisect(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        if f(a) * f(m) <= 0:
            b = m
        else:
            a = m
    return (a + b) / 2


C1 = bisect(lambda t: v(t) - V_AVG, 0.2, 0.5)
C2 = bisect(lambda t: v(t) - V_AVG, 1.5, 1.8)
# kiểm tra số liệu
assert s(0) == 0 and abs(s(T_END) - S_END) < 1e-9
assert abs(C1 - 0.3449) < 1e-3 and abs(C2 - 1.6551) < 1e-3
tt = np.linspace(0, 2, 2001)
assert v(tt).min() > 20 and v(tt).max() < 130
assert np.allclose((s(tt + 1e-6) - s(tt - 1e-6)) / 2e-6, v(tt), atol=1e-5)
assert abs(s(C1) - 60 * C1 - 14.74) < 0.01                      # d(t) = s − 60t đạt max 14.74 km
# câu đố: 150 km / 2 h = 75 km/h > 70 → chắc chắn có lúc vượt


def G(t, y):
    return np.array([GX0 + t / T_END * (GX1 - GX0), GY0 + y / 130 * (GY1 - GY0), 0.0])


def RX(km):
    return -3.6 + km / S_END * 7.2


def SPd(val, r=SP_R):
    a = np.pi * (1 - val / VMAX)
    return SP_C + r * np.array([np.cos(a), np.sin(a), 0.0])


class MeanValueTheorem(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Định lý giá trị trung bình", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Xe đi 120 km hết đúng 2 giờ.\nCó lúc nào đồng hồ chỉ đúng 60 km/h?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        road = VGroup(Line([-3.7, RD_Y, 0], [3.7, RD_Y, 0], color=DIM, stroke_width=3))
        for km in (0, 30, 60, 90, 120):
            road.add(Line([RX(km), RD_Y - 0.08, 0], [RX(km), RD_Y + 0.08, 0], color=DIM, stroke_width=2),
                     Text(f"{km}", font=FONT, font_size=18, color=DIM).move_to([RX(km), RD_Y - 0.3, 0]))
        road.add(Text("km", font=FONT, font_size=18, color=DIM).move_to([3.95, RD_Y - 0.3, 0]))
        self.play(FadeIn(road), run_time=0.6)
        t = ValueTracker(0.0)

        def car():
            x = RX(s(t.get_value()))
            body = RoundedRectangle(width=0.6, height=0.26, corner_radius=0.08, stroke_width=0, fill_color=S_C, fill_opacity=1)
            g = VGroup(body, Dot([-0.17, -0.14, 0], radius=0.06, color=WHITE), Dot([0.17, -0.14, 0], radius=0.06, color=WHITE))
            g.move_to([x, RD_Y + 0.24, 0])
            return VGroup(glow_dot([x + 0.3, RD_Y + 0.24, 0], color=GOLD, radius=0.03, halo=0.14), g)
        cr = always_redraw(car)
        clock = always_redraw(lambda: Text(f"t = {t.get_value():.2f} giờ     s = {s(t.get_value()):5.1f} km", font=FONT,
                                           font_size=24, color=WHITE).move_to([0, 3.35, 0]))
        self.add(cr, clock)
        self.play(t.animate.set_value(T_END), run_time=8.0, rate_func=linear)
        self.swap("Lúc nhanh lúc chậm, nhưng tính trung bình:\n120 km : 2 giờ = 60 km/h", color=SEC_C)
        self.wait(4.5)

        # ---------- đồ thị quãng đường ----------
        self.beat("graph")
        self.swap("Vẽ quãng đường theo thời gian.\nĐộ dốc của đồ thị là vận tốc", color=S_C)
        ax = VGroup(Line(G(0, 0), G(2.08, 0), color=DIM, stroke_width=1.4), Line(G(0, 0), G(0, 132), color=DIM, stroke_width=1.4))
        for k in (1, 2):
            ax.add(Text(f"{k} h", font=FONT, font_size=19, color=DIM).move_to(G(k, 0) + DOWN * 0.27))
        for km in (60, 120):
            ax.add(Text(f"{km}", font=FONT, font_size=19, color=DIM).move_to(G(0, km) + LEFT * 0.32))
        self.play(FadeIn(ax), run_time=0.6)
        t.set_value(0.0)
        tr = always_redraw(lambda: ParametricFunction(lambda u: G(u, s(u)), t_range=[0, max(t.get_value(), 1e-3)], color=S_C, stroke_width=3.2))
        gd = always_redraw(lambda: glow_dot(G(t.get_value(), s(t.get_value())), color=S_C, radius=0.045))
        self.add(tr, gd)
        self.play(t.animate.set_value(T_END), run_time=10.0, rate_func=linear)
        tr.clear_updaters()
        self.wait(2.0)

        # ---------- cát tuyến ----------
        self.beat("average")
        sec = Line(G(0, 0), G(2, 120), color=SEC_C, stroke_width=3)
        self.swap("Nối điểm đầu và điểm cuối: cát tuyến.\nĐộ dốc của nó là vận tốc trung bình 60", color=SEC_C)
        self.play(Create(sec), run_time=1.5)
        self.play(flash(G(2, 120), color=SEC_C), run_time=0.9)
        self.wait(5.0)

        # ---------- đồng hồ tốc độ ----------
        self.beat("speedo")
        dial = VGroup(Arc(radius=SP_R, start_angle=0, angle=np.pi, arc_center=SP_C, color=DIM, stroke_width=3))
        for val in range(0, 141, 20):
            dial.add(Line(SPd(val, SP_R - 0.12), SPd(val, SP_R), color=DIM, stroke_width=2),
                     Text(str(val), font=FONT, font_size=17, color=DIM).move_to(SPd(val, SP_R + 0.25)))
        dial.add(Line(SPd(60, SP_R - 0.35), SPd(60, SP_R + 0.02), color=SEC_C, stroke_width=6))
        dial.add(Text("km/h", font=FONT, font_size=18, color=DIM).move_to(SP_C + DOWN * 0.3))
        self.swap("Chạy lại chuyến đi với đồng hồ tốc độ.\nVạch vàng: 60 km/h", color=V_C)
        self.play(FadeIn(dial), run_time=0.7)
        t.set_value(0.0)
        needle = always_redraw(lambda: VGroup(Line(SP_C, SPd(v(t.get_value()), SP_R - 0.15), color=V_C, stroke_width=4),
                                              Dot(SP_C, radius=0.07, color=V_C)))
        vtxt = always_redraw(lambda: Text(f"{v(t.get_value()):.0f} km/h", font=FONT, font_size=26, color=V_C).move_to(SP_C + DOWN * 0.75))

        def tangent():
            a = t.get_value()
            p = G(a, s(a))
            d = G(a + 0.01, s(a) + v(a) * 0.01) - G(a, s(a))
            d = d / np.linalg.norm(d)
            col = SEC_C if abs(v(a) - V_AVG) < 3 else TAN_C
            return Line(p - 1.3 * d, p + 1.3 * d, color=col, stroke_width=2.6)
        tg = always_redraw(tangent)
        self.add(needle, vtxt, tg)
        self.play(t.animate.set_value(C1), run_time=4.0, rate_func=linear)
        self.play(flash(SPd(60), color=SEC_C), flash(G(C1, s(C1)), color=SEC_C), run_time=0.9)
        self.swap("t ≈ 0.34 giờ: kim chỉ đúng 60. Tiếp tuyến\nsong song với cát tuyến", color=SEC_C)
        mark1 = VGroup(Line(G(C1, s(C1)) + DOWN * 0.18, G(C1, s(C1)) + UP * 0.18, color=SEC_C, stroke_width=3))
        self.add(mark1)
        self.wait(4.0)
        self.play(t.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.swap("Giữa hai lúc đó kim nằm dưới 60:\nđồ thị thoải hơn cát tuyến", color=TAN_C)
        self.wait(2.5)
        self.play(t.animate.set_value(C2), run_time=4.0, rate_func=linear)
        self.play(flash(SPd(60), color=SEC_C), flash(G(C2, s(C2)), color=SEC_C), run_time=0.9)
        self.swap("t ≈ 1.66 giờ: lại đúng 60. Kim vượt qua\nvạch vàng thì phải chạm vạch vàng", color=SEC_C)
        mark2 = Line(G(C2, s(C2)) + DOWN * 0.18, G(C2, s(C2)) + UP * 0.18, color=SEC_C, stroke_width=3)
        self.add(mark2)
        self.wait(4.0)
        self.play(t.animate.set_value(T_END), run_time=2.0, rate_func=linear)
        self.wait(1.0)

        # ---------- nghiêng hình: Rolle ----------
        self.beat("rolle")
        self.swap("Vì sao luôn có? Trừ đi phần chạy đều 60t:\nd(t) = s(t) − 60t", color=TAN_C)
        lam = ValueTracker(0.0)

        def tilt():
            k = lam.get_value()
            return ParametricFunction(lambda u: G(u, s(u) - k * 60 * u + k * 60), t_range=[0, 2], color=S_C, stroke_width=3.2)
        tcurve = always_redraw(tilt)
        tsec = always_redraw(lambda: Line(G(0, lam.get_value() * 60), G(2, 120 - lam.get_value() * 60), color=SEC_C, stroke_width=3))
        tg.clear_updaters()
        needle.clear_updaters()
        vtxt.clear_updaters()
        self.remove(tr, sec, tg, gd)
        self.add(tcurve, tsec)
        self.play(FadeOut(mark1), FadeOut(mark2), FadeOut(VGroup(dial, needle, vtxt)), run_time=0.5)
        self.play(lam.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        self.swap("Cát tuyến thành nằm ngang: d bắt đầu và\nkết thúc cùng độ cao, như đi lên rồi về", color=TAN_C)
        self.wait(3.5)
        tops = VGroup(*[VGroup(Line(G(c, s(c) - 60 * c + 60) + LEFT * 0.6, G(c, s(c) - 60 * c + 60) + RIGHT * 0.6, color=SEC_C, stroke_width=3),
                               glow_dot(G(c, s(c) - 60 * c + 60), color=SEC_C, radius=0.05)) for c in (C1, C2)])
        self.play(FadeIn(tops[0]), run_time=0.6)
        self.swap("Đường đi lên rồi quay về thì có đỉnh,\nở đỉnh tiếp tuyến nằm ngang: d' = 0", color=SEC_C)
        self.wait(3.5)
        self.play(FadeIn(tops[1]), run_time=0.6)
        self.swap("d' = v − 60 = 0, tức v = 60.\nĐó là định lý Rolle, nghiêng lại là xong", color=SEC_C)
        self.wait(4.0)
        self.play(FadeOut(tops), lam.animate.set_value(0.0), run_time=3.0)
        self.wait(1.0)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        tcurve.clear_updaters()
        tsec.clear_updaters()
        cr.clear_updaters()
        clock.clear_updaters()
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s_, font=FONT, font_size=28, color=c) for s_, c in [
            ("f liên tục trên [a, b], khả vi trên (a, b)", WHITE),
            ("⇒ có c ∈ (a, b):  f'(c) = (f(b) − f(a)) / (b − a)", SEC_C),
            ("tiếp tuyến tại c song song cát tuyến", TAN_C),
            ("vận tốc tức thời = vận tốc trung bình", V_C)]]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -4.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: hai trạm thu phí cách 150 km, xe qua\nhết 2 giờ, giới hạn 70 km/h. Có phạt được không?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
