"""Reel jacobian-area-scaling (chương 13, bài 13_03): phép đổi biến kéo giãn ô lưới, |det J| là tỉ số diện tích;
rồi tích phân Gauss ∫ e^(−x²) dx = √π qua toạ độ cực.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching jacobian_area_scaling.py JacobianAreaScaling
Lưới uốn liên tục từ (u, v) sang (x, y): trước là phép tuyến tính A, sau là (u, v) ↦ (u² − v², 2uv), det J = 4(u² + v²).
Lời dẫn và mốc giây: vo_scripts_jacobian_area_scaling.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

A = np.array([[1.5, 0.6], [0.2, 1.0]])
SL, OL = 1.5, np.array([-1.5, 0.4, 0.0])
SN, ON = 1.55, np.array([-0.55, -0.3, 0.0])
U0, U1, V0, V1 = 0.3, 1.3, 0.0, 1.0
CELLS = [(0.35, 0.05), (0.75, 0.45), (1.15, 0.85)]
DC = 0.1
GC, GS = np.array([0.0, 1.6, 0.0]), 1.15        # tích phân Gauss
SUM_C = spectral(0.85)


def T(u, v):
    return np.array([u * u - v * v, 2 * u * v])


def detJ(u, v):
    return 4 * (u * u + v * v)


def poly_area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def cell_img(u, v, d=DC, n=10):
    edge = ([(u + d * k / n, v) for k in range(n)] + [(u + d, v + d * k / n) for k in range(n)] +
            [(u + d - d * k / n, v + d) for k in range(n)] + [(u, v + d - d * k / n) for k in range(n)])
    return np.array([T(a, b) for a, b in edge])


def gauss_sum(n, R=4.0):
    r = (np.arange(n) + 0.5) * R / n
    return float(np.sum(np.exp(-r * r) * 2 * np.pi * r * R / n))


# kiểm tra số liệu
assert abs(np.linalg.det(A) - 1.38) < 1e-12
for u, v in CELLS:
    ratio = poly_area(cell_img(u, v)) / DC ** 2
    assert abs(ratio / detJ(u + DC / 2, v + DC / 2) - 1) < 0.01
assert abs(gauss_sum(400) - np.pi) < 1e-4
assert abs(np.pi * 2 * 3 - 6 * np.pi) < 1e-12                     # câu đố: elip 2 × 3 có diện tích 6π


class JacobianAreaScaling(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Jacobi: hệ số phóng diện tích", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Đổi biến là uốn tờ lưới (u, v) thành (x, y).\nMỗi ô vuông bị kéo giãn bao nhiêu?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        # ---------- tuyến tính ----------
        s = ValueTracker(0.0)

        def lin(p, sv):
            q = (1 - sv) * np.array(p) + sv * (A @ np.array(p))
            return OL + SL * np.array([q[0], q[1], 0.0])

        def lgrid():
            sv = s.get_value()
            gr = VGroup()
            for k in (-0.5, 0, 0.5, 1, 1.5):
                gr.add(Line(lin((k, -0.5), sv), lin((k, 1.5), sv), color=spectral(0.3), stroke_width=1.4).set_opacity(0.6))
                gr.add(Line(lin((-0.5, k), sv), lin((1.5, k), sv), color=spectral(0.6), stroke_width=1.4).set_opacity(0.6))
            sq = [lin(p, sv) for p in ((0, 0), (1, 0), (1, 1), (0, 1))]
            gr.add(Polygon(*sq, stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.3))
            return gr

        lg = always_redraw(lgrid)
        self.play(FadeIn(lg), run_time=1.0)
        area = always_redraw(lambda: Text(f"diện tích ô vàng = {1 + s.get_value() * 0.38:.2f}", font=FONT, font_size=28,
                                          color=GOLD).move_to([0, -2.6, 0]))
        self.add(area)
        self.wait(2.0)
        self.beat("linear")
        self.swap("Phép tuyến tính A = [[1.5, 0.6], [0.2, 1]]:\nô vuông thành hình bình hành", color=GOLD)
        self.play(s.animate.set_value(1.0), run_time=4.5)
        self.wait(2.0)
        self.play(s.animate.set_value(0.0), run_time=2.0)
        self.play(s.animate.set_value(1.0), run_time=2.0)
        det_t = Text("det A = 1.5 · 1 − 0.6 · 0.2 = 1.38", font=FONT, font_size=28, color=WHITE).move_to([0, -3.4, 0])
        self.play(FadeIn(det_t, shift=UP * 0.1), run_time=0.8)
        self.swap("Mọi ô đều phóng đúng 1.38 lần:\nđịnh thức là hệ số phóng diện tích", color=GOLD)
        self.wait(5.0)

        # ---------- phi tuyến ----------
        self.beat("nonlinear")
        lg.clear_updaters()
        area.clear_updaters()
        self.play(FadeOut(lg), FadeOut(area), FadeOut(det_t), run_time=0.6)
        self.swap("Phép cong (u, v) ↦ (u² − v², 2uv):\nmỗi chỗ phóng một kiểu", color=spectral(0.6))
        m = ValueTracker(0.0)

        def nl(u, v, mv):
            q = (1 - mv) * np.array([u, v]) + mv * T(u, v)
            return ON + SN * np.array([q[0], q[1], 0.0])

        def ngrid():
            mv = m.get_value()
            gr = VGroup()
            for u in np.linspace(U0, U1, 11):
                gr.add(VMobject().set_points_as_corners([nl(u, v, mv) for v in np.linspace(V0, V1, 30)])
                       .set_stroke(spectral(0.3), 1.4, opacity=0.65))
            for v in np.linspace(V0, V1, 11):
                gr.add(VMobject().set_points_as_corners([nl(u, v, mv) for u in np.linspace(U0, U1, 30)])
                       .set_stroke(spectral(0.6), 1.4, opacity=0.65))
            for i, (u, v) in enumerate(CELLS):
                c = spectral_n(i, 3)
                pts = [nl(a, b, mv) for a, b in
                       ([(u + DC * k / 8, v) for k in range(8)] + [(u + DC, v + DC * k / 8) for k in range(8)] +
                        [(u + DC - DC * k / 8, v + DC) for k in range(8)] + [(u, v + DC - DC * k / 8) for k in range(8)])]
                gr.add(Polygon(*pts, stroke_color=c, stroke_width=2.5, fill_color=c, fill_opacity=0.7))
            return gr

        ng = always_redraw(ngrid)
        self.play(FadeIn(ng), run_time=0.8)
        self.wait(2.0)
        self.play(m.animate.set_value(1.0), run_time=5.0)
        self.wait(2.0)
        self.play(m.animate.set_value(0.0), run_time=2.5)
        self.play(m.animate.set_value(1.0), run_time=2.5)
        rows = VGroup()
        for i, (u, v) in enumerate(CELLS):
            ratio = poly_area(cell_img(u, v)) / DC ** 2
            uc, vc = u + DC / 2, v + DC / 2
            rows.add(Text(f"ô tại ({uc:.2f}, {vc:.2f}): phóng {ratio:.2f} lần,  4(u² + v²) = {detJ(uc, vc):.2f}",
                          font=FONT, font_size=24, color=spectral_n(i, 3)))
        rows.arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(rows, 8.0).move_to([0, -3.6, 0])
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.5), run_time=2.0)
        self.swap("Ô nhỏ gần như hình bình hành.\nTỉ lệ phóng = |det J| tại chỗ đó", color=GOLD)
        self.wait(6.0)
        jt = Text("J = [[2u, −2v], [2v, 2u]],   det J = 4(u² + v²)", font=FONT, font_size=26, color=WHITE)
        fitw(jt, 8.0).move_to([0, -5.2, 0])
        self.play(FadeIn(jt, shift=UP * 0.1), run_time=0.8)
        self.wait(5.0)

        # ---------- tích phân Gauss ----------
        self.beat("gauss")
        ng.clear_updaters()
        self.play(FadeOut(VGroup(ng, rows, jt)), run_time=0.6)
        self.swap("Toạ độ cực: det J = r. Dùng nó tính\n∫∫ e^(−x² − y²) dx dy trên cả mặt phẳng", color=SUM_C)
        n_r = 28
        Rmax = 2.6
        rings = VGroup()
        for k in range(n_r):
            r0, r1 = k * Rmax / n_r, (k + 1) * Rmax / n_r
            rm = (r0 + r1) / 2
            val = np.exp(-rm * rm)
            rings.add(Annulus(inner_radius=r0 * GS, outer_radius=r1 * GS, fill_color=spectral(0.85 - 0.6 * val),
                              fill_opacity=0.15 + 0.75 * val, stroke_width=0).move_to(GC))
        self.play(LaggedStart(*[FadeIn(r) for r in rings], lag_ratio=0.08), run_time=3.0)
        self.swap("Cắt thành vành khăn: vành bán kính r có\ndiện tích ≈ 2πr·dr, độ cao e^(−r²)", color=SUM_C)
        bar_axis = VGroup(Line([-3.6, -3.9, 0], [3.6, -3.9, 0], color=DIM, stroke_width=1.4))
        BS = 7.2 / 3.6
        for v in (0, 1, 2, 3):
            bar_axis.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to([-3.6 + v * BS, -4.2, 0]))
        pi_x = -3.6 + np.pi * BS
        bar_axis.add(DashedLine([pi_x, -3.3, 0], [pi_x, -4.5, 0], dash_length=0.08, color=GOLD, stroke_width=1.6),
                     Text("π", font=FONT, font_size=26, color=GOLD).move_to([pi_x, -4.75, 0]))
        self.play(FadeIn(bar_axis), run_time=0.6)
        acc = ValueTracker(0.0)

        def bar():
            k = acc.get_value()
            tot = 0.0
            for j in range(int(k)):
                rm = (j + 0.5) * Rmax / n_r
                tot += np.exp(-rm * rm) * 2 * np.pi * rm * Rmax / n_r
            w = max(tot * BS, 1e-3)
            return VGroup(Rectangle(width=w, height=0.4, stroke_width=0, fill_color=SUM_C, fill_opacity=0.85)
                          .move_to([-3.6 + w / 2, -3.6, 0]),
                          Text(f"tổng = {tot:.4f}", font=FONT, font_size=26, color=SUM_C).move_to([0, -2.85, 0]))

        def ring_hi():
            k = int(acc.get_value())
            if k <= 0 or k > n_r:
                return VGroup()
            return rings[k - 1].copy().set_fill(GOLD, 0.9)

        br = always_redraw(bar)
        rh = always_redraw(ring_hi)
        self.add(br, rh)
        self.play(acc.animate.set_value(float(n_r)), run_time=12.0, rate_func=linear)
        rh.clear_updaters()
        self.remove(rh)
        self.play(flash([pi_x, -3.6, 0], color=GOLD, r_max=0.6), run_time=0.8)
        self.swap("Tổng tiến về π (vành xa gần như không góp).\n∫₀^∞ e^(−r²)·2πr dr = π", color=GOLD)
        self.wait(5.0)
        self.swap("Mà tích phân kép = (∫ e^(−x²) dx)².\nVậy ∫ e^(−x²) dx = √π ≈ 1.7725", color=GOLD)
        self.wait(6.0)

        br.clear_updaters()
        self.play(FadeOut(VGroup(rings, bar_axis, br)), run_time=0.6)

        # ---------- lưới cực: vì sao dx dy = r dr dθ ----------
        self.beat("polar_grid")
        self.swap("Vì sao toạ độ cực có thêm r? Uốn lưới chữ nhật (r, θ)\nthành lưới cực: ô ở xa tâm bị kéo dài theo r", color=spectral(0.6))
        pm = ValueTracker(0.0)
        PC, PK = np.array([0.0, 1.2, 0.0]), 1.15

        def pmap(r, th, mv):
            rect = np.array([-2.6 + r * 1.0, -1.2 + th * 0.55])
            pol = np.array([r * np.cos(th), r * np.sin(th)]) * PK
            q = (1 - mv) * rect + mv * pol
            return PC + np.array([q[0], q[1], 0.0])

        def pgrid():
            mv = pm.get_value()
            gr = VGroup()
            for r in np.linspace(0.0, 2.6, 14):
                gr.add(VMobject().set_points_as_corners([pmap(r, t, mv) for t in np.linspace(0, TAU, 60)]).set_stroke(spectral(0.3), 1.3, opacity=0.6))
            for t in np.linspace(0, TAU, 25):
                gr.add(VMobject().set_points_as_corners([pmap(r, t, mv) for r in np.linspace(0, 2.6, 20)]).set_stroke(spectral(0.6), 1.3, opacity=0.6))
            for k, (r0, t0) in enumerate(((0.4, 0.8), (1.2, 0.8), (2.0, 0.8))):
                dr, dt = 0.2, TAU / 24
                pts = ([pmap(r0 + dr * i / 6, t0, mv) for i in range(6)] + [pmap(r0 + dr, t0 + dt * i / 6, mv) for i in range(6)] +
                       [pmap(r0 + dr - dr * i / 6, t0 + dt, mv) for i in range(6)] + [pmap(r0, t0 + dt - dt * i / 6, mv) for i in range(6)])
                gr.add(Polygon(*pts, stroke_color=spectral_n(k, 3), stroke_width=2.5, fill_color=spectral_n(k, 3), fill_opacity=0.75))
            return gr

        pg = always_redraw(pgrid)
        self.play(FadeIn(pg), run_time=0.8)
        self.wait(1.5)
        self.play(pm.animate.set_value(1.0), run_time=6.0)
        ptxt = VGroup(*[Text(f"ô tại r = {r0 + 0.1:.1f}: diện tích ≈ r · dr · dθ = {r0 + 0.1:.1f} · dr · dθ", font=FONT, font_size=25,
                             color=spectral_n(k, 3)) for k, r0 in enumerate((0.4, 1.2, 2.0))]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(ptxt, 8.0).move_to([0, -3.4, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in ptxt], lag_ratio=0.5), run_time=1.8)
        self.swap("Cung tròn dài r·dθ, bề dày dr: ô cực có diện tích\nr dr dθ. Đó là |det J| = r", color=GOLD)
        self.wait(4.0)
        self.play(pm.animate.set_value(0.0), run_time=2.5)
        self.play(pm.animate.set_value(1.0), run_time=2.5)
        pg.clear_updaters()
        self.play(FadeOut(VGroup(pg, ptxt)), run_time=0.6)

        # ---------- ví dụ tính bằng toạ độ cực ----------
        self.beat("example")
        self.swap("Ví dụ: ∬ (x² + y²) dA trên hình tròn bán kính 2", color=WHITE)
        disk = VGroup(*[Annulus(inner_radius=k * 0.2 * PK, outer_radius=(k + 1) * 0.2 * PK, stroke_width=0,
                                fill_color=spectral(0.2 + 0.06 * k), fill_opacity=0.25 + 0.06 * k).move_to(PC) for k in range(10)])
        self.play(LaggedStart(*[FadeIn(m) for m in disk], lag_ratio=0.1), run_time=1.5)
        ex = VGroup(
            Text("x² + y² = r²,   dA = r dr dθ", font=FONT, font_size=29, color=WHITE),
            Text("θ từ 0 đến 2π, r từ 0 đến 2:  ∫∫ r² · r dr dθ", font=FONT, font_size=29, color=WHITE),
            Text("= 2π · (2⁴/4) = 8π ≈ 25,13", font=FONT, font_size=31, color=GOLD),
            Text("nửa cầu bán kính 2:  ∫∫ √(4 − r²) r dr dθ = 16π/3", font=FONT, font_size=28, color=spectral(0.6)),
        ).arrange(DOWN, buff=0.45).move_to([0, -3.5, 0])
        for m_ in ex:
            fitw(m_, 8.2)
            self.play(FadeIn(m_, shift=UP * 0.15), run_time=0.6)
            self.wait(2.8)
        self.wait(1.5)
        self.play(FadeOut(VGroup(disk, ex)), run_time=0.6)

        # ---------- định thức âm: lật hướng ----------
        self.beat("negative")
        self.swap("Định thức âm? Phép (u, v) ↦ (v, u) có det = −1:\nô bị lật mặt, nhưng diện tích vẫn giữ nguyên", color=spectral(0.95))
        fm_ = ValueTracker(0.0)
        FC = np.array([0.0, 1.0, 0.0])

        def flip_pts(p, mv):
            M = (1 - mv) * np.eye(2) + mv * np.array([[0.0, 1.0], [1.0, 0.0]])
            q = M @ np.array(p)
            return FC + 1.6 * np.array([q[0], q[1], 0.0])

        def fgrid():
            mv = fm_.get_value()
            gr = VGroup()
            for k in (-1, 0, 1, 2):
                gr.add(Line(flip_pts((k, -1), mv), flip_pts((k, 2), mv), color=spectral(0.3), stroke_width=1.4).set_opacity(0.6))
                gr.add(Line(flip_pts((-1, k), mv), flip_pts((2, k), mv), color=spectral(0.6), stroke_width=1.4).set_opacity(0.6))
            P = [flip_pts(p, mv) for p in ((0.2, 0.1), (1.2, 0.1), (1.2, 0.6), (0.2, 0.6))]
            gr.add(Polygon(*P, stroke_color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.3))
            # mũi tên vòng chỉ chiều đi quanh ô
            arc = [flip_pts((0.7 + 0.3 * np.cos(a), 0.35 + 0.15 * np.sin(a)), mv) for a in np.linspace(0.3, TAU - 0.3, 30)]
            gr.add(VMobject().set_points_smoothly(arc).set_stroke(WHITE, 3))
            gr.add(Arrow(arc[-3], arc[-1], buff=0, color=WHITE, stroke_width=3, tip_length=0.15))
            det = 1 - 2 * mv ** 2 if mv < 1 else -1.0
            det = float(np.linalg.det((1 - mv) * np.eye(2) + mv * np.array([[0.0, 1.0], [1.0, 0.0]])))
            gr.add(Text(f"det = {det:+.2f}".replace("-", "−").replace(".", ","), font=FONT, font_size=28,
                        color=GOLD if det >= 0 else spectral(0.95)).move_to([0, -2.6, 0]))
            return gr

        fg = always_redraw(fgrid)
        self.play(FadeIn(fg), run_time=0.8)
        self.play(fm_.animate.set_value(1.0), run_time=5.0)
        self.swap("Giữa chừng det = 0 (lưới dẹt thành đường),\nrồi âm: chiều đi quanh ô bị đảo. Vì vậy dùng |det J|", color=spectral(0.95))
        self.play(fm_.animate.set_value(0.5), run_time=2.0)
        self.wait(1.5)
        self.play(fm_.animate.set_value(1.0), run_time=2.0)
        self.wait(3.0)
        fg.clear_updaters()
        self.play(FadeOut(fg), run_time=0.6)

        # ---------- đổi biến u = x + y, v = x − y ----------
        self.beat("uv_sub")
        self.swap("Đổi biến khéo: u = x + y, v = y − x.\nMiền hình thoi |x| + |y| ≤ 1 thành hình vuông", color=WHITE)
        um = ValueTracker(0.0)
        UC = np.array([0.0, 1.0, 0.0])

        def ump(p, mv):
            # (u, v) -> (x, y) = ((u − v)/2, (u + v)/2): quay 45° và co 1/√2; nội suy theo góc để det luôn dương
            a = mv * PI / 4
            sc = 1 - mv * (1 - 1 / np.sqrt(2))
            q = sc * np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]) @ np.array(p)
            return UC + 1.5 * np.array([q[0], q[1], 0.0])

        def ugrid():
            mv = um.get_value()
            gr = VGroup()
            for k in np.linspace(-1, 1, 9):
                gr.add(Line(ump((k, -1), mv), ump((k, 1), mv), color=spectral(0.3), stroke_width=1.5).set_opacity(0.7))
                gr.add(Line(ump((-1, k), mv), ump((1, k), mv), color=spectral(0.6), stroke_width=1.5).set_opacity(0.7))
            gr.add(Polygon(*[ump(p, mv) for p in ((-1, -1), (1, -1), (1, 1), (-1, 1))], stroke_color=GOLD, stroke_width=3, fill_opacity=0))
            return gr

        ug = always_redraw(ugrid)
        self.play(FadeIn(ug), run_time=0.8)
        ul = always_redraw(lambda: Text("mặt phẳng (u, v): hình vuông 2 × 2, diện tích 4" if um.get_value() < 0.5
                                        else "mặt phẳng (x, y): hình thoi, diện tích 2", font=FONT, font_size=26, color=GOLD).move_to([0, -2.4, 0]))
        self.add(ul)
        self.wait(1.5)
        self.play(um.animate.set_value(1.0), run_time=4.0)
        uj = VGroup(Text("x = (u − v)/2,  y = (u + v)/2", font=FONT, font_size=27, color=WHITE),
                    Text("det J = 1/4 + 1/4 = 1/2  ⇒  dx dy = ½ du dv", font=FONT, font_size=27, color=GOLD),
                    Text("∬ (x + y)² dA = ∫∫ u² · ½ du dv = ½ · (2/3) · 2 = 2/3", font=FONT, font_size=27, color=spectral(0.6)),
                    Text("chọn u, v theo hình dạng miền hoặc theo hàm cần tích phân", font=FONT, font_size=25, color=DIM)).arrange(DOWN, buff=0.3).move_to([0, -4.1, 0])
        for m_ in uj:
            fitw(m_, 8.2)
            self.play(FadeIn(m_, shift=UP * 0.1), run_time=0.6)
            self.wait(2.4)
        self.wait(1.5)
        ug.clear_updaters()
        ul.clear_updaters()
        self.play(FadeOut(VGroup(ug, ul, uj)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("dx dy = |det J| du dv", GOLD),
            ("tuyến tính: mọi ô phóng đúng |det A| lần", WHITE),
            ("cực: dx dy = r dr dθ", spectral(0.6)),
            ("∫ e^(−x²) dx = √π  (trên cả trục số)", SUM_C),
            ("det âm: lật hướng, nên lấy trị tuyệt đối", spectral(0.95))]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: (u, v) ↦ (2u, 3v) biến đường tròn đơn vị\nthành elip. Diện tích elip là bao nhiêu?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
