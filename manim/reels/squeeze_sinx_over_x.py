"""Reel squeeze-sinx-over-x (chương 1, bài 01_04): kẹp sin x / x giữa cos x và 1 bằng ba diện tích trên đường tròn đơn vị.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching squeeze_sinx_over_x.py SqueezeSinxOverX
Tam giác OAP (sin x / 2) ⊂ hình quạt OAP (x / 2) ⊂ tam giác OAT (tan x / 2), suy ra cos x ≤ sin x / x ≤ 1.
Cho x → 0, hai đầu kẹp cùng về 1. Lời dẫn và mốc giây: vo_scripts_squeeze_sinx_over_x.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

O = np.array([-2.9, -0.75, 0.0])
R = 4.6
TRI_C, SEC_C, BIG_C = spectral(0.12), spectral(0.55), spectral(0.95)
GX0, GW, GY0, GH = -3.5, 7.0, -6.2, 2.4        # đồ thị: x ∈ [−1, 1] → rộng 7; y ∈ [0.5, 1.05]

xs = np.linspace(1e-4, 1.5, 400)
assert np.all(np.sin(xs) < xs) and np.all(xs < np.tan(xs))
assert np.all(np.cos(xs) < np.sin(xs) / xs) and np.all(np.sin(xs) / xs < 1)
assert abs(np.sin(0.01) / 0.01 - 0.99998) < 1e-5


def U(x, y):
    return O + R * np.array([x, y, 0.0])


def G(x, y):
    return np.array([GX0 + (x + 1) / 2 * GW, GY0 + (y - 0.5) / 0.55 * GH, 0.0])


class SqueezeSinxOverX(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Kẹp sin x / x", font=TITLE_FONT, font_size=44, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Khi x → 0, sin x và x cùng về 0.\nTỉ số sin x / x tiến về đâu?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axes = VGroup(Line(U(-0.05, 0), U(1.12, 0), color=DIM, stroke_width=1.4),
                      Line(U(0, -0.05), U(0, 0.98), color=DIM, stroke_width=1.4))
        self.play(FadeIn(axes), run_time=0.6)
        k = ValueTracker(0.0)
        arc = always_redraw(lambda: ParametricFunction(lambda t: U(np.cos(t), np.sin(t)), t_range=[0, max(k.get_value(), 1e-3)],
                                                       color=WHITE, stroke_width=2.4))
        pen = always_redraw(lambda: glow_dot(U(np.cos(k.get_value()), np.sin(k.get_value())), color=WHITE, radius=0.04))
        self.add(arc, pen)
        self.play(k.animate.set_value(np.pi / 2), run_time=2.5, rate_func=smooth)
        self.remove(pen)
        arc.clear_updaters()
        lbl1 = Text("1", font=FONT, font_size=24, color=DIM).move_to(U(0.5, 0) + DOWN * 0.3)
        self.play(FadeIn(lbl1), run_time=0.4)

        x = ValueTracker(0.75)
        show = {"tri": False, "sec": False, "big": False}

        def geo():
            a = x.get_value()
            P, A, T, F = U(np.cos(a), np.sin(a)), U(1, 0), U(1, np.tan(a)), U(np.cos(a), 0)
            g = VGroup()
            if show["big"]:
                g.add(Polygon(O, A, T, stroke_color=BIG_C, stroke_width=2.5, fill_color=BIG_C, fill_opacity=0.18))
            if show["sec"]:
                g.add(Sector(radius=R, angle=a, arc_center=O, stroke_width=0, fill_color=SEC_C, fill_opacity=0.3))
            if show["tri"]:
                g.add(Polygon(O, A, P, stroke_color=TRI_C, stroke_width=2.5, fill_color=TRI_C, fill_opacity=0.35))
            g.add(Line(O, T if show["big"] else P, color=WHITE, stroke_width=2),
                  Line(P, F, color=TRI_C, stroke_width=2.5).set_opacity(0.9 if show["tri"] else 0),
                  Line(A, T, color=BIG_C, stroke_width=3).set_opacity(1 if show["big"] else 0),
                  ParametricFunction(lambda t: O + 0.55 * np.array([np.cos(t), np.sin(t), 0]), t_range=[0, max(a, 1e-3)],
                                     color=GOLD, stroke_width=2.5),
                  Text("x", font=FONT, font_size=24, color=GOLD).move_to(O + 0.8 * np.array([np.cos(a / 2), np.sin(a / 2), 0])),
                  glow_dot(P, color=WHITE, radius=0.045))
            return g

        gm = always_redraw(geo)
        self.add(gm)
        self.swap("Góc x (radian) chính là độ dài cung,\nvì bán kính bằng 1", color=GOLD)
        self.play(x.animate.set_value(0.45), run_time=1.5)
        self.play(x.animate.set_value(0.75), run_time=1.5)
        self.wait(1.0)

        # ---------- ba diện tích ----------
        self.beat("areas")

        def bars():
            a = x.get_value()
            vals = [(np.sin(a) / 2, "tam giác nhỏ = sin x / 2", TRI_C, "tri"), (a / 2, "hình quạt = x / 2", SEC_C, "sec"),
                    (np.tan(a) / 2, "tam giác lớn = tan x / 2", BIG_C, "big")]
            g = VGroup()
            for i, (v, lab, c, key) in enumerate(vals):
                if not show[key]:
                    continue
                y = -1.55 - 0.68 * i
                g.add(Rectangle(width=max(v * 7.0, 0.01), height=0.2, stroke_width=0, fill_color=c, fill_opacity=0.85)
                      .move_to([-3.6, y - 0.18, 0], aligned_edge=LEFT))
                g.add(Text(f"{lab} = {v:.4f}", font=FONT, font_size=22, color=c).move_to([-3.6, y + 0.1, 0], aligned_edge=LEFT))
            return g

        bs = always_redraw(bars)
        self.add(bs)
        self.swap("Tam giác nhỏ OAP:\ncao sin x, đáy 1, diện tích sin x / 2", color=TRI_C)
        show["tri"] = True
        self.play(x.animate.set_value(0.7), run_time=1.5)
        self.wait(3.0)
        self.swap("Hình quạt OAP: diện tích x / 2.\nChứa trọn tam giác nhỏ", color=SEC_C)
        show["sec"] = True
        self.play(x.animate.set_value(0.75), run_time=1.5)
        self.wait(3.0)
        self.swap("Tam giác lớn OAT: cao tan x,\ndiện tích tan x / 2. Chứa trọn hình quạt", color=BIG_C)
        show["big"] = True
        self.play(x.animate.set_value(0.72), run_time=1.5)
        self.wait(3.0)
        self.swap("Lồng nhau nên: sin x < x < tan x.\nĐổi góc, thứ tự vẫn giữ", color=WHITE)
        self.play(x.animate.set_value(0.35), run_time=3.5)
        self.play(x.animate.set_value(0.78), run_time=3.5)
        self.wait(2.0)

        # ---------- chia cho sin x ----------
        self.beat("divide")
        chain = VGroup(*[Text(s, font=FONT, font_size=27, color=c) for s, c in [
            ("sin x  <  x  <  tan x", WHITE),
            ("chia cho sin x:   1  <  x / sin x  <  1 / cos x", GOLD),
            ("lật ngược:   cos x  <  sin x / x  <  1", spectral(0.55))]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fitw(chain, 8.0).move_to([0, -4.4, 0])
        self.swap("Chia ba vế cho sin x > 0,\nrồi lật ngược (đổi chiều bất đẳng thức)", color=GOLD)
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in chain], lag_ratio=0.8), run_time=4.0)
        self.wait(6.0)
        self.play(flash(chain[2].get_center(), color=spectral(0.55), r_max=1.2), run_time=0.9)
        self.wait(2.0)
        self.play(FadeOut(chain), run_time=0.6)

        # ---------- kẹp ----------
        self.beat("squeeze")
        gax = VGroup(Line(G(-1.02, 0.5), G(1.02, 0.5), color=DIM, stroke_width=1.3),
                     Line(G(0, 0.5), G(0, 1.05), color=DIM, stroke_width=1.3),
                     Text("1", font=FONT, font_size=20, color=DIM).move_to(G(0, 1.0) + LEFT * 0.25 + UP * 0.12),
                     Text("x", font=FONT, font_size=20, color=DIM).move_to(G(1.0, 0.5) + DOWN * 0.25))
        cosc = ParametricFunction(lambda t: G(t, np.cos(t)), t_range=[-1, 1], color=BLUE, stroke_width=2.5)
        one = Line(G(-1, 1), G(1, 1), color=RED, stroke_width=2.5)
        leg = VGroup(Text("cos x", font=FONT, font_size=22, color=BLUE).move_to(G(-0.8, 0.62)),
                     Text("1", font=FONT, font_size=22, color=RED).move_to(G(-0.85, 1.0) + UP * 0.2))
        self.swap("Vẽ ba hàm: cos x ở dưới, 1 ở trên,\nsin x / x bị kẹp ở giữa", color=spectral(0.55))
        self.play(FadeIn(gax), Create(cosc), Create(one), FadeIn(leg), run_time=1.5)
        sinc = always_redraw(lambda: VGroup(
            ParametricFunction(lambda t: G(t, np.sin(t) / t if abs(t) > 1e-6 else 1.0),
                               t_range=[x.get_value(), 1], color=GOLD, stroke_width=3.2),
            ParametricFunction(lambda t: G(-t, np.sin(t) / t if abs(t) > 1e-6 else 1.0),
                               t_range=[x.get_value(), 1], color=GOLD, stroke_width=3.2)))
        dots = always_redraw(lambda: VGroup(
            glow_dot(G(x.get_value(), np.sin(x.get_value()) / x.get_value()), color=GOLD, radius=0.045),
            Dot(G(x.get_value(), np.cos(x.get_value())), radius=0.05, color=BLUE),
            Dot(G(x.get_value(), 1), radius=0.05, color=RED),
            Line(G(x.get_value(), np.cos(x.get_value())), G(x.get_value(), 1), color=WHITE, stroke_width=1.5).set_opacity(0.5)))
        ro = always_redraw(lambda: Text(
            f"x = {x.get_value():.3f}:   {np.cos(x.get_value()):.4f} < {np.sin(x.get_value()) / x.get_value():.4f} < 1",
            font=FONT, font_size=24, color=spectral(0.55)).move_to([0, -3.47, 0]))
        self.play(x.animate.set_value(0.8), run_time=1.0)
        self.add(sinc, dots, ro)
        self.play(x.animate.set_value(0.3), run_time=7.0, rate_func=smooth)
        self.wait(2.0)
        self.swap("Cho x → 0: cos x → 1. Cả hai đầu kẹp\ncùng về 1, nên sin x / x → 1", color=GOLD)
        self.play(x.animate.set_value(0.02), run_time=7.0, rate_func=smooth)
        self.play(flash(G(0, 1), color=GOLD, r_max=0.8), run_time=0.9)
        self.wait(2.0)
        self.swap("Trên hình tròn: ba diện tích gần như trùng nhau.\nsin x ≈ x khi x nhỏ", color=WHITE)
        self.play(x.animate.set_value(0.25), run_time=3.0)
        self.play(x.animate.set_value(0.05), run_time=4.0)
        self.wait(3.0)

        # ---------- radian hay độ ----------
        self.beat("degrees")
        self.swap("Vì sao phải dùng radian? Đo x bằng độ thì\nsin(x°) / x → π/180 ≈ 0.01745, không phải 1", color=RED)
        dg = ValueTracker(30.0)
        dro = always_redraw(lambda: Text(
            f"x = {dg.get_value():.2f}°:   sin(x°) / x = {np.sin(np.radians(dg.get_value())) / dg.get_value():.5f}",
            font=FONT, font_size=26, color=RED).move_to([0, 4.25, 0]))
        self.play(FadeIn(dro), run_time=0.5)
        self.play(dg.animate.set_value(0.1), x.animate.set_value(0.3), run_time=6.0, rate_func=smooth)
        self.wait(2.0)
        self.swap("Chỉ với radian, cung x và cạnh sin x\nmới cùng một đơn vị độ dài", color=GOLD)
        self.play(x.animate.set_value(0.6), run_time=2.5)
        self.play(x.animate.set_value(0.1), run_time=2.5)
        self.wait(2.0)
        self.play(FadeOut(dro), run_time=0.4)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (gm, bs, sinc, dots, ro):
            m.clear_updaters()
        self.play(FadeOut(VGroup(gm, bs, sinc, dots, ro, gax, cosc, one, leg, axes, arc, lbl1)), run_time=0.7)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("sin x / 2  <  x / 2  <  tan x / 2", WHITE),
            ("⇒  cos x  <  sin x / x  <  1", spectral(0.55)),
            ("cos x → 1 khi x → 0", BLUE),
            ("định lý kẹp:  lim sin x / x = 1  (x → 0)", GOLD),
            ("x đo bằng radian", DIM)]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: sin(3x) / x tiến về đâu khi x → 0?\nCòn sin(x²) / x thì sao?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
