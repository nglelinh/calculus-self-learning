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


def curve(fn, color, width=3.2, x0=-XR, x1=XR, n=400, clip=3.3):
    pts = []
    for x in np.linspace(x0, x1, n):
        y = float(np.clip(fn(x), -clip, clip))
        pts.append(P(x, y))
    core = VMobject().set_points_as_corners(pts).set_stroke(color, width)
    halo = core.copy().set_stroke(color, width * 4, opacity=0.18)
    return VGroup(halo, core)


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

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("y = a · f(b(x − c)) + d", WHITE),
            ("d: lên/xuống     c: sang phải (c > 0)", KN["d"][2]),
            ("b: co ngang, chu kỳ 2π/b", KN["b"][2]),
            ("a: giãn dọc, a < 0 thì lật", KN["a"][2]),
            ("f(g(x)) ≠ g(f(x)): thứ tự máy quan trọng", spectral(0.5))]]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.6, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(9.0)
        self.beat("puzzle")
        self.swap("Đố bạn: đồ thị y = sin(2x − π) là sin(2x)\ndịch sang phải bao nhiêu? π hay khác?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
