"""Reel riemann-sums (chương 4, bài 04_01): tổng Riemann trái, phải, giữa của x² trên [0, 2], n = 4 → 2048.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching riemann_sums.py RiemannSums
Bút quét từ trái sang phải, chia đôi mỗi hình chữ nhật; biểu đồ bên dưới vẽ L, R, M theo n (thang log) hội tụ về 8/3.
Lời dẫn và mốc giây: vo_scripts_riemann_sums.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

A, B = 0.0, 2.0
EXACT = 8 / 3
OX, OY, SX, SY = -3.4, -0.1, 3.4, 1.07          # đồ thị: x ∈ [0, 2], y ∈ [0, 4]
CX0, CY0, CW, CH = -2.9, -5.7, 6.5, 3.6          # biểu đồ hội tụ: log2 n ∈ [2, 11], giá trị ∈ [1.5, 4]
CURVE_C = spectral(0.05)
L_C = spectral(0.2)
R_C = spectral(1.0)
M_C = spectral(0.45)


def f(x):
    return x * x


def heights(n, mode):
    x = np.linspace(A, B, n + 1)
    if mode == "L":
        return f(x[:-1])
    if mode == "R":
        return f(x[1:])
    return f((x[:-1] + x[1:]) / 2)


def rsum(n, mode):
    return float(np.sum(heights(n, mode)) * (B - A) / n)


# kiểm tra số liệu
assert abs(rsum(4, "L") - 1.75) < 1e-12 and abs(rsum(4, "R") - 3.75) < 1e-12 and abs(rsum(4, "M") - 2.625) < 1e-12
for n in (4, 64, 2048):
    assert abs(rsum(n, "R") - rsum(n, "L") - 8 / n) < 1e-9
    assert abs(EXACT - rsum(n, "M") - 2 / (3 * n * n)) < 1e-9
    assert abs(EXACT - rsum(n, "L") - (4 / n - 4 / (3 * n * n))) < 1e-9
assert 4 / 4000 - 4 / (3 * 4000 ** 2) < 1e-3 < 4 / 3999 - 4 / (3 * 3999 ** 2)   # câu đố: n = 4000


def P(x, y):
    return np.array([OX + x * SX, OY + y * SY, 0.0])


def C(n, v):
    return np.array([CX0 + (np.log2(n) - 2) / 9 * CW, CY0 + (v - 1.5) / 2.5 * CH, 0.0])


class RiemannSums(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Tổng Riemann: diện tích từ hình chữ nhật", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Diện tích dưới parabol y = x²\ntừ 0 tới 2 là bao nhiêu?", size=27, y=5.45, w=8.2)

        # trạng thái cho mỗi kiểu tổng: (n cũ, n mới, vị trí quét 0..1)
        st = {m: {"old": 4, "new": 4, "on": False} for m in "LRM"}
        sweep = {m: ValueTracker(1.0) for m in "LRM"}
        fill_op = {"L": 0.55, "R": 0.18, "M": 0.5}
        col = {"L": L_C, "R": R_C, "M": M_C}

        def stair(mode):
            def build():
                s = st[mode]
                if not s["on"]:
                    return VGroup()
                n_new, n_old = s["new"], s["old"]
                u = sweep[mode].get_value()
                hn = heights(n_new, mode)
                ho = heights(n_old, mode)
                ratio = max(n_new // max(n_old, 1), 1)
                xs = np.linspace(A, B, n_new + 1)
                hh = np.array([hn[i] if (xs[i] + xs[i + 1]) / 2 <= A + (B - A) * u else ho[min(i // ratio, n_old - 1)]
                               for i in range(n_new)]) if n_new >= n_old else hn
                pts = [P(A, 0)]
                for i in range(n_new):
                    pts += [P(xs[i], hh[i]), P(xs[i + 1], hh[i])]
                pts.append(P(B, 0))
                poly = Polygon(*pts, stroke_color=col[mode], stroke_width=2.0 if n_new <= 64 else 1.2,
                               fill_color=col[mode], fill_opacity=fill_op[mode])
                g = VGroup(poly)
                if n_new <= 32:
                    g.add(VGroup(*[Line(P(xs[i], 0), P(xs[i], hh[i - 1] if mode == "L" else hh[min(i, n_new - 1)]),
                                        stroke_width=1.2, color=col[mode]).set_opacity(0.6) for i in range(1, n_new)]))
                return g
            return always_redraw(build)

        stairs = {m: stair(m) for m in "LRM"}

        def sweep_pen(mode):
            def pos(u):
                s = st[mode]
                x = A + (B - A) * min(max(u, 0), 1)
                n = s["new"]
                i = min(int((x - A) / (B - A) * n), n - 1)
                return P(x, heights(n, mode)[i])
            pen = glow_dot(color=WHITE, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(pos(sweep[mode].get_value())))
            tr = comet_trail(pos, sweep[mode], color=col[mode], length=0.12, n=14, width=(5, 0.4))
            return pen, tr

        def refine(mode, n_new, rt):
            s = st[mode]
            s["old"], s["new"] = s["new"], n_new
            sweep[mode].set_value(0.0)
            pen, tr = sweep_pen(mode)
            self.add(tr, pen)
            self.play(sweep[mode].animate.set_value(1.0), run_time=rt, rate_func=linear)
            s["old"] = n_new
            self.remove(tr, pen)

        # đồ thị
        axes = VGroup(Line(P(0, 0), P(2.08, 0), color=DIM, stroke_width=1.6), Line(P(0, 0), P(0, 4.15), color=DIM, stroke_width=1.6))
        for k in (0, 1, 2):
            axes.add(Text(str(k), font=FONT, font_size=22, color=DIM).move_to(P(k, 0) + DOWN * 0.28))
        for k in (2, 4):
            axes.add(Text(str(k), font=FONT, font_size=22, color=DIM).move_to(P(0, k) + LEFT * 0.25))
        drawn = ValueTracker(0.0)
        curve = always_redraw(lambda: VMobject().set_points_smoothly([P(x, f(x)) for x in np.linspace(0, max(drawn.get_value(), 1e-3), 60)]).set_stroke(CURVE_C, 3.4))

        # biểu đồ hội tụ
        chart = VGroup(Line(C(4, 1.5), C(2048, 1.5) + RIGHT * 0.15, color=DIM, stroke_width=1.4),
                       Line(C(4, 1.5), C(4, 4.0), color=DIM, stroke_width=1.4))
        for n in (4, 16, 64, 256, 1024):
            chart.add(Text(str(n), font=FONT, font_size=20, color=DIM).move_to(C(n, 1.5) + DOWN * 0.25))
        for v in (2, 3, 4):
            chart.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to(C(4, v) + LEFT * 0.25))
        chart.add(Text("n", font=FONT, font_size=22, color=DIM).move_to(C(2048, 1.5) + RIGHT * 0.35 + UP * 0.2))
        exact_line = DashedLine(C(4, EXACT), C(2048, EXACT), dash_length=0.08, stroke_width=1.6, color=GOLD)
        exact_lab = Text("8/3", font=FONT, font_size=22, color=GOLD).move_to(C(4, EXACT) + UP * 0.25 + RIGHT * 0.45)
        series = {m: [] for m in "LRM"}

        def chart_m():
            g = VGroup()
            for m in "LRM":
                pts = [C(n, v) for n, v in series[m]]
                if len(pts) >= 2:
                    g.add(VMobject().set_points_as_corners(pts).set_stroke(col[m], 2.4))
                for p in pts:
                    g.add(Dot(p, radius=0.05, color=col[m]))
            return g
        chart_lines = always_redraw(chart_m)

        def add_pt(mode, n):
            series[mode].append((n, rsum(n, mode)))
            return flash(C(n, rsum(n, mode)), color=col[mode], r_max=0.35, r_core=0.1, run_time=0.5)

        def readout():
            parts = []
            for m, name in (("L", "trái"), ("R", "phải"), ("M", "giữa")):
                if st[m]["on"]:
                    parts.append(Text(f"{name} {rsum(st[m]['old'], m):.4f}", font=FONT, font_size=26, color=col[m]))
            n = max(st[m]["old"] for m in "LRM" if st[m]["on"]) if any(st[m]["on"] for m in "LRM") else 4
            g = VGroup(Text(f"n = {n}", font=FONT, font_size=26, color=WHITE), *parts).arrange(RIGHT, buff=0.45)
            return fitw(g, 8.2).move_to([0, -1.15, 0])
        ro = always_redraw(readout)

        # ---------- mở đầu ----------
        self.add(axes)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(axes), run_time=1.2)
        self.beat("hook")
        self.add(curve)
        cpen = glow_dot(color=CURVE_C, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(P(drawn.get_value(), f(drawn.get_value()))))
        ctr = comet_trail(lambda x: P(x, f(x)), drawn, color=CURVE_C, length=0.3, n=14)
        self.add(ctr, cpen)
        self.play(drawn.animate.set_value(2.0), run_time=4.0, rate_func=linear)
        self.remove(ctr, cpen)
        region = Polygon(P(0, 0), *[P(x, f(x)) for x in np.linspace(0, 2, 60)], P(2, 0), stroke_width=0, fill_color=GOLD, fill_opacity=0.0)
        self.add(region)
        self.play(region.animate.set_fill(opacity=0.25), run_time=1.5)
        self.wait(4.0)

        # ---------- tổng trái, n = 4 ----------
        self.beat("left4")
        self.swap("Xấp xỉ bằng 4 hình chữ nhật,\nchiều cao lấy ở mép trái", color=L_C)
        self.play(region.animate.set_fill(opacity=0.0), run_time=0.6)
        self.remove(region)
        st["L"].update(on=True, old=1, new=1)
        self.add(stairs["L"], ro)
        refine("L", 4, 6.0)
        self.add(chart, exact_line, exact_lab, chart_lines)
        self.play(FadeIn(VGroup(chart, exact_line, exact_lab)), add_pt("L", 4), run_time=0.8)
        self.swap("Tổng trái = 1.75: thiếu, vì x² tăng", color=L_C)
        self.wait(3.0)

        # ---------- chia đôi ----------
        self.beat("refine")
        self.swap("Chia đôi mỗi hình chữ nhật:\nphần thiếu nhỏ dần", color=L_C)
        for n in (8, 16, 32):
            refine("L", n, 3.5)
            self.play(add_pt("L", n), run_time=0.5)
            self.wait(1.5)

        # ---------- tổng phải ----------
        self.beat("right")
        self.swap("Lấy mép phải thì dư.\nDiện tích thật bị kẹp ở giữa", color=R_C)
        st["L"].update(old=4, new=4)
        series["L"].clear()
        st["R"].update(on=True, old=4, new=4)
        self.add(stairs["R"])
        self.play(add_pt("L", 4), add_pt("R", 4), run_time=0.8)
        self.wait(4.0)
        self.swap("Khe hở giữa hai tổng = 4 × 2 / n = 8/n", color=R_C)
        self.wait(2.0)
        for n in (8, 16, 32, 64, 128):
            st["R"]["old"], st["R"]["new"] = st["R"]["new"], n
            sweep["R"].set_value(0.0)
            st["L"]["old"], st["L"]["new"] = st["L"]["new"], n
            sweep["L"].set_value(0.0)
            pen, tr = sweep_pen("R")
            self.add(tr, pen)
            self.play(sweep["L"].animate.set_value(1.0), sweep["R"].animate.set_value(1.0), run_time=2.4, rate_func=linear)
            self.remove(tr, pen)
            st["L"]["old"] = st["R"]["old"] = n
            self.play(add_pt("L", n), add_pt("R", n), run_time=0.5)
            self.wait(0.6)
        self.swap("n = 2048: hình chữ nhật mảnh hơn nét vẽ,\nhai tổng gần như dính vào nhau", color=GOLD)
        for n in (512, 2048):
            st["R"]["old"] = st["R"]["new"] = n
            st["L"]["old"] = st["L"]["new"] = n
            self.play(add_pt("L", n), add_pt("R", n), run_time=1.0)
            self.wait(1.5)
        self.wait(1.5)

        # ---------- tổng giữa ----------
        self.beat("mid")
        self.swap("Lấy điểm giữa: sai số giảm như 1/n²,\nnhanh hơn hẳn", color=M_C)
        for m in "LR":
            st[m].update(on=False)
        st["M"].update(on=True, old=4, new=4)
        self.add(stairs["M"])
        self.play(add_pt("M", 4), run_time=0.8)
        self.wait(2.0)
        for n in (8, 16, 32, 64):
            refine("M", n, 2.8)
            self.play(add_pt("M", n), run_time=0.5)
            self.wait(0.8)
        for n in (128, 512, 2048):
            st["M"]["old"] = st["M"]["new"] = n
            self.play(add_pt("M", n), run_time=0.7)
        self.swap("n = 4 đã sai chưa tới 0.042;\nn = 64: chỉ 0.00016", color=M_C)
        self.wait(4.0)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        self.play(FadeOut(VGroup(chart, exact_line, exact_lab, chart_lines, ro)), run_time=0.8)
        self.remove(chart_lines, ro)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("tổng Riemann = Σ f(xᵢ*) · Δx,  Δx = (b − a)/n", WHITE),
            ("x² tăng: tổng trái < diện tích < tổng phải", L_C),
            ("phải − trái = (f(b) − f(a)) · Δx = 8/n → 0", R_C),
            ("sai số tổng giữa = 2/(3n²)", M_C),
            ("diện tích = ∫₀² x² dx = 8/3 ≈ 2.6667", GOLD)]]).arrange(DOWN, buff=0.34, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -3.9, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=4.0)
        self.wait(9.0)
        self.beat("puzzle")
        self.swap("Đố bạn: cần n bao nhiêu để tổng trái\nsai dưới 0.001?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
