"""Reel monotone-extrema-probe (chương 3, bài 03_01): độ dốc tiếp tuyến cho biết hàm đang tăng hay giảm; cực trị và đầu mút.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching monotone_extrema_probe.py MonotoneExtremaProbe
f(x) = x³ − 3x: f' = 3x² − 3 = 0 tại x = ±1 (cực đại f(−1) = 2, cực tiểu f(1) = −2); x³ có f'(0) = 0 mà không có cực trị;
|x| có cực tiểu tại góc; trên [−2, 3] giá trị lớn nhất 18 ở đầu mút. Lời dẫn: vo_scripts_monotone_extrema_probe.py.
"""
from reelkit import *

MINT, CORAL = spectral(0.3), spectral(1.0)
CUR = GOLD


def f(x):
    return x ** 3 - 3 * x


def df(x):
    return 3 * x ** 2 - 3


xs = np.linspace(-2.2, 2.2, 4001)
assert abs(f(-1) - 2) < 1e-12 and abs(f(1) + 2) < 1e-12 and np.allclose(df(np.array([-1.0, 1.0])), 0)
assert np.all(df(xs[xs < -1]) > 0) and np.all(df(xs[(xs > -1) & (xs < 1)]) < 0) and np.all(df(xs[xs > 1]) > 0)
cand = {-2: f(-2), -1: f(-1), 1: f(1), 3: f(3)}
assert cand == {-2: -2, -1: 2, 1: -2, 3: 18} and max(cand.values()) == 18 and min(cand.values()) == -2
assert abs((20 * 2 - 5 * 4) - 20) < 1e-12 and (20 - 10 * 2) == 0


def slope_col(d):
    return interpolate_color(ManimColor(CORAL), ManimColor(MINT), 0.5 + 0.5 * np.tanh(d / 2.0))


class MonotoneExtremaProbe(Reel):
    TITLE = "Đơn điệu và cực trị"
    HOOK = "Đồ thị này lên rồi xuống rồi lại lên.\nLàm sao biết chỗ nào đang lên?"

    def probe(self, A, fn, dfn, x, B=None, show_tan=True, tan_len=1.5):
        """Điểm chạy + tiếp tuyến tô màu theo dấu độ dốc (+ điểm tương ứng trên đồ thị đạo hàm B)."""
        def pt():
            return glow_dot(A.P(x.get_value(), fn(x.get_value())), color=WHITE, radius=0.06, halo=0.22)

        def tan():
            u = x.get_value(); d = dfn(u)
            v = A.P(u + 0.01, fn(u) + 0.01 * d) - A.P(u, fn(u)); v = v / np.linalg.norm(v)
            return Line(A.P(u, fn(u)) - tan_len / 2 * v, A.P(u, fn(u)) + tan_len / 2 * v, color=slope_col(d), stroke_width=5)
        objs = [always_redraw(pt)]
        if show_tan:
            objs.append(always_redraw(tan))
        if B is not None:
            objs.append(always_redraw(lambda: glow_dot(B.P(x.get_value(), dfn(x.get_value())), color=slope_col(dfn(x.get_value())), radius=0.06, halo=0.22)))
            objs.append(always_redraw(lambda: DashedLine(B.P(x.get_value(), 0), B.P(x.get_value(), dfn(x.get_value())), dash_length=0.07,
                                                         color=slope_col(dfn(x.get_value())), stroke_width=2)))
        return objs

    def construct(self):
        self.begin()
        self.beat("hook")
        A = Plot(-2.2, 2.2, -3.6, 3.6, 0, 2.4, 7.4, 4.6)
        B = Plot(-2.2, 2.2, -4, 12, 0, -3.0, 7.4, 3.2)
        axA = A.axes([-2, -1, 1, 2], [-2, 2], xlab="x", ylab="f")
        axB = B.axes([-2, -1, 1, 2], [0, 4, 8], xlab="x", ylab="f′", zero=False)
        ttl = Text("f(x) = x³ − 3x", font=FONT, font_size=28, color=CUR).move_to([-2.0, 4.35, 0])
        self.play(FadeIn(axA), FadeIn(ttl), run_time=0.8)
        u = ValueTracker(-2.2)
        pen = always_redraw(lambda: A.curve(f, -2.2, max(u.get_value(), -2.19), CUR, n=160))
        dot = always_redraw(lambda: glow_dot(A.P(u.get_value(), f(u.get_value())), color=CUR, radius=0.055, halo=0.2))
        self.add(pen, dot)
        self.play(u.animate.set_value(2.2), run_time=5.0, rate_func=linear)
        pen.clear_updaters(); dot.clear_updaters(); self.remove(dot)
        curveA = A.curve(f, -2.2, 2.2, CUR)
        self.remove(pen); self.add(curveA)
        self.wait(1.0)

        # ---------- độ dốc tiếp tuyến ----------
        self.beat("slope")
        self.swap("Mẹo: nhìn độ dốc của tiếp tuyến. Dốc lên là\nxanh, dốc xuống là hồng; dưới là đồ thị f′", color=MINT)
        self.play(FadeIn(axB), curveA[1].animate.set_stroke(opacity=0.6), run_time=0.8)
        x = ValueTracker(-2.15)
        objs = self.probe(A, f, df, x, B)
        trB = always_redraw(lambda: B.curve(df, -2.2, max(x.get_value(), -2.19), WHITE, width=2.4, n=160, halo=False))
        ro = always_redraw(lambda: Text(f"x = {x.get_value():+.2f}     f′(x) = {df(x.get_value()):+.2f}".replace("-", "−"), font=FONT, font_size=27,
                                        color=slope_col(df(x.get_value()))).move_to([0, -5.5, 0]))
        self.add(trB, *objs, ro)
        self.play(x.animate.set_value(-1.0), run_time=3.0, rate_func=linear)
        self.play(x.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.play(x.animate.set_value(2.15), run_time=3.0, rate_func=linear)
        self.wait(0.5)

        # ---------- tô màu hàm tăng / giảm ----------
        self.beat("sign")
        self.swap("f′ > 0: hàm tăng (xanh). f′ < 0: hàm giảm (hồng).\nĐổi dấu đúng tại chỗ f′ = 0", color=WHITE)
        for m in (trB, *objs, ro):
            m.clear_updaters()
        self.play(FadeOut(VGroup(trB, *objs, ro)), run_time=0.5)
        cB = B.curve(df, -2.2, 2.2, WHITE, width=2.4, halo=False)
        self.add(cB)
        segs = VGroup(A.curve(f, -2.2, -1, MINT, width=5, halo=False), A.curve(f, -1, 1, CORAL, width=5, halo=False),
                      A.curve(f, 1, 2.2, MINT, width=5, halo=False))
        fills = VGroup(
            Polygon(B.P(-2.2, 0), *[B.P(v, df(v)) for v in np.linspace(-2.2, -1, 30)], B.P(-1, 0), stroke_width=0, fill_color=MINT, fill_opacity=0.3),
            Polygon(B.P(-1, 0), *[B.P(v, df(v)) for v in np.linspace(-1, 1, 30)], B.P(1, 0), stroke_width=0, fill_color=CORAL, fill_opacity=0.3),
            Polygon(B.P(1, 0), *[B.P(v, df(v)) for v in np.linspace(1, 2.2, 30)], B.P(2.2, 0), stroke_width=0, fill_color=MINT, fill_opacity=0.3))
        self.play(LaggedStart(*[Create(s) for s in segs], lag_ratio=0.5), FadeIn(fills), run_time=3.0)
        labs = VGroup(Text("tăng", font=FONT, font_size=24, color=MINT).move_to(A.P(-1.85, -2.7)),
                      Text("giảm", font=FONT, font_size=24, color=CORAL).move_to(A.P(0, 2.2)),
                      Text("tăng", font=FONT, font_size=24, color=MINT).move_to(A.P(1.85, 2.9)))
        self.play(FadeIn(labs), run_time=0.8)
        self.wait(3.0)

        # ---------- điểm tới hạn ----------
        self.beat("critical")
        self.swap("Điểm tới hạn: f′(x) = 0, tiếp tuyến nằm ngang.\n3x² − 3 = 0 cho x = −1 và x = 1", color=GOLD)
        cr = VGroup()
        for xv in (-1, 1):
            cr.add(DashedLine(A.P(xv, f(xv)), B.P(xv, 0), dash_length=0.08, color=GOLD, stroke_width=1.8),
                   glow_dot(A.P(xv, f(xv)), color=GOLD, radius=0.07, halo=0.26), glow_dot(B.P(xv, 0), color=GOLD, radius=0.06, halo=0.22))
        self.play(Create(cr), run_time=1.5)
        for xv in (-1, 1):
            self.play(flash(A.P(xv, f(xv)), color=GOLD, r_max=0.7), run_time=0.8)
        bar_y = -5.4
        bar = VGroup(*[Rectangle(width=(B.P(b, 0)[0] - B.P(a, 0)[0]), height=0.42, stroke_width=0, fill_color=c, fill_opacity=0.5)
                       .move_to([(B.P(a, 0)[0] + B.P(b, 0)[0]) / 2, bar_y, 0]) for a, b, c in ((-2.2, -1, MINT), (-1, 1, CORAL), (1, 2.2, MINT))])
        sg = VGroup(*[Text(s_, font=FONT, font_size=28, color=WHITE).move_to([B.P(m_, 0)[0], bar_y, 0]) for s_, m_ in (("+", -1.6), ("−", 0), ("+", 1.6))])
        tk = VGroup(*[Text(s_, font=FONT, font_size=22, color=GOLD).move_to([B.P(m_, 0)[0], bar_y - 0.42, 0]) for s_, m_ in (("−1", -1), ("1", 1))])
        self.play(FadeIn(bar), FadeIn(sg), FadeIn(tk), run_time=1.0)
        self.swap("Bảng dấu của f′: cộng, trừ, cộng.\nTăng, giảm, tăng", color=GOLD)
        self.wait(3.0)

        # ---------- thử dấu hai bên ----------
        self.beat("test")
        self.swap("Thử hai bên x = −1: trước đó f′ > 0, sau đó f′ < 0.\nĐổi từ + sang −: đỉnh, cực đại địa phương", color=MINT)
        self.play(FadeOut(VGroup(labs, fills, cB)), run_time=0.5)
        xp = ValueTracker(-1.5)
        po = self.probe(A, f, df, xp, None, tan_len=1.7)
        self.add(*po)
        self.play(xp.animate.set_value(-0.5), run_time=3.0, rate_func=linear)
        lab_max = Text("cực đại: f(−1) = 2", font=FONT, font_size=26, color=MINT).move_to(A.P(-0.6, 2.75))
        self.play(FadeIn(lab_max), flash(A.P(-1, 2), color=MINT, r_max=0.8), run_time=1.0)
        self.wait(1.0)
        self.swap("Quanh x = 1: f′ đổi từ − sang +.\nĐáy thung lũng, cực tiểu địa phương", color=CORAL)
        self.play(xp.animate.set_value(0.5), run_time=2.0)
        self.play(xp.animate.set_value(1.5), run_time=3.0, rate_func=linear)
        lab_min = Text("cực tiểu: f(1) = −2", font=FONT, font_size=26, color=CORAL).move_to(A.P(1.0, -3.2))
        self.play(FadeIn(lab_min), flash(A.P(1, -2), color=CORAL, r_max=0.8), run_time=1.0)
        self.wait(2.0)
        for m in po:
            m.clear_updaters()
        self.play(FadeOut(VGroup(*po, lab_max, lab_min, bar, sg, tk, cr, segs, curveA, axA, axB, ttl)), run_time=0.8)

        # ---------- vì sao cực trị cần f′ = 0: cát tuyến kẹp ----------
        self.beat("fermat")
        self.swap("Vì sao đỉnh buộc phải có f′ = 0? Kẻ cát tuyến từ đỉnh\nx = −1 sang hai phía rồi thu hẹp khoảng cách h", color=GOLD)
        Z = Plot(-2.3, 0.3, -1.2, 3.0, 0, 2.3, 7.4, 4.6)
        axZ = Z.axes([-2, -1, 0], [1, 2], xlab="x", ylab="f", zero=False)
        cZ = Z.curve(f, -2.3, 0.3, CUR, width=3.6)
        top = glow_dot(Z.P(-1, 2), color=GOLD, radius=0.07, halo=0.26)
        self.play(FadeIn(axZ), Create(cZ), FadeIn(top), run_time=2.0)
        hz = ValueTracker(1.0)

        def secant(sgn):
            h_ = hz.get_value()
            xq = -1 + sgn * h_
            a_, b_ = Z.P(-1, 2), Z.P(xq, f(xq))
            col = MINT if sgn < 0 else CORAL
            far = a_ + (b_ - a_) / np.linalg.norm(b_ - a_) * 2.6 * (1 if sgn > 0 else 1)
            return VGroup(Line(2 * a_ - far if False else a_, far, color=col, stroke_width=4),
                          glow_dot(b_, color=col, radius=0.07, halo=0.24))
        sl, sr = always_redraw(lambda: secant(-1)), always_redraw(lambda: secant(1))
        hz_val = always_redraw(lambda: VGroup(
            Text(f"h = {hz.get_value():.2f}", font=FONT, font_size=28, color=WHITE).move_to([0, -2.1, 0]),
            Text(f"độ dốc bên trái = {3 * hz.get_value() + hz.get_value() ** 2:+.2f}", font=FONT, font_size=26, color=MINT).move_to([-2.0, -2.75, 0]),
            Text(f"bên phải = {-3 * hz.get_value() + hz.get_value() ** 2:+.2f}".replace("-", "−"), font=FONT, font_size=26, color=CORAL).move_to([2.1, -2.75, 0])))
        self.add(sl, sr, hz_val)
        self.play(hz.animate.set_value(0.5), run_time=3.0)
        self.play(hz.animate.set_value(0.08), run_time=5.0)
        self.swap("Bên trái dốc dương, bên phải dốc âm, và cả hai dần\nvề f′(−1). Số vừa ≥ 0 vừa ≤ 0 chỉ có thể bằng 0", color=GOLD)
        self.wait(4.0)
        self.play(flash(Z.P(-1, 2), color=GOLD, r_max=0.8), run_time=0.9)
        self.wait(1.5)
        for m in (sl, sr, hz_val):
            m.clear_updaters()
        self.play(FadeOut(VGroup(sl, sr, hz_val, axZ, cZ, top)), run_time=0.7)

        # ---------- f′ = 0 chưa chắc cực trị: x³ ----------
        self.beat("cubic")
        self.swap("Cẩn thận: f′ = 0 chưa chắc là cực trị.\nVới g(x) = x³, g′(0) = 0 mà đồ thị vẫn tăng", color=GOLD)
        g = lambda v: v ** 3
        dg = lambda v: 3 * v ** 2
        A2 = Plot(-1.5, 1.5, -3.6, 3.6, 0, 2.4, 7.4, 4.6)
        B2 = Plot(-1.5, 1.5, -1, 7, 0, -3.0, 7.4, 3.2)
        ax2 = VGroup(A2.axes([-1, 1], [-2, 2], xlab="x", ylab="g"), B2.axes([-1, 1], [2, 4, 6], xlab="x", ylab="g′", zero=False))
        c2 = A2.curve(g, -1.5, 1.5, CUR); d2 = B2.curve(dg, -1.5, 1.5, WHITE, width=2.4, halo=False)
        self.play(FadeIn(ax2), Create(c2), Create(d2), run_time=1.5)
        x2 = ValueTracker(-1.4)
        po2 = self.probe(A2, g, dg, x2, B2, tan_len=1.6)
        ro2 = always_redraw(lambda: Text(f"x = {x2.get_value():+.2f}     g′(x) = {dg(x2.get_value()):.2f}".replace("-", "−"), font=FONT, font_size=27,
                                         color=slope_col(dg(x2.get_value()))).move_to([0, -5.4, 0]))
        self.add(*po2, ro2)
        self.play(x2.animate.set_value(0.0), run_time=3.5, rate_func=linear)
        self.play(flash(A2.P(0, 0), color=GOLD, r_max=0.7), run_time=0.8)
        self.wait(1.0)
        self.swap("g′ không đổi dấu (luôn ≥ 0) nên g không có cực trị:\ntiếp tuyến ngang nhưng đồ thị cứ đi lên", color=GOLD)
        self.play(x2.animate.set_value(1.4), run_time=3.5, rate_func=linear)
        self.wait(2.5)
        for m in (*po2, ro2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(*po2, ro2, ax2, c2, d2)), run_time=0.7)

        # ---------- góc nhọn: |x| ----------
        self.beat("corner")
        self.swap("Ngược lại, chỗ không có đạo hàm cũng có thể là\ncực trị: |x| nhọn xuống ở x = 0", color=ROSE if False else CORAL)
        A3 = Plot(-2, 2, -0.5, 2.5, 0, 2.4, 7.4, 4.6)
        ax3 = A3.axes([-2, -1, 1, 2], [1, 2], xlab="x", ylab="y")
        c3 = A3.curve(abs, -2, 2, CUR)
        self.play(FadeIn(ax3), Create(c3), run_time=1.5)
        ar_l = seg_arrow(A3.P(-0.15, 0.15) + UL * 0.9, A3.P(-0.15, 0.15), CORAL, 4)
        ar_r = seg_arrow(A3.P(0.15, 0.15) + UR * 0.9, A3.P(0.15, 0.15), MINT, 4)
        slab = VGroup(Text("độ dốc −1", font=FONT, font_size=26, color=CORAL).move_to([-2.2, 0.95, 0]),
                      Text("độ dốc +1", font=FONT, font_size=26, color=MINT).move_to([2.2, 0.95, 0]))
        self.play(Create(ar_l), Create(ar_r), FadeIn(slab), run_time=1.5)
        self.play(flash(A3.P(0, 0), color=GOLD, r_max=0.7), run_time=0.8)
        nt = para("Hai phía có độ dốc khác nhau nên không có tiếp tuyến duy nhất,\nf′(0) không tồn tại. Nhưng dấu đổi từ − sang +: cực tiểu", size=26, color=WHITE, y=-1.3, w=8.2)
        self.play(FadeIn(nt), run_time=0.8)
        self.wait(5.0)
        self.swap("Vậy điểm tới hạn gồm cả hai loại: f′ = 0\nvà f′ không tồn tại", color=GOLD)
        self.wait(3.0)
        self.play(FadeOut(VGroup(ax3, c3, ar_l, ar_r, slab, nt)), run_time=0.7)

        # ---------- cực trị địa phương không phải lớn nhất ----------
        self.beat("global")
        self.swap("Cực đại địa phương chưa chắc là lớn nhất: trên cả\ntrục số, x³ − 3x cứ tăng mãi nên không có giá trị lớn nhất", color=GOLD)
        G = Plot(-3.2, 3.2, -22, 22, 0, 2.3, 7.4, 4.8)
        axG = G.axes([-3, -2, -1, 1, 2, 3], [-20, -10, 10, 20], xlab="x", ylab="f")
        cG = G.curve(f, -3.2, 3.2, CUR, width=3.6)
        self.play(FadeIn(axG), Create(cG), run_time=2.0)
        dg_ = glow_dot(G.P(-1, 2), color=MINT, radius=0.07, halo=0.26)
        lv = DashedLine(G.P(-3.2, 2), G.P(3.2, 2), dash_length=0.1, color=MINT, stroke_width=2.4)
        lt = Text("cực đại địa phương: 2", font=FONT, font_size=25, color=MINT).move_to(G.P(-1.6, 2) + UP * 0.55)
        self.play(FadeIn(dg_), Create(lv), FadeIn(lt), run_time=1.5)
        self.wait(1.5)
        xm = ValueTracker(-1.0)
        mv = always_redraw(lambda: glow_dot(G.P(xm.get_value(), f(xm.get_value())), color=WHITE, radius=0.07, halo=0.24))
        self.add(mv)
        self.play(xm.animate.set_value(3.1), run_time=4.0)
        nb = para("Đồ thị vượt qua mức 2 từ x = 2: f(3) = 18 > 2.\nĐầu kia đi xuống −∞ nên cũng không có giá trị nhỏ nhất", size=26, color=WHITE, y=-2.7, w=8.2)
        self.play(FadeIn(nb), run_time=0.8)
        self.wait(5.0)
        mv.clear_updaters()
        self.play(FadeOut(VGroup(axG, cG, dg_, lv, lt, mv, nb)), run_time=0.7)

        # ---------- đoạn đóng ----------
        self.beat("closed")
        self.swap("Trên một đoạn đóng, ta xét thêm hai đầu mút.\nVí dụ f(x) = x³ − 3x trên [−2, 3]", color=GOLD)
        C = Plot(-2.5, 3.4, -4, 20, 0, 2.2, 7.4, 4.9)
        axC = C.axes([-2, -1, 1, 2, 3], [-2, 2, 10, 18], xlab="x", ylab="f")
        cC = C.curve(f, -2, 3, CUR, width=3.6)
        self.play(FadeIn(axC), Create(cC), run_time=2.0)
        pts = {xv: glow_dot(C.P(xv, f(xv)), color=(WHITE if xv in (-2, 3) else GOLD), radius=0.065, halo=0.24) for xv in (-2, -1, 1, 3)}
        self.play(*[FadeIn(p) for p in pts.values()], run_time=1.0)
        rows = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in [
            ("đầu mút x = −2:   f = −2", WHITE), ("tới hạn x = −1:   f = 2", GOLD),
            ("tới hạn x = 1:   f = −2", GOLD), ("đầu mút x = 3:   f = 18", WHITE)]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        rows.move_to([-1.1, -2.35, 0]).align_to([-3.6, 0, 0], LEFT)
        for r_ in rows:
            self.play(FadeIn(r_, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(1.0)
        hl = Line(C.P(-2.5, 24), C.P(3.4, 24), color=MINT, stroke_width=3)
        self.swap("Quét một đường ngang từ trên xuống: lần đầu chạm\nđồ thị là giá trị lớn nhất, 18 tại đầu mút x = 3", color=MINT)
        self.play(Create(hl), run_time=0.5)
        self.play(hl.animate.shift(DOWN * (C.P(0, 24)[1] - C.P(0, 18)[1])), run_time=3.0)
        self.play(flash(C.P(3, 18), color=MINT, r_max=0.8), run_time=0.8)
        self.wait(1.5)
        hl2 = Line(C.P(-2.5, -6), C.P(3.4, -6), color=CORAL, stroke_width=3)
        self.swap("Quét từ dưới lên: chạm lần đầu ở −2, tại hai điểm\nx = −2 và x = 1. Nhỏ nhất là −2, đạt ở cả hai nơi", color=CORAL)
        self.play(FadeOut(hl), Create(hl2), run_time=0.6)
        self.play(hl2.animate.shift(UP * (C.P(0, -2)[1] - C.P(0, -6)[1])), run_time=3.0)
        self.play(flash(C.P(-2, -2), color=CORAL, r_max=0.7), flash(C.P(1, -2), color=CORAL, r_max=0.7), run_time=0.9)
        self.wait(2.5)
        self.play(FadeOut(VGroup(axC, cC, hl2, rows, *pts.values())), run_time=0.7)

        # ---------- quả bóng ----------
        self.beat("ball")
        self.swap("Ví dụ đời thường: ném bóng lên, độ cao h = 20t − 5t².\nĐạo hàm là vận tốc v = 20 − 10t", color=GOLD)
        H = Plot(0, 4.2, -2, 24, 0.5, 1.8, 6.6, 4.6)
        axH = H.axes([1, 2, 3, 4], [10, 20], xlab="t (s)", ylab="h (m)")
        hf = lambda t: 20 * t - 5 * t * t
        dh = lambda t: 20 - 10 * t
        cH = H.curve(hf, 0, 4.0, CUR)
        track_x = -3.75
        trk = Line([track_x, H.P(0, 0)[1], 0], [track_x, H.P(0, 22)[1], 0], color=DIM, stroke_width=2)
        self.play(FadeIn(axH), Create(cH), Create(trk), run_time=1.5)
        tt = ValueTracker(0.0)
        bdot = always_redraw(lambda: glow_dot(H.P(tt.get_value(), hf(tt.get_value())), color=WHITE, radius=0.06, halo=0.22))
        ball = always_redraw(lambda: glow_dot([track_x, H.P(0, hf(tt.get_value()))[1], 0], color=GOLD, radius=0.12, halo=0.35))
        varr = always_redraw(lambda: seg_arrow([track_x + 0.45, H.P(0, hf(tt.get_value()))[1], 0],
                                               [track_x + 0.45, H.P(0, hf(tt.get_value()))[1] + 0.045 * dh(tt.get_value()) * 2.0 + 1e-3, 0],
                                               slope_col(dh(tt.get_value())), 5))
        vro = always_redraw(lambda: Text(f"t = {tt.get_value():.1f} s   v = {dh(tt.get_value()):+.0f} m/s   h = {hf(tt.get_value()):.1f} m".replace("-", "−"),
                                         font=FONT, font_size=27, color=slope_col(dh(tt.get_value()))).move_to([0, -2.3, 0]))
        self.add(bdot, ball, varr, vro)
        self.play(tt.animate.set_value(2.0), run_time=5.0, rate_func=linear)
        self.play(flash(H.P(2, 20), color=GOLD, r_max=0.9), run_time=0.9)
        self.swap("Tới t = 2 s: v = 0, bóng dừng ở đỉnh h = 20 m.\nv đổi từ + sang −: độ cao cực đại", color=GOLD)
        self.wait(2.5)
        self.play(tt.animate.set_value(4.0), run_time=5.0, rate_func=linear)
        self.wait(1.5)
        for m in (bdot, ball, varr, vro):
            m.clear_updaters()
        self.play(FadeOut(VGroup(axH, cH, trk, bdot, ball, varr, vro)), run_time=0.7)

        # ---------- tóm tắt + câu đố ----------
        self.summary([
            ("f′ > 0 trên một khoảng: f tăng;  f′ < 0: f giảm", MINT),
            ("điểm tới hạn: f′ = 0 hoặc f′ không tồn tại", GOLD),
            ("f′ đổi + → −: cực đại;  − → +: cực tiểu", WHITE),
            ("f′ = 0 mà không đổi dấu (x³): không có cực trị", CORAL),
            ("trên [a, b]: so giá trị ở điểm tới hạn và hai đầu mút", spectral(0.6))], y=0.6, hold=11.0)
        self.puzzle("Đố bạn: f(x) = x⁴ − 2x². Tìm các điểm tới hạn\nvà các khoảng mà f tăng, giảm.", hold=13.0)
