"""Reel harmonic-stacking (chương 7, bài 07_02): chồng khối nhô khỏi mép bàn, độ nhô = H_n / 2 → ∞.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching harmonic_stacking.py HarmonicStacking
Mỗi lần chèn một khối mới xuống đáy, cả chồng trượt thêm 1/(2n); trọng tâm của mọi chồng con nằm đúng mép khối bên dưới.
Sau đó: đồ thị độ nhô theo n (thang log) và phép nhóm 1/3 + 1/4 ≥ 1/2, 1/5 + … + 1/8 ≥ 1/2, …
Lời dẫn và mốc giây: vo_scripts_harmonic_stacking.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

NMAX = 8
L, HB = 2.4, 0.5                 # chiều dài, chiều cao khối trên màn hình
EX, TY = -1.2, -1.6              # mép bàn, mặt bàn
CX0, CY0, CXS, CYS = -3.3, -4.6, 7.0 / 6, 1.1   # đồ thị: log10 n ∈ [0, 6], độ nhô ∈ [0, 7.3]
TABLE_C = "#3a4a6a"
CURVE_C = spectral(0.75)
SUM_C = spectral(0.35)


def H(n):
    return float(np.sum(1.0 / np.arange(1, n + 1)))


HS = np.cumsum(1.0 / np.arange(1, 10 ** 6 + 1))   # HS[n-1] = H_n


def first_n(target):
    """n nhỏ nhất để độ nhô H_n/2 ≥ target."""
    return int(np.argmax(HS / 2 >= target)) + 1


# kiểm tra số liệu
assert abs(H(4) / 2 - 25 / 24) < 1e-12 and H(3) / 2 < 1 < H(4) / 2
assert [first_n(k) for k in (1, 2, 3, 4, 5)] == [4, 31, 227, 1674, 12367]
for g in range(1, 6):
    assert sum(1 / k for k in range(2 ** (g - 1) + 1, 2 ** g + 1)) >= 0.5
assert abs(H(32) - 4.0585) < 1e-3 and 1 + 5 / 2 <= H(32)
assert 2.70e8 < np.exp(20 - 0.5772) < 2.73e8   # câu đố: nhô 10 khối cần Hₙ ≥ 20, n ≈ 2.7 × 10⁸
assert abs(H(8) - 2.718) < 1e-3 and abs(np.log(9) - 2.197) < 1e-3 and all(H(n) >= np.log(n + 1) for n in (1, 8, 100, 10 ** 5))
GAMMA = {n: HS[n - 1] - np.log(n) for n in (10, 100, 1000, 10 ** 6)}
assert abs(GAMMA[10] - 0.6264) < 1e-4 and abs(GAMMA[100] - 0.5822) < 1e-4 and abs(GAMMA[1000] - 0.5777) < 1e-4 and abs(GAMMA[10 ** 6] - 0.57722) < 1e-5
SQ = np.cumsum(1.0 / np.arange(1, 101) ** 2)
assert abs(SQ[9] - 1.5498) < 1e-4 and abs(SQ[99] - 1.6350) < 1e-4 and abs(np.pi ** 2 / 6 - 1.6449) < 1e-4
ALT = np.cumsum([(-1) ** (k + 1) / k for k in range(1, 11)])
assert abs(ALT[9] - 0.6456) < 1e-4 and abs(np.log(2) - 0.6931) < 1e-4
_sv = np.ones(10 ** 6 + 1, bool); _sv[:2] = False
for _i in range(2, 1001):
    if _sv[_i]:
        _sv[_i * _i::_i] = False
_PR = np.nonzero(_sv)[0]
PSUM = {n: float((1.0 / _PR[_PR <= n]).sum()) for n in (100, 10 ** 4, 10 ** 6)}
assert abs(PSUM[100] - 1.803) < 1e-3 and abs(PSUM[10 ** 4] - 2.483) < 1e-3 and abs(PSUM[10 ** 6] - 2.887) < 1e-3
assert abs(np.log(np.log(10 ** 6)) + 0.2615 - PSUM[10 ** 6]) < 1e-3
# Kempner (1914): bỏ mọi số hạng có chữ số 9 thì tổng hội tụ, ≈ 22.92 (giá trị Baillie 1979: 22.92067…)


def right_edges(n):
    """mép phải (theo chiều dài khối, tính từ mép bàn) của khối thứ m = 1..n tính từ trên xuống."""
    return [sum(1 / (2 * j) for j in range(m, n + 1)) for m in range(1, n + 1)]


def ease(a):
    return a * a * (3 - 2 * a)


class HarmonicStacking(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Chồng khối nhô ra vô hạn", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một khối dài 1 đặt trên bàn.\nĐẩy ra được bao xa mà không đổ?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        # ---------- bàn ----------
        table = VGroup(
            Rectangle(width=EX + 4.2, height=0.35, stroke_color=spectral(0.6), stroke_width=2,
                      fill_color=TABLE_C, fill_opacity=0.9).move_to([(EX - 4.2) / 2, TY - 0.175, 0]),
            Line([EX - 0.4, TY - 0.35, 0], [EX - 0.4, TY - 2.0, 0], color=TABLE_C, stroke_width=6),
            Line([-3.8, TY - 0.35, 0], [-3.8, TY - 2.0, 0], color=TABLE_C, stroke_width=6))
        plumb = DashedLine([EX, TY - 0.35, 0], [EX, TY + NMAX * HB + 0.2, 0], dash_length=0.1, stroke_width=1.4,
                           color=DIM).set_opacity(0.7)
        self.play(Create(table), run_time=1.5)
        self.add(plumb)

        st = {"n": 1, "a": 0.0}
        tr = ValueTracker(0.0)          # tham số chuyển cảnh n → n + 1
        one = ValueTracker(0.0)         # khối đầu tiên trượt từ trái vào

        def layout():
            """[(x_trái, y_đáy, màu, độ mờ)] cho trạng thái hiện tại."""
            n, a = st["n"], tr.get_value()
            lift = ease(min(1.0, 2 * a))
            slide = ease(max(0.0, 2 * a - 1))
            out = []
            if n == 1:
                r = 0.5 * ease(one.get_value())
                re = [r]
            else:
                re = right_edges(n)
            for m, r in enumerate(re, start=1):
                if a > 0:
                    r = r + slide / (2 * (n + 1))
                out.append((EX + (r - 1) * L, TY + (n - m) * HB + lift * HB, spectral((m - 1) / (NMAX - 1)), 1.0))
            if a > 0:
                r = 1 / (2 * (n + 1)) - (1 - slide) * 0.6
                out.append((EX + (r - 1) * L, TY, spectral(n / (NMAX - 1)), slide))
            return out

        def stack():
            gr = VGroup()
            for x0, y0, c, op in layout():
                gr.add(Rectangle(width=L, height=HB, stroke_color=c, stroke_width=2.2, stroke_opacity=op,
                                 fill_color=c, fill_opacity=0.28 * op).move_to([x0 + L / 2, y0 + HB / 2, 0]))
            return gr

        def coms():
            """trọng tâm của mỗi chồng con k khối trên cùng (k = 1..n)."""
            gr = VGroup()
            lay = [b for b in layout() if b[3] >= 1.0]
            for k in range(1, len(lay) + 1):
                xs = [b[0] + L / 2 for b in lay[:k]]
                ys = [b[1] + HB / 2 for b in lay[:k]]
                gr.add(glow_dot([np.mean(xs), lay[k - 1][1] + 0.0, 0], color=GOLD, radius=0.04, halo=0.14))
            return gr

        def measure():
            lay = layout()
            top = max(lay, key=lambda b: b[1])
            xr = top[0] + L
            y = top[1] + HB + 0.3
            gr = VGroup()
            if xr - EX > 0.05:
                gr.add(Line([EX, y, 0], [xr, y, 0], color=GOLD, stroke_width=3))
                gr.add(Line([EX, y - 0.1, 0], [EX, y + 0.1, 0], color=GOLD, stroke_width=2))
                gr.add(Line([xr, y - 0.1, 0], [xr, y + 0.1, 0], color=GOLD, stroke_width=2))
            return gr

        stk = always_redraw(stack)
        self.add(stk)
        self.play(one.animate.set_value(1.0), run_time=3.0)
        self.add(always_redraw(measure))
        cm = always_redraw(coms)
        self.add(cm)
        self.swap("Trọng tâm (chấm vàng) phải nằm trên bàn:\nnhô được nửa khối", color=GOLD)
        read = Text("n = 1   độ nhô = 0.500", font=FONT, font_size=30, color=WHITE).move_to([0, -4.3, 0])
        terms = Text("1/2", font=FONT, font_size=26, color=SUM_C).move_to([0, -5.0, 0])
        self.play(FadeIn(read), FadeIn(terms), run_time=0.6)
        self.wait(4.0)

        # ---------- chồng thêm khối ----------
        self.beat("stack")
        self.swap("Mẹo: chèn khối mới xuống đáy,\nđẩy cả chồng ra thêm 1/(2n)", color=SUM_C)
        for n in range(1, NMAX):
            tr.set_value(0.0)
            self.play(tr.animate.set_value(1.0), run_time=2.6 if n < 4 else 1.8, rate_func=linear)
            st["n"] = n + 1
            tr.set_value(0.0)
            nn = n + 1
            new_read = Text(f"n = {nn}   độ nhô = {H(nn) / 2:.3f}", font=FONT, font_size=30, color=WHITE).move_to([0, -4.3, 0])
            new_terms = Text(" + ".join(f"1/{2 * j}" for j in range(1, nn + 1)), font=FONT, font_size=26, color=SUM_C)
            fitw(new_terms, 8.0).move_to([0, -5.0, 0])
            self.play(FadeTransform(read, new_read), FadeTransform(terms, new_terms), run_time=0.5)
            read, terms = new_read, new_terms
            if nn == 2:
                self.swap("Mỗi chồng con có trọng tâm\nđúng trên mép khối bên dưới", color=GOLD)
                self.wait(3.0)
            elif nn == 4:
                top_x = EX + (H(4) / 2 - 1) * L
                self.swap("4 khối: 25/24 > 1. Khối trên cùng\nđã nằm hẳn ngoài mép bàn!", color=GOLD)
                self.play(flash([top_x, TY + 3.5 * HB + HB * 0.5, 0], color=GOLD, r_max=0.7), run_time=0.8)
                self.wait(3.5)
                self.swap("Thêm khối thì nhô thêm, nhưng ngày càng ít:\n1/10, 1/12, 1/14, 1/16 …", color=SUM_C)
            else:
                self.wait(1.2)
        self.wait(2.0)

        # ---------- đồ thị độ nhô theo n ----------
        self.beat("chart")
        self.swap("Độ nhô = (1 + 1/2 + 1/3 + … + 1/n) / 2.\nCứ chồng mãi thì nhô tới đâu?", color=CURVE_C)
        for m in (stk, cm):
            m.clear_updaters()
        rest = [m for m in self.mobjects if m not in (title, self.capt) and m is not self.mobjects[0]]
        self.play(*[FadeOut(m) for m in rest], run_time=1.0)

        def P(u, v):
            return np.array([CX0 + u * CXS, CY0 + v * CYS, 0.0])

        axes = VGroup(Line(P(0, 0), P(6.1, 0), color=DIM, stroke_width=1.6), Line(P(0, 0), P(0, 7.4), color=DIM, stroke_width=1.6))
        lab_x = ["1", "10", "100", "1000", "10⁴", "10⁵", "10⁶"]
        for u, s in enumerate(lab_x):
            axes.add(Text(s, font=FONT, font_size=20, color=DIM).move_to(P(u, 0) + DOWN * 0.3))
        for v in range(1, 8):
            axes.add(Line(P(0, v), P(6.0, v), color=DIM, stroke_width=0.8).set_opacity(0.25))
            axes.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to(P(0, v) + LEFT * 0.3))
        axes.add(Text("số khối n", font=FONT, font_size=22, color=DIM).move_to(P(3, 0) + DOWN * 0.75))
        axes.add(Text("độ nhô (chiều dài khối)", font=FONT, font_size=22, color=DIM).move_to(P(0, 7.4) + UP * 0.35, aligned_edge=LEFT))
        self.play(FadeIn(axes), run_time=1.0)

        uu = ValueTracker(0.0)

        def over(u):
            n = int(round(10 ** u))
            return HS[n - 1] / 2

        def curve():
            u1 = max(uu.get_value(), 1e-3)
            us = np.linspace(0, u1, 240)
            return VMobject().set_points_as_corners([P(u, over(u)) for u in us]).set_stroke(CURVE_C, 3.4)

        cur = always_redraw(curve)
        pen = glow_dot(color=CURVE_C, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(P(uu.get_value(), over(uu.get_value()))))
        self.add(cur, pen)
        marks = [(k, first_n(k)) for k in (1, 2, 3, 4, 5)]
        u_prev = 0.0
        for k, n in marks:
            u = np.log10(n)
            self.play(uu.animate.set_value(u), run_time=1.2 + 1.6 * (u - u_prev), rate_func=linear)
            u_prev = u
            pt = P(u, H(n) / 2)
            lab = Text(f"n = {n}", font=FONT, font_size=22, color=GOLD).next_to(pt, DR, buff=0.12)
            self.play(flash(pt, color=GOLD, r_max=0.5), FadeIn(lab), run_time=0.6)
            self.add(glow_dot(pt, color=GOLD, radius=0.04, halo=0.14))
            if k == 2:
                self.swap("Nhô 2 khối cần 31 khối, nhô 3 khối cần 227…\nchậm, nhưng không bao giờ dừng", color=CURVE_C)
        self.play(uu.animate.set_value(6.0), run_time=2.5, rate_func=linear)
        self.swap("Một triệu khối: nhô khoảng 7.2 chiều dài.\nTăng như (ln n)/2, không có trần", color=CURVE_C)
        self.wait(5.5)

        # ---------- vì sao chuỗi điều hoà phân kỳ ----------
        self.beat("why")
        pen.clear_updaters()
        cur.clear_updaters()
        rest = [m for m in self.mobjects if m not in (title, self.capt) and m is not self.mobjects[0]]
        self.play(*[FadeOut(m) for m in rest], run_time=1.0)
        self.swap("Vì sao không có trần? Nhóm các số hạng:\nmỗi nhóm ít nhất 1/2", color=SUM_C)
        W, XL = 6.0, -3.6
        rows = VGroup()
        labels = ["1/2", "1/3 + 1/4", "1/5 + … + 1/8", "1/9 + … + 1/16", "1/17 + … + 1/32"]
        for g in range(1, 6):
            y = 3.6 - (g - 1) * 1.35
            ks = list(range(2 ** (g - 1) + 1, 2 ** g + 1))
            segs = VGroup()
            x = XL
            for i, k in enumerate(ks):
                w = W / k
                c = spectral_n(i, len(ks)) if len(ks) > 1 else spectral(0.35)
                segs.add(Rectangle(width=w, height=0.38, stroke_color=c, stroke_width=1.4, fill_color=c, fill_opacity=0.5)
                         .move_to([x + w / 2, y, 0]))
                x += w
            ref = Rectangle(width=W / 2, height=0.12, stroke_width=0, fill_color=GOLD, fill_opacity=0.75).move_to([XL + W / 4, y - 0.36, 0])
            tot = sum(1 / k for k in ks)
            lab = Text(f"{labels[g - 1]} = {tot:.3f}", font=FONT, font_size=22, color=WHITE).move_to([XL, y + 0.45, 0], aligned_edge=LEFT)
            self.play(FadeIn(ref), FadeIn(lab), run_time=0.4)
            self.play(LaggedStart(*[GrowFromEdge(s, LEFT) for s in segs], lag_ratio=0.85 if len(segs) < 6 else 0.5),
                      run_time=1.6 + 0.12 * len(segs))
            self.play(flash([x, y, 0], color=GOLD, r_max=0.4), run_time=0.5)
            rows.add(VGroup(segs, ref, lab))
            if g == 2:
                self.swap("Vạch vàng dài đúng 1/2. Nhóm nào cũng\nphủ kín vạch vàng", color=GOLD)
        bound = Text("1 + 1/2 + … + 1/32 ≥ 1 + 5 × 1/2 = 3.5", font=FONT, font_size=28, color=GOLD)
        fitw(bound, 8.0).move_to([0, -3.7, 0])
        self.play(FadeIn(bound, shift=UP * 0.15), run_time=0.8)
        self.swap("Nhóm thì vô hạn, mỗi nhóm thêm ≥ 1/2,\nnên tổng vượt mọi con số", color=SUM_C)
        self.wait(6.5)

        # ---------- so với diện tích dưới 1/x ----------
        self.beat("integral")
        rest = [m for m in self.mobjects if m not in (title, self.capt) and m is not self.mobjects[0]]
        self.play(*[FadeOut(m) for m in rest], run_time=0.8)
        self.swap("So với diện tích dưới y = 1/x: cột thứ k\ncao 1/k, rộng 1, nằm trùm lên đường cong", color=CURVE_C)

        def Q(x, y):
            return np.array([-3.4 + (x - 1) * 0.85, -3.4 + y * 4.0, 0.0])
        qax = VGroup(Line(Q(1, 0), Q(9.3, 0), color=DIM, stroke_width=1.6), Line(Q(1, 0), Q(1, 1.08), color=DIM, stroke_width=1.6),
                     *[Text(str(k), font=FONT, font_size=20, color=DIM).move_to(Q(k, 0) + DOWN * 0.28) for k in (1, 3, 5, 7, 9)],
                     Text("1", font=FONT, font_size=20, color=DIM).move_to(Q(1, 1) + LEFT * 0.25))
        hb = VGroup(*[Polygon(Q(k, 0), Q(k, 1 / k), Q(k + 1, 1 / k), Q(k + 1, 0), stroke_color=SUM_C, stroke_width=1.6,
                              fill_color=SUM_C, fill_opacity=0.4) for k in range(1, 9)])
        hc = VMobject().set_points_smoothly([Q(x, 1 / x) for x in np.linspace(1, 9.3, 120)]).set_stroke(GOLD, 3.4)
        self.play(FadeIn(qax), run_time=0.6)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.1) for b in hb], lag_ratio=0.3), run_time=2.5)
        self.play(Create(hc), run_time=1.5)
        ib = Text("H₈ = 2.718  ≥  ∫₁⁹ dx/x = ln 9 = 2.197", font=FONT, font_size=27, color=GOLD)
        fitw(ib, 8.0).move_to([0, 2.6, 0])
        self.play(FadeIn(ib), run_time=0.6)
        self.wait(2.5)
        self.swap("Hₙ ≥ ln(n + 1) → ∞. Còn hiệu Hₙ − ln n\ntiến về hằng số Euler γ ≈ 0.5772", color=CURVE_C)
        gl = VGroup(*[Text(f"n = {lab}:  Hₙ − ln n = {GAMMA[n]:.5f}", font=FONT, font_size=25, color=WHITE if n < 10 ** 6 else GOLD)
                      for n, lab in ((10, "10"), (100, "100"), (1000, "1000"), (10 ** 6, "10⁶"))]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        gl.move_to([0, -5.2, 0])
        self.play(LaggedStart(*[FadeIn(l) for l in gl], lag_ratio=0.5), run_time=2.0)
        self.wait(4.0)

        # ---------- bình phương thì hội tụ ----------
        self.beat("squares")
        self.play(FadeOut(VGroup(ib, gl)), run_time=0.5)
        self.swap("Bình phương thì khác: 1 + 1/4 + 1/9 + …\nhội tụ về π²/6 ≈ 1.645 (Euler, 1734)", color=spectral(0.95))
        sb = VGroup(*[Polygon(Q(k, 0), Q(k, 1 / k ** 2), Q(k + 1, 1 / k ** 2), Q(k + 1, 0), stroke_color=spectral(0.95), stroke_width=1.6,
                              fill_color=spectral(0.95), fill_opacity=0.5) for k in range(1, 9)])
        self.play(hb.animate.set_fill(opacity=0.12).set_stroke(opacity=0.35), *[TransformFromCopy(hb[i], sb[i]) for i in range(8)], run_time=2.0)
        sl = VGroup(*[Text(s, font=FONT, font_size=25, color=c) for s, c in [
            ("n = 10:  1.5498", WHITE), ("n = 100:  1.6350", WHITE), ("π²/6 = 1.6449", GOLD)]]).arrange(DOWN, buff=0.18, aligned_edge=LEFT)
        sl.move_to([0, 2.5, 0])
        self.play(LaggedStart(*[FadeIn(l) for l in sl], lag_ratio=0.5), run_time=1.8)
        self.wait(2.0)
        self.swap("Số hạng phải nhỏ đi đủ nhanh:\n1/n thì chưa đủ, 1/n² thì đủ", color=GOLD)
        self.wait(4.5)
        self.play(FadeOut(VGroup(qax, hb, hc, sb, sl)), run_time=0.6)

        # ---------- chuỗi đan dấu ----------
        self.beat("alternating")
        A_C = spectral(0.5)
        self.swap("Đổi dấu xen kẽ: 1 − 1/2 + 1/3 − 1/4 + …\nthì lại hội tụ, về ln 2 ≈ 0.693", color=A_C)

        def NL(v, y=-3.6):
            return np.array([-3.4 + v * 6.0, y, 0.0])
        nl = VGroup(Line(NL(-0.02), NL(1.1), color=DIM, stroke_width=1.6),
                    *[VGroup(Line(NL(v) + DOWN * 0.08, NL(v) + UP * 0.08, color=DIM, stroke_width=1.4),
                             Text(str(v), font=FONT, font_size=20, color=DIM).move_to(NL(v) + DOWN * 0.3)) for v in (0, 0.5, 1)])
        self.play(FadeIn(nl), run_time=0.6)
        prev = 0.0
        arrs = VGroup()
        for k in range(10):
            yk = 2.6 - 0.58 * k
            a = Arrow(NL(prev, yk), NL(ALT[k], yk), buff=0, color=spectral(0.2 + 0.07 * k), stroke_width=3.5, max_tip_length_to_length_ratio=0.2)
            arrs.add(a)
            self.play(GrowArrow(a), run_time=0.55 if k < 4 else 0.35)
            prev = ALT[k]
        ln2 = DashedLine(NL(np.log(2), 2.9), NL(np.log(2), -3.6), dash_length=0.1, color=GOLD, stroke_width=2)
        lt = Text("S₁₀ = 0.6456     ln 2 = 0.6931", font=FONT, font_size=25, color=GOLD).move_to([0, -4.5, 0])
        self.play(Create(ln2), FadeIn(lt), run_time=0.8)
        self.swap("Mỗi bước nhỏ hơn bước trước và đổi chiều:\ntổng riêng zíc zắc, kẹp dần quanh ln 2", color=A_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(nl, arrs, ln2, lt)), run_time=0.6)

        # ---------- bỏ các số có chữ số 9 ----------
        self.beat("kempner")
        K_C = spectral(0.15)
        self.swap("Lạ hơn nữa: bỏ mọi 1/n mà n có chữ số 9\n(1/9, 1/19, 1/29, …, cả 1/90 … 1/99)", color=K_C)
        nums = VGroup(*[Text(str(n), font=FONT, font_size=26, color=(DIM if "9" in str(n) else WHITE)) for n in range(1, 41)])
        nums.arrange_in_grid(rows=5, cols=8, buff=(0.45, 0.35))
        fitw(nums, 7.6).move_to([0, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in nums], lag_ratio=0.04), run_time=1.6)
        cross = VGroup(*[Line(m.get_corner(DL), m.get_corner(UR), color=RED, stroke_width=3) for n, m in zip(range(1, 41), nums) if "9" in str(n)])
        self.play(LaggedStart(*[Create(c) for c in cross], lag_ratio=0.3), run_time=1.5)
        kt = Text("phần còn lại hội tụ:  tổng ≈ 22.92", font=FONT, font_size=28, color=GOLD).move_to([0, -2.6, 0])
        self.play(FadeIn(kt), run_time=0.6)
        self.swap("Số càng nhiều chữ số càng dễ chứa số 9:\nhầu hết các số hạng bị bỏ, nên tổng hữu hạn", color=GOLD)
        self.wait(4.5)
        self.play(FadeOut(VGroup(nums, cross, kt)), run_time=0.6)

        # ---------- chỉ giữ số nguyên tố: vẫn phân kỳ ----------
        self.beat("primes")
        P_C = spectral(0.6)
        self.swap("Ngược lại: chỉ giữ 1/p với p nguyên tố\n(1/2 + 1/3 + 1/5 + 1/7 + …). Tổng có hữu hạn không?", color=P_C)
        isp = lambda n: n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))
        pn = VGroup(*[Text(str(n), font=FONT, font_size=26, color=(P_C if isp(n) else DIM)) for n in range(1, 41)])
        pn.arrange_in_grid(rows=5, cols=8, buff=(0.45, 0.35))
        fitw(pn, 7.6).move_to([0, 0.2, 0])
        self.play(LaggedStart(*[FadeIn(m) for m in pn], lag_ratio=0.04), run_time=1.6)
        rings_ = VGroup(*[Circle(radius=0.3, color=P_C, stroke_width=2).move_to(m) for n, m in zip(range(1, 41), pn) if isp(n)])
        self.play(LaggedStart(*[Create(c) for c in rings_], lag_ratio=0.2), run_time=1.5)
        pl = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in [
            (f"p ≤ 100:  tổng = {PSUM[100]:.3f}", WHITE),
            (f"p ≤ 10 000:  tổng = {PSUM[10 ** 4]:.3f}", WHITE),
            (f"p ≤ 1 triệu:  tổng = {PSUM[10 ** 6]:.3f} ≈ ln(ln n) + 0.26", GOLD)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(pl, 7.8).move_to([0, -2.9, 0])
        for l in pl:
            self.play(FadeIn(l, shift=UP * 0.1), run_time=0.5)
            self.wait(1.2)
        self.swap("Vẫn phân kỳ, chỉ chậm hơn nữa: ln(ln n) → ∞.\nSố nguyên tố đủ dày để tổng không dừng", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(VGroup(pn, rings_, pl)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("độ nhô của n khối = (1 + 1/2 + … + 1/n) / 2 = Hₙ / 2", SUM_C),
            ("Hₙ ≈ ln n + 0.577 → ∞: chuỗi điều hoà phân kỳ", CURVE_C),
            ("1/3 + 1/4 ≥ 1/2,  1/5 + … + 1/8 ≥ 1/2,  …", WHITE),
            ("số hạng → 0 vẫn chưa đủ để chuỗi hội tụ", GOLD),
            ("1/n² → π²/6;  đan dấu 1 − 1/2 + 1/3 − … → ln 2", spectral(0.95)),
            ("bỏ số chứa 9: hội tụ;  chỉ 1/p: phân kỳ", spectral(0.6))]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: cần khoảng bao nhiêu khối để nhô\n10 chiều dài? Gợi ý: Hₙ ≈ ln n + 0.577", color=GOLD)
        self.wait(9.5)
        self.beat("end")
