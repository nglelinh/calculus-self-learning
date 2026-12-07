"""Reel convexity-chord-jensen (chương 3, bài 03_02): dây cung nằm trên đồ thị là lồi; f'' cho biết lồi hay lõm; điểm uốn; Jensen và AM–GM; ngại rủi ro.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching convexity_chord_jensen.py ConvexityChordJensen
Quy ước của khoá: lồi = dây cung nằm trên đồ thị (như x²); lõm = ngược lại (như ln). Lời dẫn: vo_scripts_convexity_chord_jensen.py.
"""
from reelkit import *

MINT, CORAL = spectral(0.3), spectral(1.0)
CUR = GOLD


def h(x):
    return x ** 3 - 3 * x ** 2 + 2


def dh(x):
    return 3 * x ** 2 - 6 * x


assert h(1) == 0 and dh(1) == -3 and abs(h(2.5) - (-3 * 2.5 + 3) - (2.5 - 1) ** 3) < 1e-12
assert abs((np.log(2) + np.log(8)) / 2 - np.log(4)) < 1e-12 and np.log(5) > np.log(4)
assert abs(np.exp((np.log(50) + np.log(150)) / 2) - 86.60254) < 1e-4 and abs(100 - 86.60254 - 13.39746) < 1e-9
assert all(((b - a) / 2) ** 2 >= 0 for a, b in [(-1.5, 0.5), (-1.5, 1.8)])


class ConvexityChordJensen(Reel):
    TITLE = "Lồi, lõm và điểm uốn"
    HOOK = "Nối hai điểm bất kỳ trên đồ thị bằng một dây cung.\nDây nằm trên hay nằm dưới đồ thị?"

    def chord(self, P, fn, ta, tb, col_up=MINT, col_dn=CORAL, n=60, show_mid=False):
        """Dây cung giữa hai điểm có hoành độ ta, tb (ValueTracker) + vùng tô giữa dây và đồ thị."""
        def make():
            a, b = ta.get_value(), tb.get_value()
            xs_ = np.linspace(a, b, n)
            ys_ = fn(xs_)
            line_y = fn(a) + (fn(b) - fn(a)) * (xs_ - a) / (b - a)
            up = float(np.mean(line_y - ys_)) >= 0
            col = col_up if up else col_dn
            top = [P.P(x_, y_) for x_, y_ in zip(xs_, line_y)]
            bot = [P.P(x_, y_) for x_, y_ in zip(xs_[::-1], ys_[::-1])]
            poly = VMobject().set_points_as_corners(top + bot + [top[0]]).set_stroke(width=0).set_fill(col, opacity=0.30)
            ln = Line(P.P(a, fn(a)), P.P(b, fn(b)), color=col, stroke_width=4.2)
            g = VGroup(poly, ln, glow_dot(P.P(a, fn(a)), color=WHITE, radius=0.07, halo=0.22), glow_dot(P.P(b, fn(b)), color=WHITE, radius=0.07, halo=0.22))
            return g
        return always_redraw(make)

    def construct(self):
        self.begin()
        self.beat("hook")
        # ---------- dây cung trên x² và ln ----------
        P1 = Plot(-2.2, 2.2, -0.4, 4.8, 0, 1.9, 7.4, 5.0)
        ax1 = P1.axes([-2, -1, 1, 2], [1, 2, 3, 4], xlab="x", ylab="y", zero=False)
        sq = lambda x: x ** 2
        c1 = P1.curve(sq, -2.2, 2.2, CUR, width=3.6)
        lb1 = Text("y = x²", font=FONT, font_size=28, color=CUR).move_to(P1.P(1.6, 4.3) + RIGHT * 0.2)
        self.play(FadeIn(ax1), Create(c1), FadeIn(lb1), run_time=2.0)
        ta, tb = ValueTracker(-1.5), ValueTracker(0.4)
        ch1 = self.chord(P1, sq, ta, tb)
        ro1 = always_redraw(lambda: Text(f"ở trung điểm:  dây cung {(sq(ta.get_value()) + sq(tb.get_value())) / 2:.2f}  ≥  đồ thị {sq((ta.get_value() + tb.get_value()) / 2):.2f}",
                                         font=FONT, font_size=26, color=MINT).move_to([0, -1.55, 0]))
        self.add(ch1, ro1)
        self.wait(1.2)
        self.swap("Với y = x², dây cung luôn nằm TRÊN đồ thị,\nkéo hai đầu đi đâu cũng vậy. Đó là hàm lồi", color=MINT)
        self.play(tb.animate.set_value(1.9), run_time=3.0)
        self.play(ta.animate.set_value(-0.6), run_time=2.5)
        self.play(ta.animate.set_value(-2.0), tb.animate.set_value(1.0), run_time=3.0)
        self.wait(1.5)
        for m in (ch1, ro1):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ch1, ro1, ax1, c1, lb1)), run_time=0.7)

        P2 = Plot(0.0, 10.0, -1.6, 2.8, 0, 1.9, 7.4, 4.6)
        ax2 = P2.axes([2, 4, 6, 8, 10], [-1, 1, 2], xlab="x", ylab="y", zero=False)
        lg = lambda x: np.log(x)
        c2 = P2.curve(lg, 0.2, 10.0, CUR, width=3.6)
        lb2 = Text("y = ln x", font=FONT, font_size=28, color=CUR).move_to(P2.P(8.5, 1.2))
        self.swap("Với y = ln x thì ngược lại: dây cung nằm DƯỚI\nđồ thị. Đó là hàm lõm, tức −f là hàm lồi", color=CORAL)
        self.play(FadeIn(ax2), Create(c2), FadeIn(lb2), run_time=2.0)
        ta2, tb2 = ValueTracker(1.0), ValueTracker(4.0)
        ch2 = self.chord(P2, lg, ta2, tb2)
        ro2 = always_redraw(lambda: Text(f"ở trung điểm:  dây cung {(lg(ta2.get_value()) + lg(tb2.get_value())) / 2:.2f}  ≤  đồ thị {lg((ta2.get_value() + tb2.get_value()) / 2):.2f}",
                                         font=FONT, font_size=26, color=CORAL).move_to([0, -1.3, 0]))
        self.add(ch2, ro2)
        self.play(tb2.animate.set_value(9.0), run_time=3.5)
        self.play(ta2.animate.set_value(2.5), run_time=3.0)
        self.wait(2.0)
        for m in (ch2, ro2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ch2, ro2, ax2, c2, lb2)), run_time=0.7)

        # ---------- độ dốc tăng nghĩa là lồi ----------
        self.beat("slope")
        self.swap("Cách khác: đi dọc đồ thị lồi thì tiếp tuyến luôn quay\nngược chiều kim đồng hồ, độ dốc f′ chỉ tăng", color=GOLD)
        A = Plot(-2.2, 2.2, -0.4, 4.8, 0, 2.5, 7.4, 4.4)
        B = Plot(-2.2, 2.2, -5, 5, 0, -2.6, 7.4, 3.0)
        axs = VGroup(A.axes([-2, -1, 1, 2], [2, 4], xlab="x", ylab="f", zero=False), B.axes([-2, -1, 1, 2], [-4, 4], xlab="x", ylab="f′", zero=False))
        cA = A.curve(sq, -2.2, 2.2, CUR, width=3.4)
        cB = B.curve(lambda x: 2 * x, -2.2, 2.2, WHITE, width=2.6, halo=False)
        self.play(FadeIn(axs), Create(cA), Create(cB), run_time=2.0)
        xt = ValueTracker(-1.9)

        def tangent():
            u = xt.get_value(); d = 2 * u
            v = A.P(u + 0.01, sq(u) + 0.01 * d) - A.P(u, sq(u)); v = v / np.linalg.norm(v)
            return VGroup(Line(A.P(u, sq(u)) - 1.7 * v, A.P(u, sq(u)) + 1.7 * v, color=MINT, stroke_width=5),
                          glow_dot(A.P(u, sq(u)), color=WHITE, radius=0.07, halo=0.22))
        tg = always_redraw(tangent)
        bd = always_redraw(lambda: glow_dot(B.P(xt.get_value(), 2 * xt.get_value()), color=MINT, radius=0.07, halo=0.24))
        vl = always_redraw(lambda: DashedLine(B.P(xt.get_value(), 0), B.P(xt.get_value(), 2 * xt.get_value()), dash_length=0.07, color=MINT, stroke_width=2))
        rd = always_redraw(lambda: Text(f"x = {xt.get_value():+.2f}     độ dốc f′ = {2 * xt.get_value():+.2f}".replace("-", "−"), font=FONT, font_size=27, color=MINT).move_to([0, -5.35, 0]))
        self.add(tg, bd, vl, rd)
        self.play(xt.animate.set_value(1.9), run_time=8.0, rate_func=linear)
        self.wait(1.0)
        self.swap("f′ = 2x là đường thẳng đi lên, nên f″ = 2 > 0.\nQuy tắc: f″ ≥ 0 thì lồi, f″ ≤ 0 thì lõm", color=GOLD)
        self.wait(4.0)
        for m in (tg, bd, vl, rd):
            m.clear_updaters()
        self.play(FadeOut(VGroup(tg, bd, vl, rd, axs, cA, cB)), run_time=0.7)

        # ---------- điểm uốn: x³ − 3x² + 2 ----------
        self.beat("inflect")
        self.swap("Hàm bậc ba f(x) = x³ − 3x² + 2 có f″ = 6x − 6.\nCong xuống ở bên trái, cong lên ở bên phải", color=GOLD)
        A = Plot(-1.3, 3.3, -6.2, 6.2, 0, 2.4, 7.4, 4.6)
        B = Plot(-1.3, 3.3, -14, 14, 0, -3.0, 7.4, 3.2)
        axs = VGroup(A.axes([-1, 1, 2, 3], [-4, 4], xlab="x", ylab="f", zero=False), B.axes([-1, 1, 2, 3], [-10, 10], xlab="x", ylab="f″", zero=False))
        cL = A.curve(h, -1.3, 1.0, CORAL, width=3.8); cR = A.curve(h, 1.0, 3.3, MINT, width=3.8)
        d2 = lambda x: 6 * x - 6
        cB1 = B.curve(d2, -1.3, 1.0, CORAL, width=3.0, halo=False); cB2 = B.curve(d2, 1.0, 3.3, MINT, width=3.0, halo=False)
        self.play(FadeIn(axs), Create(cL), Create(cR), run_time=2.0)
        self.play(Create(cB1), Create(cB2), run_time=1.5)
        sg = VGroup(Text("f″ < 0: lõm", font=FONT, font_size=24, color=CORAL).move_to(B.P(0.55, -11.5)),
                    Text("f″ > 0: lồi", font=FONT, font_size=24, color=MINT).move_to(B.P(0.9, 10.5)))
        self.play(FadeIn(sg), run_time=1.0)
        xi = ValueTracker(-1.2)

        def tan3():
            u = xi.get_value(); d = dh(u)
            v = A.P(u + 0.01, h(u) + 0.01 * d) - A.P(u, h(u)); v = v / np.linalg.norm(v)
            col = CORAL if u < 1 else MINT
            return VGroup(Line(A.P(u, h(u)) - 1.5 * v, A.P(u, h(u)) + 1.5 * v, color=WHITE, stroke_width=3.2),
                          glow_dot(A.P(u, h(u)), color=col, radius=0.08, halo=0.26))
        t3 = always_redraw(tan3)
        b3 = always_redraw(lambda: glow_dot(B.P(xi.get_value(), d2(xi.get_value())), color=(CORAL if xi.get_value() < 1 else MINT), radius=0.07, halo=0.24))
        self.add(t3, b3)
        self.play(xi.animate.set_value(0.97), run_time=5.0, rate_func=linear)
        self.swap("Tại x = 1, f″ đổi dấu: đó là điểm uốn (1, 0).\nTiếp tuyến tại đây xuyên qua đồ thị", color=GOLD)
        self.play(flash(A.P(1, 0), color=GOLD, r_max=0.9), flash(B.P(1, 0), color=GOLD, r_max=0.7), run_time=1.0)
        self.play(xi.animate.set_value(1.03), run_time=1.5)
        self.play(xi.animate.set_value(3.2), run_time=5.0, rate_func=linear)
        self.wait(1.0)
        nt = para("Chênh lệch giữa đồ thị và tiếp tuyến tại 1 là (x − 1)³:\nâm bên trái, dương bên phải", size=26, color=WHITE, y=-5.4, w=8.2)
        self.play(FadeIn(nt), run_time=0.8)
        self.wait(4.0)
        for m in (t3, b3):
            m.clear_updaters()
        self.play(FadeOut(VGroup(t3, b3, axs, cL, cR, cB1, cB2, sg, nt)), run_time=0.7)

        # ---------- f″ = 0 chưa đủ: x⁴ ----------
        self.beat("quartic")
        self.swap("Cẩn thận: f″ = 0 chưa đủ để là điểm uốn.\nVới x⁴, f″ = 12x² bằng 0 tại 0 nhưng không đổi dấu", color=GOLD)
        A = Plot(-1.5, 1.5, -0.4, 5.6, 0, 2.4, 7.4, 4.6)
        B = Plot(-1.5, 1.5, -2, 28, 0, -3.0, 7.4, 3.2)
        axs = VGroup(A.axes([-1, 1], [2, 4], xlab="x", ylab="f", zero=False), B.axes([-1, 1], [10, 20], xlab="x", ylab="f″", zero=False))
        c4 = A.curve(lambda x: x ** 4, -1.5, 1.5, MINT, width=3.6)
        d4 = B.curve(lambda x: 12 * x ** 2, -1.5, 1.5, MINT, width=3.0, halo=False)
        self.play(FadeIn(axs), Create(c4), Create(d4), run_time=2.0)
        z = glow_dot(B.P(0, 0), color=GOLD, radius=0.08, halo=0.28)
        self.play(FadeIn(z), flash(B.P(0, 0), color=GOLD, r_max=0.8), run_time=1.0)
        self.wait(2.0)
        self.swap("f″ chạm 0 rồi lại dương: x⁴ lồi trên cả trục số,\nkhông có điểm uốn nào", color=MINT)
        self.wait(5.0)
        self.play(FadeOut(VGroup(axs, c4, d4, z)), run_time=0.7)

        # ---------- hàm lồi nằm trên mọi tiếp tuyến ----------
        self.beat("tangent")
        self.swap("Hàm lồi khả vi còn nằm TRÊN mọi tiếp tuyến của nó:\nf(y) ≥ f(x) + f′(x)(y − x). Kéo điểm tiếp xúc dọc đồ thị", color=GOLD)
        A = Plot(-2.2, 2.2, -0.6, 4.8, 0, 2.0, 7.4, 4.8)
        axA = A.axes([-2, -1, 1, 2], [1, 2, 3, 4], xlab="x", ylab="f", zero=False)
        cA = A.curve(sq, -2.2, 2.2, CUR, width=3.6)
        self.play(FadeIn(axA), Create(cA), run_time=1.5)
        ut = ValueTracker(-1.8)

        def tline():
            u = ut.get_value(); d = 2 * u
            a_, b_ = max(-2.2, u - 1.3), min(2.2, u + 1.3)
            g = VGroup(Line(A.P(a_, sq(u) + d * (a_ - u)), A.P(b_, sq(u) + d * (b_ - u)), color=MINT, stroke_width=4.4),
                       glow_dot(A.P(u, sq(u)), color=WHITE, radius=0.07, halo=0.22))
            return g
        tl = always_redraw(tline)
        self.add(tl)
        self.play(ut.animate.set_value(1.8), run_time=9.0, rate_func=linear)
        self.play(ut.animate.set_value(0.0), run_time=3.0)
        self.swap("Tại điểm có f′ = 0 tiếp tuyến nằm ngang, và cả đồ thị\nnằm trên nó: điểm đó là cực tiểu TOÀN CỤC", color=GOLD)
        hz2 = DashedLine(A.P(-2.2, 0), A.P(2.2, 0), dash_length=0.1, color=GOLD, stroke_width=2.6)
        self.play(Create(hz2), flash(A.P(0, 0), color=GOLD, r_max=0.8), run_time=1.5)
        self.wait(6.0)
        tl.clear_updaters()
        self.play(FadeOut(VGroup(tl, axA, cA, hz2)), run_time=0.7)

        # ---------- Jensen, AM-GM ----------
        self.beat("jensen")
        self.swap("Với hàm lõm, trung bình của giá trị nhỏ hơn giá trị\ncủa trung bình. Thử với ln tại hai điểm 2 và 8", color=GOLD)
        P2 = Plot(0.0, 10.0, -1.6, 2.8, 0, 2.0, 7.4, 4.6)
        ax2 = P2.axes([2, 4, 6, 8, 10], [-1, 1, 2], xlab="x", ylab="y", zero=False)
        c2 = P2.curve(lg, 0.2, 10.0, CUR, width=3.6)
        self.play(FadeIn(ax2), Create(c2), run_time=1.5)
        lam = ValueTracker(0.0)
        xm = lambda: 2 * lam.get_value() + 8 * (1 - lam.get_value())
        ym = lambda: lam.get_value() * lg(2) + (1 - lam.get_value()) * lg(8)

        def jens():
            g = VGroup(Line(P2.P(2, lg(2)), P2.P(8, lg(8)), color=CORAL, stroke_width=4),
                       glow_dot(P2.P(2, lg(2)), color=WHITE, radius=0.07, halo=0.22), glow_dot(P2.P(8, lg(8)), color=WHITE, radius=0.07, halo=0.22),
                       DashedLine(P2.P(xm(), ym()), P2.P(xm(), lg(xm())), dash_length=0.07, color=GOLD, stroke_width=2.4),
                       glow_dot(P2.P(xm(), ym()), color=CORAL, radius=0.08, halo=0.26), glow_dot(P2.P(xm(), lg(xm())), color=MINT, radius=0.08, halo=0.26))
            return g
        jg = always_redraw(jens)
        jr = always_redraw(lambda: Text(f"λ = {lam.get_value():.2f}   x = {xm():.1f}   λ·ln2 + (1−λ)·ln8 = {ym():.2f}  ≤  ln x = {lg(xm()):.2f}".replace("−1", "−1"),
                                        font=FONT, font_size=24, color=WHITE).move_to([0, -1.55, 0]))
        self.add(jg, jr)
        self.play(lam.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.play(lam.animate.set_value(0.5), run_time=2.0)
        self.play(flash(P2.P(5, lg(5)), color=MINT, r_max=0.8), flash(P2.P(5, lg(4)), color=CORAL, r_max=0.8), run_time=1.0)
        self.swap("Giữa hai điểm: x = 5 cho ln 5 ≈ 1,61, còn trung bình\ncủa ln 2 và ln 8 là ln 4 ≈ 1,39. Vậy ln 5 ≥ ln 4", color=GOLD)
        self.wait(4.0)
        self.swap("Vì ln tăng, ta được 5 ≥ 4:\ntrung bình cộng ≥ trung bình nhân (AM–GM)", color=GOLD)
        am = para("(2 + 8) / 2 = 5   ≥   √(2 · 8) = 4", size=34, color=GOLD, y=-3.4, w=8.2)
        self.play(FadeIn(am), run_time=1.0)
        self.wait(5.0)
        for m in (jg, jr):
            m.clear_updaters()
        self.play(FadeOut(VGroup(jg, jr, ax2, c2, am)), run_time=0.7)

        # ---------- ngại rủi ro ----------
        self.beat("risk")
        self.swap("Ngại rủi ro: có 100 triệu, tung đồng xu được 150 hoặc còn 50.\nKỳ vọng 100 triệu, nhưng độ thoả dụng u = ln w lõm", color=GOLD)
        R = Plot(30, 170, 3.2, 5.4, 0, 1.9, 7.4, 4.6)
        axR = R.axes([50, 100, 150], [], xlab="w (triệu)", ylab="u", zero=True)
        cR_ = R.curve(lg, 30, 170, CUR, width=3.6)
        self.play(FadeIn(axR), Create(cR_), run_time=1.5)
        p50, p150 = glow_dot(R.P(50, lg(50)), color=WHITE, radius=0.07, halo=0.22), glow_dot(R.P(150, lg(150)), color=WHITE, radius=0.07, halo=0.22)
        chR = Line(R.P(50, lg(50)), R.P(150, lg(150)), color=CORAL, stroke_width=4)
        self.play(FadeIn(p50), FadeIn(p150), Create(chR), run_time=1.5)
        eu = (lg(50) + lg(150)) / 2
        cm = glow_dot(R.P(100, eu), color=CORAL, radius=0.08, halo=0.26)
        cs = glow_dot(R.P(100, lg(100)), color=MINT, radius=0.08, halo=0.26)
        v100 = DashedLine(R.P(100, 3.2), R.P(100, lg(100)), dash_length=0.08, color=DIM, stroke_width=2)
        self.play(Create(v100), FadeIn(cm), FadeIn(cs), run_time=1.5)
        lab_u = VGroup(Text("chắc chắn 100: ln 100 ≈ 4,61", font=FONT, font_size=24, color=MINT).move_to(R.P(100, lg(100)) + UP * 0.75 + LEFT * 1.5),
                       Text("chơi: ½ ln 50 + ½ ln 150 ≈ 4,46", font=FONT, font_size=24, color=CORAL).move_to(R.P(100, eu) + DOWN * 0.8 + RIGHT * 1.9))
        self.play(FadeIn(lab_u), run_time=1.0)
        self.wait(3.0)
        self.swap("Mức chắc chắn cho cùng độ thoả dụng với trò chơi là\n√7500 ≈ 86,6 triệu: sẵn sàng trả tới 13,4 triệu phí bảo hiểm", color=GOLD)
        hz_ = DashedLine(R.P(100, eu), R.P(86.6, eu), dash_length=0.08, color=GOLD, stroke_width=2.4)
        ce = glow_dot(R.P(86.6, lg(86.6)), color=GOLD, radius=0.08, halo=0.28)
        vl2 = DashedLine(R.P(86.6, eu), R.P(86.6, 3.2), dash_length=0.08, color=GOLD, stroke_width=2.4)
        self.play(Create(hz_), run_time=1.2)
        self.play(Create(vl2), FadeIn(ce), run_time=1.0)
        br = VGroup(Line(R.P(86.6, 3.05), R.P(100, 3.05), color=GOLD, stroke_width=3.5), Text("13,4", font=FONT, font_size=24, color=GOLD).move_to(R.P(93.3, 3.05) + DOWN * 0.32))
        self.play(FadeIn(br), run_time=1.0)
        self.wait(5.0)
        self.play(FadeOut(VGroup(axR, cR_, p50, p150, chR, cm, cs, v100, lab_u, hz_, ce, vl2, br)), run_time=0.7)

        # ---------- học máy: hàm mất mát lồi ----------
        self.beat("ml")
        self.swap("Học máy: hạ gradient từ hai điểm xuất phát khác nhau.\nHàm mất mát lồi (trên) luôn về cùng một đáy", color=GOLD)
        Lc = Plot(-2.4, 2.4, -0.3, 5.0, 0, 2.5, 7.4, 3.4)
        Ln = Plot(-2.4, 2.4, -2.3, 3.6, 0, -1.8, 7.4, 3.4)
        qf = lambda w: 0.25 * w ** 4 - w ** 2 + 0.5 * w
        dq = lambda w: w ** 3 - 2 * w + 0.5
        axL = VGroup(Lc.axes([-2, -1, 1, 2], [2, 4], xlab="w", ylab="L", zero=False), Ln.axes([-2, -1, 1, 2], [-2, 2], xlab="w", ylab="L", zero=False))
        cLc = Lc.curve(sq, -2.4, 2.4, CUR, width=3.4); cLn = Ln.curve(qf, -2.4, 2.4, CUR, width=3.4)
        self.play(FadeIn(axL), Create(cLc), Create(cLn), run_time=2.0)

        def descend(dfun, w0, lr, n):
            w = [w0]
            for _ in range(n):
                w.append(w[-1] - lr * dfun(w[-1]))
            return np.array(w)
        N = 40
        pc = [descend(lambda w: 2 * w, w0, 0.12, N) for w0 in (-2.2, 2.0)]
        pn = [descend(dq, w0, 0.08, N) for w0 in (-0.2, 0.9)]
        assert abs(pc[0][-1]) < 1e-3 and abs(pc[1][-1]) < 1e-3 and pn[0][-1] < -1.2 and pn[1][-1] > 1.0
        sk = ValueTracker(0.0)

        def at(arr):
            k = sk.get_value(); i = int(min(np.floor(k), N - 1)); fr = min(k - i, 1.0)
            return arr[i] * (1 - fr) + arr[i + 1] * fr

        def balls():
            g = VGroup()
            for arr, col in zip(pc, (CORAL, MINT)):
                w_ = at(arr); g.add(glow_dot(Lc.P(w_, sq(w_)), color=col, radius=0.1, halo=0.3))
            for arr, col in zip(pn, (CORAL, MINT)):
                w_ = at(arr); g.add(glow_dot(Ln.P(w_, qf(w_)), color=col, radius=0.1, halo=0.3))
            return g
        bl = always_redraw(balls)
        self.add(bl)
        self.play(sk.animate.set_value(N), run_time=14.0, rate_func=linear)
        self.play(flash(Lc.P(0, 0), color=GOLD, r_max=0.8), run_time=0.9)
        self.swap("Hàm không lồi (dưới) có nhiều đáy: hai điểm xuất phát\nrơi vào hai đáy khác nhau, một đáy tốt hơn đáy kia", color=CORAL)
        self.wait(7.0)
        bl.clear_updaters()
        self.play(FadeOut(VGroup(bl, axL, cLc, cLn)), run_time=0.7)

        # ---------- tóm tắt + câu đố ----------
        self.summary([
            ("lồi: dây cung nằm trên đồ thị;  lõm: nằm dưới", MINT),
            ("f″ ≥ 0 thì lồi;  f″ ≤ 0 thì lõm", WHITE),
            ("điểm uốn: f″ đổi dấu (f″ = 0 chưa đủ, x⁴)", GOLD),
            ("Jensen: f(trung bình) ≤ trung bình của f với f lồi", CORAL),
            ("ln lõm cho AM–GM và mô tả người ngại rủi ro", spectral(0.6))], y=2.4, hold=11.0)
        self.puzzle("Đố bạn: f(x) = e^(−x²) lồi trên những khoảng nào?\nGợi ý: tính f″ rồi xét dấu.", hold=13.0)
