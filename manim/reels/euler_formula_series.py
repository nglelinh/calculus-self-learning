"""Reel euler-formula-series (chương 8, bài 08_03): chuỗi e^{ix} = Σ (ix)^k/k! là đường gấp khúc trong mặt phẳng phức, điểm cuối → cos x + i sin x.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching euler_formula_series.py EulerFormulaSeries
Mỗi số hạng nhân thêm ix: quay 90° và co giãn theo x. x = 1: gấp khúc cuộn về (cos 1, sin 1). Tách số hạng chẵn (thực, → cos x)
và lẻ (ảo, → sin x). x = 2, π, 2π: gấp khúc vung xa nhưng vẫn cuộn về đường tròn đơn vị. Cho x chạy: điểm cuối quay trên đường tròn.
Dưới: đồ thị cos x và sin x theo x với các điểm Re/Im của tổng riêng. Lời dẫn: vo_scripts_euler_formula_series.py.
"""
import math
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

NMAX = 14
RE_C, IM_C, PT_C, CIRC_C = spectral(0.12), spectral(0.62), GOLD, DIM


def partials(x, N=NMAX):
    s, out = 0j, []
    for k in range(N + 1):
        s += (1j * x) ** k / math.factorial(k)
        out.append(s)
    return out


def terms(x, N=NMAX):
    return [(1j * x) ** k / math.factorial(k) for k in range(N + 1)]


# kiểm tra số liệu
for x in (1.0, 2.0, PI, 4.5, TAU):
    p = partials(x, 40)[-1]
    assert abs(p.real - np.cos(x)) < 1e-9 and abs(p.imag - np.sin(x)) < 1e-9
for x in (1.0, 2.0, PI):
    t = terms(x)
    assert all(abs(t[k].imag) < 1e-12 for k in range(0, NMAX, 2)) and all(abs(t[k].real) < 1e-12 for k in range(1, NMAX, 2))

# cộng góc, xoắn ốc, căn bậc n của 1
A1, B1 = 0.7, 1.1
assert abs(np.exp(1j * A1) * np.exp(1j * B1) - np.exp(1j * (A1 + B1))) < 1e-12
assert abs(np.cos(A1 + B1) - (np.cos(A1) * np.cos(B1) - np.sin(A1) * np.sin(B1))) < 1e-12
DAMP = -0.15
for n in (3, 5, 8):
    assert abs(sum(np.exp(2j * np.pi * k / n) for k in range(n))) < 1e-12
    assert all(abs(np.exp(2j * np.pi * k / n) ** n - 1) < 1e-9 for k in range(n))
assert abs(np.exp(1j * np.pi) + 1) < 1e-15

# ---------- mặt phẳng phức ----------
SC = 0.92
OC = np.array([0.0, 1.35, 0.0])


def C(z):
    return OC + np.array([z.real * SC, z.imag * SC, 0.0])


# ---------- đồ thị dưới ----------
GX0, GXS = -3.5, 7.0 / TAU       # x ∈ [0, 2π]
GY0, GYS = -5.35, 1.05


def G(x, y):
    return np.array([GX0 + x * GXS, GY0 + y * GYS, 0.0])


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def term_label(k, x):
    if k == 0:
        return "1"
    pw = "" if k == 1 else ("²" if k == 2 else "³" if k == 3 else f"^{k}")
    fac = "" if k <= 1 else f"/{k}!"
    return f"(ix){pw}{fac}"


class EulerFormulaSeries(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Công thức Euler bằng chuỗi", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("eˣ = 1 + x + x²/2! + x³/3! + …\nThay x bằng ix thì chuyện gì xảy ra?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")
        self.wait(4.5)

        # mặt phẳng phức
        plane = VGroup(
            Line(C(-4.6), C(4.6), color=DIM, stroke_width=1.6),
            Line(C(-4.6j), C(4.6j), color=DIM, stroke_width=1.6),
        )
        for v in (-4, -3, -2, -1, 1, 2, 3, 4):
            plane.add(Line(C(v) + DOWN * 0.06, C(v) + UP * 0.06, color=DIM, stroke_width=1.3),
                      Line(C(v * 1j) + LEFT * 0.06, C(v * 1j) + RIGHT * 0.06, color=DIM, stroke_width=1.3))
            if abs(v) <= 3 or v == -4:
                plane.add(Text(vn(v, 0), font=FONT, font_size=18, color=DIM).next_to(C(v), DOWN, buff=0.1))
            if v in (-3, -2, -1, 1, 2, 3):
                plane.add(Text(vn(v, 0) + "i", font=FONT, font_size=18, color=DIM).next_to(C(v * 1j), LEFT, buff=0.1))
        plane.add(Text("Re", font=FONT, font_size=22, color=DIM).next_to(C(4.6), RIGHT, buff=0.1),
                  Text("Im", font=FONT, font_size=22, color=DIM).next_to(C(4.6j), UP, buff=0.1))
        unit = Circle(radius=SC, color=CIRC_C, stroke_width=2.2).move_to(OC).set_stroke(opacity=0.8)
        self.play(Create(plane), run_time=1.0)
        self.play(Create(unit), run_time=1.0)
        self.swap("e^(ix) = 1 + ix + (ix)²/2! + (ix)³/3! + …\nMỗi số hạng là một mũi tên trong mặt phẳng phức", color=WHITE)
        self.wait(3.0)

        # ---------- x = 1: thêm từng số hạng ----------
        self.beat("x1")
        xv = ValueTracker(1.0)
        nv = ValueTracker(0)     # số số hạng đã thêm (0..NMAX+1)

        def shown():
            return min(int(np.floor(nv.get_value() + 1e-6)), NMAX + 1)

        def poly():
            n = shown()
            p = partials(xv.get_value())
            pts = [C(0)] + [C(z) for z in p[:n]]
            g = VGroup()
            for i in range(1, len(pts)):
                k = i - 1
                col = RE_C if k % 2 == 0 else IM_C
                if np.linalg.norm(pts[i] - pts[i - 1]) > 1e-3:
                    g.add(Arrow(pts[i - 1], pts[i], buff=0, color=col, stroke_width=4.5, max_tip_length_to_length_ratio=0.25,
                                tip_length=0.16))
            return g

        chain = always_redraw(poly)
        enddot = always_redraw(lambda: glow_dot(C(partials(xv.get_value())[max(shown() - 1, 0)]) if shown() > 0 else C(0),
                                                color=PT_C, radius=0.055, halo=0.22))
        # bảng số hạng bên phải trên
        def term_table():
            n = shown()
            t = terms(xv.get_value())
            rows = VGroup()
            for k in range(min(n, 7)):
                col = RE_C if k % 2 == 0 else IM_C
                z = t[k]
                val = vn(z.real) if k % 2 == 0 else vn(z.imag) + "i"
                rows.add(Text(f"{term_label(k, 1)} = {val}", font=FONT, font_size=21, color=col))
            if n > 7:
                rows.add(Text("…", font=FONT, font_size=21, color=DIM))
            if len(rows) == 0:
                return VGroup()
            rows.arrange(DOWN, buff=0.1, aligned_edge=LEFT)
            return rows.move_to([3.0, 4.75, 0], aligned_edge=RIGHT + UP)

        table = always_redraw(term_table)
        self.add(chain, enddot, table)
        self.play(nv.animate.set_value(1), run_time=0.8)
        self.swap("Bắt đầu từ 1. Nhân với i là quay 90°\nngược chiều kim đồng hồ", color=WHITE)
        self.wait(2.0)
        for n in range(2, 8):
            self.play(nv.animate.set_value(n), run_time=1.3)
            self.wait(0.8)
        self.swap("Mỗi lần nhân ix: quay 90° và nhân độ dài với x.\nChia cho k! nên các mũi tên nhỏ dần", color=WHITE)
        self.play(nv.animate.set_value(NMAX + 1), run_time=3.0)
        self.wait(1.5)

        # đích
        tgt = glow_dot(C(np.cos(1) + 1j * np.sin(1)), color=WHITE, radius=0.04, halo=0.16)
        tgt_lab = Text("cos 1 + i sin 1", font=FONT, font_size=23, color=WHITE).move_to(C(np.cos(1) + 1j * np.sin(1)) + np.array([1.35, -0.45, 0]))
        self.play(FadeIn(tgt), FadeIn(tgt_lab), run_time=0.6)
        self.swap("Đường gấp khúc cuộn lại về một điểm\ntrên đường tròn đơn vị: cos 1 + i sin 1", color=GOLD)
        self.wait(4.0)

        # ---------- tách thực / ảo ----------
        self.beat("split")
        self.play(FadeOut(table), run_time=0.5)
        self.swap("Tách phần thực và phần ảo:\ni² = −1, i³ = −i, i⁴ = 1, …", color=WHITE)
        real_lines = VGroup(*[Text(s, font=FONT, font_size=25, color=c) for s, c in [
            ("phần thực:  1 − x²/2! + x⁴/4! − …  →  cos x", RE_C),
            ("phần ảo:    x − x³/3! + x⁵/5! − …  →  sin x", IM_C),
        ]]).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        for m in real_lines:
            fitw(m, 8.2)
        real_lines.move_to([0, 4.7, 0])
        self.play(LaggedStart(*[FadeIn(m, shift=RIGHT * 0.2) for m in real_lines], lag_ratio=0.6), run_time=2.0)
        # hình chiếu của điểm cuối
        e = C(np.cos(1) + 1j * np.sin(1))
        pr = DashedLine(e, np.array([e[0], OC[1], 0]), dash_length=0.08, color=RE_C, stroke_width=2.5)
        pi_ = DashedLine(e, np.array([OC[0], e[1], 0]), dash_length=0.08, color=IM_C, stroke_width=2.5)
        lr = Text("cos 1", font=FONT, font_size=22, color=RE_C).next_to(np.array([e[0], OC[1], 0]), DOWN, buff=0.3)
        li = Text("sin 1", font=FONT, font_size=22, color=IM_C).next_to(np.array([OC[0], e[1], 0]), LEFT, buff=0.3)
        self.play(Create(pr), Create(pi_), FadeIn(lr), FadeIn(li), run_time=1.2)
        self.swap("Vậy e^(ix) = cos x + i sin x:\ncông thức Euler", color=GOLD)
        self.wait(5.0)
        self.play(FadeOut(VGroup(pr, pi_, lr, li, real_lines, tgt, tgt_lab)), run_time=0.6)

        # ---------- đồ thị dưới ----------
        self.beat("graphs")
        gaxes = VGroup(Line(G(-0.1, 0), G(TAU + 0.15, 0), color=DIM, stroke_width=1.5),
                       Line(G(0, -1.35), G(0, 1.35), color=DIM, stroke_width=1.5))
        for x, lab in ((PI / 2, "π/2"), (PI, "π"), (3 * PI / 2, "3π/2"), (TAU, "2π")):
            gaxes.add(Line(G(x, 0) + DOWN * 0.06, G(x, 0) + UP * 0.06, color=DIM, stroke_width=1.2),
                      Text(lab, font=FONT, font_size=18, color=DIM).next_to(G(x, 0), DOWN, buff=0.1))
        for y in (-1, 1):
            gaxes.add(Text(vn(y, 0), font=FONT, font_size=18, color=DIM).next_to(G(0, y), LEFT, buff=0.1))
        cosc = VMobject().set_points_smoothly([G(x, np.cos(x)) for x in np.linspace(0, TAU, 160)]).set_stroke(RE_C, 3.2)
        sinc = VMobject().set_points_smoothly([G(x, np.sin(x)) for x in np.linspace(0, TAU, 160)]).set_stroke(IM_C, 3.2)
        gl = VGroup(Text("cos x", font=FONT, font_size=22, color=RE_C).move_to(G(0.55, -1.25)),
                    Text("sin x", font=FONT, font_size=22, color=IM_C).move_to(G(1.25, 1.2)))
        self.play(Create(gaxes), run_time=0.8)
        self.play(Create(cosc), Create(sinc), FadeIn(gl), run_time=2.0)
        dot_re = always_redraw(lambda: Dot(G(xv.get_value(), partials(xv.get_value())[max(shown() - 1, 0)].real), radius=0.07, color=RE_C))
        dot_im = always_redraw(lambda: Dot(G(xv.get_value(), partials(xv.get_value())[max(shown() - 1, 0)].imag), radius=0.07, color=IM_C))
        def xw(x):
            # sau khi quay quá 2π, vị trí trên đồ thị dưới lặp lại theo chu kỳ 2π
            return x - TAU if x > TAU + 1e-6 else x

        vline = always_redraw(lambda: DashedLine(G(xw(xv.get_value()), -1.35), G(xw(xv.get_value()), 1.35), dash_length=0.06, color=PT_C, stroke_width=1.6))
        xlab = always_redraw(lambda: Text("x = " + vn(xv.get_value()), font=FONT, font_size=24, color=PT_C).move_to([-2.9, 4.2, 0]))
        xlab.set_opacity(0)
        self.add(vline, dot_re, dot_im, xlab)
        self.play(xlab.animate.set_opacity(1), run_time=0.4)
        self.swap("Dưới: đồ thị cos x và sin x.\nHai chấm là phần thực và phần ảo của tổng riêng", color=WHITE)
        self.wait(4.0)

        # ---------- x = 2 ----------
        self.beat("x2")
        self.swap("Tăng x lên 2: các mũi tên dài hơn,\ngấp khúc vung ra xa hơn trước khi cuộn lại", color=WHITE)
        self.play(xv.animate.set_value(2.0), run_time=5.0, rate_func=smooth)
        self.wait(4.0)

        # ---------- x = π ----------
        self.beat("xpi")
        self.swap("x = π: gấp khúc vung rất xa,\nnhưng điểm cuối vẫn về −1 = e^(iπ)", color=GOLD)
        self.play(xv.animate.set_value(PI), run_time=5.0, rate_func=smooth)
        self.play(flash(C(-1), color=GOLD), run_time=0.9)
        self.wait(4.0)

        # ---------- quét x, điểm cuối quay ----------
        self.beat("rotate")
        self.swap("Cho x chạy liên tục: điểm cuối của gấp khúc\nquay đều trên đường tròn đơn vị", color=WHITE)
        self.play(FadeOut(chain), run_time=0.8)
        chain.clear_updaters()
        enddot.clear_updaters()
        self.remove(enddot)
        pt = glow_dot(color=PT_C, radius=0.06, halo=0.24).add_updater(lambda m: m.move_to(C(np.cos(xv.get_value()) + 1j * np.sin(xv.get_value()))))
        # Không dùng TracedPath (mất lịch sử khi render theo chunk). Cung tròn từ góc bắt đầu tới x hiện tại.
        rot_a0 = ValueTracker(PI)

        def trace_curve():
            a0, a1 = rot_a0.get_value(), xv.get_value()
            if a1 - a0 < 1e-3:
                return VGroup()
            ts = np.linspace(a0, a1, max(int((a1 - a0) * 40), 3))
            return VMobject().set_points_smoothly([C(np.cos(u) + 1j * np.sin(u)) for u in ts]).set_stroke(PT_C, 3.5)

        trace = always_redraw(trace_curve)
        exact = ValueTracker(0)

        def dot_upd(d, comp):
            def upd(m):
                x = xw(xv.get_value())
                part = partials(x)[NMAX]
                pv = part.real if comp == "re" else part.imag
                ev = np.cos(x) if comp == "re" else np.sin(x)
                m.move_to(G(x, (1 - exact.get_value()) * pv + exact.get_value() * ev))
            d.clear_updaters()
            d.add_updater(upd)
        dot_upd(dot_re, "re")
        dot_upd(dot_im, "im")
        self.add(trace, pt)
        self.play(exact.animate.set_value(1), run_time=0.01)
        self.swap("Bỏ đường gấp khúc, chỉ giữ điểm cos x + i sin x.\nKhi x chạy tiếp, điểm quay đều trên đường tròn", color=WHITE)
        self.play(xv.animate.set_value(PI + TAU), run_time=16.0, rate_func=linear)
        self.wait(1.5)

        # ---------- nhân = cộng góc ----------
        self.beat("angles")
        for m in (dot_re, dot_im, vline, xlab):
            m.clear_updaters()
        pt.clear_updaters()
        self.play(*[FadeOut(m) for m in (pt, dot_re, dot_im, vline, xlab, trace, plane, unit, gaxes, cosc, sinc, gl)], run_time=0.8)
        R2, O2 = 2.0, np.array([0.0, 1.0, 0.0])

        def Cn(z):
            return O2 + R2 * np.array([z.real, z.imag, 0.0])

        pl2 = VGroup(Line(Cn(-1.4), Cn(1.4), color=DIM, stroke_width=1.4), Line(Cn(-1.4j), Cn(1.4j), color=DIM, stroke_width=1.4),
                     Circle(radius=R2, color=CIRC_C, stroke_width=1.6).move_to(O2))
        self.swap("Vì sao công thức này quý? Nhân hai số\ne^(ia) · e^(ib) = e^(i(a + b)): góc cộng lại", color=PT_C)
        self.play(FadeIn(pl2), run_time=0.6)
        ta, tb = ValueTracker(A1), ValueTracker(B1)

        def ang_parts():
            a, b = ta.get_value(), tb.get_value()
            g = VGroup()
            for z, col, lab, off in ((np.exp(1j * a), RE_C, "e^(ia)", 0.35), (np.exp(1j * b), IM_C, "e^(ib)", 0.35),
                                     (np.exp(1j * (a + b)), PT_C, "e^(i(a+b))", 0.55)):
                g.add(Arrow(Cn(0), Cn(z), buff=0, color=col, stroke_width=5, max_tip_length_to_length_ratio=0.12),
                      Text(lab, font=FONT, font_size=22, color=col).move_to(Cn(z * (1 + off / R2 * 1.4))))
            g.add(Arc(radius=0.55, start_angle=0, angle=a, arc_center=O2, color=RE_C, stroke_width=3),
                  Arc(radius=0.8, start_angle=a, angle=b, arc_center=O2, color=IM_C, stroke_width=3))
            g.add(Text(f"a = {vn(a)},  b = {vn(b)},  a + b = {vn(a + b)}", font=FONT, font_size=25, color=WHITE).move_to([0, -1.75, 0]))
            return g
        ap = always_redraw(ang_parts)
        self.add(ap)
        self.wait(2.5)
        self.play(ta.animate.set_value(1.6), tb.animate.set_value(0.6), run_time=3.0)
        self.play(ta.animate.set_value(A1), tb.animate.set_value(B1), run_time=2.0)
        ap.clear_updaters()
        trig = VGroup(*[Text(t_, font=FONT, font_size=25, color=c_) for t_, c_ in [
            ("(cos a + i sin a)(cos b + i sin b) = cos(a+b) + i sin(a+b)", WHITE),
            ("phần thực:  cos(a+b) = cos a cos b − sin a sin b", RE_C),
            ("phần ảo:  sin(a+b) = sin a cos b + cos a sin b", IM_C)]]).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        fitw(trig, 8.3).move_to([0, -3.4, 0])
        self.swap("Khai triển tích, so phần thực và phần ảo:\nra luôn công thức cộng lượng giác", color=GOLD)
        for l_ in trig:
            self.play(FadeIn(l_, shift=UP * 0.12), run_time=0.6)
            self.wait(2.2)
        self.wait(2.0)
        self.play(FadeOut(ap), FadeOut(trig), run_time=0.6)

        # ---------- xoắn ốc: e^((a + i)t) ----------
        self.beat("spiral")
        self.swap("Thêm phần thực: e^((−0,15 + i)t) = e^(−0,15t)·e^(it).\nVừa quay vừa co: xoắn ốc vào gốc", color=RE_C)
        tt = ValueTracker(0.0)
        sp = always_redraw(lambda: VMobject().set_points_smoothly(
            [Cn(np.exp((DAMP + 1j) * u)) for u in np.linspace(0, max(tt.get_value(), 0.02), 240)]).set_stroke(RE_C, 3))
        sdot = always_redraw(lambda: glow_dot(Cn(np.exp((DAMP + 1j) * tt.get_value())), color=PT_C, radius=0.06, halo=0.24))
        DX0, DXS, DY0, DYS = -3.5, 7.0 / (4 * PI), -3.6, 1.0
        dax = VGroup(Line([DX0, DY0, 0], [DX0 + 7.1, DY0, 0], color=DIM, stroke_width=1.2),
                     Text("phần thực theo t: dao động tắt dần", font=FONT, font_size=22, color=DIM).move_to([0, DY0 + 1.35, 0]))
        dcv = always_redraw(lambda: VMobject().set_points_smoothly(
            [np.array([DX0 + u * DXS, DY0 + DYS * np.exp(DAMP * u) * np.cos(u), 0]) for u in np.linspace(0, max(tt.get_value(), 0.02), 240)])
            .set_stroke(RE_C, 3))
        env = VGroup(*[ParametricFunction(lambda u, sg=sg: np.array([DX0 + u * DXS, DY0 + sg * DYS * np.exp(DAMP * u), 0]), t_range=[0, 4 * PI],
                                          color=DIM, stroke_width=1.4).set_stroke(opacity=0.6) for sg in (1, -1)])
        self.play(FadeIn(dax), FadeIn(env), run_time=0.6)
        self.add(sp, sdot, dcv)
        self.play(tt.animate.set_value(4 * PI), run_time=9.0, rate_func=linear)
        for m in (sp, sdot, dcv):
            m.clear_updaters()
        self.swap("Phần thực là e^(−0,15t)·cos t: lò xo có ma sát,\nmạch điện RLC. Euler biến dao động thành quay", color=RE_C)
        self.wait(5.5)
        grow = ParametricFunction(lambda u: Cn(np.exp((0.08 + 1j) * u)), t_range=[0, TAU], color=spectral(0.95), stroke_width=3)
        self.swap("Phần thực dương, e^((0,08 + i)t): xoắn ốc ra,\ndao động lớn dần, hệ mất ổn định", color=spectral(0.95))
        self.play(Create(grow), run_time=3.0)
        self.wait(2.5)
        self.play(FadeOut(VGroup(sp, sdot, dcv, dax, env, grow)), run_time=0.6)

        # ---------- căn bậc n của 1 ----------
        self.beat("roots")
        self.swap("Giải zⁿ = 1: các nghiệm là e^(2πik/n),\nchia đều đường tròn", color=PT_C)

        def roots_mob(n):
            pts = [Cn(np.exp(2j * PI * k / n)) for k in range(n)]
            return VGroup(Polygon(*pts, stroke_color=PT_C, stroke_width=3, fill_color=PT_C, fill_opacity=0.12),
                          *[glow_dot(p, color=PT_C, radius=0.06, halo=0.22) for p in pts],
                          Text(f"n = {n}:  {n} nghiệm, tổng = 0", font=FONT, font_size=26, color=PT_C).move_to([0, -1.75, 0]))
        rm = roots_mob(3)
        self.play(FadeIn(rm), run_time=0.8)
        self.wait(2.5)
        for n in (5, 8):
            self.play(Transform(rm, roots_mob(n)), run_time=1.2)
            self.wait(2.5)
        self.swap("Mỗi nghiệm quay góc 2π/n; nhân với nó n lần\nlà quay đủ một vòng, về lại 1", color=GOLD)
        self.wait(4.0)
        eip = Text("x = π:  e^(iπ) + 1 = 0", font=FONT, font_size=34, color=GOLD).move_to([0, -3.2, 0])
        self.swap("Và trường hợp đẹp nhất, nửa vòng quay:", color=GOLD)
        self.play(Transform(rm, roots_mob(2)), FadeIn(eip, shift=UP * 0.15), run_time=1.0)
        self.wait(4.0)
        self.play(FadeOut(VGroup(rm, eip, pl2)), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("e^(ix) = 1 + ix + (ix)²/2! + (ix)³/3! + …", WHITE),
            ("nhân ix: quay 90°, nhân độ dài với x", GOLD),
            ("số hạng chẵn (thực) → cos x", RE_C),
            ("số hạng lẻ (ảo) → sin x", IM_C),
            ("e^(ix) = cos x + i sin x,  điểm quay trên đường tròn", PT_C),
            ("nhân ⇔ cộng góc;  nghiệm zⁿ = 1: e^(2πik/n)", spectral(0.85)),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: với x = π, tổng riêng chỉ gồm\nphần thực là bao nhiêu sau 1, 3, 5 số hạng?\nCó tiến về −1 không?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
