"""Reel epsilon-delta-game (chương 1, bài 01_02): trò chơi ε–δ với f(x) = x² tại a = 2, L = 4.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching epsilon_delta_game.py EpsilonDeltaGame
Người thách chọn dải ε quanh L, ta đáp bằng dải δ quanh a. Mỗi vòng ε nhỏ hơn và khung hình phóng to
theo; δ tốt nhất là √(4+ε) − 2 và ε/δ tiến về 4 (độ dốc tại 2). Cuối cùng: hàm nhảy, không δ nào thắng.
Lời dẫn và mốc giây: vo_scripts_epsilon_delta_game.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

A, L = 2.0, 4.0
HW, HH, PY = 3.6, 3.7, 0.7          # nửa rộng, nửa cao, tâm dọc của khung đồ thị
EPS_C = spectral(0.62)              # vàng: dải ε
DEL_C = spectral(0.2)               # cyan: dải δ
CURVE_C = spectral(0.05)
OK_C = spectral(0.4)                # bạc hà: trong dải
ROSE = spectral(1.0)
ROUNDS = [1.0, 0.5, 0.2, 0.05]


def best_delta(e):
    return np.sqrt(4 + e) - 2       # cạnh phải chặt hơn cạnh trái 2 − √(4 − ε)


# kiểm tra số liệu: δ tốt nhất làm |x² − 4| < ε trên cả khoảng, và ε/δ → 4
for e in ROUNDS:
    d = best_delta(e)
    xs = np.linspace(A - d, A + d, 20001)[1:-1]
    assert np.all(np.abs(xs ** 2 - L) < e) and d < 2 - np.sqrt(4 - e) + 1e-12
assert abs(ROUNDS[-1] / best_delta(ROUNDS[-1]) - 4.0) < 0.02
_d = np.concatenate([-np.geomspace(1e-4, 1, 4000), np.geomspace(1e-4, 1, 4000)])
assert np.all(np.abs(2 * _d * np.sin(1 / _d)) <= 2 * np.abs(_d))            # dao động bị kẹp: δ = ε/2 thắng
assert abs(np.sqrt(4.05) - 2 - 0.01246) < 1e-5 and min(1, 0.05 / 5) < np.sqrt(4.05) - 2           # δ = min(1, ε/5) an toàn
_xs = np.linspace(1.0, 3.0, 20001)
assert np.all(np.abs(_xs + 2) <= 5 + 1e-12)                                                          # |x − 2| ≤ 1 ⇒ |x + 2| ≤ 5
for _dd in (0.2, 0.05, 0.01):                                               # 4 + sin(1/d): trong mọi δ có điểm f = 5
    _k = int(np.ceil((1 / _dd - np.pi / 2) / (2 * np.pi))) + 1
    _x = 1 / (np.pi / 2 + 2 * np.pi * _k)
    assert 0 < _x < _dd and abs(np.sin(1 / _x) - 1) < 1e-9


class EpsilonDeltaGame(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Trò chơi ε–δ: “tiến tới” nghĩa là gì?", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.capt = para("x tiến tới 2 thì x² tiến tới 4…", size=27, y=5.45, w=8.2)

        z = ValueTracker(1.0)          # hệ số phóng: cửa sổ x ∈ a ± 2z, y ∈ L ± 5z
        eps = ValueTracker(0.0)
        dl = ValueTracker(0.0)
        mo = ValueTracker(0.0)         # 0: x², 1: hàm nhảy
        sw = ValueTracker(-1.0)        # vị trí điểm thử: x = a + sw·δ
        wx = lambda: 2.0 * z.get_value()
        wy = lambda: 5.0 * z.get_value()

        FN = {"A": "sq", "B": "sq"}
        mixv = ValueTracker(0.0)       # chuyển dần từ hàm FN["A"] sang FN["B"]

        def base(k, x):
            x = np.asarray(x, dtype=float)
            d = x - A
            ds = np.where(np.abs(d) < 1e-9, 1e-9, d)
            if k == "sq":
                return x ** 2 + mo.get_value() * (x >= A)
            if k == "hole":
                return x + 2
            if k == "wig":
                return 4 + 2 * d * np.sin(1 / ds)
            return 4 + np.sin(1 / ds)

        def f(x):
            m = mixv.get_value()
            if m <= 0:
                return base(FN["A"], x)
            if m >= 1:
                return base(FN["B"], x)
            return (1 - m) * base(FN["A"], x) + m * base(FN["B"], x)

        def S(x, y):
            return np.array([(x - A) / wx() * HW, PY + (y - L) / wy() * HH, 0.0])

        def inside(y):
            return abs(y - L) <= wy()

        box = Rectangle(width=2 * HW, height=2 * HH, stroke_color=DIM, stroke_width=1.2).move_to([0, PY, 0]).set_stroke(opacity=0.5)

        def runs(xs, keep):
            out, cur = [], []
            for x, k in zip(xs, keep):
                if k:
                    cur.append(x)
                elif cur:
                    out.append(cur); cur = []
            if cur:
                out.append(cur)
            return out

        def polyline(xs, color, width):
            m = VMobject().set_stroke(color, width)
            if len(xs) >= 2:
                m.set_points_as_corners([S(x, f(x)) for x in xs])
            return m

        def curve_m():
            xs = np.linspace(A - wx(), A + wx(), 500 if FN["A"] == FN["B"] == "sq" else 3000)
            ys = f(xs)
            ok = np.abs(ys - L) <= wy()
            if mo.get_value() > 0:          # tách tại điểm nhảy
                ok = ok & (np.abs(xs - A) > 1e-9)
                left = [x for x in xs if x < A]
                right = [x for x in xs if x >= A]
                g = VGroup()
                for part in (left, right):
                    part = np.array(part)
                    if len(part):
                        for r in runs(part, np.abs(f(part) - L) <= wy()):
                            g.add(polyline(r, CURVE_C, 3.2))
                return g
            return VGroup(*[polyline(r, CURVE_C, 3.2) for r in runs(xs, ok)])
        curve = always_redraw(curve_m)

        def guides():
            g = VGroup(DashedLine(S(A - wx(), L), S(A + wx(), L), dash_length=0.08, stroke_width=1.2, color=DIM).set_opacity(0.6),
                       DashedLine(S(A, L - wy()), S(A, L + wy()), dash_length=0.08, stroke_width=1.2, color=DIM).set_opacity(0.6))
            g.add(Text("4", font=FONT, font_size=24, color=EPS_C).move_to(S(A - wx(), L) + LEFT * 0.0 + UP * 0.22 + RIGHT * 0.2))
            g.add(Text("2", font=FONT, font_size=24, color=DEL_C).move_to(S(A, L - wy()) + DOWN * 0.42))
            zz = 1.0 / z.get_value()
            g.add(Text(f"phóng to ×{zz:.0f}", font=FONT, font_size=22, color=DIM).move_to([HW - 0.85, PY - HH + 0.25, 0]))
            return g
        guide = always_redraw(guides)
        hole = always_redraw(lambda: Circle(radius=0.07, color=WHITE, stroke_width=2).move_to(S(A, L)).set_fill(opacity=0))

        def eps_band():
            e = eps.get_value()
            if e <= 1e-6:
                return VGroup()
            h = min(e / wy() * HH, HH)
            r = Rectangle(width=2 * HW, height=2 * h, stroke_width=0, fill_color=EPS_C, fill_opacity=0.13).move_to([0, PY + 0, 0]).shift(UP * (S(A, L)[1] - PY))
            top = DashedLine([-HW, r.get_top()[1], 0], [HW, r.get_top()[1], 0], dash_length=0.1, stroke_width=1.6, color=EPS_C)
            bot = DashedLine([-HW, r.get_bottom()[1], 0], [HW, r.get_bottom()[1], 0], dash_length=0.1, stroke_width=1.6, color=EPS_C)
            return VGroup(r, top, bot)
        eband = always_redraw(eps_band)

        def del_band():
            d = dl.get_value()
            if d <= 1e-7:
                return VGroup()
            w = min(d / wx() * HW, HW)
            r = Rectangle(width=2 * w, height=2 * HH, stroke_width=0, fill_color=DEL_C, fill_opacity=0.13).move_to([0, PY, 0])
            l = DashedLine([-w, PY - HH, 0], [-w, PY + HH, 0], dash_length=0.1, stroke_width=1.6, color=DEL_C)
            rr = DashedLine([w, PY - HH, 0], [w, PY + HH, 0], dash_length=0.1, stroke_width=1.6, color=DEL_C)
            return VGroup(r, l, rr)
        dband = always_redraw(del_band)

        def judge():
            d, e = dl.get_value(), eps.get_value()
            g = VGroup()
            if d <= 1e-7 or e <= 1e-6:
                return g
            xs = np.linspace(A - d, A + d, 400)
            xs = xs[np.abs(xs - A) > 1e-12]
            good = np.abs(f(xs) - L) < e
            for side in (xs[xs < A], xs[xs > A]):
                gs = np.abs(f(side) - L) < e
                for r in runs(side, gs):
                    g.add(polyline(r, OK_C, 6))
                for r in runs(side, ~gs):
                    vis = [x for x in r if inside(f(x))]
                    if len(vis) >= 2:
                        g.add(polyline(vis, RED, 6))
            return g
        jd = always_redraw(judge)

        def readout():
            e, d = eps.get_value(), dl.get_value()
            parts = []
            if e > 0:
                parts.append(Text(f"ε = {e:.3f}", font=FONT, font_size=30, color=EPS_C))
            if d > 0:
                parts.append(Text(f"δ = {d:.4f}", font=FONT, font_size=30, color=DEL_C))
            if not parts:
                return VGroup()
            return VGroup(*parts).arrange(RIGHT, buff=0.8).move_to([0, -3.95, 0])
        ro = always_redraw(readout)

        # điểm thử: x = a + sw·δ (trên trục dưới khung) và (x, f(x)) trên đồ thị
        px = lambda: A + sw.get_value() * dl.get_value()
        probe_y = PY - HH
        xdot = glow_dot(color=DEL_C, radius=0.04, halo=0.17).add_updater(lambda m: m.move_to([S(px(), L)[0], probe_y, 0]))
        ydot = glow_dot(color=OK_C, radius=0.045, halo=0.2)

        def ymove(m):
            x = px()
            y = f(x)
            p = S(x, y)
            p[1] = np.clip(p[1], PY - HH, PY + HH)
            m.move_to(p)
            m[:-1].set_fill(OK_C if abs(y - L) < eps.get_value() else RED)
        ydot.add_updater(ymove)
        drop = always_redraw(lambda: DashedLine([S(px(), L)[0], probe_y, 0], ydot.get_center(), dash_length=0.07,
                                                stroke_width=1.2, color=WHITE).set_opacity(0.45))

        # bảng ε, δ, ε/δ
        hdr = VGroup(*[Text(s, font=FONT, font_size=26, color=c) for s, c in [("ε", EPS_C), ("δ tốt nhất", DEL_C), ("ε / δ", WHITE)]])
        cols_x = [-2.6, 0.0, 2.6]
        for t_, x in zip(hdr, cols_x):
            t_.move_to([x, -4.55, 0])
        rows = VGroup()

        def add_row(e):
            d = best_delta(e)
            r = VGroup(Text(f"{e:g}", font=FONT, font_size=26, color=EPS_C), Text(f"{d:.4f}", font=FONT, font_size=26, color=DEL_C),
                       Text(f"{e / d:.2f}", font=FONT, font_size=26))
            y = -5.0 - 0.42 * len(rows)
            for t_, x in zip(r, cols_x):
                t_.move_to([x, y, 0])
            rows.add(r)
            return r

        # ---------- mở đầu: hai điểm chạy về (2, 4) ----------
        self.add(box, curve, guide, hole)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(box), run_time=1.2)
        self.beat("hook")
        hk = ValueTracker(0.0)
        hl = lambda s: S(A - 1.8 * (1 - smooth_t(s)), f(A - 1.8 * (1 - smooth_t(s))))
        hr = lambda s: S(A + 0.9 * (1 - smooth_t(s)), f(A + 0.9 * (1 - smooth_t(s))))
        def smooth_t(s):
            return 1 - (1 - min(max(s, 0), 1)) ** 2
        pl = glow_dot(color=CURVE_C, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(hl(hk.get_value())))
        pr = glow_dot(color=ROSE, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(hr(hk.get_value())))
        tl = comet_trail(hl, hk, color=CURVE_C, length=0.15, n=16)
        tr = comet_trail(hr, hk, color=ROSE, length=0.15, n=16)
        self.add(tl, tr, pl, pr)
        self.play(hk.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.play(flash(S(A, L), color=WHITE, r_max=0.7), run_time=0.8)
        self.swap("…nhưng “tiến tới” chính xác là gì?\nThử chơi một trò chơi.")
        self.wait(2.0)
        self.play(FadeOut(VGroup(tl, tr, pl, pr)), run_time=0.6)

        # ---------- luật chơi ----------
        self.beat("rules")
        self.swap("Người thách chọn sai số ε:\nmột dải ngang quanh 4", color=EPS_C)
        self.add(eband, dband, jd, ro)
        self.play(eps.animate.set_value(1.0), run_time=2.5)
        self.wait(2.0)
        self.swap("Ta đáp bằng δ: một dải dọc quanh 2", color=DEL_C)
        self.add(drop, xdot, ydot)
        self.play(dl.animate.set_value(0.5), run_time=3.0)
        self.swap("δ quá rộng: có điểm rơi khỏi dải ε.\nThua!", color=RED)
        self.play(sw.animate.set_value(1.0), run_time=3.5, rate_func=linear)
        self.play(flash(ydot.get_center(), color=RED, r_max=0.8), run_time=0.8)
        self.wait(1.0)

        # ---------- vòng 1 ----------
        self.beat("round1")
        self.swap("Thu hẹp δ đến khi cả đoạn cong\nnằm gọn trong dải", color=OK_C)
        self.play(dl.animate.set_value(best_delta(1.0)), run_time=3.0)
        self.play(sw.animate.set_value(-1.0), run_time=3.0, rate_func=linear)
        self.play(sw.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        self.play(flash(S(A, L), color=OK_C, r_max=0.9), FadeIn(hdr), FadeIn(add_row(1.0)), run_time=0.9)
        self.wait(1.5)

        # ---------- các vòng sau: ε nhỏ dần, phóng to theo ----------
        for i, e in enumerate(ROUNDS[1:], start=2):
            self.beat(f"round{i}")
            self.swap(f"Vòng {i}: siết ε = {e:g}\nvà phóng to theo", color=EPS_C)
            self.play(sw.animate.set_value(0.0), dl.animate.set_value(0.0), run_time=1.0)
            self.play(eps.animate.set_value(e), z.animate.set_value(e), run_time=3.5)
            self.play(dl.animate.set_value(best_delta(e)), run_time=2.5)
            self.play(sw.animate.set_value(-1.0), run_time=1.5, rate_func=linear)
            self.play(sw.animate.set_value(1.0), run_time=2.5, rate_func=linear)
            self.play(flash(S(A, L), color=OK_C, r_max=0.9), FadeIn(add_row(e)), run_time=0.9)
            self.wait(1.0)

        self.beat("linear")
        self.swap("Phóng đủ gần, đồ thị gần như thẳng:\nδ ≈ ε/4", color=GOLD)
        self.play(*[Indicate(r[2], color=GOLD, scale_factor=1.15) for r in rows], run_time=2.0)
        self.wait(3.0)
        self.swap("Số 4 là độ dốc của x² tại 2\n(chương 2 gọi là đạo hàm)", color=GOLD)
        self.wait(4.0)

        # ---------- phản ví dụ: hàm nhảy ----------
        self.beat("jump")
        self.swap("Giờ đổi sang một hàm\nnhảy lên 1 đơn vị tại x = 2", color=ROSE)
        self.play(FadeOut(VGroup(hdr, rows)), sw.animate.set_value(0.0), dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=1.0)
        self.play(z.animate.set_value(0.4), run_time=2.5)
        self.play(mo.animate.set_value(1.0), run_time=3.0)
        self.play(eps.animate.set_value(0.5), run_time=2.0)
        self.swap("ε = 0.5: δ nhỏ đến đâu,\nnhánh phải vẫn ở ngoài dải", color=RED)
        self.play(dl.animate.set_value(0.4), run_time=1.5)
        for d in (0.2, 0.08, 0.02):
            self.play(dl.animate.set_value(d), run_time=1.6)
            self.play(sw.animate.set_value(1.0), run_time=1.2, rate_func=linear)
            self.play(flash(ydot.get_center(), color=RED, r_max=0.7), sw.animate.set_value(0.0), run_time=0.8)
        self.swap("Không có δ nào thắng:\nhàm này không có giới hạn tại 2", color=RED)
        self.wait(3.0)

        def switch(k, zz, rt=2.5):
            FN["A"], FN["B"] = FN["B"], k
            mixv.set_value(0.0)
            self.play(mixv.animate.set_value(1.0), z.animate.set_value(zz), run_time=rt)
            FN["A"] = k
            mixv.set_value(0.0)

        def sweep_both(rt=2.4):
            self.play(sw.animate.set_value(-1.0), run_time=rt / 2, rate_func=linear)
            self.play(sw.animate.set_value(1.0), run_time=rt / 2, rate_func=linear)

        # ---------- lỗ thủng: giới hạn không cần f(2) ----------
        self.beat("hole")
        self.swap("f(x) = (x² − 4)/(x − 2): không xác định tại 2,\nnhưng bằng x + 2 ở mọi chỗ khác", color=OK_C)
        self.play(sw.animate.set_value(0.0), dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=0.8)
        switch("hole", 0.5)
        self.play(eps.animate.set_value(1.0), run_time=1.2)
        self.play(dl.animate.set_value(1.0), run_time=1.2)
        sweep_both()
        self.swap("Độ dốc 1 nên δ = ε là thắng. Giới hạn vẫn là 4,\ndù f(2) không tồn tại (chấm rỗng)", color=OK_C)
        self.play(eps.animate.set_value(0.3), dl.animate.set_value(0.3), run_time=1.5)
        sweep_both(2.0)
        self.wait(2.5)

        # ---------- dao động nhưng bị kẹp ----------
        self.beat("wiggle")
        self.swap("f(x) = 4 + 2(x − 2) sin(1/(x − 2)): dao động vô hạn\nlần gần 2, nhưng |f(x) − 4| ≤ 2|x − 2|", color=spectral(0.8))
        self.play(sw.animate.set_value(0.0), dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=0.8)
        switch("wig", 0.3, rt=3.0)
        self.play(eps.animate.set_value(0.6), run_time=1.2)
        self.play(dl.animate.set_value(0.3), run_time=1.2)
        sweep_both()
        self.swap("Chọn δ = ε/2 thì luôn thắng, dù đồ thị\nlượn sóng dày đặc: giới hạn bằng 4", color=spectral(0.8))
        self.play(sw.animate.set_value(0.0), eps.animate.set_value(0.2), dl.animate.set_value(0.1), z.animate.set_value(0.1), run_time=2.0)
        sweep_both(2.0)
        self.wait(2.5)

        # ---------- dao động không tắt: không có giới hạn ----------
        self.beat("osc")
        self.swap("f(x) = 4 + sin(1/(x − 2)): dao động giữa 3 và 5\nmãi mãi, càng gần 2 càng nhanh", color=ROSE)
        self.play(sw.animate.set_value(0.0), dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=0.8)
        switch("osc", 0.3, rt=3.0)
        self.play(eps.animate.set_value(0.5), run_time=1.2)
        for d in (0.2, 0.05):
            self.play(dl.animate.set_value(d), run_time=1.2)
            sweep_both(2.0)
        self.swap("ε = 0.5: δ nhỏ đến đâu cũng chứa chỗ f = 5\nvà f = 3. Không có giới hạn tại 2", color=ROSE)
        self.wait(3.0)
        self.play(sw.animate.set_value(0.0), dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=0.8)
        switch("sq", 0.4, rt=1.5)

        # ---------- chứng minh bằng chữ: δ = min(1, ε/5) ----------
        self.beat("proof")
        self.swap("Không cần vẽ cũng thắng được: tìm δ cho x² tại 2\nbằng một công thức dùng cho mọi ε", color=OK_C)
        pf = VGroup(*[Text(s_, font=FONT, font_size=27, color=c_) for s_, c_ in [
            ("|x² − 4| = |x − 2| · |x + 2|", WHITE),
            ("nếu |x − 2| < 1 thì 1 < x < 3, nên |x + 2| < 5", DEL_C),
            ("⇒ |x² − 4| < 5 |x − 2|", WHITE),
            ("chọn δ = min(1, ε/5):  |x² − 4| < 5δ ≤ ε", EPS_C),
            ("ε = 0.05 ⇒ δ = 0.01  (tốt nhất ≈ 0.01246)", OK_C)]]).arrange(DOWN, buff=0.26, aligned_edge=LEFT)
        fitw(pf, 8.0).move_to([0, -5.1, 0])
        for l in pf:
            self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.5)
            self.wait(1.1)
        self.swap("δ không cần tốt nhất, chỉ cần đủ nhỏ.\nMột công thức thắng mọi ε: đó là một chứng minh", color=OK_C)
        self.wait(3.5)
        self.play(FadeOut(pf), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt: luật của trò chơi", color=GOLD)
        self.play(FadeOut(VGroup(xdot, ydot, drop)), dl.animate.set_value(0.0), eps.animate.set_value(0.0),
                  mo.animate.set_value(0.0), z.animate.set_value(1.0), run_time=1.5)
        self.remove(xdot, ydot, drop)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("lim f(x) = L khi x → a nghĩa là:", WHITE),
            ("với mọi ε > 0 có δ > 0 sao cho", EPS_C),
            ("0 < |x − a| < δ  ⇒  |f(x) − L| < ε", DEL_C),
            ("với x² tại 2: δ = √(4 + ε) − 2 thắng mọi ε", OK_C),
            ("f(a) không cần tồn tại; dao động không tắt thì không có giới hạn", ROSE)]]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -5.1, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(5.0)
        self.beat("puzzle")
        self.swap("Đố bạn: với f(x) = 3x + 1 tại a = 1,\nchọn δ theo ε thế nào?", color=GOLD)
        self.wait(6.0)
        self.beat("end")
