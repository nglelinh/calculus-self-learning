"""Reel surface-and-level-curves (chương 10, bài 10_01): mặt z = f(x, y) bị mặt phẳng ngang cắt, đường mức in xuống bản đồ.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching surface_and_level_curves.py SurfaceAndLevelCurves
Không có fx3d.py: mặt vẽ dạng lưới dây bằng phép chiếu trực giao tự viết (góc phương vị + góc ngẩng, camera = tracker).
Đường mức tính bằng marching squares. Lời dẫn và mốc giây: vo_scripts_surface_and_level_curves.py.
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

D = 2.2                         # miền [-D, D]²
S3, C3 = 1.0, np.array([0.0, 1.35, 0.0])     # khung 3D
SM, CM = 0.84, np.array([0.0, -3.75, 0.0])   # bản đồ đường mức
NG = 56
LEVELS = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4]


def hill(x, y):
    return 1.6 * np.exp(-((x - 0.8) ** 2 + (y - 0.3) ** 2) / 0.6) + 1.0 * np.exp(-((x + 1.0) ** 2 + (y + 0.7) ** 2) / 0.5)


def saddle(x, y):
    return 0.8 + 0.3 * (x * x - y * y)


GX = np.linspace(-D, D, NG)
XX, YY = np.meshgrid(GX, GX)
ZH, ZS = hill(XX, YY), saddle(XX, YY)
# kiểm tra số liệu: đỉnh cao ≈ 1.6 gần (0.8, 0.3), đỉnh thấp ≈ 1.0 gần (−1, −0.7)
assert 1.55 < ZH.max() < 1.7 and abs(hill(-1.0, -0.7) - 1.0) < 0.05
assert abs(saddle(0, 0) - 0.8) < 1e-12
# câu đố: f = x² + y², mức c = 1, 2, 3, 4 có bán kính √c: 1, 1.414, 1.732, 2 (không cách đều)
assert np.allclose(np.sqrt([1, 2, 3, 4]), [1, 1.41421356, 1.73205081, 2])


def cone(x, y):
    return 0.5 * np.hypot(x, y)


def plane(x, y):
    return 0.8 + 0.25 * x + 0.15 * y


def egg(x, y):
    return 0.8 + 0.45 * np.sin(1.4 * x) * np.cos(1.4 * y)


def egg_grad(x, y):
    return np.array([0.63 * np.cos(1.4 * x) * np.cos(1.4 * y), -0.63 * np.sin(1.4 * x) * np.sin(1.4 * y)])


ZC, ZP, ZE = cone(XX, YY), plane(XX, YY), egg(XX, YY)
assert np.allclose(np.array([0.25, 0.5, 0.75, 1.0]) / 0.5, [0.5, 1.0, 1.5, 2.0])      # nón: bán kính cách đều 0.5
assert ZC.max() < 1.6 and -0.1 < ZP.min() and ZP.max() < 1.7 and 0.34 < ZE.min() and ZE.max() < 1.26
_h = 1e-6
for _x, _y in ((0.5, 0.4), (-0.6, 0.3), (1.6, 1.2)):
    _g = np.array([(egg(_x + _h, _y) - egg(_x - _h, _y)), (egg(_x, _y + _h) - egg(_x, _y - _h))]) / (2 * _h)
    assert np.allclose(_g, egg_grad(_x, _y), atol=1e-6)
ZST = {"A": ZH, "B": ZS}


def mix(m):
    return (1 - m) * ZST["A"] + m * ZST["B"]


def march(Z, c):
    """các đoạn thẳng (x0, y0, x1, y1) của đường mức Z = c."""
    segs = []
    n = Z.shape[0]
    h = GX[1] - GX[0]
    above = Z > c
    for i in range(n - 1):
        for j in range(n - 1):
            a, b, cc, d = above[i, j], above[i, j + 1], above[i + 1, j + 1], above[i + 1, j]
            if a == b == cc == d:
                continue
            z = (Z[i, j], Z[i, j + 1], Z[i + 1, j + 1], Z[i + 1, j])
            P = ((GX[j], GX[i]), (GX[j + 1], GX[i]), (GX[j + 1], GX[i + 1]), (GX[j], GX[i + 1]))
            pts = []
            for k in range(4):
                k2 = (k + 1) % 4
                if (z[k] > c) != (z[k2] > c):
                    t = (c - z[k]) / (z[k2] - z[k])
                    pts.append((P[k][0] + t * (P[k2][0] - P[k][0]), P[k][1] + t * (P[k2][1] - P[k][1])))
            if len(pts) == 2:
                segs.append((*pts[0], *pts[1]))
            elif len(pts) == 4:
                segs.append((*pts[0], *pts[1]))
                segs.append((*pts[2], *pts[3]))
    return segs


def seg_mob(pairs, color, width, opacity=1.0):
    """một VMobject nhiều đường con rời nhau (mỗi đoạn một đường bậc ba thẳng)."""
    m = VMobject()
    if not pairs:
        return m.set_points_as_corners([ORIGIN, ORIGIN + RIGHT * 1e-4]).set_stroke(color, 0)
    arr = []
    for a, b in pairs:
        arr += [a, a + (b - a) / 3, a + 2 * (b - a) / 3, b]
    m.set_points(np.array(arr))
    return m.set_stroke(color, width, opacity)


class SurfaceAndLevelCurves(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Mặt cong và đường mức", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Hàm hai biến z = f(x, y): mỗi điểm (x, y)\ncó một độ cao. Ta được một ngọn đồi", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(0.6), ValueTracker(0.5)
        grow, morph = ValueTracker(0.0), ValueTracker(0.0)
        lev = ValueTracker(-1.0)          # độ cao mặt cắt; < 0: ẩn

        def pr(x, y, z):
            a, e = az.get_value(), el.get_value()
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e) + z * np.cos(e), 0.0])

        def Z():
            return mix(morph.get_value()) * grow.get_value()

        def surface():
            z = Z()
            gr = VGroup()
            step = 4
            for i in range(0, NG, step):
                gr.add(VMobject().set_points_as_corners([pr(GX[j], GX[i], z[i, j]) for j in range(NG)])
                       .set_stroke(spectral(0.15 + 0.6 * i / NG), 1.4, opacity=0.75))
            for j in range(0, NG, step):
                gr.add(VMobject().set_points_as_corners([pr(GX[j], GX[i], z[i, j]) for i in range(NG)])
                       .set_stroke(spectral(0.15 + 0.6 * j / NG), 1.4, opacity=0.75))
            return gr

        def cut():
            c = lev.get_value()
            gr = VGroup()
            if c < 0:
                return gr.add(VMobject().set_points_as_corners([C3, C3 + RIGHT * 1e-4]).set_stroke(WHITE, 0))
            corners = [pr(x, y, c) for x, y in ((-D, -D), (D, -D), (D, D), (-D, D))]
            gr.add(Polygon(*corners, stroke_color=GOLD, stroke_width=1.2, fill_color=GOLD, fill_opacity=0.12))
            segs = march(Z(), c)
            gr.add(seg_mob([(pr(s[0], s[1], c), pr(s[2], s[3], c)) for s in segs], GOLD, 4.0))
            gr.add(seg_mob([(CM + SM * np.array([s[0], s[1], 0]), CM + SM * np.array([s[2], s[3], 0])) for s in segs], GOLD, 3.0))
            return gr

        frame_map = Square(side_length=2 * D * SM, stroke_color=DIM, stroke_width=1.4).move_to(CM)
        map_lab = Text("bản đồ nhìn từ trên xuống", font=FONT, font_size=22, color=DIM).next_to(frame_map, DOWN, buff=0.15)
        surf = always_redraw(surface)
        self.add(surf)
        self.play(grow.animate.set_value(1.0), az.animate.set_value(1.1), run_time=4.0)
        self.play(az.animate.set_value(1.7), run_time=4.0, rate_func=linear)
        self.play(az.animate.set_value(2.1), run_time=2.0, rate_func=linear)

        # ---------- cắt ngang ----------
        self.beat("slice")
        self.swap("Cắt bằng mặt phẳng nằm ngang z = c:\nvết cắt là một đường mức", color=GOLD)
        ct = always_redraw(cut)
        self.add(ct)
        self.play(FadeIn(frame_map), FadeIn(map_lab), lev.animate.set_value(0.2), run_time=1.5)
        stamps = VGroup()
        self.add(stamps)
        for k, c in enumerate(LEVELS):
            self.play(lev.animate.set_value(c), az.animate.increment_value(0.18), run_time=2.0 if k < 3 else 1.4)
            col = spectral(0.1 + 0.8 * k / (len(LEVELS) - 1))
            segs = march(ZH, c)
            st = seg_mob([(CM + SM * np.array([s[0], s[1], 0]), CM + SM * np.array([s[2], s[3], 0])) for s in segs], col, 2.4)
            stamps.add(st)
            self.play(flash(CM + SM * np.array([0.8, 0.3, 0]) if c > 1.0 else CM, color=col, r_max=0.3), run_time=0.4)
            self.wait(0.8)
            if k == 2:
                self.swap("Mỗi độ cao c in xuống bản đồ một đường.\nBước cao độ đều: 0.2, 0.4, 0.6 …", color=GOLD)
            if k == 4:
                self.swap("Trên 1.0 chỉ còn đỉnh cao:\nđường mức thu thành một vòng nhỏ", color=GOLD)
        self.play(lev.animate.set_value(1.58), run_time=1.5)
        self.play(lev.animate.set_value(-1.0), run_time=0.01)
        self.wait(2.5)

        # ---------- nhìn từ trên xuống ----------
        self.beat("topdown")
        self.swap("Nâng camera lên thẳng đứng: mặt cong\nhoá thành chính bản đồ đường mức", color=spectral(0.6))
        ghost = always_redraw(lambda: VGroup(*[seg_mob([(pr(*((p - CM)[:2] / SM), c), pr(*((q - CM)[:2] / SM), c))
                                                         for p, q in zip(m.get_points()[0::4], m.get_points()[3::4])],
                                                        m.get_stroke_color(), 2.2)
                                                for m, c in zip(stamps, LEVELS)]))
        self.add(ghost)
        self.play(el.animate.set_value(np.pi / 2 - 0.02), az.animate.set_value(2 * np.pi), run_time=6.0)
        self.wait(4.0)
        self.play(el.animate.set_value(0.5), az.animate.set_value(2 * np.pi + 0.7), run_time=4.0)
        self.wait(2.0)

        # ---------- người leo núi ----------
        self.beat("hike")
        self.swap("Đường mức sít nhau = dốc đứng.\nThưa ra = thoai thoải", color=spectral(0.3))
        u = ValueTracker(0.0)

        def path_xy(t):
            return np.array([-2.0 + 2.8 * t, -1.6 + 1.9 * t])

        def hiker3():
            x, y = path_xy(u.get_value())
            return pr(x, y, hill(x, y))

        def hiker2():
            x, y = path_xy(u.get_value())
            return CM + SM * np.array([x, y, 0])

        d3 = glow_dot(color=WHITE, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(hiker3()))
        d2 = glow_dot(color=WHITE, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(hiker2()))
        t3 = comet_trail(lambda t: pr(*path_xy(t), hill(*path_xy(t))), u, color=WHITE, length=0.25)
        t2 = comet_trail(lambda t: CM + SM * np.array([*path_xy(t), 0]), u, color=WHITE, length=0.25)
        rd = always_redraw(lambda: Text(f"độ cao z = {hill(*path_xy(u.get_value())):.2f}", font=FONT, font_size=26,
                                        color=WHITE).move_to([2.6, -1.55, 0]))
        self.add(t3, t2, d3, d2, rd)
        self.play(u.animate.set_value(1.0), az.animate.increment_value(0.5), run_time=12.0, rate_func=linear)
        self.wait(3.5)
        for m in (d3, d2, t3, t2, rd):
            m.clear_updaters()
        self.play(FadeOut(VGroup(d3, d2, t3, t2, rd)), run_time=0.6)

        # ---------- yên ngựa ----------
        self.beat("saddle")
        self.swap("Đổi hàm: z = 0.8 + 0.3(x² − y²), yên ngựa.\nĐường mức thành các hyperbol", color=spectral(0.85))
        ghost.clear_updaters()
        self.play(FadeOut(ghost), FadeOut(stamps), run_time=0.6)
        self.play(morph.animate.set_value(1.0), run_time=4.0)
        stamps2 = VGroup()
        self.add(stamps2)
        for k, c in enumerate([0.2, 0.5, 0.8, 1.1, 1.4]):
            self.play(lev.animate.set_value(c), az.animate.increment_value(0.2), run_time=1.3)
            self.wait(0.8)
            col = spectral(0.1 + 0.8 * k / 4)
            segs = march(ZS, c)
            stamps2.add(seg_mob([(CM + SM * np.array([s[0], s[1], 0]), CM + SM * np.array([s[2], s[3], 0])) for s in segs], col, 2.4))
        self.play(lev.animate.set_value(-1.0), run_time=0.01)
        self.swap("Mức c = 0.8 đi qua điểm yên ngựa:\nhai đường thẳng cắt nhau", color=spectral(0.85))
        self.wait(5.0)

        # ---------- thêm vài mặt: nón, mặt phẳng, khay trứng ----------
        def to_map(segs, col, w=2.4):
            return seg_mob([(CM + SM * np.array([s[0], s[1], 0]), CM + SM * np.array([s[2], s[3], 0])) for s in segs], col, w)

        def new_surface(Znew, levels, cap1, cap2, col_c, old_stamps):
            self.swap(cap1, color=col_c)
            self.play(FadeOut(old_stamps), run_time=0.6)
            ZST["A"], ZST["B"] = mix(1.0), Znew
            morph.set_value(0.0)
            self.play(morph.animate.set_value(1.0), az.animate.increment_value(0.3), run_time=3.0)
            st_ = VGroup()
            self.add(st_)
            for k, c in enumerate(levels):
                self.play(lev.animate.set_value(c), az.animate.increment_value(0.15), run_time=1.3)
                self.wait(0.6)
                st_.add(to_map(march(Znew, c), spectral(0.1 + 0.8 * k / max(len(levels) - 1, 1))))
            self.play(lev.animate.set_value(-1.0), run_time=0.01)
            self.swap(cap2, color=col_c)
            self.wait(4.5)
            return st_

        self.beat("cone")
        stamps3 = new_surface(ZC, [0.25, 0.5, 0.75, 1.0],
                              "Mặt nón z = 0.5 √(x² + y²):\nđường mức là các đường tròn",
                              "Các vòng tròn cách đều nhau 0.5:\nđộ dốc như nhau ở mọi nơi trên sườn nón", spectral(0.45), stamps2)
        self.beat("plane")
        stamps4 = new_surface(ZP, [0.2, 0.5, 0.8, 1.1, 1.4],
                              "Mặt phẳng nghiêng z = 0.8 + 0.25x + 0.15y:\nđường mức là các đường thẳng song song",
                              "Song song và cách đều: mặt phẳng dốc\ny hệt nhau ở mọi điểm, cùng một hướng", spectral(0.7), stamps3)
        self.beat("egg")
        stamps5 = new_surface(ZE, [0.5, 0.65, 0.8, 0.95, 1.1],
                              "Khay trứng z = 0.8 + 0.45 sin(1.4x) cos(1.4y):\nnhiều đỉnh, nhiều hố, nhiều yên ngựa",
                              "Quanh đỉnh và hố: vòng kín. Mức 0.8 là lưới\nđường thẳng cắt nhau tại các điểm yên ngựa", spectral(0.95), stamps4)

        # ---------- hướng dốc nhất vuông góc đường mức ----------
        self.beat("perp")
        self.swap("Hướng lên dốc nhất (mũi tên) luôn\nvuông góc với đường mức đi qua điểm đó", color=GOLD)
        arrows = VGroup()
        for x, y in ((0.5, 0.4), (-0.6, 0.3), (0.6, -1.0), (-1.5, -0.5), (1.6, 1.2), (0.2, 1.6), (-1.2, 1.5), (1.7, -0.4)):
            g = egg_grad(x, y)
            g = g / np.linalg.norm(g)
            p0 = CM + SM * np.array([x, y, 0])
            arrows.add(Arrow(p0, p0 + 0.55 * np.array([g[0], g[1], 0]), buff=0, color=GOLD, stroke_width=4, max_tip_length_to_length_ratio=0.3))
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), run_time=3.0)
        self.wait(4.0)
        self.swap("Đi dọc đường mức thì độ cao không đổi;\nđi vuông góc với nó thì độ cao đổi nhanh nhất", color=GOLD)
        self.wait(5.0)
        self.play(FadeOut(VGroup(arrows, stamps5)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        surf.clear_updaters()
        ct.clear_updaters()
        self.play(FadeOut(VGroup(surf, ct)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("đồ thị: mặt z = f(x, y) trong không gian", WHITE),
            ("đường mức: {(x, y) : f(x, y) = c}", GOLD),
            ("mức cách đều, đường sít nhau ⇒ dốc", spectral(0.3)),
            ("đồi: vòng kín quanh đỉnh; yên ngựa: hyperbol", spectral(0.85)),
            ("nón: vòng tròn cách đều; mặt phẳng: đường thẳng song song", spectral(0.45)),
            ("hướng dốc nhất ⟂ đường mức", GOLD)]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.4, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(12.0)
        self.beat("puzzle")
        self.swap("Đố bạn: f = x² + y², các mức c = 1, 2, 3, 4\ncó cách đều nhau trên bản đồ không?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
