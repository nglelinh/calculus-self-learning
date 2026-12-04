"""Reel riemann-rearrangement (chương 7, bài 07_05): sắp xếp lại chuỗi điều hoà đan dấu 1 − 1/2 + 1/3 − 1/4 + … để tổng bằng L bất kỳ.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching riemann_rearrangement.py RiemannRearrangement
Thứ tự gốc → ln 2 ≈ 0.693. Một dương, hai âm → (1/2) ln 2 ≈ 0.347. Thuật toán tham lam (lấy dương tới khi vượt L, rồi âm tới khi
xuống dưới L) cho L = 1.5, sau đó L = −0.5: cùng các số hạng, chỉ đổi thứ tự. Lời dẫn: vo_scripts_riemann_rearrangement.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

LN2 = np.log(2)
POS_C, NEG_C, TGT_C = spectral(0.45), spectral(0.98), GOLD
X0, XS = -3.7, 7.4 / 120        # chỉ số số hạng 0..120 → x
Y0, YS = -3.7, 1.75            # tổng −1 → y;  1 đơn vị tổng = 1.75


def greedy(L, N):
    """Thứ tự tham lam: dương tới khi tổng > L, rồi âm tới khi tổng ≤ L. Trả về list (số hạng, mẫu)."""
    p, n, s, out = 1, 2, 0.0, []
    while len(out) < N:
        while s <= L and len(out) < N:
            out.append((1 / p, p)); s += 1 / p; p += 2
        while s > L and len(out) < N:
            out.append((-1 / n, n)); s -= 1 / n; n += 2
    return out


def alt(N):
    return [((-1) ** k / (k + 1), k + 1) for k in range(N)]


def one_two(N):
    """1 dương, 2 âm: 1, −1/2, −1/4, 1/3, −1/6, −1/8, …"""
    out, k = [], 1
    while len(out) < N:
        out += [(1 / (2 * k - 1), 2 * k - 1), (-1 / (4 * k - 2), 4 * k - 2), (-1 / (4 * k), 4 * k)]
        k += 1
    return out[:N]


def partial(terms):
    s, out = 0.0, [0.0]
    for t, _ in terms:
        s += t; out.append(s)
    return out


N = 120
A, B, C, D = alt(N), one_two(N), greedy(1.5, N), greedy(-0.5, N)
SA, SB, SC, SD = partial(A), partial(B), partial(C), partial(D)
# kiểm tra số liệu
assert abs(SA[N] - LN2) < 0.01
assert abs(SB[N] - LN2 / 2) < 0.01
assert abs(partial(greedy(1.5, 1500))[-1] - 1.5) < 0.003 and abs(partial(greedy(-0.5, 1500))[-1] + 0.5) < 0.003
for X in (B, C, D):
    ds = [d for _, d in X]
    assert len(set(ds)) == N   # mỗi số hạng chỉ dùng một lần
assert [d for _, d in C[:10]] == [1, 3, 5, 2, 7, 9, 11, 13, 15, 4]
print("checks ok", round(SA[N], 4), round(SB[N], 4), round(SC[N], 4), round(SD[N], 4))


def P(k, s):
    return np.array([X0 + k * XS, Y0 + (s + 1) * YS, 0.0])


def term_str(t, d):
    return ("+" if t > 0 else "−") + ("1" if d == 1 else f"1/{d}")


class RiemannRearrangement(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Sắp xếp lại chuỗi đan dấu", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("1 − 1/2 + 1/3 − 1/4 + … = ln 2 ≈ 0.693.\nĐổi thứ tự các số hạng, tổng có đổi không?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)

        # trục
        axes = VGroup(Line(P(0, -1) + LEFT * 0.1, P(N, -1) + RIGHT * 0.2, color=DIM, stroke_width=1.6),
                      Line(P(0, -1), P(0, 2.1), color=DIM, stroke_width=1.6))
        for s in (-1, -0.5, 0, 0.5, 1, 1.5, 2):
            axes.add(Line(P(0, s) + LEFT * 0.08, P(0, s) + RIGHT * 0.08, color=DIM, stroke_width=1.4),
                     Text(f"{s:g}".replace("-", "−"), font=FONT, font_size=18, color=DIM).next_to(P(0, s), LEFT, buff=0.15))
        for k in (20, 40, 60, 80, 100, 120):
            axes.add(Text(str(k), font=FONT, font_size=18, color=DIM).next_to(P(k, -1), DOWN, buff=0.12))
        axes.add(Text("số số hạng", font=FONT, font_size=20, color=DIM).next_to(P(N, -1), DOWN + LEFT * 0.2, buff=0.45))
        axes.add(Text("tổng riêng", font=FONT, font_size=20, color=DIM).move_to(P(0, 2.1) + RIGHT * 0.95))
        self.beat("hook")
        self.play(Create(axes), run_time=1.0)

        # băng số hạng: 12 số hạng đầu theo thứ tự đang dùng
        strip_y = 3.35

        def strip(terms, label):
            g = VGroup()
            cells = []
            for i, (t, d) in enumerate(terms[:12]):
                c = POS_C if t > 0 else NEG_C
                box = RoundedRectangle(corner_radius=0.08, width=0.62, height=0.5, stroke_color=c, stroke_width=2.2,
                                       fill_color=c, fill_opacity=0.12)
                tx = Text(term_str(t, d), font=FONT, font_size=20, color=c).move_to(box)
                cells.append(VGroup(box, tx))
            row = VGroup(*cells).arrange(RIGHT, buff=0.06).move_to([0.1, strip_y, 0])
            lab = Text(label, font=FONT, font_size=21, color=DIM).next_to(row, UP, buff=0.12).align_to(row, LEFT)
            g.add(row, lab)
            return g

        stripA = strip(A, "thứ tự gốc")
        self.play(FadeIn(stripA), run_time=0.8)

        # đường tổng riêng
        def path(S, color, upto=None):
            pts = [P(k, S[k]) for k in range(len(S))]
            m = VMobject().set_points_as_corners(pts)
            m.set_stroke(color, 3.4)
            return m

        ln2_line = DashedLine(P(0, LN2), P(N, LN2), dash_length=0.12, color=GOLD, stroke_width=2)
        ln2_lab = Text("ln 2", font=FONT, font_size=22, color=GOLD).next_to(P(N, LN2), RIGHT, buff=0.08)
        kA = ValueTracker(0)
        curveA = always_redraw(lambda: path(SA[:max(int(kA.get_value()), 1) + 1], WHITE) if kA.get_value() >= 1 else VGroup())
        penA = glow_dot(color=WHITE, radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kA.get_value(), SA[min(int(round(kA.get_value())), N)])))
        self.add(curveA, penA)
        self.beat("original")
        self.play(kA.animate.set_value(N), run_time=9.0, rate_func=linear)
        penA.clear_updaters()
        self.play(Create(ln2_line), FadeIn(ln2_lab), run_time=0.8)
        self.wait(6.0)

        # ---------- một dương, hai âm ----------
        self.beat("one_two")
        stripB = strip(B, "một dương, hai âm")
        self.swap("Sắp xếp lại: sau mỗi số hạng dương\nlấy hai số hạng âm", color=WHITE)
        self.play(FadeTransform(stripA, stripB), run_time=0.9)
        half_line = DashedLine(P(0, LN2 / 2), P(N, LN2 / 2), dash_length=0.12, color=spectral(0.75), stroke_width=2)
        half_lab = Text("½ ln 2", font=FONT, font_size=22, color=spectral(0.75)).next_to(P(N, LN2 / 2), RIGHT, buff=0.08)
        kB = ValueTracker(0)
        curveB = always_redraw(lambda: path(SB[:max(int(kB.get_value()), 1) + 1], spectral(0.75)) if kB.get_value() >= 1 else VGroup())
        penB = glow_dot(color=spectral(0.75), radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kB.get_value(), SB[min(int(round(kB.get_value())), N)])))
        self.add(curveB, penB)
        self.play(kB.animate.set_value(N), run_time=8.0, rate_func=linear)
        penB.clear_updaters()
        self.play(Create(half_line), FadeIn(half_lab), run_time=0.8)
        self.swap("Cùng các số hạng, tổng giảm một nửa:\n≈ 0.347", color=spectral(0.75))
        self.wait(7.0)

        # ---------- tham lam L = 1.5 ----------
        self.beat("greedy")
        self.play(FadeOut(curveA), FadeOut(penA), FadeOut(curveB), FadeOut(penB), FadeOut(ln2_line), FadeOut(ln2_lab),
                  FadeOut(half_line), FadeOut(half_lab), run_time=0.8)
        stripC = strip(C, "tham lam cho L = 1.5")
        self.play(FadeTransform(stripB, stripC), run_time=0.9)
        Lt = ValueTracker(1.5)
        tgt = always_redraw(lambda: DashedLine(P(0, Lt.get_value()), P(N, Lt.get_value()), dash_length=0.12, color=GOLD, stroke_width=2.6))
        tgt_lab = always_redraw(lambda: Text(f"L = {Lt.get_value():.1f}".replace("-", "−"), font=FONT, font_size=23, color=GOLD).next_to(P(N, Lt.get_value()), RIGHT, buff=0.08))
        self.play(Create(tgt), FadeIn(tgt_lab), run_time=0.8)
        self.swap("Thuật toán tham lam: lấy số hạng dương\ntới khi tổng vượt L, rồi lấy số hạng âm\ntới khi tổng xuống dưới L", color=GOLD)
        kC = ValueTracker(0)
        curveC = always_redraw(lambda: path(SC[:max(int(kC.get_value()), 1) + 1], spectral(0.3)) if kC.get_value() >= 1 else VGroup())
        penC = glow_dot(color=spectral(0.3), radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kC.get_value(), SC[min(int(round(kC.get_value())), N)])))
        self.add(curveC, penC)
        self.play(kC.animate.set_value(12), run_time=9.0, rate_func=linear)
        self.swap("Mỗi lần vượt qua L là đổi dấu.\nSố hạng nhỏ dần nên dao động nhỏ dần", color=WHITE)
        self.play(kC.animate.set_value(N), run_time=9.0, rate_func=linear)
        penC.clear_updaters()
        self.wait(5.0)

        # ---------- đổi L = −0.5 ----------
        self.beat("change_L")
        stripD = strip(D, "tham lam cho L = −0.5")
        self.swap("Đổi mục tiêu: L = −0.5.\nCùng các số hạng, chỉ đổi thứ tự", color=GOLD)
        kD = ValueTracker(0)
        curveD = always_redraw(lambda: path(SD[:max(int(kD.get_value()), 1) + 1], spectral(0.85)) if kD.get_value() >= 1 else VGroup())
        penD = glow_dot(color=spectral(0.85), radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kD.get_value(), SD[min(int(round(kD.get_value())), N)])))
        self.play(FadeTransform(stripC, stripD), Lt.animate.set_value(-0.5), run_time=1.5)
        self.add(curveD, penD)
        self.play(kD.animate.set_value(N), run_time=9.0, rate_func=linear)
        penD.clear_updaters()
        self.swap("Tổng riêng bám sát −0.5.\nĐịnh lý Riemann: với mọi L đều có\nmột cách sắp xếp như vậy", color=WHITE)
        self.wait(7.0)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.play(FadeOut(curveC), FadeOut(penC), FadeOut(curveD), FadeOut(penD), FadeOut(tgt), FadeOut(tgt_lab),
                  FadeOut(stripD), FadeOut(axes), run_time=0.8)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("1 − 1/2 + 1/3 − 1/4 + … hội tụ về ln 2", WHITE),
            ("nhưng không hội tụ tuyệt đối: tổng |số hạng| = ∞", DIM),
            ("sắp xếp lại được để tổng bằng mọi L", GOLD),
            ("tham lam: dương tới khi vượt L, âm tới khi dưới L", spectral(0.3)),
            ("hội tụ tuyệt đối thì mọi thứ tự cho cùng tổng", spectral(0.75)),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(2.2)
        self.wait(3.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: muốn tổng bằng 0, số hạng đầu tiên\ncủa thứ tự tham lam là gì?\nCòn nếu muốn tổng bằng 2?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
