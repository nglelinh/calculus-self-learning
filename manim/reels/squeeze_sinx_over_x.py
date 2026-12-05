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
_w = np.geomspace(1e-4, 1, 5000)
assert np.all(np.abs(_w * np.sin(1 / _w)) <= _w)                                    # −|x| ≤ x sin(1/x) ≤ |x|
for _x, _v in ((0.5, 0.4897), (0.1, 0.49958), (0.01, 0.4999958)):
    assert abs((1 - np.cos(_x)) / _x ** 2 - _v) < 1e-4
    assert abs((np.sin(_x) / _x) ** 2 / (1 + np.cos(_x)) - (1 - np.cos(_x)) / _x ** 2) < 1e-12
_big = np.linspace(1, 30, 3000)
assert np.all(np.abs(np.sin(_big) / _big) <= 1 / _big)
for _x in (0.5, 0.1, 0.01):
    assert abs((_x - np.sin(_x)) / (_x ** 3 / 6) - 1) < 0.013


for _x, _v in ((0.5, 1.0926), (0.1, 1.00335), (0.01, 1.0000333)):
    assert abs(np.tan(_x) / _x - _v) < 1e-4 * _v
assert np.tan(1.15) / 1.15 < 2.0 and np.all(np.sin(xs) / xs < np.tan(xs) / xs)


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

        # ---------- kẹp một hàm dao động: x sin(1/x) ----------
        self.beat("wiggle")
        for m in (gm, bs, sinc, dots, ro):
            m.clear_updaters()
        self.play(FadeOut(VGroup(gm, bs, sinc, dots, ro, gax, cosc, one, leg, axes, arc, lbl1)), run_time=0.7)
        W_C = spectral(0.8)
        self.swap("Định lý kẹp dùng được cả với hàm dao động\nđiên loạn: f(x) = x · sin(1/x)", color=W_C)

        def H(x, y):
            return np.array([3.6 * x, -1.2 + 2.4 * y, 0.0])
        hax = VGroup(Line(H(-1.05, 0), H(1.05, 0), color=DIM, stroke_width=1.3), Line(H(0, -1.05), H(0, 1.05), color=DIM, stroke_width=1.3),
                     Text("1", font=FONT, font_size=20, color=DIM).move_to(H(1, 0) + DOWN * 0.25),
                     Text("−1", font=FONT, font_size=20, color=DIM).move_to(H(-1, 0) + DOWN * 0.25))
        bnd = VGroup(Line(H(-1, 1), H(0, 0), color=RED, stroke_width=2.2), Line(H(0, 0), H(1, 1), color=RED, stroke_width=2.2),
                     Line(H(-1, -1), H(0, 0), color=BLUE, stroke_width=2.2), Line(H(0, 0), H(1, -1), color=BLUE, stroke_width=2.2))
        blab = VGroup(Text("|x|", font=FONT, font_size=22, color=RED).move_to(H(0.85, 1.0) + UP * 0.1 + LEFT * 0.5),
                      Text("−|x|", font=FONT, font_size=22, color=BLUE).move_to(H(0.85, -1.0) + DOWN * 0.1 + LEFT * 0.5))
        wx = np.geomspace(0.003, 1, 2500)
        wig = VGroup(VMobject().set_points_as_corners([H(v, v * np.sin(1 / v)) for v in wx]).set_stroke(GOLD, 2.4),
                     VMobject().set_points_as_corners([H(-v, v * np.sin(1 / v)) for v in wx]).set_stroke(GOLD, 2.4))
        self.play(FadeIn(hax), Create(bnd), FadeIn(blab), run_time=1.2)
        self.play(Create(wig), run_time=3.0)
        xt = ValueTracker(0.0)
        wd = always_redraw(lambda: glow_dot(H(10 ** xt.get_value(), 10 ** xt.get_value() * np.sin(10 ** -xt.get_value())), color=GOLD, radius=0.05))
        wro = always_redraw(lambda: fitw(Text(f"x = {10 ** xt.get_value():.3f}:   −{10 ** xt.get_value():.3f} ≤ f(x) = "
                                              f"{10 ** xt.get_value() * np.sin(10 ** -xt.get_value()):+.4f} ≤ {10 ** xt.get_value():.3f}",
                                              font=FONT, font_size=23, color=W_C), 8.2).move_to([0, 2.3, 0]))
        self.add(wd, wro)
        self.play(xt.animate.set_value(-2.0), run_time=6.0, rate_func=linear)
        wd.clear_updaters()
        wro.clear_updaters()
        self.swap("sin(1/x) không có giới hạn, nhưng hai đầu kẹp\n±|x| cùng về 0, nên x · sin(1/x) → 0", color=GOLD)
        self.wait(4.5)
        self.play(FadeOut(VGroup(hax, bnd, blab, wig, wd, wro)), run_time=0.6)

        # ---------- dùng kết quả: (1 − cos x)/x² → 1/2 ----------
        self.beat("cosine")
        self.swap("Dùng kết quả vừa có: (1 − cos x) / x²\ntiến về đâu khi x → 0?", color=BLUE)
        cl = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in [
            ("(1 − cos x) / x²  =  sin²x / (x²(1 + cos x))", WHITE),
            ("=  (sin x / x)²  ·  1 / (1 + cos x)", spectral(0.55)),
            ("→  1²  ·  1/2  =  1/2", GOLD)]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(cl, 8.0).move_to([0, 2.0, 0])
        for l in cl:
            self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(1.5)
        tb = VGroup(*[Text(s, font=FONT, font_size=26, color=c) for s, c in [
            ("x = 0.5:   (1 − cos x)/x² = 0.48971", WHITE),
            ("x = 0.1:   0.49958", WHITE),
            ("x = 0.01:  0.4999958", GOLD)]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fitw(tb, 7.5).move_to([0, -2.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in tb], lag_ratio=0.6), run_time=2.5)
        self.swap("Nhân liên hợp 1 + cos x để đưa về sin x / x:\n1 − cos x ≈ x²/2 khi x nhỏ", color=BLUE)
        self.wait(4.5)
        self.play(FadeOut(VGroup(cl, tb)), run_time=0.6)

        # ---------- kẹp ở vô cùng ----------
        self.beat("infinity")
        self.swap("Kẹp cả khi x → ∞: −1/x ≤ sin x / x ≤ 1/x,\nhai đầu kẹp cùng về 0", color=W_C)

        def I(x, y):
            return np.array([-3.6 + (x - 0.5) / 29.5 * 7.2, -1.6 + y * 3.2, 0.0])
        iax = VGroup(Line(I(0.5, 0), I(30.5, 0), color=DIM, stroke_width=1.3), Line(I(0.5, -0.3), I(0.5, 1.05), color=DIM, stroke_width=1.3),
                     *[Text(str(v), font=FONT, font_size=20, color=DIM).move_to(I(v, 0) + DOWN * 0.25) for v in (10, 20, 30)],
                     Text("1", font=FONT, font_size=20, color=DIM).move_to(I(0.5, 1) + LEFT * 0.25))
        xi = np.linspace(1, 30, 900)
        up = VMobject().set_points_smoothly([I(v, 1 / v) for v in xi]).set_stroke(RED, 2.2)
        dn = VMobject().set_points_as_corners([I(v, -1 / v) for v in xi if 1 / v <= 0.3]).set_stroke(BLUE, 2.2)
        sc = VMobject().set_points_as_corners([I(v, np.sin(v) / v) for v in np.linspace(0.5, 30, 1500)]).set_stroke(GOLD, 2.8)
        self.play(FadeIn(iax), Create(up), Create(dn), run_time=1.2)
        self.play(Create(sc), run_time=4.0, rate_func=linear)
        iro = Text("x = 30:   |sin x / x| ≤ 1/30 ≈ 0.033", font=FONT, font_size=26, color=W_C).move_to([0, 2.4, 0])
        self.play(FadeIn(iro), run_time=0.5)
        self.swap("Sóng sin x / x tắt dần, kẹt trong ống ±1/x:\nlim sin x / x = 0 khi x → ∞, khác hẳn khi x → 0", color=GOLD)
        self.wait(4.5)
        self.play(FadeOut(VGroup(iax, up, dn, sc, iro)), run_time=0.6)

        # ---------- sin x ≈ x sai bao nhiêu ----------
        self.beat("error")
        self.swap("sin x ≈ x khi x nhỏ. Sai bao nhiêu?\nSo x − sin x với x³/6", color=TRI_C)
        rows = [("x", "sin x", "x − sin x", "x³/6")]
        for v in (0.5, 0.1, 0.01):
            rows.append((f"{v}", f"{np.sin(v):.7f}", f"{v - np.sin(v):.3e}", f"{v ** 3 / 6:.3e}"))
        cells = VGroup(*[Text(s_, font=FONT, font_size=25, color=(DIM if i == 0 else (GOLD if j >= 2 else WHITE)))
                         for i, r in enumerate(rows) for j, s_ in enumerate(r)])
        cells.arrange_in_grid(rows=4, cols=4, buff=(0.5, 0.35))
        fitw(cells, 8.0).move_to([0, 0.6, 0])
        self.play(FadeIn(cells[:4]), run_time=0.5)
        for i in range(1, 4):
            self.play(FadeIn(cells[4 * i: 4 * i + 4], shift=UP * 0.1), run_time=0.7)
            self.wait(1.3)
        self.swap("Sai số ≈ x³/6: góc 0.1 rad (5.7°) chỉ sai 0.00017.\nVì thế con lắc dao động nhỏ dùng sin θ ≈ θ", color=GOLD)
        self.wait(5.0)
        self.play(FadeOut(cells), run_time=0.6)

        # ---------- hệ quả: tan x / x và sin 5x / sin 2x ----------
        self.beat("tanx")
        T_C = spectral(0.9)
        self.swap("Hệ quả: tan x / x = (sin x / x) · 1 / cos x\n→ 1 · 1 = 1 khi x → 0", color=T_C)

        def K(x, y):
            return np.array([3.0 * x, -3.5 + (y - 0.5) * 2.667, 0.0])
        kax = VGroup(Line(K(-1.2, 0.5), K(1.2, 0.5), color=DIM, stroke_width=1.3), Line(K(0, 0.5), K(0, 2.05), color=DIM, stroke_width=1.3),
                     DashedLine(K(-1.2, 1), K(1.2, 1), dash_length=0.08, color=DIM, stroke_width=1.3),
                     Text("1", font=FONT, font_size=20, color=DIM).move_to(K(0, 1) + LEFT * 0.25 + UP * 0.15))
        kx = np.concatenate([np.linspace(-1.15, -0.01, 200), np.linspace(0.01, 1.15, 200)])
        ks = VMobject().set_points_smoothly([K(v, np.sin(v) / v) for v in kx[:200]] + [K(v, np.sin(v) / v) for v in kx[200:]]).set_stroke(GOLD, 2.8)
        kt = VMobject().set_points_smoothly([K(v, np.tan(v) / v) for v in kx[:200]] + [K(v, np.tan(v) / v) for v in kx[200:]]).set_stroke(T_C, 2.8)
        klab = VGroup(Text("sin x / x", font=FONT, font_size=22, color=GOLD).move_to(K(1.0, 0.72)),
                      Text("tan x / x", font=FONT, font_size=22, color=T_C).move_to(K(0.62, 1.85)))
        self.play(FadeIn(kax), Create(ks), Create(kt), FadeIn(klab), run_time=2.0)
        kv = VGroup(*[Text(s_, font=FONT, font_size=25, color=c_) for s_, c_ in [
            ("x = 0.5:  tan x / x = 1.0926", WHITE), ("x = 0.1:  1.00335", WHITE), ("x = 0.01:  1.0000333", GOLD)]]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        fitw(kv, 7.5).move_to([0, 2.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.1) for l in kv], lag_ratio=0.6), run_time=2.0)
        self.play(flash(K(0, 1), color=GOLD, r_max=0.6), run_time=0.7)
        self.wait(2.0)
        self.swap("Hai đường cùng chạm 1 tại x = 0: sin x / x từ dưới,\ntan x / x từ trên, số 1 nằm kẹp ở giữa", color=T_C)
        self.wait(4.0)
        k2 = kv
        self.play(FadeOut(VGroup(kax, ks, kt, klab, k2)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("sin x / 2  <  x / 2  <  tan x / 2", WHITE),
            ("⇒  cos x  <  sin x / x  <  1", spectral(0.55)),
            ("cos x → 1 khi x → 0", BLUE),
            ("định lý kẹp:  lim sin x / x = 1  (x → 0)", GOLD),
            ("x đo bằng radian;  sin x ≈ x, sai cỡ x³/6", DIM),
            ("kẹp cũng cho x sin(1/x) → 0 và sin x / x → 0 khi x → ∞", W_C),
            ("hệ quả: tan x / x → 1", spectral(0.9))]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: sin(3x) / x tiến về đâu khi x → 0?\nCòn sin(x²) / x thì sao?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
