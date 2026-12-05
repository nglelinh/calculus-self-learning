"""Reel arc-length-polyline (chương 6, bài 06_02): độ dài cung = giới hạn độ dài đường gấp khúc.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching arc_length_polyline.py ArcLengthPolyline
Trên: bánh xe bán kính 1 lăn trên đường, một điểm trên vành vẽ đường cycloid; x = t − sin t, y = 1 − cos t, một vòm dài 8.
Giữa: đường gấp khúc nội tiếp y = sin x trên [0, π], n = 4, 16, 64 đoạn; độ dài 3.790 → 3.818 → 3.820 ≈ ∫√(1+cos²x) dx.
Dưới: phóng to một đoạn thành tam giác vuông: Δs = √(Δx² + Δy²) ≈ √(1 + f′²) Δx.
Câu đố: bậc thang trên đường chéo dài 2, không hội tụ về √2: gấp khúc phải "nằm ép theo" đường cong. Lời dẫn: vo_scripts_arc_length_polyline.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

SINE_C, POLY_C, CYC_C, WHEEL_C = spectral(0.62), GOLD, spectral(0.98), DIM
STAIR_C = spectral(0.15)


def poly_len(f, a, b, n):
    xs = np.linspace(a, b, n + 1)
    return float(np.sum(np.hypot(np.diff(xs), np.diff(f(xs)))))


SIN_L = 3.8201977890277   # ∫₀^π √(1+cos²x) dx
assert abs(poly_len(np.sin, 0, np.pi, 4) - 3.790) < 1e-3
assert abs(poly_len(np.sin, 0, np.pi, 64) - SIN_L) < 2e-4
assert poly_len(np.sin, 0, np.pi, 4) < poly_len(np.sin, 0, np.pi, 16) < poly_len(np.sin, 0, np.pi, 64) < SIN_L


def cyc(t):
    return np.array([t - np.sin(t), 1 - np.cos(t)])


def cyc_len(n):
    t = np.linspace(0, 2 * np.pi, n + 1)
    pts = np.stack([t - np.sin(t), 1 - np.cos(t)], axis=1)
    return float(np.sum(np.hypot(*np.diff(pts, axis=0).T)))


assert abs(cyc_len(4000) - 8) < 1e-5

PAR_L = 1.4789428575445975     # ∫₀¹ √(1 + 4x²) dx = √5/2 + asinh(2)/4
assert abs(PAR_L - (np.sqrt(5) / 2 + np.arcsinh(2) / 4)) < 1e-12
assert poly_len(np.square, 0, 1, 2) < poly_len(np.square, 0, 1, 4) < poly_len(np.square, 0, 1, 16) < PAR_L
assert abs(poly_len(np.square, 0, 1, 2) - 1.4604) < 1e-3


def ngon(n):
    return 2 * n * np.sin(np.pi / n)          # chu vi đa giác đều nội tiếp đường tròn bán kính 1


assert abs(ngon(6) - 6) < 1e-12 and abs(ngon(96) - 6.2821) < 1e-4
_ts = np.linspace(0, 2 * np.pi, 20001)
assert np.allclose(np.hypot(1 - np.cos(_ts), np.sin(_ts)), 2 * np.sin(_ts / 2), atol=1e-12)   # tốc độ cycloid
assert abs(np.trapezoid(2 * np.sin(_ts / 2), _ts) - 8) < 1e-6
assert abs((4 / 3) ** 5 - 4.214) < 1e-3


def koch(pts, d):
    rot = np.array([[0.5, -np.sqrt(3) / 2, 0], [np.sqrt(3) / 2, 0.5, 0], [0, 0, 1]])
    for _ in range(d):
        new = []
        for a, b in zip(pts[:-1], pts[1:]):
            v = (b - a) / 3
            new += [a, a + v, a + v + rot @ v, a + 2 * v]
        new.append(pts[-1])
        pts = new
    return pts


def fmt(v, k=3):
    return f"{v:.{k}f}".replace(".", ",")


# ---------- bố cục ----------
WX0, WS = -PI * 0.55, 0.55          # cycloid: x ∈ [0, 2π] → x màn hình; đơn vị 0.55
WY0 = 2.75                         # mặt đường (y = 0) của cycloid
SX0, SS = -3.6, 7.2 / PI           # sin: x ∈ [0, π] → x màn hình
SY0 = -1.75                        # trục y = 0 của sin
ZY0 = -6.0                         # đáy vùng phóng to


def W(x, y):
    return np.array([WX0 + x * WS, WY0 + y * WS, 0.0])


def S(x, y):
    return np.array([SX0 + x * SS, SY0 + y * SS, 0.0])


def vn(s):
    return str(s).replace("-", "−").replace(".", ",")


class ArcLengthPolyline(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    # ---------- cấu hình sin ----------
    def sine_panel(self):
        g = VGroup()
        axis = Line(S(-0.05, 0), S(PI + 0.12, 0), color=DIM, stroke_width=1.6)
        for x, lab in ((0, "0"), (PI / 2, "π/2"), (PI, "π")):
            axis_t = Text(lab, font=FONT, font_size=20, color=DIM).next_to(S(x, 0), DOWN, buff=0.12)
            g.add(Line(S(x, 0) + DOWN * 0.07, S(x, 0) + UP * 0.07, color=DIM, stroke_width=1.4), axis_t)
        g.add(axis, Line(S(0, 0), S(0, 1.25), color=DIM, stroke_width=1.6))
        curve = VMobject().set_points_smoothly([S(x, np.sin(x)) for x in np.linspace(0, PI, 120)])
        curve.set_stroke(SINE_C, 4.5)
        g.add(curve)
        g.add(Text("y = sin x", font=FONT, font_size=24, color=SINE_C).move_to(S(2.05, 1.12)))
        return g, curve

    def polyline(self, n, color=POLY_C, width=5):
        xs = np.linspace(0, PI, n + 1)
        m = VMobject().set_points_as_corners([S(x, np.sin(x)) for x in xs])
        m.set_stroke(color, width)
        dots = VGroup(*[Dot(S(x, np.sin(x)), radius=0.045, color=color) for x in xs])
        return VGroup(m, dots)

    def readout(self, n, color=POLY_C):
        L = poly_len(np.sin, 0, np.pi, n)
        a = Text(f"n = {n} đoạn", font=FONT, font_size=26, color=color)
        b = Text(f"độ dài gấp khúc ≈ {fmt(L)}", font=FONT, font_size=26, color=color)
        c = Text(f"độ dài cung ≈ {fmt(SIN_L)}", font=FONT, font_size=24, color=SINE_C)
        return VGroup(a, b, c).arrange(DOWN, buff=0.16).move_to([0, -3.55, 0])

    def construct(self):
        add_bg(self)
        title = Text("Độ dài cung bằng đường gấp khúc", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Thước kẻ chỉ đo được đoạn thẳng.\nĐo độ dài một đường cong thế nào?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")
        self.wait(4.0)

        # ---------- cycloid: bánh xe lăn ----------
        self.beat("cycloid")
        self.swap("Bánh xe bán kính 1 lăn trên đường,\nmột điểm trên vành vẽ nên đường cycloid", color=WHITE)
        # Không dùng TracedPath: khi render theo chunk, đoạn chunk sau mất lịch sử vết.
        # Vẽ phần cycloid từ 0 tới t, có tính cả phép biến đổi (phóng to + dịch xuống) của phần kiểm tra cycloid.
        cyc_scale = ValueTracker(1.0)
        cyc_shift = ValueTracker(0.0)
        cyc_op = ValueTracker(1.0)

        def W2(x, y):
            base = W(x, y)
            k = cyc_scale.get_value()
            return W(PI, 0) + k * (base - W(PI, 0)) + DOWN * cyc_shift.get_value()

        def traced_curve():
            tt = max(t.get_value(), 0.002)
            ts = np.linspace(0, tt, max(int(tt * 30), 3))
            return VMobject().set_points_smoothly([W2(*cyc(u)) for u in ts]).set_stroke(CYC_C, 4.5, opacity=cyc_op.get_value())

        road = always_redraw(lambda: Line(W2(-0.25, 0), W2(2 * PI + 0.3, 0), color=DIM, stroke_width=2, stroke_opacity=cyc_op.get_value()))
        self.play(Create(road), run_time=0.6)
        t = ValueTracker(0.001)

        def wheel():
            tt = t.get_value()
            c = W(tt, 1)
            g = VGroup(Circle(radius=WS, color=WHEEL_C, stroke_width=2.2).move_to(c))
            for k in range(6):
                ang = k * PI / 3 - tt
                g.add(Line(c, c + WS * np.array([np.cos(ang), np.sin(ang), 0]), color=WHEEL_C, stroke_width=1.2).set_opacity(0.5))
            return g

        wheel_m = always_redraw(wheel)
        pnt_m = always_redraw(lambda: glow_dot(W(*cyc(t.get_value())), color=CYC_C, radius=0.055, halo=0.22))
        traced = always_redraw(traced_curve)
        self.add(traced, wheel_m, pnt_m)
        self.play(t.animate.set_value(2 * PI), run_time=9.0, rate_func=linear)
        self.wait(0.6)
        self.swap("Một vòm cycloid dài đúng 8 lần bán kính: 8\n(sẽ kiểm tra ở cuối video)", color=CYC_C)
        self.wait(3.0)
        wheel_m.clear_updaters()
        pnt_m.clear_updaters()
        cyc_panel = VGroup(road, traced)
        self.play(FadeOut(wheel_m), FadeOut(pnt_m), run_time=0.6)

        # ---------- sin + gấp khúc ----------
        self.beat("polyline")
        self.play(cyc_op.animate.set_value(0.45), run_time=0.8)
        self.swap("Nối các điểm trên đường cong bằng đoạn thẳng:\nđường gấp khúc nội tiếp", color=WHITE)
        panel, curve = self.sine_panel()
        self.play(Create(panel), run_time=1.2)
        n_cur = 4
        poly = self.polyline(4)
        ro = self.readout(4)
        self.play(Create(poly[0]), FadeIn(poly[1]), run_time=2.5)
        self.play(FadeIn(ro), run_time=0.6)
        self.wait(3.0)

        self.beat("refine")
        self.swap("Chia nhỏ dần: 16 đoạn, rồi 64 đoạn.\nGấp khúc ép sát vào đường cong", color=WHITE)
        for n in (16, 64):
            new_poly = self.polyline(n)
            new_ro = self.readout(n)
            self.play(Transform(poly, new_poly), FadeTransform(ro, new_ro), run_time=2.5)
            ro = new_ro
            self.wait(3.0)
        self.swap("Độ dài tăng dần về 3,820.\nĐó là độ dài cung ∫₀^π √(1 + cos²x) dx", color=GOLD)
        self.wait(4.0)

        # ---------- phóng to một đoạn ----------
        self.beat("zoom")
        self.play(FadeOut(poly), FadeOut(ro), run_time=0.6)
        self.swap("Phóng to một đoạn nhỏ:\ntam giác vuông có cạnh Δx và Δy", color=WHITE)
        xa, xb = 0.20, 0.20 + PI / 4
        ya, yb = np.sin(xa), np.sin(xb)
        # vùng phóng to: dưới, tỉ lệ đều
        ZS = 2.2
        ZC = np.array([0.6, ZY0 + 0.9, 0.0])
        xm, ym = (xa + xb) / 2, (ya + yb) / 2

        def Z(x, y):
            return ZC + np.array([(x - xm) * ZS, (y - ym) * ZS, 0.0])

        # khung phóng to trên đồ thị sin
        box = Rectangle(width=(xb - xa) * SS + 0.1, height=(max(ya, yb) - min(ya, yb)) * SS + 0.25, stroke_color=GOLD,
                        stroke_width=2).move_to(S(xm, ym))
        zcurve = VMobject().set_points_smoothly([Z(x, np.sin(x)) for x in np.linspace(xa - 0.12, xb + 0.12, 60)]).set_stroke(SINE_C, 5)
        A, B, C = Z(xa, ya), Z(xb, ya), Z(xb, yb)
        chord = Line(Z(xa, ya), C, color=POLY_C, stroke_width=6)
        dx = Line(A, B, color=WHITE, stroke_width=3)
        dy = Line(B, C, color=WHITE, stroke_width=3)
        rt_ang = RightAngle(dx, dy, length=0.18, color=DIM)
        lx = Text("Δx", font=FONT, font_size=28, color=WHITE).next_to(dx, DOWN, buff=0.15)
        ly = Text("Δy", font=FONT, font_size=28, color=WHITE).next_to(dy, RIGHT, buff=0.15)
        ls = Text("Δs = √(Δx² + Δy²)", font=FONT, font_size=28, color=POLY_C).move_to((A + C) / 2 + np.array([-1.65, 0.45, 0]))
        self.play(Create(box), run_time=0.6)
        self.play(FadeIn(zcurve), Create(chord), FadeIn(VGroup(dx, dy, rt_ang, lx, ly)), run_time=1.5)
        self.play(FadeIn(ls), run_time=0.6)
        self.wait(3.0)
        self.swap("Δs = √(1 + (Δy/Δx)²) · Δx,\nvà Δy/Δx dần thành f′(x)", color=WHITE)
        f1 = para("L = lim Σ Δs = ∫ √(1 + f′(x)²) dx", size=32, color=GOLD, y=-3.4, w=8.0)
        self.play(FadeIn(f1), run_time=0.8)
        self.wait(5.0)

        # ---------- kiểm tra cycloid ----------
        self.beat("cycloid_len")
        self.play(FadeOut(VGroup(box, zcurve, chord, dx, dy, rt_ang, lx, ly, ls, f1, panel)), run_time=0.7)
        self.play(cyc_scale.animate.set_value(1.3), cyc_shift.animate.set_value(3.6), cyc_op.animate.set_value(1.0), run_time=1.0)
        self.swap("Quay lại cycloid: chia vòm thành các đoạn thẳng", color=CYC_C)
        def WC(tt):
            return W2(*cyc(tt))

        cyc_ro = None
        cpoly = None
        for n in (4, 16, 64):
            ts = np.linspace(0, 2 * PI, n + 1)
            new = VGroup(VMobject().set_points_as_corners([WC(tt) for tt in ts]).set_stroke(POLY_C, 5),
                         VGroup(*[Dot(WC(tt), radius=0.045, color=POLY_C) for tt in ts]))
            L = cyc_len(n)
            new_ro = Text(f"n = {n} đoạn:  độ dài ≈ {fmt(L)}   (vòm dài 8)", font=FONT, font_size=27, color=POLY_C)
            fitw(new_ro, 8.2).move_to([0, -1.6, 0])
            if cpoly is None:
                self.play(Create(new[0]), FadeIn(new[1]), FadeIn(new_ro), run_time=2.0)
                cpoly, cyc_ro = new, new_ro
            else:
                self.play(Transform(cpoly, new), FadeTransform(cyc_ro, new_ro), run_time=2.0)
                cyc_ro = new_ro
            self.wait(2.0)
        self.swap("Một vòm cycloid dài 8 lần bán kính bánh xe:\nL = 8r", color=GOLD)
        self.wait(3.5)

        # ---------- bậc thang ----------
        self.beat("stairs")
        traced.clear_updaters(); road.clear_updaters()
        self.play(FadeOut(cpoly), FadeOut(cyc_ro), FadeOut(cyc_panel), run_time=0.7)
        self.swap("Cẩn thận: không phải đường gấp khúc nào\ncũng cho đúng độ dài", color=WHITE)
        D0 = np.array([-2.2, -2.4, 0.0])
        side = 4.4
        D1 = D0 + np.array([side, side, 0.0])
        sq = VGroup(Line(D0, D0 + RIGHT * side, color=DIM, stroke_width=1.6), Line(D0 + RIGHT * side, D1, color=DIM, stroke_width=1.6))
        diag = Line(D0, D1, color=SINE_C, stroke_width=5)
        dlab = Text("đường chéo = √2 ≈ 1,414", font=FONT, font_size=26, color=SINE_C).move_to(D0 + np.array([side * 0.30, side * 0.80, 0]))
        self.play(Create(sq), Create(diag), FadeIn(dlab), run_time=1.2)
        stair = None
        sro = None
        for n in (2, 4, 8, 32):
            pts = [D0]
            for k in range(n):
                pts.append(pts[-1] + RIGHT * side / n)
                pts.append(pts[-1] + UP * side / n)
            new = VMobject().set_points_as_corners(pts).set_stroke(STAIR_C, 4)
            new_ro = Text(f"bậc thang {n} bậc:  độ dài = 1 + 1 = 2", font=FONT, font_size=27, color=STAIR_C).move_to([0, -3.3, 0])
            if stair is None:
                self.play(Create(new), FadeIn(new_ro), run_time=1.5)
                stair, sro = new, new_ro
            else:
                self.play(Transform(stair, new), FadeTransform(sro, new_ro), run_time=1.2)
                sro = new_ro
            self.wait(1.2)
        self.swap("Bậc thang ngày càng sát đường chéo,\nnhưng độ dài luôn là 2, không về √2", color=STAIR_C)
        self.wait(4.0)
        self.swap("Vì các bậc đi ngang rồi đi dọc,\nkhông nằm ép theo hướng của đường chéo", color=WHITE)
        self.wait(3.5)

        # ---------- parabol y = x² ----------
        self.beat("parabola")
        self.play(FadeOut(stair), FadeOut(sro), FadeOut(sq), FadeOut(diag), FadeOut(dlab), run_time=0.7)
        self.swap("Thử công thức với y = x² trên [0, 1]:\nL = ∫₀¹ √(1 + 4x²) dx ≈ 1,479", color=SINE_C)
        PO, PS = np.array([-2.75, -3.6, 0.0]), 5.0

        def Pq(x, y):
            return PO + PS * np.array([x, y, 0.0])
        pax = VGroup(Line(Pq(-0.05, 0), Pq(1.1, 0), color=DIM, stroke_width=1.6), Line(Pq(0, -0.05), Pq(0, 1.1), color=DIM, stroke_width=1.6),
                     Text("1", font=FONT, font_size=20, color=DIM).next_to(Pq(1, 0), DOWN, buff=0.12),
                     Text("1", font=FONT, font_size=20, color=DIM).next_to(Pq(0, 1), LEFT, buff=0.12))
        pcur = VMobject().set_points_smoothly([Pq(x, x * x) for x in np.linspace(0, 1, 80)]).set_stroke(SINE_C, 4.5)
        plab = Text("y = x²", font=FONT, font_size=24, color=SINE_C).move_to(Pq(0.45, 0.62))
        self.play(FadeIn(pax), Create(pcur), FadeIn(plab), run_time=1.5)

        def ppoly(n):
            xs = np.linspace(0, 1, n + 1)
            return VGroup(VMobject().set_points_as_corners([Pq(x, x * x) for x in xs]).set_stroke(POLY_C, 4.5),
                          VGroup(*[Dot(Pq(x, x * x), radius=0.045, color=POLY_C) for x in xs]))

        def pro(n):
            g = VGroup(Text(f"n = {n} đoạn:  gấp khúc ≈ {fmt(poly_len(np.square, 0, 1, n), 4)}", font=FONT, font_size=26, color=POLY_C),
                       Text(f"tích phân:  L ≈ {fmt(PAR_L, 4)}", font=FONT, font_size=24, color=SINE_C)).arrange(DOWN, buff=0.16)
            return g.move_to([0, -4.75, 0])
        pp, pr = ppoly(2), pro(2)
        self.play(Create(pp[0]), FadeIn(pp[1]), FadeIn(pr), run_time=1.5)
        self.wait(2.0)
        for n in (4, 16):
            npp, npr = ppoly(n), pro(n)
            self.play(Transform(pp, npp), FadeTransform(pr, npr), run_time=1.5)
            pr = npr
            self.wait(2.0)
        self.swap("Gấp khúc 1,4604 → 1,4743 → 1,4787:\ntiến về đúng con số tích phân cho", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(VGroup(pax, pcur, plab, pp, pr)), run_time=0.6)

        # ---------- đường tròn: Archimedes ----------
        self.beat("circle")
        self.swap("Kiểm tra với đường tròn bán kính 1: đa giác đều\nnội tiếp 6, 12, 24, 96 cạnh (cách của Archimedes)", color=CYC_C)
        CC, CR = np.array([0.0, -1.3, 0.0]), 2.4
        circ = Circle(radius=CR, color=SINE_C, stroke_width=4).move_to(CC)
        self.play(Create(circ), run_time=1.2)

        def gon(n):
            pts = [CC + CR * np.array([np.cos(2 * PI * k / n + PI / 2), np.sin(2 * PI * k / n + PI / 2), 0]) for k in range(n + 1)]
            return VMobject().set_points_as_corners(pts).set_stroke(POLY_C, 4)

        def gro(n):
            return Text(f"{n} cạnh:  chu vi = {fmt(ngon(n), 4)}   (2π ≈ 6,2832)", font=FONT, font_size=26, color=POLY_C).move_to([0, -4.4, 0])
        gp, gr_ = gon(6), gro(6)
        self.play(Create(gp), FadeIn(gr_), run_time=1.5)
        self.wait(1.5)
        for n in (12, 24, 96):
            ngp, ngr = gon(n), gro(n)
            self.play(Transform(gp, ngp), FadeTransform(gr_, ngr), run_time=1.2)
            gr_ = ngr
            self.wait(1.5)
        self.swap("Chu vi tiến về 2π: cùng một ý tưởng,\nđã dùng từ hơn 2000 năm trước", color=GOLD)
        self.wait(3.5)
        self.play(FadeOut(VGroup(circ, gp, gr_)), run_time=0.6)

        # ---------- dạng tham số: chứng minh vòm cycloid dài 8 ----------
        self.beat("speed")
        self.swap("Đường cong tham số: L = ∫ √(x′² + y′²) dt.\nCycloid: x′ = 1 − cos t,  y′ = sin t", color=CYC_C)
        VO_, VSX, VSY = np.array([-3.4, -4.3, 0.0]), 6.8 / (2 * PI), 1.4

        def V(tt, y):
            return VO_ + np.array([tt * VSX, y * VSY, 0.0])
        vax = VGroup(Line(V(-0.05, 0), V(2 * PI + 0.2, 0), color=DIM, stroke_width=1.6), Line(V(0, -0.05), V(0, 2.3), color=DIM, stroke_width=1.6))
        for tt, lab in ((PI, "π"), (2 * PI, "2π")):
            vax.add(Text(lab, font=FONT, font_size=20, color=DIM).next_to(V(tt, 0), DOWN, buff=0.12))
        vax.add(Text("2", font=FONT, font_size=20, color=DIM).next_to(V(0, 2), LEFT, buff=0.12))
        vcur = VMobject().set_points_smoothly([V(tt, 2 * np.sin(tt / 2)) for tt in np.linspace(0, 2 * PI, 120)]).set_stroke(CYC_C, 4.5)
        vlab = Text("tốc độ  √(x′² + y′²) = 2 sin(t/2)", font=FONT, font_size=25, color=CYC_C).move_to([0, -0.8, 0])
        self.play(FadeIn(vax), run_time=0.6)
        self.play(Create(vcur), FadeIn(vlab), run_time=2.0)
        self.wait(3.0)
        self.swap("Độ dài = diện tích dưới đường tốc độ:\n∫₀^2π 2 sin(t/2) dt = [−4 cos(t/2)] = 4 + 4 = 8", color=GOLD)
        fa = ValueTracker(1e-3)
        area = always_redraw(lambda: VMobject().set_points_as_corners(
            [V(0, 0)] + [V(tt, 2 * np.sin(tt / 2)) for tt in np.linspace(0, fa.get_value(), 80)] + [V(fa.get_value(), 0), V(0, 0)])
            .set_stroke(width=0).set_fill(GOLD, opacity=0.3))
        aro = always_redraw(lambda: Text(f"diện tích ≈ {fmt(4 - 4 * np.cos(fa.get_value() / 2), 2)}", font=FONT, font_size=26, color=GOLD).move_to([0, -5.5, 0]))
        self.add(area, aro)
        self.play(fa.animate.set_value(2 * PI), run_time=5.0, rate_func=linear)
        area.clear_updaters()
        aro.clear_updaters()
        self.play(flash(V(PI, 1.0), color=GOLD, r_max=0.6), run_time=0.6)
        self.wait(3.5)
        self.play(FadeOut(VGroup(vax, vcur, vlab, area, aro)), run_time=0.6)

        # ---------- bông tuyết Koch: dài vô hạn ----------
        self.beat("koch")
        self.swap("Có đường cong dài vô hạn: đường Koch.\nMỗi bước, mỗi đoạn thay bằng 4 đoạn dài 1/3", color=STAIR_C)
        KA, KB = np.array([-3.6, -3.4, 0.0]), np.array([3.6, -3.4, 0.0])

        def kmob(d):
            return VMobject().set_points_as_corners(koch([KA, KB], d)).set_stroke(STAIR_C, 3.5 if d < 4 else 2.2)

        def kro(d):
            return Text(f"bước {d}:  độ dài = (4/3)^{d} ≈ {fmt((4 / 3) ** d, 3)}", font=FONT, font_size=26, color=STAIR_C).move_to([0, -4.6, 0])
        km, kr = kmob(0), kro(0)
        self.play(Create(km), FadeIn(kr), run_time=1.0)
        self.wait(1.0)
        for d in range(1, 6):
            nkm, nkr = kmob(d), kro(d)
            self.play(Transform(km, nkm), FadeTransform(kr, nkr), run_time=1.2)
            kr = nkr
            self.wait(1.0)
        self.swap("Gấp khúc dài mãi không dừng: (4/3)ⁿ → ∞.\nĐường Koch không có độ dài hữu hạn", color=GOLD)
        self.wait(4.0)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.play(FadeOut(km), FadeOut(kr), run_time=0.7)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("chia đường cong thành n đoạn thẳng nhỏ", WHITE),
            ("mỗi đoạn: Δs = √(Δx² + Δy²) = √(1 + (Δy/Δx)²) Δx", GOLD),
            ("n → ∞: độ dài cung L = ∫ √(1 + f′(x)²) dx", spectral(0.45)),
            ("tham số: L = ∫ √(x′² + y′²) dt;  vòm cycloid dài 8r", CYC_C),
            ("gấp khúc phải nằm ép theo hướng đường cong", STAIR_C),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: y = cosh x trên [−1, 1] dài 2 sinh 1 ≈ 2,350.\nCòn đường thẳng nối (−1, cosh 1) với (1, cosh 1)\ndài bao nhiêu? Vì sao ngắn hơn?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
