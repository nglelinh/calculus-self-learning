"""Reel partial-derivatives-slices (chương 10, bài 10_03): hai lát cắt y = y0 và x = x0 qua cùng một điểm cho hai đạo hàm riêng, ghép thành mặt phẳng tiếp xúc.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching partial_derivatives_slices.py PartialDerivativesSlices
f(x, y) = x² + 3xy − y² tại (1, 2): f = 3, f_x = 2x + 3y = 8, f_y = 3x − 2y = −1 (ví dụ 1 của bài).
Mặt phẳng tiếp xúc z = 3 + 8(x − 1) − (y − 2). Chiếu trực giao tự viết, camera = ValueTracker (không dùng TracedPath).
Lời dẫn: vo_scripts_partial_derivatives_slices.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

S3 = 1.3
C3 = np.array([0.0, 0.4, 0.0])
DD = 2.0                        # nửa cạnh miền vẽ
NG = 30
A0, B0 = 1.0, 2.0
SX_C, SY_C = spectral(0.15), spectral(0.6)     # lát cắt y = b (hướng x), lát cắt x = a (hướng y)


def f(x, y):
    return x * x + 3 * x * y - y * y


def fx(x, y):
    return 2 * x + 3 * y


def fy(x, y):
    return 3 * x - 2 * y


assert abs(f(A0, B0) - 3) < 1e-12 and abs(fx(A0, B0) - 8) < 1e-12 and abs(fy(A0, B0) + 1) < 1e-12


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def poly(pts, color, width, opacity=1.0):
    m = VMobject().set_points_as_corners(pts)
    return m.set_stroke(color, width, opacity)


class PartialDerivativesSlices(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Đạo hàm riêng: hai lát cắt", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Đứng trên một ngọn đồi.\nĐi về phía đông, hay phía bắc: dốc khác nhau?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(-0.9), ValueTracker(0.42)
        grow = ValueTracker(0.0)
        a, b = ValueTracker(A0), ValueTracker(B0)
        cut_x = ValueTracker(0.0)     # 0..1: hiện lát cắt y = b
        cut_y = ValueTracker(0.0)
        tan_x = ValueTracker(0.0)
        tan_y = ValueTracker(0.0)
        plane = ValueTracker(0.0)
        zoff = ValueTracker(-0.3)     # dịch độ cao để mặt nằm giữa khung
        KS = 0.19                     # co trục z cho vừa khung (f trải từ khoảng −8 đến 12)

        def pr(x, y, z):
            aa, e = az.get_value(), el.get_value()
            X = x * np.cos(aa) - y * np.sin(aa)
            Y = x * np.sin(aa) + y * np.cos(aa)
            return C3 + S3 * np.array([X, Y * np.sin(e) + (KS * z + zoff.get_value()) * np.cos(e), 0.0])

        G = np.linspace(-DD, DD, NG)

        def surface():
            g = grow.get_value()
            gr = VGroup()
            for i, yy in enumerate(G[::2]):
                gr.add(poly([pr(x, yy, g * f(x, yy)) for x in G], spectral(0.25 + 0.4 * (yy + DD) / (2 * DD)), 1.5, 0.55))
            for j, xx in enumerate(G[::2]):
                gr.add(poly([pr(xx, y, g * f(xx, y)) for y in G], spectral(0.25 + 0.4 * (xx + DD) / (2 * DD)), 1.5, 0.55))
            return gr

        def pdot():
            return glow_dot(color=WHITE, radius=0.05, halo=0.2).move_to(pr(a.get_value(), b.get_value(), grow.get_value() * f(a.get_value(), b.get_value())))

        surf = always_redraw(surface)
        self.add(surf)
        self.play(grow.animate.set_value(1.0), run_time=3.5)
        self.play(az.animate.set_value(-0.5), run_time=3.0, rate_func=linear)
        pd = always_redraw(pdot)
        self.add(pd)
        self.swap("Điểm P = (1, 2) trên mặt z = x² + 3xy − y².\nz(P) = 1 + 6 − 4 = 3", color=WHITE)
        self.wait(3.0)

        # ---------- lát cắt y = b ----------
        self.beat("slice_x")
        self.swap("Cắt mặt bằng mặt phẳng đứng y = 2.\nVết cắt: đường cong z = f(x, 2) = x² + 6x − 4", color=SX_C)

        def slice_x():
            bb, t = b.get_value(), cut_x.get_value()
            if t <= 0:
                return VGroup()
            x0, x1 = -DD, -DD + 2 * DD * t
            xs = np.linspace(x0, x1, 60)
            g = VGroup(poly([pr(x, bb, f(x, bb)) for x in xs], SX_C, 5))
            quad = [pr(-DD, bb, -8.0), pr(DD, bb, -8.0), pr(DD, bb, 14.0), pr(-DD, bb, 14.0)]
            g.add(Polygon(*quad, stroke_color=SX_C, stroke_width=1.0, fill_color=SX_C, fill_opacity=0.08 * t))
            return g

        sx = always_redraw(slice_x)
        self.add(sx)
        self.play(cut_x.animate.set_value(1.0), run_time=3.0)
        self.wait(2.0)

        def tangent_x():
            t = tan_x.get_value()
            if t <= 0:
                return VGroup()
            aa, bb = a.get_value(), b.get_value()
            z0, m = f(aa, bb), fx(aa, bb)
            h = 1.0 * t
            p0, p1 = pr(aa - h, bb, z0 - m * h), pr(aa + h, bb, z0 + m * h)
            return VGroup(Line(p0, p1, color=GOLD, stroke_width=5))

        tx = always_redraw(tangent_x)
        self.add(tx)
        self.play(tan_x.animate.set_value(1.0), run_time=1.5)
        lab_fx = para("tiếp tuyến dọc theo x:\nđộ dốc fₓ(1, 2) = 2·1 + 3·2 = 8", size=27, color=GOLD, y=-3.9, w=8.0)
        self.play(FadeIn(lab_fx), run_time=0.8)
        self.swap("Đi theo hướng x, giữ y = 2 cố định:\nđường cong dốc lên rất nhanh, độ dốc 8", color=SX_C)
        self.wait(4.0)

        # ---------- lát cắt x = a ----------
        self.beat("slice_y")
        self.swap("Bây giờ cắt bằng mặt phẳng đứng x = 1.\nVết cắt: đường cong z = f(1, y) = 1 + 3y − y²", color=SY_C)

        def slice_y():
            aa, t = a.get_value(), cut_y.get_value()
            if t <= 0:
                return VGroup()
            ys = np.linspace(-DD, -DD + 2 * DD * t, 60)
            g = VGroup(poly([pr(aa, y, f(aa, y)) for y in ys], SY_C, 5))
            quad = [pr(aa, -DD, -8.0), pr(aa, DD, -8.0), pr(aa, DD, 14.0), pr(aa, -DD, 14.0)]
            g.add(Polygon(*quad, stroke_color=SY_C, stroke_width=1.0, fill_color=SY_C, fill_opacity=0.08 * t))
            return g

        sy = always_redraw(slice_y)
        self.add(sy)
        self.play(cut_y.animate.set_value(1.0), run_time=3.0)
        self.play(az.animate.set_value(-1.2), run_time=3.0, rate_func=linear)

        def tangent_y():
            t = tan_y.get_value()
            if t <= 0:
                return VGroup()
            aa, bb = a.get_value(), b.get_value()
            z0, m = f(aa, bb), fy(aa, bb)
            h = 1.2 * t
            return VGroup(Line(pr(aa, bb - h, z0 - m * h), pr(aa, bb + h, z0 + m * h), color=spectral(0.9), stroke_width=5))

        ty = always_redraw(tangent_y)
        self.add(ty)
        self.play(tan_y.animate.set_value(1.0), run_time=1.5)
        lab_fy = para("tiếp tuyến dọc theo y:\nđộ dốc fᵧ(1, 2) = 3·1 − 2·2 = −1", size=27, color=spectral(0.9), y=-5.0, w=8.0)
        self.play(FadeIn(lab_fy), run_time=0.8)
        self.swap("Đi theo hướng y, giữ x = 1 cố định:\nđường cong hơi dốc xuống, độ dốc −1", color=SY_C)
        self.wait(4.5)

        # ---------- mặt phẳng tiếp xúc ----------
        self.beat("plane")
        self.swap("Hai tiếp tuyến cắt nhau tại P.\nMặt phẳng duy nhất chứa cả hai: mặt phẳng tiếp xúc", color=GOLD)

        def tplane():
            t = plane.get_value()
            if t <= 0:
                return VGroup()
            aa, bb = a.get_value(), b.get_value()
            z0, mx, my = f(aa, bb), fx(aa, bb), fy(aa, bb)
            r = 1.1 * t
            cor = []
            for dx, dy in ((-r, -r), (r, -r), (r, r), (-r, r)):
                cor.append(pr(aa + dx, bb + dy, z0 + mx * dx + my * dy))
            g = VGroup(Polygon(*cor, stroke_color=GOLD, stroke_width=2.0, fill_color=GOLD, fill_opacity=0.22))
            for s in np.linspace(-r, r, 5):
                g.add(Line(pr(aa + s, bb - r, z0 + mx * s - my * r), pr(aa + s, bb + r, z0 + mx * s + my * r), color=GOLD, stroke_width=0.8).set_stroke(opacity=0.5))
                g.add(Line(pr(aa - r, bb + s, z0 - mx * r + my * s), pr(aa + r, bb + s, z0 + mx * r + my * s), color=GOLD, stroke_width=0.8).set_stroke(opacity=0.5))
            return g

        tp = always_redraw(tplane)
        self.add(tp)
        self.play(plane.animate.set_value(1.0), run_time=3.0)
        self.play(az.animate.set_value(-0.6), run_time=4.0, rate_func=linear)
        self.play(FadeOut(lab_fx), FadeOut(lab_fy), run_time=0.5)
        eq = para("z = 3 + 8(x − 1) − (y − 2)", size=34, color=GOLD, y=-4.2, w=8.0)
        self.play(FadeIn(eq), run_time=0.8)
        self.wait(4.0)
        self.swap("Xoay camera: mặt phẳng áp sát mặt cong\nngay quanh P, dù xa hơn thì tách ra", color=GOLD)
        self.play(az.animate.set_value(0.4), el.animate.set_value(0.25), run_time=6.0, rate_func=linear)
        self.wait(3.0)

        # ---------- di chuyển điểm ----------
        self.beat("move")
        self.swap("Di chuyển P: hai lát cắt và mặt phẳng\ntiếp xúc thay đổi theo", color=WHITE)
        self.play(a.animate.set_value(-0.6), b.animate.set_value(0.4), run_time=7.0, rate_func=linear)
        rd = always_redraw(lambda: para(f"P = ({vn(a.get_value(), 1)}, {vn(b.get_value(), 1)}):  fₓ = {vn(fx(a.get_value(), b.get_value()), 1)},  fᵧ = {vn(fy(a.get_value(), b.get_value()), 1)}",
                                        size=28, color=WHITE, y=-5.3, w=8.0))
        self.play(FadeOut(eq), FadeIn(rd), run_time=0.6)
        self.wait(2.0)
        self.play(a.animate.set_value(0.8), b.animate.set_value(-1.0), az.animate.set_value(-0.9), el.animate.set_value(0.42), run_time=7.0, rate_func=linear)
        self.wait(3.0)

        # ---------- trải lát cắt thành đồ thị 2D ----------
        self.beat("flatten")
        self.play(a.animate.set_value(A0), b.animate.set_value(B0), run_time=3.0)
        keep_prev = []
        for m in (surf, pd, sx, sy, tx, ty, tp, rd):
            c = m.copy()
            self.remove(m)
            self.add(c)
            keep_prev.append(c)
        fade0 = ValueTracker(1.0)
        for m in keep_prev:
            base = [(sub, sub.get_stroke_opacity(), sub.get_fill_opacity()) for sub in m.get_family()]

            def fk0(mm, base=base):
                v = fade0.get_value()
                for sub, so, fo in base:
                    sub.set_stroke(opacity=so * v)
                    sub.set_fill(opacity=fo * v)
            m.add_updater(fk0)
        self.play(fade0.animate.set_value(0.0), run_time=0.8)
        self.remove(*keep_prev)
        self.swap("Trải lát cắt y = 2 ra thành đồ thị phẳng\nz = f(x, 2) = x² + 6x − 4", color=SX_C)

        UL = np.array([-3.3, 1.6, 0.0])      # gốc đồ thị lát cắt theo x
        UR = np.array([1.5, 1.6, 0.0])       # gốc đồ thị lát cắt theo y
        KX, KZ = 0.62, 0.2                 # tỉ lệ ngang, tỉ lệ đứng (z trải rộng)

        def ax2(O, xlab):
            g = VGroup(Arrow(O + LEFT * 2.0, O + RIGHT * 2.1, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                       Arrow(O + DOWN * 0.5, O + UP * 2.3, buff=0, color=DIM, stroke_width=2, tip_length=0.15))
            g.add(Text(xlab, font=FONT, font_size=22, color=DIM).next_to(g[0].get_end(), DOWN, buff=0.08))
            g.add(Text("z", font=FONT, font_size=22, color=DIM).next_to(g[1].get_end(), LEFT, buff=0.08))
            return g

        def g2(O, x, z):
            return O + np.array([KX * x, KZ * z, 0.0])

        gx = ax2(UL, "x")
        cx = VMobject().set_points_as_corners([g2(UL, x, f(x, B0)) for x in np.linspace(-2.2, 2.6, 80)]).set_stroke(SX_C, 4)
        self.play(FadeIn(gx), Create(cx), run_time=2.5)
        # cát tuyến → tiếp tuyến
        hh_ = ValueTracker(1.2)
        PX = g2(UL, A0, f(A0, B0))

        def secant():
            h = hh_.get_value()
            slope = (f(A0 + h, B0) - f(A0, B0)) / h
            L = 1.3
            p_a = g2(UL, A0 - L, f(A0, B0) - slope * L)
            p_b = g2(UL, A0 + L, f(A0, B0) + slope * L)
            q = g2(UL, A0 + h, f(A0 + h, B0))
            g = VGroup(Line(p_a, p_b, color=GOLD, stroke_width=4),
                       glow_dot(color=WHITE, radius=0.04, halo=0.16).move_to(PX),
                       glow_dot(color=spectral(0.9), radius=0.04, halo=0.16).move_to(q))
            return g

        sc = always_redraw(secant)
        self.add(sc)
        self.play(FadeIn(sc), run_time=0.6)
        rd_s = always_redraw(lambda: para(
            f"h = {vn(hh_.get_value())}    cát tuyến: [f(1 + h, 2) − f(1, 2)] / h = {vn((f(A0 + hh_.get_value(), B0) - f(A0, B0)) / hh_.get_value())}",
            size=26, color=GOLD, y=-2.2, w=8.0))
        self.add(rd_s)
        self.swap("Nối P với một điểm lân cận: cát tuyến.\nCho h nhỏ dần, cát tuyến quay về tiếp tuyến", color=GOLD)
        self.play(hh_.animate.set_value(0.05), run_time=7.0, rate_func=linear)
        self.swap("Giới hạn độ dốc cát tuyến = 8\n= đạo hàm riêng fₓ(1, 2)", color=GOLD)
        self.wait(3.5)

        # ---------- lát cắt theo y dạng 2D ----------
        self.beat("flat_y")
        gy = ax2(UR, "y")
        cy = VMobject().set_points_as_corners([g2(UR, y, f(A0, y)) for y in np.linspace(-1.2, 3.6, 80)]).set_stroke(SY_C, 4)
        # dời đồ thị x sang trái, thêm đồ thị y bên phải
        self.play(FadeOut(rd_s), run_time=0.4)
        PY = g2(UR, B0, f(A0, B0))
        ty2 = Line(g2(UR, B0 - 1.3, f(A0, B0) + 1.3), g2(UR, B0 + 1.3, f(A0, B0) - 1.3), color=spectral(0.9), stroke_width=4)
        dpy = glow_dot(color=WHITE, radius=0.04, halo=0.16).move_to(PY)
        self.swap("Lát cắt x = 1: đồ thị z = f(1, y) = 1 + 3y − y²\ntiếp tuyến dốc xuống, độ dốc fᵧ = −1", color=SY_C)
        self.play(FadeIn(gy), Create(cy), run_time=2.5)
        self.play(Create(ty2), FadeIn(dpy), run_time=1.2)
        lab_sx = Text("fₓ = 8", font=FONT, font_size=28, color=GOLD).move_to(UL + np.array([-1.4, 2.0, 0]))
        lab_sy = Text("fᵧ = −1", font=FONT, font_size=28, color=spectral(0.9)).move_to(UR + np.array([-1.4, 2.0, 0]))
        self.play(FadeIn(lab_sx), FadeIn(lab_sy), run_time=0.8)
        self.swap("Cùng một điểm, hai hướng: đi theo x tăng nhanh (8),\nđi theo y giảm chậm (−1)", color=WHITE)
        self.wait(4.0)

        # ---------- xấp xỉ bằng mặt phẳng tiếp xúc ----------
        self.beat("approx")
        grp2 = VGroup(gx, cx, sc, gy, cy, ty2, dpy, lab_sx, lab_sy)
        self.play(FadeOut(grp2), run_time=0.8)
        self.swap("Dùng mặt phẳng tiếp xúc để xấp xỉ:\nz ≈ 3 + 8(x − 1) − (y − 2)", color=GOLD)
        rows = VGroup()
        data = [(0.1, 0.1), (0.05, -0.05), (0.5, 0.5)]
        cols = [-3.3, -1.0, 1.3, 3.4]
        hdrs = ["điểm (x, y)", "xấp xỉ mặt phẳng", "giá trị thật", "sai số"]
        y0 = 2.6

        def trow(vals, y, color, size=26):
            return VGroup(*[Text(v, font=FONT, font_size=size, color=color).move_to([cx, y, 0]) for v, cx in zip(vals, cols)])

        hdr = trow(hdrs, y0, DIM, 24)
        rows.add(hdr)
        for k, (dx, dy) in enumerate(data):
            xq, yq = A0 + dx, B0 + dy
            ap = 3 + 8 * dx - dy
            tv = f(xq, yq)
            rows.add(trow([f"({vn(xq)}, {vn(yq)})", vn(ap, 3), vn(tv, 3), vn(tv - ap, 3)], y0 - 0.75 * (k + 1),
                          (spectral(0.3), spectral(0.6), spectral(0.85))[k]))
        for r in rows:
            self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(2.2)
        self.swap("Càng gần P, sai số càng nhỏ so với khoảng cách:\nmặt phẳng tiếp xúc là xấp xỉ tuyến tính tốt nhất", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(rows), run_time=0.6)

        # ---------- ví dụ hàm khác ----------
        self.beat("example2")
        self.swap("Ví dụ khác: f = eˣ sin y, tại điểm (0, π/2).\nKhi đó f = 1,  fₓ = eˣ sin y = 1,  fᵧ = eˣ cos y = 0", color=spectral(0.6))
        box = VGroup(
            VGroup(Text("mặt phẳng tiếp xúc:", font=FONT, font_size=32, color=GOLD),
                   Text("z = 1 + 1·x + 0·(y − π/2) = 1 + x", font=FONT, font_size=34, color=GOLD)).arrange(DOWN, buff=0.3),
            VGroup(Text("tại (0,1;  π/2 + 0,1):", font=FONT, font_size=30, color=WHITE),
                   Text("xấp xỉ 1,1     thật ≈ 1,0996", font=FONT, font_size=32, color=WHITE)).arrange(DOWN, buff=0.3),
        ).arrange(DOWN, buff=0.8).move_to([0, 1.2, 0])
        for m in box:
            fitw(m, 8.2)
        self.play(FadeIn(box[0], shift=UP * 0.2), run_time=1.0)
        self.wait(4.0)
        self.play(FadeIn(box[1], shift=UP * 0.2), run_time=1.0)
        self.swap("Theo hướng y, độ dốc bằng 0: mặt phẳng\nnằm ngang theo y, chỉ nghiêng theo x", color=spectral(0.6))
        self.wait(5.0)
        self.play(FadeOut(box), run_time=0.6)

        # ---------- một biến so với hai biến ----------
        self.beat("compare")
        self.swap("Hàm một biến: chỉ có một hướng để đi,\nmột tiếp tuyến. Hàm hai biến: vô số hướng", color=WHITE)
        cmp_ = VGroup(
            Text("một biến:   f′(a) = độ dốc tiếp tuyến", font=FONT, font_size=29, color=spectral(0.3)),
            Text("hai biến:   fₓ(a, b), fᵧ(a, b) = độ dốc hai lát cắt", font=FONT, font_size=29, color=spectral(0.6)),
            Text("mặt phẳng tiếp xúc ghép hai độ dốc đó lại", font=FONT, font_size=29, color=GOLD),
        ).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to([0, 1.2, 0])
        for m in cmp_:
            fitw(m, 8.2)
        for m in cmp_:
            self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(3.0)
        self.wait(2.0)
        self.play(FadeOut(cmp_), run_time=0.6)

        # ---------- mọi hướng: đạo hàm theo hướng ----------
        self.beat("directions")
        self.swap("Đi theo hướng bất kỳ u = (cos θ, sin θ) từ P:\nđộ dốc = fₓ cos θ + fᵧ sin θ = 8 cos θ − sin θ", color=WHITE)
        th = ValueTracker(0.0)
        OC = np.array([0.0, 0.9, 0.0])
        KR = 0.3
        circ = Circle(radius=1.0, color=DIM, stroke_width=2).move_to(OC)
        axs = VGroup(Line(OC + LEFT * 2.9, OC + RIGHT * 2.9, color=DIM, stroke_width=2),
                     Line(OC + DOWN * 2.9, OC + UP * 2.9, color=DIM, stroke_width=2))
        lx = Text("x", font=FONT, font_size=24, color=DIM).move_to(OC + RIGHT * 3.1)
        ly = Text("y", font=FONT, font_size=24, color=DIM).move_to(OC + UP * 3.1)

        def dslope(t):
            return 8 * np.cos(t) - np.sin(t)

        def polar_trace():
            ts = np.linspace(0, th.get_value(), max(2, int(120 * th.get_value() / TAU) + 2))
            pts = [OC + KR * abs(dslope(t)) * np.array([np.cos(t), np.sin(t), 0]) for t in ts]
            g = VGroup()
            for i in range(len(pts) - 1):
                col = spectral(0.15) if dslope(ts[i]) >= 0 else spectral(0.85)
                g.add(Line(pts[i], pts[i + 1], color=col, stroke_width=4))
            return g

        def uvec():
            t = th.get_value()
            u = np.array([np.cos(t), np.sin(t), 0])
            return VGroup(Arrow(OC, OC + u, buff=0, color=WHITE, stroke_width=5, tip_length=0.18),
                          glow_dot(color=GOLD, radius=0.05, halo=0.2).move_to(OC + KR * abs(dslope(t)) * u))

        def rd():
            t = th.get_value()
            return para(f"θ = {int(round(np.degrees(t))) % 360}°   độ dốc = {vn(dslope(t))}", size=30,
                        color=spectral(0.15) if dslope(t) >= 0 else spectral(0.85), y=-2.9, w=8.0)

        ptr, uv, rdl = always_redraw(polar_trace), always_redraw(uvec), always_redraw(rd)
        self.play(FadeIn(VGroup(axs, circ, lx, ly)), run_time=0.6)
        leg = para("đường cong: |độ dốc| theo từng hướng\n(xanh: đi lên, cam: đi xuống)", size=24, color=DIM, y=-3.9, w=8.0)
        self.add(ptr, uv, rdl, leg)
        self.play(th.animate.set_value(TAU), run_time=9.0, rate_func=linear)
        self.swap("Dốc nhất theo hướng (8, −1), độ dốc √65 ≈ 8,06.\nθ = 0 và 90° chỉ là hai trường hợp riêng: fₓ và fᵧ", color=GOLD)
        gv = Arrow(OC, OC + KR * np.array([8.0, -1.0, 0]), buff=0, color=GOLD, stroke_width=6, tip_length=0.25)
        self.play(th.animate.set_value(TAU - np.arctan(1 / 8)), GrowArrow(gv), run_time=2.0)
        self.wait(4.0)
        for m in (ptr, uv, rdl):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ptr, uv, rdl, gv, axs, circ, lx, ly, leg)), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")

        fade = ValueTracker(1.0)
        keep = []
        for m in keep:
            base = [(sub, sub.get_stroke_opacity(), sub.get_fill_opacity()) for sub in m.get_family()]

            def fade_keep(mm, base=base):
                v = fade.get_value()
                for sub, so, fo in base:
                    sub.set_stroke(opacity=so * v)
                    sub.set_fill(opacity=fo * v)

            m.add_updater(fade_keep)
        self.play(fade.animate.set_value(0.0), run_time=0.8)
        self.remove(*keep)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("cố định y = b, cắt mặt: đường cong z = f(x, b)", SX_C),
            ("độ dốc của nó tại x = a là đạo hàm riêng fₓ(a, b)", GOLD),
            ("cố định x = a: độ dốc lát cắt là fᵧ(a, b)", SY_C),
            ("hai tiếp tuyến xác định mặt phẳng tiếp xúc:", WHITE),
            ("z = f(a, b) + fₓ(a, b)(x − a) + fᵧ(a, b)(y − b)", GOLD),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: f = x²y tại (1, 3).\nTính fₓ, fᵧ và viết mặt phẳng tiếp xúc.", color=GOLD)
        self.wait(8.0)
        self.beat("end")
