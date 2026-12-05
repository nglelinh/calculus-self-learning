"""Reel fubini-slicing (chương 13, bài 13_01): thể tích dưới mặt cắt thành lát theo x rồi theo y, hai cách cho cùng kết quả.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching fubini_slicing.py FubiniSlicing
Ví dụ 1 của bài: ∬ x²y trên [0,2]×[1,2] = 4. Lát theo x: A(x) = 3x²/2; lát theo y: B(y) = 8y/3.
Ví dụ 2: ∬ sin(x+y) trên [0,π/2]² = 2. Giá trị trung bình = thể tích / diện tích.
Chiếu trực giao tự viết; lát cắt dựng lại từ ValueTracker (không dùng TracedPath). Lời dẫn: vo_scripts_fubini_slicing.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

S3 = 1.55
C3 = np.array([0.0, 0.2, 0.0])
X_C, Y_C = spectral(0.15), spectral(0.6)


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def f1(x, y):
    return x * x * y


def riemann(f, a, b, c, d, n):
    hx, hy = (b - a) / n, (d - c) / n
    xs = a + (np.arange(n) + 0.5) * hx
    ys = c + (np.arange(n) + 0.5) * hy
    return float(sum(f(x, y) for x in xs for y in ys) * hx * hy)


assert abs(riemann(f1, 0, 2, 1, 2, 400) - 4) < 1e-3
assert abs(riemann(lambda x, y: np.sin(x + y), 0, PI / 2, 0, PI / 2, 400) - 2) < 1e-3


def redraw_group(func):
    """Như always_redraw nhưng cho Group chứa PMobject (Group.become không nội suy màu được)."""
    g = Group(*func().submobjects)

    def upd(m):
        new = func()
        m.remove(*m.submobjects)
        m.add(*new.submobjects)

    g.add_updater(upd)
    return g


class FubiniSlicing(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Fubini: cắt thể tích thành lát", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Thể tích dưới mặt z = x²y, trên hình chữ nhật\n0 ≤ x ≤ 2, 1 ≤ y ≤ 2. Tính thế nào?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(-0.85), ValueTracker(0.5)
        KS = ValueTracker(0.2)
        dom = [0.0, 2.0, 1.0, 2.0]
        fcur = [f1]
        grow = ValueTracker(0.0)

        def pr(x, y, z):
            a, e = az.get_value(), el.get_value()
            cx, cy = (dom[0] + dom[1]) / 2, (dom[2] + dom[3]) / 2
            sc = 2.2 / max(dom[1] - dom[0], dom[3] - dom[2])
            xx, yy = (x - cx) * sc, (y - cy) * sc
            X = xx * np.cos(a) - yy * np.sin(a)
            Y = xx * np.sin(a) + yy * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e) + KS.get_value() * z * np.cos(e) - 0.6, 0.0])

        def fz(x, y):
            return grow.get_value() * fcur[0](x, y)

        def surface():
            gr = VGroup()
            a, b, c, d = dom
            xs, ys = np.linspace(a, b, 21), np.linspace(c, d, 21)
            for y in ys[::2]:
                gr.add(VMobject().set_points_as_corners([pr(x, y, fz(x, y)) for x in xs]).set_stroke(spectral(0.35), 1.5, opacity=0.6))
            for x in xs[::2]:
                gr.add(VMobject().set_points_as_corners([pr(x, y, fz(x, y)) for y in ys]).set_stroke(spectral(0.55), 1.5, opacity=0.6))
            base = Polygon(pr(a, c, 0), pr(b, c, 0), pr(b, d, 0), pr(a, d, 0), stroke_color=DIM, stroke_width=2, fill_color=DIM, fill_opacity=0.12)
            gr.add(base)
            for x, y in ((a, c), (b, c), (b, d), (a, d)):
                gr.add(Line(pr(x, y, 0), pr(x, y, fz(x, y)), color=DIM, stroke_width=1.5))
            return gr

        surf = always_redraw(surface)
        self.add(surf)
        self.play(grow.animate.set_value(1.0), run_time=3.0)
        self.play(az.animate.set_value(-0.35), run_time=4.0, rate_func=linear)
        self.wait(1.0)

        # ---------- hộp Riemann ----------
        self.beat("boxes")
        self.swap("Cách 1: chia đáy thành n × n ô, dựng cột\ncao f(tâm ô). Tổng thể tích các cột ≈ thể tích", color=WHITE)

        def boxes(n):
            a, b, c, d = dom
            hx, hy = (b - a) / n, (d - c) / n
            g = VGroup()
            for i in range(n):
                for j in range(n):
                    x0, y0 = a + i * hx, c + j * hy
                    h = fcur[0](x0 + hx / 2, y0 + hy / 2)
                    col = spectral(0.1 + 0.8 * h / 8)
                    top = [pr(x0, y0, h), pr(x0 + hx, y0, h), pr(x0 + hx, y0 + hy, h), pr(x0, y0 + hy, h)]
                    g.add(Polygon(*top, stroke_color=col, stroke_width=1.2, fill_color=col, fill_opacity=0.45))
                    for x, y in ((x0, y0), (x0 + hx, y0)):
                        g.add(Line(pr(x, y, 0), pr(x, y, h), color=col, stroke_width=1.0).set_stroke(opacity=0.6))
            return g

        prev, prevlab = None, None
        for n in (2, 4, 8, 16):
            bx = boxes(n)
            lab = para(f"n = {n}:  tổng = {vn(riemann(f1, 0, 2, 1, 2, n), 4)}", size=30, color=GOLD, y=-4.4, w=8.0)
            if prev is None:
                self.play(FadeIn(bx), FadeIn(lab), run_time=1.2)
            else:
                self.play(FadeOut(prev), FadeIn(bx), FadeTransform(prevlab, lab), run_time=1.2)
            prev, prevlab = bx, lab
            self.wait(1.8)
        self.swap("n càng lớn, tổng càng tiến về 4.\nNhưng cộng hàng nghìn cột thì quá mệt!", color=GOLD)
        self.wait(3.0)
        self.play(FadeOut(prev), FadeOut(prevlab), run_time=0.6)

        # ---------- lát theo x ----------
        self.beat("slice_x")
        self.swap("Cách 2: cắt bằng mặt phẳng x = hằng số.\nMỗi lát là một miếng phẳng có diện tích A(x)", color=X_C)
        xs_t = ValueTracker(0.0)
        PO = np.array([-3.4, -5.3, 0.0])
        KXa, KYa = 3.0, 0.27

        def slab_x():
            x0 = xs_t.get_value()
            ys = np.linspace(dom[2], dom[3], 30)
            pts = [pr(x0, dom[2], 0)] + [pr(x0, y, fz(x0, y)) for y in ys] + [pr(x0, dom[3], 0)]
            return Polygon(*pts, stroke_color=X_C, stroke_width=3, fill_color=X_C, fill_opacity=0.5)

        def area_graph(var, fA, rng, col, lbl):
            t = var.get_value()
            g = VGroup(Arrow(PO, PO + RIGHT * 6.9, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                       Arrow(PO, PO + UP * 2.3, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                       Text(lbl, font=FONT, font_size=26, color=col).next_to(PO + UP * 2.3, RIGHT, buff=0.2))
            ts = np.linspace(rng[0], max(t, rng[0] + 1e-3), 60)
            pts = [PO + np.array([KXa * (s - rng[0]), KYa * fA(s), 0]) for s in ts]
            g.add(Polygon(PO + np.array([0, 0, 0]), *pts, PO + np.array([KXa * (ts[-1] - rng[0]), 0, 0]),
                          stroke_width=0, fill_color=col, fill_opacity=0.35))
            g.add(VMobject().set_points_as_corners(pts).set_stroke(col, 3))
            return g

        slx = always_redraw(slab_x)
        agx = always_redraw(lambda: area_graph(xs_t, lambda x: 1.5 * x * x, (0, 2), X_C, "A(x) = ∫ x²y dy = 3x²/2"))
        rdx = always_redraw(lambda: para(f"x = {vn(xs_t.get_value())}   A(x) = {vn(1.5 * xs_t.get_value() ** 2)}", size=26, color=X_C, y=-2.3, w=8.0))
        self.add(slx, agx, rdx)
        self.play(xs_t.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.wait(1.5)
        self.play(xs_t.animate.set_value(2.0), run_time=4.0, rate_func=linear)
        resx = para("thể tích = ∫₀² A(x) dx = ∫₀² 3x²/2 dx = 4", size=30, color=GOLD, y=-6.2, w=8.0)
        self.play(FadeIn(resx), run_time=0.8)
        self.swap("Cộng diện tích các lát (tích phân theo x):\nra đúng 4", color=GOLD)
        self.wait(3.5)
        for m in (slx, agx, rdx):
            m.clear_updaters()
        self.play(FadeOut(VGroup(slx, agx, rdx, resx)), run_time=0.6)

        # ---------- lát theo y ----------
        self.beat("slice_y")
        self.swap("Cắt theo cách khác: mặt phẳng y = hằng số.\nLát có diện tích B(y) = ∫ x²y dx = 8y/3", color=Y_C)
        ys_t = ValueTracker(1.0)

        def slab_y():
            y0 = ys_t.get_value()
            xs = np.linspace(dom[0], dom[1], 30)
            pts = [pr(dom[0], y0, 0)] + [pr(x, y0, fz(x, y0)) for x in xs] + [pr(dom[1], y0, 0)]
            return Polygon(*pts, stroke_color=Y_C, stroke_width=3, fill_color=Y_C, fill_opacity=0.5)

        KXa = 6.0
        sly = always_redraw(slab_y)
        agy = always_redraw(lambda: area_graph(ys_t, lambda y: 8 * y / 3, (1, 2), Y_C, "B(y) = 8y/3"))
        rdy = always_redraw(lambda: para(f"y = {vn(ys_t.get_value())}   B(y) = {vn(8 * ys_t.get_value() / 3)}", size=26, color=Y_C, y=-2.3, w=8.0))
        self.add(sly, agy, rdy)
        self.play(az.animate.set_value(0.5), run_time=2.0)
        self.play(ys_t.animate.set_value(2.0), run_time=6.0, rate_func=linear)
        resy = para("thể tích = ∫₁² 8y/3 dy = 4   (cùng kết quả!)", size=30, color=GOLD, y=-6.2, w=8.0)
        self.play(FadeIn(resy), run_time=0.8)
        self.swap("Định lý Fubini: với f liên tục, cắt theo x\nhay theo y đều cho cùng một thể tích", color=GOLD)
        self.wait(4.0)
        for m in (sly, agy, rdy):
            m.clear_updaters()
        self.play(FadeOut(VGroup(sly, agy, rdy, resy)), run_time=0.6)

        # ---------- tách biến ----------
        self.beat("separable")
        self.swap("Khi f = g(x)·h(y), tích phân kép tách thành\ntích của hai tích phân đơn", color=WHITE)
        sep = VGroup(
            Text("∬ x²y dA = (∫₀² x² dx) · (∫₁² y dy)", font=FONT, font_size=30, color=WHITE),
            Text("= 8/3 · 3/2 = 4", font=FONT, font_size=32, color=GOLD),
        ).arrange(DOWN, buff=0.35).move_to([0, -4.0, 0])
        for m in sep:
            fitw(m, 8.0)
        self.play(FadeIn(sep[0]), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(sep[1]), run_time=0.8)
        self.wait(3.0)
        self.play(FadeOut(sep), run_time=0.5)

        # ---------- ví dụ 2 ----------
        self.beat("example2")
        self.swap("Ví dụ 2: z = sin(x + y) trên [0, π/2] × [0, π/2]", color=spectral(0.85))
        surf.clear_updaters()
        self.play(FadeOut(surf), run_time=0.5)
        dom[:] = [0.0, PI / 2, 0.0, PI / 2]
        fcur[0] = lambda x, y: np.sin(x + y)
        KS.set_value(0.9)
        grow.set_value(0.0)
        surf = always_redraw(surface)
        self.add(surf)
        self.play(grow.animate.set_value(1.0), az.animate.set_value(-0.6), run_time=3.0)
        xs_t.set_value(0.0)
        KXa = 6.6 / (PI / 2)
        KYa = 1.1

        def slab_x2():
            x0 = xs_t.get_value()
            ys = np.linspace(0, PI / 2, 30)
            pts = [pr(x0, 0, 0)] + [pr(x0, y, fz(x0, y)) for y in ys] + [pr(x0, PI / 2, 0)]
            return Polygon(*pts, stroke_color=X_C, stroke_width=3, fill_color=X_C, fill_opacity=0.5)

        sl2 = always_redraw(slab_x2)
        ag2 = always_redraw(lambda: area_graph(xs_t, lambda x: np.cos(x) + np.sin(x), (0, PI / 2), X_C, "A(x) = cos x + sin x"))
        self.add(sl2, ag2)
        self.play(xs_t.animate.set_value(PI / 2), az.animate.set_value(0.2), run_time=7.0, rate_func=linear)
        r2 = para("tích phân từ 0 đến π/2 của (cos x + sin x) dx = 1 + 1 = 2", size=30, color=GOLD, y=-6.2, w=8.0)
        self.play(FadeIn(r2), run_time=0.8)
        self.swap("Lát lớn nhất ở giữa (A = √2 khi x = π/4).\nThể tích = 2", color=GOLD)
        self.wait(3.5)
        for m in (sl2, ag2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(sl2, ag2, r2)), run_time=0.6)

        # ---------- giá trị trung bình ----------
        self.beat("average")
        self.swap("Giá trị trung bình = thể tích / diện tích đáy\n= 2 / (π²/4) ≈ 0,81", color=WHITE)
        avg = 2 / (PI * PI / 4)
        old = fcur[0]
        mm = ValueTracker(0.0)
        fcur[0] = lambda x, y: (1 - mm.get_value()) * old(x, y) + mm.get_value() * avg
        self.play(mm.animate.set_value(1.0), run_time=4.0)
        self.swap("Làm phẳng mặt cong thành tấm cao 0,81:\nthể tích không đổi", color=GOLD)
        self.wait(2.5)
        self.play(mm.animate.set_value(0.0), run_time=3.0)
        self.wait(1.5)

        # ---------- chọn thứ tự ----------
        self.beat("order")
        surf.clear_updaters()
        self.play(FadeOut(surf), run_time=0.6)
        self.swap("Chọn thứ tự khéo: ∬ x·eˣʸ trên [0, 1]²", color=WHITE)
        ordr = VGroup(
            Text("theo y trước: ∫ x eˣʸ dy = eˣʸ  (dễ)", font=FONT, font_size=28, color=spectral(0.3)),
            Text("rồi ∫₀¹ (eˣ − 1) dx = e − 2 ≈ 0,718", font=FONT, font_size=28, color=GOLD),
            Text("theo x trước: phải tích phân từng phần, rối hơn", font=FONT, font_size=28, color=DIM),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 1.2, 0])
        for m in ordr:
            fitw(m, 8.2)
        for m in ordr:
            self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(2.2)
        self.wait(1.5)
        self.play(FadeOut(ordr), run_time=0.6)

        # ---------- miền không chữ nhật ----------
        self.beat("region")
        self.swap("Miền không phải hình chữ nhật: tam giác D,\n0 ≤ y ≤ x ≤ 1. Tính ∬ (x + y) dA", color=WHITE)
        O2, K2 = np.array([-2.0, -2.2, 0.0]), 4.0

        def p2(x, y):
            return O2 + K2 * np.array([x, y, 0.0])

        ax2 = VGroup(Arrow(p2(0, 0), p2(1.15, 0), buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                     Arrow(p2(0, 0), p2(0, 1.15), buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                     Text("x", font=FONT, font_size=24, color=DIM).move_to(p2(1.22, 0)),
                     Text("y", font=FONT, font_size=24, color=DIM).move_to(p2(0, 1.22)),
                     Text("1", font=FONT, font_size=22, color=DIM).move_to(p2(1, -0.06)),
                     Text("1", font=FONT, font_size=22, color=DIM).move_to(p2(-0.06, 1)))
        tri = Polygon(p2(0, 0), p2(1, 0), p2(1, 1), stroke_color=WHITE, stroke_width=3, fill_color=spectral(0.5), fill_opacity=0.18)
        dg = Text("y = x", font=FONT, font_size=24, color=WHITE).move_to(p2(0.42, 0.62))
        self.play(FadeIn(ax2), Create(tri), FadeIn(dg), run_time=1.2)
        sx_ = ValueTracker(0.05)
        vl = always_redraw(lambda: VGroup(
            Line(p2(sx_.get_value(), 0), p2(sx_.get_value(), sx_.get_value()), color=X_C, stroke_width=6),
            Text(f"x = {vn(sx_.get_value())}: y từ 0 đến {vn(sx_.get_value())}", font=FONT, font_size=26, color=X_C).move_to([0, -3.3, 0])))
        self.add(vl)
        self.play(sx_.animate.set_value(0.95), run_time=4.0, rate_func=linear)
        rg1 = VGroup(Text("lát dọc: ∫₀ˣ (x + y) dy = x² + x²/2 = 3x²/2", font=FONT, font_size=28, color=X_C),
                     Text("rồi ∫₀¹ 3x²/2 dx = 1/2", font=FONT, font_size=30, color=GOLD)).arrange(DOWN, buff=0.3).move_to([0, -4.5, 0])
        for m in rg1:
            fitw(m, 8.2)
        self.play(FadeIn(rg1), run_time=0.8)
        self.wait(3.0)
        vl.clear_updaters()
        self.play(FadeOut(VGroup(vl, rg1)), run_time=0.5)
        self.swap("Đổi thứ tự: cắt ngang. Với y cố định,\nx chạy từ y đến 1 (cận phải đổi theo!)", color=Y_C)
        sy_ = ValueTracker(0.05)
        hl = always_redraw(lambda: VGroup(
            Line(p2(sy_.get_value(), sy_.get_value()), p2(1, sy_.get_value()), color=Y_C, stroke_width=6),
            Text(f"y = {vn(sy_.get_value())}: x từ {vn(sy_.get_value())} đến 1", font=FONT, font_size=26, color=Y_C).move_to([0, -3.3, 0])))
        self.add(hl)
        self.play(sy_.animate.set_value(0.95), run_time=4.0, rate_func=linear)
        rg2 = VGroup(Text("lát ngang: ∫ᵧ¹ (x + y) dx = 1/2 + y − 3y²/2", font=FONT, font_size=28, color=Y_C),
                     Text("rồi ∫₀¹ (1/2 + y − 3y²/2) dy = 1/2   (khớp!)", font=FONT, font_size=30, color=GOLD)).arrange(DOWN, buff=0.3).move_to([0, -4.5, 0])
        for m in rg2:
            fitw(m, 8.2)
        self.play(FadeIn(rg2), run_time=0.8)
        self.wait(3.5)
        hl.clear_updaters()
        self.play(FadeOut(VGroup(hl, rg2, dg)), run_time=0.5)

        # ---------- xác suất ----------
        self.beat("prob")
        self.swap("Ứng dụng xác suất: X, Y ngẫu nhiên đều trên [0, 1].\nP(X + Y ≤ 1) = diện tích miền x + y ≤ 1 = 1/2", color=spectral(0.85))
        tri2 = Polygon(p2(0, 0), p2(1, 0), p2(0, 1), stroke_color=spectral(0.85), stroke_width=3, fill_color=spectral(0.85), fill_opacity=0.15)
        sq = Square(side_length=K2, stroke_color=DIM, stroke_width=2).move_to(p2(0.5, 0.5))
        self.play(ReplacementTransform(tri, tri2), FadeIn(sq), run_time=1.0)
        rng_ = np.random.default_rng(7)
        P = rng_.random((240, 2))
        nshow = ValueTracker(0)

        CIN, COUT = color_to_rgb(spectral(0.85)), color_to_rgb(spectral(0.3))

        def dots_():
            n = int(nshow.get_value())
            g = Group()
            if n:
                cloud = PMobject(stroke_width=9)
                cloud.add_points(np.array([p2(x, y) for x, y in P[:n]]),
                                 rgbas=np.array([[*(CIN if x + y <= 1 else COUT), 1.0] for x, y in P[:n]]))
                g.add(cloud)
            return g

        def count_():
            n = int(nshow.get_value())
            hit = int(np.sum(P[:n].sum(axis=1) <= 1)) if n else 0
            return Text(f"{n} điểm, trong miền: {hit}  →  tỉ lệ {vn(hit / n if n else 0)}", font=FONT, font_size=27, color=WHITE).move_to([0, -3.6, 0])

        dd = redraw_group(dots_)
        cnt = always_redraw(count_)
        self.add(dd, cnt)
        self.play(nshow.animate.set_value(240), run_time=7.0, rate_func=linear)
        self.wait(2.5)
        dd.clear_updaters()
        cnt.clear_updaters()
        self.play(FadeOut(Group(dd, cnt, tri2, sq, ax2)), run_time=0.6)

        # ---------- Cavalieri ----------
        self.beat("cavalieri")
        self.swap("Nguyên lý Cavalieri: hai khối có mọi lát\ncùng diện tích thì cùng thể tích", color=WHITE)
        sh = ValueTracker(0.0)
        NL = 16

        def stack(cx, sign):
            g = VGroup()
            for i in range(NL):
                h = i / (NL - 1)
                off = sign * sh.get_value() * 0.9 * np.sin(PI * h * 1.5)
                g.add(Rectangle(width=2.2, height=0.24, stroke_color=spectral(0.2 + 0.6 * h), stroke_width=1.5,
                                fill_color=spectral(0.2 + 0.6 * h), fill_opacity=0.45).move_to([cx + off, -2.4 + 0.27 * i, 0]))
            return g

        st1 = stack(-2.1, 0)
        st2 = always_redraw(lambda: stack(2.1, 1))
        self.play(FadeIn(st1), FadeIn(st2), run_time=0.8)
        self.play(sh.animate.set_value(1.0), run_time=3.0)
        cv = para("mỗi lát: cùng diện tích ⇒ tổng thể tích bằng nhau\nđó chính là ∫ A(z) dz", size=27, color=GOLD, y=-4.0, w=8.0)
        self.play(FadeIn(cv), run_time=0.8)
        self.play(sh.animate.set_value(-0.8), run_time=3.0)
        self.wait(2.0)
        st2.clear_updaters()
        self.play(FadeOut(VGroup(st1, st2, cv)), run_time=0.6)

        # ---------- khi Fubini sai ----------
        self.beat("fails")
        self.swap("Cẩn thận: Fubini cần f liên tục (hoặc ∬|f| hữu hạn).\nPhản ví dụ: f = (x² − y²)/(x² + y²)² trên [0, 1]²", color=spectral(0.9))
        hm = VGroup()
        nn = 18
        for i in range(nn):
            for j in range(nn):
                x, y = (i + 0.5) / nn, (j + 0.5) / nn
                v = (x * x - y * y) / (x * x + y * y) ** 2
                a_ = min(1.0, abs(v) / 6)
                hm.add(Square(side_length=K2 / nn, stroke_width=0, fill_color=spectral(0.15) if v > 0 else spectral(0.85),
                              fill_opacity=0.15 + 0.8 * a_).move_to(p2(x, y)))
        self.play(FadeIn(hm), run_time=1.2)
        fl = VGroup(Text("theo y trước, rồi x:  π/4", font=FONT, font_size=30, color=spectral(0.15)),
                    Text("theo x trước, rồi y:  −π/4", font=FONT, font_size=30, color=spectral(0.85)),
                    Text("f phình vô hạn gần (0, 0): hai phần dương, âm vô hạn", font=FONT, font_size=26, color=WHITE)).arrange(DOWN, buff=0.35).move_to([0, -4.0, 0])
        for m in fl:
            fitw(m, 8.2)
            self.play(FadeIn(m, shift=UP * 0.15), run_time=0.6)
            self.wait(2.2)
        self.wait(2.0)
        self.play(FadeOut(VGroup(hm, fl)), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("tích phân kép = giới hạn tổng thể tích các cột", WHITE),
            ("cắt theo x: thể tích = ∫ A(x) dx", X_C),
            ("cắt theo y: thể tích = ∫ B(y) dy", Y_C),
            ("Fubini: hai thứ tự cho cùng kết quả (f liên tục)", GOLD),
            ("miền cong: cận trong phụ thuộc biến ngoài", WHITE),
            ("chọn thứ tự giúp tính dễ hơn", WHITE),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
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
        self.swap("Đố bạn: tính ∬ (x + y) trên [0, 1] × [0, 2]\nbằng cả hai thứ tự. Có cùng kết quả không?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
