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


def two_one(N):
    """2 dương, 1 âm: 1, 1/3, −1/2, 1/5, 1/7, −1/4, …"""
    out, k = [], 1
    while len(out) < N:
        out += [(1 / (4 * k - 3), 4 * k - 3), (1 / (4 * k - 1), 4 * k - 1), (-1 / (2 * k), 2 * k)]
        k += 1
    return out[:N]


def ramp_L(k):
    return RAMP_C * np.log1p(k)


def climb(N):
    """Tham lam với mục tiêu tăng dần L_k = 0.33·ln(1 + k) → ∞: tổng riêng leo lên vô cùng."""
    p, n, s, out = 1, 2, 0.0, []
    while len(out) < N:
        if s <= ramp_L(len(out)):
            out.append((1 / p, p)); s += 1 / p; p += 2
        else:
            out.append((-1 / n, n)); s -= 1 / n; n += 2
    return out


RAMP_C = 0.33


def sq_alt(N):
    return [((-1) ** k / (k + 1) ** 2, k + 1) for k in range(N)]


def sq_one_two(N):
    return [((1 if t > 0 else -1) / d ** 2, d) for t, d in one_two(N)]


def harm(n):
    return np.log(n) + np.euler_gamma + 1 / (2 * n) - 1 / (12 * n * n)


def pos_sum(n):
    return harm(2 * n) - 0.5 * harm(n)


N = 120
A, B, C, D = alt(N), one_two(N), greedy(1.5, N), greedy(-0.5, N)
E, F, G, H = two_one(N), climb(N), sq_alt(N), sq_one_two(N)
SA, SB, SC, SD = partial(A), partial(B), partial(C), partial(D)
SE, SF, SG, SH = partial(E), partial(F), partial(G), partial(H)
PI12 = np.pi ** 2 / 12
# kiểm tra số liệu
assert abs(SA[N] - LN2) < 0.01
assert abs(SB[N] - LN2 / 2) < 0.01
assert abs(partial(greedy(1.5, 1500))[-1] - 1.5) < 0.003 and abs(partial(greedy(-0.5, 1500))[-1] + 0.5) < 0.003
assert abs(SE[N] - 1.5 * LN2) < 0.01
assert SF[N] > 1.5 and max(SF) < 2.1 and max(abs(SF[k] - ramp_L(k)) for k in range(20, N + 1)) < 0.1
assert abs(SG[N] - PI12) < 0.001 and abs(SH[N] - PI12) < 0.01
assert abs(pos_sum(1000) - sum(1 / (2 * k - 1) for k in range(1, 1001))) < 1e-6
gr = greedy(1.5, 20000)
assert abs(sum(t > 0 for t, _ in gr) / sum(t < 0 for t, _ in gr) - np.exp(2 * (1.5 - LN2))) < 0.15
assert abs(np.exp(2 * (1.5 - LN2)) - 5.0) < 0.05
for X in (B, C, D, E, F):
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

        def strip(terms, label, sq=False):
            g = VGroup()
            cells = []
            for i, (t, d) in enumerate(terms[:12]):
                c = POS_C if t > 0 else NEG_C
                box = RoundedRectangle(corner_radius=0.08, width=0.62, height=0.5, stroke_color=c, stroke_width=2.2,
                                       fill_color=c, fill_opacity=0.12)
                tx = Text(term_str(t, d * d if sq else d), font=FONT, font_size=19 if sq else 20, color=c).move_to(box)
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
        tgt_lab = always_redraw(lambda: Text(f"L = {Lt.get_value():.2f}".replace("-", "−"), font=FONT, font_size=23, color=GOLD).move_to(P(N, Lt.get_value()) + UP * 0.25 + LEFT * 0.45))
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

        # ---------- p dương, q âm ----------
        self.beat("pq")
        self.play(FadeOut(curveC), FadeOut(penC), FadeOut(curveD), FadeOut(penD), run_time=0.7)
        stripE = strip(E, "hai dương, một âm")
        self.swap("Thử theo mẫu: hai số hạng dương,\nrồi một số hạng âm", color=WHITE)
        self.play(FadeTransform(stripD, stripE), Lt.animate.set_value(1.5 * LN2), run_time=1.2)
        kE = ValueTracker(0)
        curveE = always_redraw(lambda: path(SE[:max(int(kE.get_value()), 1) + 1], spectral(0.6)) if kE.get_value() >= 1 else VGroup())
        penE = glow_dot(color=spectral(0.6), radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kE.get_value(), SE[min(int(round(kE.get_value())), N)])))
        self.add(curveE, penE)
        self.play(kE.animate.set_value(N), run_time=8.0, rate_func=linear)
        penE.clear_updaters()
        self.swap("Tổng ≈ 1.04 = (3/2)·ln 2. Quy luật: p dương,\nq âm luân phiên cho ln 2 + ½·ln(p/q)", color=spectral(0.6))
        self.wait(6.0)
        self.swap("1 : 1 → ln 2 ≈ 0.693;   1 : 2 → ½ ln 2 ≈ 0.347\n2 : 1 → ln 2 + ½ ln 2 ≈ 1.040", color=WHITE)
        self.wait(6.0)
        self.swap("Muốn L = 1.5 thì p/q = e^(2(1.5 − ln 2)) ≈ 5:\ntham lam lấy chừng 5 dương cho mỗi âm", color=GOLD)
        self.wait(6.0)

        # ---------- leo lên vô cùng ----------
        self.beat("infinity")
        self.play(FadeOut(curveE), FadeOut(penE), FadeOut(tgt), FadeOut(tgt_lab), run_time=0.7)
        stripF = strip(F, "tham lam, mục tiêu tăng dần")
        ramp = DashedVMobject(VMobject().set_points_smoothly([P(k, ramp_L(k)) for k in np.linspace(0, N, 60)]),
                              num_dashes=60).set_stroke(GOLD, 2.6)
        ramp_lab = Text("L → ∞", font=FONT, font_size=23, color=GOLD).move_to(P(N, ramp_L(N)) + UP * 0.3 + LEFT * 0.4)
        self.swap("Cho mục tiêu tăng dần mãi:\nL = 0.33·ln(1 + k), không bị chặn", color=GOLD)
        self.play(FadeTransform(stripE, stripF), Create(ramp), FadeIn(ramp_lab), run_time=1.2)
        kF = ValueTracker(0)
        curveF = always_redraw(lambda: path(SF[:max(int(kF.get_value()), 1) + 1], spectral(0.15)) if kF.get_value() >= 1 else VGroup())
        penF = glow_dot(color=spectral(0.15), radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(P(kF.get_value(), SF[min(int(round(kF.get_value())), N)])))
        self.add(curveF, penF)
        self.play(kF.animate.set_value(N), run_time=9.0, rate_func=linear)
        penF.clear_updaters()
        self.swap("Tổng riêng leo lên vô cùng (chậm, như ln),\nvẫn với đúng các số hạng ấy, mỗi số một lần", color=WHITE)
        self.wait(6.0)
        self.swap("Tương tự: có thể bắt tổng riêng dao động mãi\ngiữa hai số bất kỳ", color=spectral(0.15))
        self.wait(5.0)

        # ---------- vì sao: dương và âm đều phân kỳ ----------
        self.beat("why")
        self.play(FadeOut(curveF), FadeOut(penF), FadeOut(ramp), FadeOut(ramp_lab), FadeOut(stripF), FadeOut(axes), run_time=0.8)
        self.swap("Vì sao làm được? Tách riêng phần dương\nvà phần âm rồi cộng từng phần", color=WHITE)
        lg = ValueTracker(1.0)

        def counters():
            n = int(round(10 ** lg.get_value()))
            ps, ns = pos_sum(n), 0.5 * harm(n)
            bw = 0.55
            g = VGroup(
                Text(f"n = {n:,}".replace(",", "."), font=FONT, font_size=30, color=DIM).move_to([0, 2.6, 0]),
                Text("1 + 1/3 + 1/5 + … (n số hạng)", font=FONT, font_size=26, color=POS_C).move_to([0, 1.6, 0]),
                Rectangle(width=bw * ps, height=0.42, stroke_width=0, fill_color=POS_C, fill_opacity=0.75).move_to([-3.6 + bw * ps / 2, 0.85, 0]),
                Text(f"≈ {ps:.2f}", font=FONT, font_size=26, color=POS_C).move_to([-3.6 + bw * ps + 0.75, 0.85, 0]),
                Text("1/2 + 1/4 + 1/6 + … (n số hạng)", font=FONT, font_size=26, color=NEG_C).move_to([0, -0.4, 0]),
                Rectangle(width=bw * ns, height=0.42, stroke_width=0, fill_color=NEG_C, fill_opacity=0.75).move_to([-3.6 + bw * ns / 2, -1.15, 0]),
                Text(f"≈ {ns:.2f}", font=FONT, font_size=26, color=NEG_C).move_to([-3.6 + bw * ns + 0.75, -1.15, 0]),
            )
            return g

        cn = always_redraw(counters)
        self.add(cn)
        self.play(lg.animate.set_value(6.0), run_time=8.0, rate_func=linear)
        cn.clear_updaters()
        self.swap("Cả hai phần đều tăng tới vô cùng (như ln n),\nnhưng từng số hạng thì nhỏ dần về 0", color=GOLD)
        self.wait(6.0)
        self.swap("Nên luôn còn đủ dương để vượt lên L, đủ âm\nđể kéo xuống, và bước nhảy cứ nhỏ dần", color=WHITE)
        self.wait(6.0)

        # ---------- hội tụ tuyệt đối: thứ tự không quan trọng ----------
        self.beat("absolute")
        self.play(FadeOut(cn), FadeIn(axes), run_time=0.8)
        stripG = strip(G, "bình phương mẫu: 1 − 1/4 + 1/9 − …", sq=True)
        self.swap("Chuỗi 1 − 1/4 + 1/9 − 1/16 + … hội tụ tuyệt đối:\ntổng |số hạng| = π²/6, hữu hạn", color=WHITE)
        self.play(FadeIn(stripG), run_time=0.8)
        pi_line = DashedLine(P(0, PI12), P(N, PI12), dash_length=0.12, color=GOLD, stroke_width=2)
        pi_lab = Text("π²/12", font=FONT, font_size=22, color=GOLD).next_to(P(N, PI12), RIGHT, buff=0.08)
        kG = ValueTracker(0)
        curveG = always_redraw(lambda: path(SG[:max(int(kG.get_value()), 1) + 1], WHITE) if kG.get_value() >= 1 else VGroup())
        curveH = always_redraw(lambda: path(SH[:max(int(kG.get_value()), 1) + 1], spectral(0.75)) if kG.get_value() >= 1 else VGroup())
        self.add(curveG, curveH)
        self.play(kG.animate.set_value(N), run_time=7.0, rate_func=linear)
        self.play(Create(pi_line), FadeIn(pi_lab), run_time=0.8)
        self.swap("Thứ tự gốc (trắng) và một dương, hai âm (tím)\nđều về π²/12 ≈ 0.822", color=spectral(0.75))
        self.wait(6.0)
        self.swap("Hội tụ tuyệt đối thì mọi cách sắp xếp\ncho cùng một tổng", color=GOLD)
        self.wait(5.0)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.play(FadeOut(curveG), FadeOut(curveH), FadeOut(pi_line), FadeOut(pi_lab),
                  FadeOut(stripG), FadeOut(axes), run_time=0.8)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("1 − 1/2 + 1/3 − 1/4 + … hội tụ về ln 2", WHITE),
            ("nhưng không hội tụ tuyệt đối: tổng |số hạng| = ∞", DIM),
            ("sắp xếp lại được để tổng bằng mọi L", GOLD),
            ("tham lam: dương tới khi vượt L, âm tới khi dưới L", spectral(0.3)),
            ("p dương, q âm luân phiên: ln 2 + ½·ln(p/q)", spectral(0.6)),
            ("hội tụ tuyệt đối thì mọi thứ tự cho cùng tổng", spectral(0.75)),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.6, 0])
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
