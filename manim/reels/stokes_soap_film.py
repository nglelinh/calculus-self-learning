"""Reel stokes-soap-film (chương 15, bài 15_04): nhiều màng xà phòng căng trên cùng một vòng dây,
thông lượng của curl F qua màng nào cũng bằng lưu số ∮ F · dr trên vòng dây.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching stokes_soap_film.py StokesSoapFilm
F = (−y, x, 0), curl F = (0, 0, 2), vòng dây x² + y² = 1: ∮ = 2π. Không có fx3d.py: lưới dây chiếu trực giao tự viết.
Lời dẫn và mốc giây: vo_scripts_stokes_soap_film.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

S3, C3 = 2.2, np.array([0.0, 1.0, 0.0])
WIRE_C = GOLD
FILM_C = spectral(0.55)
CURL_C = RED
NRAD, NANG = 8, 24


def film_z(r, th, h, w):
    return h * (1 - r * r) * (1 + w * np.cos(3 * th))


def flux(h, w, n=240):
    """thông lượng của curl F = (0, 0, 2) qua mặt z = film_z, pháp tuyến hướng lên (tính số)."""
    rs = (np.arange(n) + 0.5) / n
    ts = (np.arange(n) + 0.5) / n * 2 * np.pi
    R, T = np.meshgrid(rs, ts)
    e = 1e-6
    def P(r, t):
        z = film_z(r, t, h, w)
        return np.stack([r * np.cos(t), r * np.sin(t), z])
    Pr = (P(R + e, T) - P(R - e, T)) / (2 * e)
    Pt = (P(R, T + e) - P(R, T - e)) / (2 * e)
    N = np.cross(Pr, Pt, axis=0)
    return float(np.sum(2 * N[2]) * (1 / n) * (2 * np.pi / n))


# kiểm tra số liệu: ∮ (−y dx + x dy) trên đường tròn đơn vị = 2π; mọi màng cho cùng 2π
ts = np.linspace(0, 2 * np.pi, 100001)
circ = np.trapezoid(np.sin(ts) ** 2 + np.cos(ts) ** 2, ts)
assert abs(circ - 2 * np.pi) < 1e-9
for h, w in ((0, 0), (0.8, 0), (1.4, 0), (1.0, 0.35)):
    assert abs(flux(h, w) - 2 * np.pi) < 1e-3
# câu đố: mặt kín (không biên) → thông lượng curl = 0


class StokesSoapFilm(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Stokes: màng xà phòng", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một vòng dây tròn đặt trong dòng nước xoáy\nF = (−y, x, 0)", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(0.3), ValueTracker(0.42)
        h, w = ValueTracker(0.0), ValueTracker(0.0)
        fo = ValueTracker(0.0)      # độ hiện của màng

        def pr(x, y, z):
            a, e_ = az.get_value(), el.get_value()
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e_) + z * np.cos(e_), 0.0])

        def wire(u=1.0):
            return VMobject().set_points_as_corners([pr(np.cos(t), np.sin(t), 0) for t in np.linspace(0, 2 * np.pi * u, 120)])

        dr = ValueTracker(0.0)
        wr = always_redraw(lambda: wire(max(dr.get_value(), 1e-3)).set_stroke(WIRE_C, 5))
        pen = glow_dot(color=GOLD, radius=0.06, halo=0.25).add_updater(
            lambda m: m.move_to(pr(np.cos(2 * np.pi * dr.get_value()), np.sin(2 * np.pi * dr.get_value()), 0)))

        def flow():
            gr = VGroup()
            for rr in (0.45, 1.0, 1.45):
                for k in range(10 if rr > 0.5 else 6):
                    t = k * 2 * np.pi / (10 if rr > 0.5 else 6) + 0.4 * az.get_value()
                    p = np.array([rr * np.cos(t), rr * np.sin(t), -0.0])
                    v = np.array([-p[1], p[0], 0]) * 0.22
                    a, b = pr(*p), pr(*(p + v))
                    gr.add(Arrow(a, b, buff=0, color=spectral(0.75), stroke_width=2.4,
                                 max_tip_length_to_length_ratio=0.35).set_opacity(0.55))
            return gr

        fl = always_redraw(flow)
        self.add(fl, wr, pen)
        self.play(dr.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        pen.clear_updaters()
        self.remove(pen)
        self.wait(3.0)

        # ---------- lưu số ----------
        self.beat("circulation")
        self.swap("Đi một vòng trên dây, cộng F · dr:\nđó là lưu số, nước đẩy ta đi bao nhiêu", color=GOLD)
        cu = ValueTracker(0.0)
        bead = glow_dot(color=WHITE, radius=0.07, halo=0.28).add_updater(
            lambda m: m.move_to(pr(np.cos(2 * np.pi * cu.get_value()), np.sin(2 * np.pi * cu.get_value()), 0)))
        tr = comet_trail(lambda s: pr(np.cos(2 * np.pi * s), np.sin(2 * np.pi * s), 0), cu, color=WHITE, length=0.08)
        rd = always_redraw(lambda: Text(f"∮ F · dr = {2 * np.pi * cu.get_value():.3f}", font=FONT, font_size=30, color=GOLD)
                           .move_to([0, -3.0, 0]))
        self.add(tr, bead, rd)
        self.play(cu.animate.set_value(1.0), az.animate.increment_value(0.4), run_time=10.0, rate_func=linear)
        self.play(flash(bead.get_center(), color=GOLD, r_max=0.6), run_time=0.7)
        self.swap("Lưu số = 2π ≈ 6.283", color=GOLD)
        self.wait(4.0)
        for m in (bead, tr):
            m.clear_updaters()
        self.remove(bead, tr)
        rd.clear_updaters()

        # ---------- màng phẳng ----------
        self.beat("flat")
        self.swap("Căng một màng xà phòng phẳng trên vòng dây.\ncurl F = (0, 0, 2): mũi tên đỏ xuyên màng", color=FILM_C)

        def film():
            gr = VGroup()
            hv, wv, op = h.get_value(), w.get_value(), fo.get_value()
            for i in range(1, NRAD + 1):
                r = i / NRAD
                gr.add(VMobject().set_points_as_corners([pr(r * np.cos(t), r * np.sin(t), film_z(r, t, hv, wv))
                                                         for t in np.linspace(0, 2 * np.pi, 60)]).set_stroke(FILM_C, 1.4, opacity=0.7 * op))
            for j in range(NANG):
                t = j * 2 * np.pi / NANG
                gr.add(VMobject().set_points_as_corners([pr(r * np.cos(t), r * np.sin(t), film_z(r, t, hv, wv))
                                                         for r in np.linspace(0, 1, 14)]).set_stroke(FILM_C, 1.2, opacity=0.55 * op))
            for r, t in ((0.0, 0.0), (0.55, 0.3), (0.55, 2.4), (0.55, 4.5)):
                z = film_z(r, t, hv, wv)
                a = pr(r * np.cos(t), r * np.sin(t), z)
                b = pr(r * np.cos(t), r * np.sin(t), z + 0.45)
                gr.add(Arrow(a, b, buff=0, color=CURL_C, stroke_width=4, max_tip_length_to_length_ratio=0.3).set_opacity(op))
            return gr

        fm = always_redraw(film)
        self.add(fm)
        self.play(fo.animate.set_value(1.0), run_time=2.0)
        frd = always_redraw(lambda: Text(f"thông lượng curl F qua màng = {flux(h.get_value(), w.get_value(), 60):.3f}",
                                         font=FONT, font_size=26, color=FILM_C).move_to([0, -3.8, 0]))
        self.add(frd)
        self.play(az.animate.increment_value(0.6), run_time=5.0)
        self.swap("Thông lượng của curl qua màng phẳng:\n2 × diện tích π = 2π. Bằng đúng lưu số!", color=FILM_C)
        self.wait(5.0)

        # ---------- thổi phồng ----------
        self.beat("bubble")
        self.swap("Thổi màng phồng lên thành bong bóng.\nVòng dây (biên) giữ nguyên…", color=FILM_C)
        self.play(h.animate.set_value(0.8), az.animate.increment_value(0.5), run_time=5.0)
        self.play(h.animate.set_value(1.4), el.animate.set_value(0.3), run_time=5.0)
        self.swap("…thông lượng vẫn 6.283. Màng to hơn,\nnhưng curl xuyên xiên nên bù trừ vừa khít", color=FILM_C)
        self.wait(4.0)
        self.play(h.animate.set_value(1.0), w.animate.set_value(0.35), az.animate.increment_value(0.8), run_time=6.0)
        self.swap("Màng méo kiểu gì cũng vậy: chỉ biên\nquyết định thông lượng của curl", color=GOLD)
        self.wait(5.0)
        self.play(h.animate.set_value(-0.9), w.animate.set_value(0.0), run_time=5.0)
        self.swap("Cả màng võng xuống dưới: vẫn 2π", color=FILM_C)
        self.wait(4.0)

        # ---------- vì sao ----------
        self.beat("why")
        self.play(h.animate.set_value(0.0), el.animate.set_value(1.45), az.animate.set_value(0.0), run_time=3.0)
        self.swap("Nhìn từ trên: chia màng thành ô nhỏ.\nLưu số các ô kề nhau triệt tiêu ở cạnh chung", color=WHITE)
        cells = VGroup()
        for i in range(1, 4):
            for j in range(8):
                r0, r1 = (i - 1) / 3, i / 3
                t0, t1 = j * np.pi / 4, (j + 1) * np.pi / 4
                pts = ([pr(r0 * np.cos(t), r0 * np.sin(t), 0) for t in np.linspace(t0, t1, 6)] +
                       [pr(r1 * np.cos(t), r1 * np.sin(t), 0) for t in np.linspace(t1, t0, 6)])
                c = spectral_n((i * 8 + j) % 6, 6)
                cells.add(Polygon(*pts, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.18))
        self.play(LaggedStart(*[Create(c) for c in cells], lag_ratio=0.04), run_time=3.0)
        self.wait(3.0)
        self.swap("Chỉ còn lại các cạnh nằm trên vòng dây:\ntổng = lưu số quanh biên", color=GOLD)
        self.play(cells.animate.set_fill(opacity=0.05).set_stroke(opacity=0.25), run_time=1.5)
        self.play(flash(pr(1, 0, 0), color=GOLD, r_max=0.6), run_time=0.8)
        self.wait(4.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (fm, frd, fl, wr):
            m.clear_updaters()
        self.play(FadeOut(VGroup(fm, frd, fl, cells, rd)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("Stokes:  ∬_S (curl F) · n dS = ∮_∂S F · dr", GOLD),
            ("F = (−y, x, 0):  curl F = (0, 0, 2)", CURL_C),
            ("mọi màng có biên là vòng tròn: 2π", FILM_C),
            ("chỉ biên ∂S quyết định, không phải hình dạng S", WHITE)]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.6, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(13.0)
        self.beat("puzzle")
        self.swap("Đố bạn: thổi bong bóng thành mặt cầu kín\n(không còn biên). Thông lượng curl bằng bao nhiêu?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
