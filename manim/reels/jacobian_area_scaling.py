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

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        br.clear_updaters()
        self.play(FadeOut(VGroup(rings, bar_axis, br)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("dx dy = |det J| du dv", GOLD),
            ("tuyến tính: mọi ô phóng đúng |det A| lần", WHITE),
            ("cực: dx dy = r dr dθ", spectral(0.6)),
            ("∫ e^(−x²) dx = √π  (trên cả trục số)", SUM_C)]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(12.0)
        self.beat("puzzle")
        self.swap("Đố bạn: (u, v) ↦ (2u, 3v) biến đường tròn đơn vị\nthành elip. Diện tích elip là bao nhiêu?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
