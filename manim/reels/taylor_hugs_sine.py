"""Reel taylor-hugs-sine (chương 8, bài 08_03): đa thức Maclaurin bậc 1, 3, 5, …, 17 lần lượt "ôm" đồ thị sin.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching taylor_hugs_sine.py TaylorHugsSine
Mỗi bậc mới mọc ra từ bậc trước (thêm đúng một số hạng); dải vàng trên trục là vùng |Pₙ − sin| < 0.05,
cột bên dưới ghi bán kính vùng khớp theo bậc (tăng gần như đều, khoảng 0.76 mỗi lần thêm 2 bậc).
Lời dẫn và mốc giây: vo_scripts_taylor_hugs_sine.py (in "BEAT <tên> <giây>" khi dựng).
"""
import math
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

XR = 7.3                                   # x ∈ [-XR, XR]
OX, OY, SX, SY = 0.0, 1.3, 0.56, 0.95      # đồ thị sin
YCLIP = 2.55
BX0, BY0, BW, BSY = -3.6, -5.4, 0.8, 0.42   # biểu đồ cột: bán kính khớp theo bậc
TOL = 0.05
DEGS = list(range(1, 18, 2))
SIN_C = WHITE


def P(n, x):
    return sum((-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1) for k in range((n - 1) // 2 + 1))


def term(n, x):
    """số hạng bậc n (n lẻ)."""
    k = (n - 1) // 2
    return (-1) ** k * x ** n / math.factorial(n)


XS = np.linspace(0, XR, 7301)


def fit_r(n):
    e = np.abs(P(n, XS) - np.sin(XS))
    bad = e >= TOL
    return float(XS[np.argmax(bad)]) if bad.any() else XR


R = {n: fit_r(n) for n in DEGS}
# kiểm tra số liệu
assert abs(R[1] - 0.675) < 2e-3 and abs(R[7] - 3.0) < 2e-3 and abs(R[17] - 6.811) < 2e-3
assert all(0.7 < R[n + 2] - R[n] < 0.8 for n in DEGS[1:-1])
assert abs(P(9, math.pi)) < 0.007 and abs(P(11, math.pi)) < 5e-4
assert abs(P(17, 2 * math.pi)) > 0.01 > abs(P(19, 2 * math.pi))      # câu đố: bậc 19


def G(x, y):
    return np.array([OX + x * SX, OY + y * SY, 0.0])


def col(n):
    return spectral(DEGS.index(n) / (len(DEGS) - 1))


class TaylorHugsSine(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Đa thức Taylor ôm lấy sin", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Đồ thị y = sin x: sóng lặp mãi.\nĐa thức có bắt chước được không?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axes = VGroup(Line(G(-XR, 0), G(XR, 0), color=DIM, stroke_width=1.4),
                      Line(G(0, -2.6), G(0, 2.6), color=DIM, stroke_width=1.4))
        for k in (-2, -1, 1, 2):
            lab = {-2: "−2π", -1: "−π", 1: "π", 2: "2π"}[k]
            axes.add(Line(G(k * PI, -0.08), G(k * PI, 0.08), color=DIM, stroke_width=1.4))
            axes.add(Text(lab, font=FONT, font_size=20, color=DIM).move_to(G(k * PI, 0) + DOWN * 0.4))
        self.play(FadeIn(axes), run_time=0.8)

        drawn = ValueTracker(-XR)
        sin_c = always_redraw(lambda: VMobject().set_points_smoothly(
            [G(x, np.sin(x)) for x in np.linspace(-XR, max(drawn.get_value(), -XR + 1e-3), 200)]).set_stroke(SIN_C, 3.0))
        pen = glow_dot(color=WHITE, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(G(drawn.get_value(), np.sin(drawn.get_value()))))
        trail = comet_trail(lambda t: G(t, np.sin(t)), drawn, color=spectral(0.5), length=1.6)
        self.add(sin_c, trail, pen)
        self.play(drawn.animate.set_value(XR), run_time=5.0, rate_func=linear)
        self.remove(trail, pen)
        sin_c.clear_updaters()
        self.wait(2.0)

        # ---------- đa thức, có morph thêm số hạng ----------
        st = {"n": 1}
        s = ValueTracker(0.0)            # 0 → 1: thêm số hạng bậc n + 2
        grow = ValueTracker(0.0)         # bậc 1 mọc ra từ gốc

        def poly_y(x):
            n = st["n"]
            return P(n, x) + s.get_value() * term(n + 2, x)

        def poly():
            n = st["n"]
            c = interpolate_color(ManimColor(col(n)), ManimColor(col(min(n + 2, 17))), s.get_value())
            xmax = XR * grow.get_value()
            xs = np.linspace(-xmax, xmax, 500)
            ys = np.array([poly_y(x) for x in xs])
            gr = VGroup()
            run = []
            for x, y in zip(xs, ys):
                if abs(y) <= YCLIP:
                    run.append(G(x, y))
                else:
                    if len(run) > 1:
                        gr.add(VMobject().set_points_as_corners(run).set_stroke(c, 4.0))
                    run = []
            if len(run) > 1:
                gr.add(VMobject().set_points_as_corners(run).set_stroke(c, 4.0))
            if len(gr) == 0:
                gr.add(VMobject().set_points_as_corners([G(0, 0), G(0, 0) + RIGHT * 1e-3]).set_stroke(c, 0))
            return gr

        rr = ValueTracker(0.0)

        def band():
            r = rr.get_value()
            c = GOLD
            gr = VGroup(Line(G(-r, 0), G(r, 0), color=c, stroke_width=9).set_stroke(opacity=0.55),
                        DashedLine(G(r, -2.4), G(r, 2.4), dash_length=0.08, color=c, stroke_width=1.3).set_opacity(0.6),
                        DashedLine(G(-r, -2.4), G(-r, 2.4), dash_length=0.08, color=c, stroke_width=1.3).set_opacity(0.6))
            return gr

        # biểu đồ cột
        bars_axis = VGroup(Line([BX0 - 0.3, BY0, 0], [BX0 + BW * 9, BY0, 0], color=DIM, stroke_width=1.4))
        for i, n in enumerate(DEGS):
            bars_axis.add(Text(str(n), font=FONT, font_size=20, color=DIM).move_to([BX0 + BW * (i + 0.5), BY0 - 0.28, 0]))
        bars_axis.add(Text("bậc", font=FONT, font_size=20, color=DIM).move_to([BX0 - 0.15, BY0 - 0.28, 0], aligned_edge=RIGHT))
        bars_axis.add(Text("bán kính vùng khớp (|sai| < 0.05)", font=FONT, font_size=22, color=DIM).move_to([0, BY0 + 3.35, 0]))
        bars = {}

        def add_bar(n):
            i = DEGS.index(n)
            h = R[n] * BSY
            b = Rectangle(width=BW * 0.7, height=h, stroke_width=0, fill_color=col(n), fill_opacity=0.8)
            b.move_to([BX0 + BW * (i + 0.5), BY0 + h / 2, 0])
            t = Text(f"{R[n]:.2f}", font=FONT, font_size=18, color=col(n)).move_to([BX0 + BW * (i + 0.5), BY0 + h + 0.2, 0])
            bars[n] = VGroup(b, t)
            return [GrowFromEdge(b, DOWN), FadeIn(t)]

        self.beat("deg1")
        self.swap("Bậc 1: P₁(x) = x. Cùng giá trị, cùng độ dốc tại 0", color=col(1))
        pl = always_redraw(poly)
        self.add(pl)
        self.play(grow.animate.set_value(1.0), run_time=2.5)
        bd = always_redraw(band)
        self.add(bd)
        self.play(FadeIn(bars_axis), rr.animate.set_value(R[1]), run_time=1.5)
        self.play(*add_bar(1), run_time=0.8)
        self.swap("Dải vàng: nơi đa thức sai lệch\ndưới 0.05. Chỉ tới |x| ≈ 0.68", color=GOLD)
        self.wait(4.0)

        self.beat("hug")
        notes = {
            1: "Thêm − x³/3!: đường thẳng uốn cong theo sin",
            3: "Thêm + x⁵/5!: ôm qua đỉnh sóng đầu tiên",
            5: "Thêm − x⁷/7!: vùng khớp tới gần ±π",
            7: "Mỗi số hạng mới chỉnh phần xa,\ngần gốc gần như không đổi",
        }
        for n in DEGS[:-1]:
            if n in notes:
                self.swap(notes[n], color=col(n + 2))
            if n == 9:
                self.swap("Bậc càng cao, vùng khớp càng rộng:\nmỗi lần thêm 2 bậc, rộng thêm khoảng 0.76", color=GOLD)
            slow = n < 9
            self.play(s.animate.set_value(1.0), run_time=3.5 if slow else 1.8)
            st["n"] = n + 2
            s.set_value(0.0)
            self.play(rr.animate.set_value(R[n + 2]), *add_bar(n + 2), run_time=1.2 if slow else 0.8)
            self.play(flash(G(R[n + 2], np.sin(R[n + 2])), color=GOLD, r_max=0.45), run_time=0.6)
            self.wait(3.5 if slow else 1.5)
        self.wait(1.5)

        # ---------- thăm dò tại x = π ----------
        self.beat("probe")
        self.swap("Tại x = π (sin π = 0): đa thức các bậc\ncho giá trị càng lúc càng sát 0", color=GOLD)
        bars_grp = VGroup(bars_axis, *bars.values())
        self.play(FadeOut(bars_grp), run_time=0.8)
        rows = VGroup()
        for i, n in enumerate([1, 3, 5, 7, 9, 11, 13]):
            v = P(n, math.pi)
            rows.add(Text(f"P{n}(π) = {v:+.6f}" if abs(v) >= 1e-4 else f"P{n}(π) = {v:+.2e}", font=FONT, font_size=24,
                          color=col(n)))
        rows.arrange_in_grid(rows=4, cols=2, buff=(0.6, 0.28), flow_order="dr", col_alignments="ll")
        fitw(rows, 8.0).move_to([0, -3.6, 0])
        probe = glow_dot(G(PI, 0), color=GOLD, radius=0.05, halo=0.22)
        self.add(probe)
        for r in rows:
            self.play(FadeIn(r, shift=UP * 0.1), run_time=0.6)
            self.wait(1.0)
        self.play(flash(G(PI, 0), color=GOLD, r_max=0.7), run_time=0.8)
        self.wait(5.0)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.play(FadeOut(rows), FadeOut(probe), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("sin x = x − x³/3! + x⁵/5! − x⁷/7! + …", WHITE),
            ("Pₙ khớp với sin về giá trị và các đạo hàm tại 0", col(5)),
            ("sai số ≤ |x|ⁿ⁺²/(n + 2)!: giai thừa thắng luỹ thừa", col(11)),
            ("nên chuỗi hội tụ về sin với mọi x", GOLD)]]).arrange(DOWN, buff=0.38, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -3.6, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: tại x = 2π, cần bậc nhỏ nhất\nlà bao nhiêu để sai dưới 0.01?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
