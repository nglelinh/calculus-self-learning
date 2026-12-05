"""Reel graph-transform (chương 0, bài 00_02): bốn núm vặn điều khiển y = a·sin(b(x − c)) + d, rồi hợp hàm.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching graph_transform.py GraphTransform
Mỗi núm là một phép biến đổi: d dịch lên xuống, c dịch ngang, b co giãn ngang (chu kỳ 2π/b), a co giãn dọc và lật.
Sau đó hợp hàm: sin(x²) khác (sin x)², và sin|x| đối xứng. Lời dẫn và mốc giây: vo_scripts_graph_transform.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

OC = np.array([0.0, 1.9, 0.0])
SX, SY = 4.0 / (2 * np.pi), 0.75          # x ∈ [−2π, 2π] → rộng 8; y × 0.75
XR = 2 * np.pi
KN = {"a": (-2.0, 2.0, spectral(1.0), "a  (cao)"), "b": (0.25, 3.0, spectral(0.62), "b  (nhịp)"),
      "c": (-np.pi, np.pi, spectral(0.35), "c  (ngang)"), "d": (-1.5, 1.5, spectral(0.1), "d  (dọc)")}
ROWS = {"a": -2.15, "b": -3.05, "c": -3.95, "d": -4.85}
TX0, TX1 = -1.2, 2.9
CUR_C = GOLD


def P(x, y):
    return OC + np.array([x * SX, y * SY, 0.0])


def f(x, a, b, c, d):
    return a * np.sin(b * (x - c)) + d


# kiểm tra số liệu
xs = np.linspace(-5, 5, 101)
assert np.allclose(f(xs, 1, 1, np.pi / 2, 0), -np.cos(xs))                        # dịch π/2 sang phải: −cos
assert np.allclose(f(xs + 4 * np.pi, 1, 0.5, 0, 0), f(xs, 1, 0.5, 0, 0))          # b = 0.5: chu kỳ 4π
assert np.allclose(f(xs, -1, 1, 0, 0), np.sin(-xs))                              # a = −1: lật, sin lẻ
assert np.allclose(np.sin(2 * xs - np.pi), f(xs, 1, 2, np.pi / 2, 0))             # câu đố: dịch π/2, không phải π
assert not np.allclose(np.sin(xs ** 2), np.sin(xs) ** 2)
assert np.allclose(np.abs(np.sin(xs)), np.where(np.sin(xs) >= 0, np.sin(xs), -np.sin(xs)))
_tg = lambda x: 1.5 * np.sin(2 * (x - np.pi / 4)) - 0.5                           # đọc tham số
assert abs(_tg(np.pi / 2) - 1.0) < 1e-12 and abs(_tg(np.pi / 4) + 0.5) < 1e-12 and np.allclose(_tg(xs + np.pi), _tg(xs))
assert abs(np.log(3.3) - 1.194) < 1e-3


def curve(fn, color, width=3.2, x0=-XR, x1=XR, n=400, clip=3.3):
    pts = []
    for x in np.linspace(x0, x1, n):
        y = float(np.clip(fn(x), -clip, clip))
        pts.append(P(x, y))
    core = VMobject().set_points_as_corners(pts).set_stroke(color, width)
    halo = core.copy().set_stroke(color, width * 4, opacity=0.18)
    return VGroup(halo, core)


def curve_cut(fn, color, width=3.2, n=500, lim=3.3):
    pts = [P(x, fn(x)) for x in np.linspace(-XR, XR, n) if abs(fn(x)) <= lim]
    core = VMobject().set_points_as_corners(pts).set_stroke(color, width)
    halo = core.copy().set_stroke(color, width * 4, opacity=0.18)
    return VGroup(halo, core)


def sg(v):
    return ("+ " if v >= 0 else "− ") + f"{abs(v):.2f}"


class GraphTransform(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def turn(self, *pairs, rt=2.0):
        self.play(*[self.k[n].animate.set_value(v) for n, v in pairs], run_time=rt, rate_func=smooth)

    def construct(self):
        add_bg(self)
        title = Text("Biến đổi đồ thị", font=TITLE_FONT, font_size=44, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một đồ thị sin, bốn núm vặn.\nMỗi núm là một phép biến đổi", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axes = VGroup(Line(P(-XR, 0), P(XR, 0), color=DIM, stroke_width=1.4),
                      Line(P(0, -3.0), P(0, 3.3), color=DIM, stroke_width=1.4))
        for k, lab in ((-2, "−2π"), (-1, "−π"), (1, "π"), (2, "2π")):
            axes.add(Line(P(k * np.pi, -0.1), P(k * np.pi, 0.1), color=DIM, stroke_width=1.4))
            axes.add(Text(lab, font=FONT, font_size=19, color=DIM).move_to(P(k * np.pi, 0) + DOWN * 0.3 + RIGHT * 0.22))
        for yv in (-2, -1, 1, 2):
            axes.add(Line(P(0, yv) + LEFT * 0.06, P(0, yv) + RIGHT * 0.06, color=DIM, stroke_width=1.4))
            axes.add(Text(str(yv).replace("-", "−"), font=FONT, font_size=17, color=DIM).move_to(P(0, yv) + LEFT * 0.3))
        self.play(FadeIn(axes), run_time=0.8)

        # bút sáng vẽ sin x
        u = ValueTracker(-XR)
        pen_c = always_redraw(lambda: curve(np.sin, CUR_C, x1=max(u.get_value(), -XR + 1e-3), n=200))
        pen = always_redraw(lambda: glow_dot(P(u.get_value(), np.sin(u.get_value())), color=CUR_C, radius=0.045, halo=0.2))
        self.add(pen_c, pen)
        self.play(u.animate.set_value(XR), run_time=4.0, rate_func=linear)
        self.remove(pen)
        pen_c.clear_updaters()
        ghost = curve(np.sin, DIM, width=1.6).set_stroke(opacity=0.45)
        self.add(ghost)

        # bốn núm
        self.k = {"a": ValueTracker(1.0), "b": ValueTracker(1.0), "c": ValueTracker(0.0), "d": ValueTracker(0.0)}
        K = self.k

        def fx(x):
            return f(x, K["a"].get_value(), K["b"].get_value(), K["c"].get_value(), K["d"].get_value())

        live = always_redraw(lambda: curve(fx, CUR_C))

        def knob_row(n):
            lo, hi, col, lab = KN[n]
            y = ROWS[n]

            def mk():
                v = K[n].get_value()
                xk = TX0 + (v - lo) / (hi - lo) * (TX1 - TX0)
                vs = f"{v:+.2f}".replace("-", "−")
                return VGroup(
                    Text(lab, font=FONT, font_size=25, color=col).move_to([-2.9, y, 0]),
                    Line([TX0, y, 0], [TX1, y, 0], color=col, stroke_width=2).set_opacity(0.35),
                    Line([TX0, y, 0], [xk, y, 0], color=col, stroke_width=5).set_opacity(0.8),
                    glow_dot([xk, y, 0], color=col, radius=0.07, halo=0.26),
                    Text(vs, font=FONT, font_size=24, color=col).move_to([3.65, y, 0]))
            return always_redraw(mk)

        def formula():
            a, b, c, d = (K[n].get_value() for n in "abcd")
            parts = [("y = ", WHITE), (f"{a:.2f}", KN["a"][2]), (" · sin(", WHITE), (f"{b:.2f}", KN["b"][2]),
                     ("·(x " + ("−" if c >= 0 else "+") + " ", WHITE), (f"{abs(c):.2f}", KN["c"][2]),
                     (")) " + ("+" if d >= 0 else "−") + " ", WHITE), (f"{abs(d):.2f}", KN["d"][2])]
            g = VGroup(*[Text(s.replace("-", "−"), font=FONT, font_size=28, color=col) for s, col in parts]).arrange(RIGHT, buff=0.06)
            return fitw(g, 8.2).move_to([0, -1.15, 0])

        rows = VGroup(*[knob_row(n) for n in "abcd"])
        fm = always_redraw(formula)
        self.remove(pen_c)
        self.add(live)
        self.play(FadeIn(rows), FadeIn(fm), run_time=1.0)
        self.wait(1.5)

        # ---------- d: dịch dọc ----------
        self.beat("shift_d")
        self.swap("Núm d: cộng thêm d, cả đồ thị\ntrượt lên hoặc xuống", color=KN["d"][2])
        self.turn(("d", 1.2), rt=2.0)
        self.turn(("d", -1.2), rt=2.5)
        self.turn(("d", 0.6), rt=1.5)
        self.swap("Mỗi điểm cao thêm đúng d.\nHình dạng giữ nguyên", color=KN["d"][2])
        self.turn(("d", -0.6), rt=2.0)
        self.turn(("d", 0.0), rt=1.5)
        self.wait(1.0)

        # ---------- c: dịch ngang ----------
        self.beat("shift_c")
        self.swap("Núm c: thay x bằng x − c.\nc dương thì đồ thị sang PHẢI", color=KN["c"][2])
        self.turn(("c", np.pi / 2), rt=2.5)
        self.play(flash(P(np.pi, 1), color=KN["c"][2]), run_time=0.9)
        self.swap("Dịch π/2 sang phải: sin trở thành −cos.\nĐỉnh cũ ở π/2 giờ nằm ở π", color=KN["c"][2])
        self.wait(2.5)
        self.turn(("c", -np.pi / 2), rt=3.0)
        self.swap("c âm: sang trái. Trừ trong ngoặc mà\nđi sang phải, dễ nhầm nhất", color=KN["c"][2])
        self.turn(("c", np.pi), rt=3.0)
        self.turn(("c", 0.0), rt=2.0)
        self.wait(1.0)

        # ---------- b: co giãn ngang ----------
        self.beat("stretch_b")
        self.swap("Núm b: nhân x với b. b > 1 thì sóng\ndày lên, chu kỳ còn 2π/b", color=KN["b"][2])
        self.turn(("b", 2.0), rt=2.5)
        self.wait(1.5)
        self.turn(("b", 3.0), rt=2.0)
        self.swap("b = 0.5: sóng giãn ra,\nchu kỳ dài gấp đôi, 4π", color=KN["b"][2])
        self.turn(("b", 0.5), rt=3.0)
        period = VGroup(Line(P(-2 * np.pi, -1.55), P(2 * np.pi, -1.55), color=KN["b"][2], stroke_width=3),
                        Text("một chu kỳ = 4π", font=FONT, font_size=22, color=KN["b"][2]).move_to(P(0, -1.55) + DOWN * 0.3 + RIGHT * 1.0))
        self.play(Create(period), run_time=1.2)
        self.wait(2.5)
        self.play(FadeOut(period), run_time=0.5)
        self.turn(("b", 1.0), rt=1.5)

        # ---------- a: co giãn dọc, lật ----------
        self.beat("amp_a")
        self.swap("Núm a: nhân cả hàm với a.\nĐỉnh cao lên a lần", color=KN["a"][2])
        self.turn(("a", 2.0), rt=2.5)
        self.wait(1.0)
        self.turn(("a", 0.5), rt=2.0)
        self.swap("a âm: đồ thị lật ngược qua trục x.\na = −1 cho đúng sin(−x)", color=KN["a"][2])
        self.turn(("a", -1.0), rt=2.5)
        self.wait(2.0)
        self.turn(("a", -2.0), rt=1.5)
        self.turn(("a", 1.0), rt=2.0)

        # ---------- phối hợp ----------
        self.beat("combo")
        self.swap("Vặn cả bốn cùng lúc:\ny = 1.5 sin(2(x − 0.5)) + 0.8", color=GOLD)
        self.turn(("a", 1.5), ("b", 2.0), ("c", 0.5), ("d", 0.8), rt=4.0)
        self.wait(3.0)
        self.swap("Thứ tự đọc: trong ngoặc là ngang (b, c),\nngoài ngoặc là dọc (a, d)", color=GOLD)
        self.turn(("a", -0.8), ("b", 0.7), ("c", -1.5), ("d", -0.6), rt=4.0)
        self.wait(2.5)
        self.turn(("a", 1.0), ("b", 1.0), ("c", 0.0), ("d", 0.0), rt=2.5)

        # ---------- hợp hàm ----------
        self.beat("compose")
        live.clear_updaters()
        self.play(FadeOut(rows), FadeOut(fm), FadeOut(live), run_time=0.6)
        self.remove(rows, fm)
        self.swap("Hợp hàm: cho x đi qua hai máy nối tiếp.\nĐổi thứ tự máy, kết quả khác hẳn", color=WHITE)

        def pipeline(first, second, col):
            boxes = VGroup()
            items = [("x", None), (first, col), (second, col), ("y", None)]
            xs_ = [-3.6, -1.35, 1.35, 3.6]
            for (s, c), x in zip(items, xs_):
                t = fitw(Text(s, font=FONT, font_size=26, color=WHITE if c is None else c), 1.95)
                if c is not None:
                    boxes.add(RoundedRectangle(width=2.2, height=0.8, corner_radius=0.15, stroke_color=c, stroke_width=2.5).move_to([x, -2.4, 0]))
                boxes.add(t.move_to([x, -2.4, 0]))
            for x0, x1 in ((-3.4, -2.5), (-0.22, 0.22), (2.5, 3.4)):
                boxes.add(Arrow([x0, -2.4, 0], [x1, -2.4, 0], buff=0, color=DIM, stroke_width=3, max_tip_length_to_length_ratio=0.4))
            return boxes

        def run_comp(first, second, fn, col, label, note, xr=XR):
            pp = pipeline(first, second, col)
            lab = Text(label, font=FONT, font_size=30, color=col).move_to([0, -3.6, 0])
            self.play(FadeIn(pp), FadeIn(lab), run_time=0.8)
            uu = ValueTracker(-xr)
            cc = always_redraw(lambda: curve(fn, col, x0=-xr, x1=max(uu.get_value(), -xr + 1e-3), n=500))
            dot = always_redraw(lambda: glow_dot(P(uu.get_value(), fn(uu.get_value())), color=col, radius=0.045, halo=0.2))
            self.add(cc, dot)
            self.play(uu.animate.set_value(xr), run_time=5.0, rate_func=linear)
            self.remove(dot)
            cc.clear_updaters()
            self.swap(note, color=col)
            self.wait(4.0)
            return VGroup(pp, lab, cc)

        g1 = run_comp("bình phương", "sin", lambda x: np.sin(x * x), spectral(0.15), "y = sin(x²)",
                      "Bình phương trước rồi mới sin:\nsóng dày dần khi đi ra xa gốc")
        self.play(FadeOut(g1[0]), FadeOut(g1[1]), g1[2].animate.set_stroke(opacity=0.25), run_time=0.6)
        g2 = run_comp("sin", "bình phương", lambda x: np.sin(x) ** 2, spectral(0.85), "y = (sin x)²",
                      "Sin trước rồi bình phương: không bao giờ âm,\nchu kỳ chỉ còn π")
        self.play(FadeOut(g2[0]), FadeOut(g2[1]), g2[2].animate.set_stroke(opacity=0.25), run_time=0.6)
        g3 = run_comp("trị tuyệt đối", "sin", lambda x: np.sin(abs(x)), spectral(0.5), "y = sin|x|",
                      "Trị tuyệt đối trước: nửa phải được\nsoi gương sang nửa trái")
        self.play(FadeOut(VGroup(g1[2], g2[2], g3)), run_time=0.7)

        # ---------- núm vặn cho hàm bất kỳ: parabol ----------
        self.beat("parabola")
        pcol = spectral(0.75)
        self.swap("Bốn núm dùng được cho mọi hàm. Parabol\ny = a(x − c)² + d: đỉnh dời tới (c, d)", color=pcol)
        pa = {n: ValueTracker(v) for n, v in (("a", 0.25), ("c", 0.0), ("d", -1.5))}
        pv = lambda n: pa[n].get_value()
        pfn = lambda x: pv("a") * (x - pv("c")) ** 2 + pv("d")
        pg = always_redraw(lambda: curve_cut(pfn, pcol))
        vtx = always_redraw(lambda: glow_dot(P(pv("c"), pv("d")), color=WHITE, radius=0.05, halo=0.2))
        pfm = always_redraw(lambda: fitw(Text(f"y = {pv('a'):.2f}(x {sg(-pv('c'))})² {sg(pv('d'))}".replace("-", "−"), font=FONT, font_size=30, color=pcol), 8.0).move_to([0, -2.4, 0]))
        vlab = always_redraw(lambda: Text(f"đỉnh ({pv('c'):.2f}, {pv('d'):.2f})".replace("-", "−"), font=FONT, font_size=26, color=WHITE).move_to([0, -3.2, 0]))
        self.play(FadeIn(VGroup(pg, vtx, pfm, vlab)), run_time=0.8)
        self.play(pa["c"].animate.set_value(2.0), run_time=2.0)
        self.play(pa["d"].animate.set_value(-0.5), run_time=1.5)
        self.play(pa["a"].animate.set_value(0.8), run_time=1.5)
        self.swap("a âm: parabol úp xuống, vẫn quanh đỉnh (c, d)", color=pcol)
        self.play(pa["a"].animate.set_value(-0.4), pa["d"].animate.set_value(2.0), pa["c"].animate.set_value(-1.5), run_time=2.5)
        self.wait(2.0)
        for m in (pg, vtx, pfm, vlab):
            m.clear_updaters()
        self.play(FadeOut(VGroup(pg, vtx, pfm, vlab)), run_time=0.6)

        # ---------- |f(x)|: gập phần âm ----------
        self.beat("abs_f")
        acol = spectral(0.3)
        self.swap("Còn |sin x|: phần âm được gập lên trên.\nKhác sin|x| (soi gương trái phải)", color=acol)
        kk = ValueTracker(1.0)
        fold = always_redraw(lambda: curve(lambda x: np.sin(x) if np.sin(x) >= 0 else np.sin(x) * (2 * kk.get_value() - 1), acol))
        alab = Text("y = |sin x|", font=FONT, font_size=30, color=acol).move_to([0, -2.4, 0])
        self.play(FadeIn(fold), FadeIn(alab), run_time=0.6)
        self.play(kk.animate.set_value(0.0), run_time=3.0)
        self.swap("|f(x)| gập theo trục ngang (giá trị y),\nf(|x|) gập theo trục dọc (giá trị x)", color=acol)
        self.wait(3.5)
        fold.clear_updaters()
        self.play(FadeOut(VGroup(fold, alab)), run_time=0.6)

        # ---------- −f(x) và f(−x) ----------
        self.beat("mirror")
        ecol, mcol = GOLD, spectral(0.15)
        self.swap("Hai tấm gương với y = eˣ:\n−f(x) lật dọc, f(−x) lật ngang", color=ecol)
        e1 = curve_cut(np.exp, ecol)
        el = Text("y = eˣ", font=FONT, font_size=30, color=ecol).move_to([-2.2, -2.4, 0])
        self.play(Create(e1), FadeIn(el), run_time=1.5)
        e2 = curve_cut(lambda x: -np.exp(x), mcol)
        l2 = Text("y = −eˣ", font=FONT, font_size=30, color=mcol).move_to([2.2, -2.4, 0])
        self.play(TransformFromCopy(e1, e2), FadeIn(l2), run_time=2.0)
        self.wait(1.5)
        e3 = curve_cut(lambda x: np.exp(-x), spectral(0.5))
        l3 = Text("y = e^(−x)  (f(−x))", font=FONT, font_size=30, color=spectral(0.5)).move_to([0, -3.2, 0])
        self.play(TransformFromCopy(e1, e3), FadeIn(l3), run_time=2.0)
        self.swap("Dấu trừ ngoài hàm: lật qua trục x.\nDấu trừ trong ngoặc: lật qua trục y", color=ecol)
        self.wait(3.0)
        self.play(FadeOut(VGroup(e1, e2, e3, el, l2, l3)), run_time=0.6)

        # ---------- đọc ngược tham số từ đồ thị ----------
        self.beat("read")
        rcol = spectral(0.62)
        self.swap("Ngược lại: nhìn đồ thị, đọc ra a, b, c, d", color=rcol)
        tgt = curve(_tg, rcol)
        tdash = DashedVMobject(tgt[1], num_dashes=90).set_stroke(rcol, 2.4)
        self.play(Create(tdash), run_time=1.5)
        mid = DashedLine(P(-XR, -0.5), P(XR, -0.5), dash_length=0.1, color=KN["d"][2], stroke_width=2)
        amp = Line(P(np.pi / 2, -0.5), P(np.pi / 2, 1.0), color=KN["a"][2], stroke_width=4)
        per = Line(P(np.pi / 4, -2.3), P(5 * np.pi / 4, -2.3), color=KN["b"][2], stroke_width=4)
        notes = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in [
            ("đường giữa y = −0.5  →  d = −0.5", KN["d"][2]),
            ("đường giữa tới đỉnh = 1.5  →  a = 1.5", KN["a"][2]),
            ("một chu kỳ dài π  →  b = 2π/π = 2", KN["b"][2]),
            ("bắt đầu đi lên tại x = π/4  →  c = π/4", KN["c"][2])]]).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        fitw(notes, 8.0).move_to([0, -2.9, 0])
        for vis, nt in zip((mid, amp, per, None), notes):
            anims = [FadeIn(nt, shift=UP * 0.1)]
            if vis is not None:
                anims.append(Create(vis))
            else:
                anims.append(flash(P(np.pi / 4, -0.5), color=KN["c"][2], r_max=0.5))
            self.play(*anims, run_time=1.0)
            self.wait(1.2)
        self.swap("y = 1.5 sin(2(x − π/4)) − 0.5:\nđường liền phủ kín đường đứt", color=rcol)
        self.play(Create(tgt), run_time=2.0)
        self.wait(2.5)
        self.play(FadeOut(VGroup(tdash, tgt, mid, amp, per, notes)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("y = a · f(b(x − c)) + d", WHITE),
            ("d: lên/xuống     c: sang phải (c > 0)", KN["d"][2]),
            ("b: co ngang, chu kỳ 2π/b", KN["b"][2]),
            ("a: giãn dọc, a < 0 thì lật", KN["a"][2]),
            ("f(g(x)) ≠ g(f(x)): thứ tự máy quan trọng", spectral(0.5)),
            ("−f(x) lật dọc, f(−x) lật ngang, |f| gập lên", spectral(0.15))]]).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.8, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(9.0)
        self.beat("puzzle")
        self.swap("Đố bạn: đồ thị y = sin(2x − π) là sin(2x)\ndịch sang phải bao nhiêu? π hay khác?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
