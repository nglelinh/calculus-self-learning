"""Reel field-flow-div-curl (chương 14, bài 14_01): hạt trôi theo trường vectơ, bánh xe nhỏ đo curl, vòng chất lỏng đo div.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching field_flow_div_curl.py FieldFlowDivCurl
Ba trường tuyến tính F = M·p (xoáy, nguồn, trượt) nên dòng chảy tính đúng bằng e^(tM): diện tích vòng = A₀·e^(div·t),
bánh xe quay với vận tốc góc curl/2. Lời dẫn và mốc giây: vo_scripts_field_flow_div_curl.py.
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

SC, OC = 1.45, np.array([0.0, 1.55, 0.0])
BX, BY = 2.3, 2.0
FIELDS = {
    "rot": np.array([[0.0, -1.0], [1.0, 0.0]]),
    "src": np.array([[0.6, 0.0], [0.0, 0.6]]),
    "shear": np.array([[0.0, 1.0], [0.0, 0.0]]),
    "sink": np.array([[-0.5, 0.0], [0.0, -0.5]]),
    "spiral": np.array([[-0.3, -1.0], [1.0, -0.3]]),
    "hyper": np.array([[0.6, 0.0], [0.0, -0.6]]),
}
WHEEL = np.array([1.1, 0.9])
RING_C, RING_R = np.array([-1.0, -0.6]), 0.42
PART_C = spectral(0.5)
rng = np.random.default_rng(3)
P0 = rng.uniform(-1, 1, (70, 2)) * [BX, BY]
PH = rng.uniform(0, 1, 70)


def expm2(M, t):
    out, term = np.eye(2), np.eye(2)
    for k in range(1, 30):
        term = term @ (M * t) / k
        out = out + term
    return out


def div(M):
    return float(M[0, 0] + M[1, 1])


def curl(M):
    return float(M[1, 0] - M[0, 1])


def shoelace(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


# kiểm tra số liệu
assert (div(FIELDS["rot"]), curl(FIELDS["rot"])) == (0.0, 2.0)
assert (div(FIELDS["src"]), curl(FIELDS["src"])) == (1.2, 0.0)
assert (div(FIELDS["shear"]), curl(FIELDS["shear"])) == (0.0, -1.0)
ring0 = np.array([[RING_R * np.cos(a), RING_R * np.sin(a)] for a in np.linspace(0, 2 * np.pi, 400, endpoint=False)])
for name, M in FIELDS.items():
    E = expm2(M, 1.0)
    assert abs(shoelace(ring0 @ E.T) / shoelace(ring0) - np.exp(div(M))) < 1e-9
assert abs(np.linalg.det(expm2(FIELDS["shear"], 2.0)) - 1) < 1e-12
assert (div(FIELDS["sink"]), curl(FIELDS["sink"])) == (-1.0, 0.0)
assert abs(div(FIELDS["spiral"]) + 0.6) < 1e-12 and curl(FIELDS["spiral"]) == 2.0
assert (div(FIELDS["hyper"]), curl(FIELDS["hyper"])) == (0.0, 0.0)
# câu đố: F = (x − y, x + y): div 2, curl 2


def W(p):
    return OC + SC * np.array([p[0], p[1], 0.0])


class FieldFlowDivCurl(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def arrows(self, M):
        gr = VGroup()
        for x in np.linspace(-2.0, 2.0, 9):
            for y in np.linspace(-1.75, 1.75, 8):
                v = M @ np.array([x, y])
                n = np.linalg.norm(v)
                if n < 1e-6:
                    continue
                L = 0.12 + 0.22 * min(n / 2.0, 1.0)
                q = W((x, y))
                gr.add(Arrow(q, q + L * np.array([*v / n, 0]), buff=0, color=spectral(0.2 + 0.6 * min(n / 2.5, 1)),
                             stroke_width=2.2, max_tip_length_to_length_ratio=0.35).set_opacity(0.55))
        return gr

    def run_field(self, M, period, t_run, notes, clamp=99.0, speed=0.4, ring_c=RING_C):
        t = ValueTracker(0.0)

        def pos(i, tt):
            s = (tt / period + PH[i]) % 1.0
            p = P0[i] * (0.35 if div(M) > 0 else 1.0)
            return expm2(M, s * period) @ p

        def parts():
            gr = VGroup()
            tt = t.get_value()
            for i in range(len(P0)):
                p = pos(i, tt)
                if abs(p[0]) > BX or abs(p[1]) > BY:
                    continue
                sph = (tt / period + PH[i]) % 1.0 * period
                if sph < 0.12:
                    continue
                q = expm2(M, sph - 0.12) @ (P0[i] * (0.35 if div(M) > 0 else 1.0))
                gr.add(Line(W(q), W(p), color=PART_C, stroke_width=2.5).set_opacity(0.6))
                gr.add(Dot(W(p), radius=0.035, color=WHITE))
            return gr

        def wheel():
            a = curl(M) / 2 * t.get_value()
            c = W(WHEEL)
            gr = VGroup(Circle(radius=0.32, color=GOLD, stroke_width=2.5).move_to(c))
            for k in range(4):
                d = np.array([np.cos(a + k * np.pi / 2), np.sin(a + k * np.pi / 2), 0])
                gr.add(Line(c, c + 0.32 * d, color=GOLD, stroke_width=3))
            gr.add(Dot(c, radius=0.05, color=GOLD))
            return gr

        def ring():
            E = expm2(M, min(t.get_value(), clamp))
            pts = (ring0[::8] @ E.T) + E @ ring_c
            return Polygon(*[W(p) for p in pts], stroke_color=spectral(0.85), stroke_width=3,
                           fill_color=spectral(0.85), fill_opacity=0.3)

        def readout():
            tt = min(t.get_value(), clamp)
            ratio = np.exp(div(M) * tt)
            ang = np.degrees(curl(M) / 2 * t.get_value())
            return VGroup(
                Text(f"div F = {div(M):+.1f}    vòng: diện tích × {ratio:.2f}", font=FONT, font_size=26, color=spectral(0.85)),
                Text(f"curl F = {curl(M):+.1f}    bánh xe quay {ang:+.0f}°", font=FONT, font_size=26, color=GOLD),
            ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, -2.75, 0])

        ar = self.arrows(M)
        pt = always_redraw(parts)
        wh = always_redraw(wheel)
        rg = always_redraw(ring)
        rd = always_redraw(readout)
        self.play(FadeIn(ar), run_time=0.8)
        self.add(pt)
        self.play(t.animate.set_value(t_run * 0.3), run_time=t_run * 0.3 / speed, rate_func=linear)
        self.add(rg, wh, rd)
        self.swap(notes[0][0], color=notes[0][1])
        self.play(t.animate.set_value(t_run), run_time=t_run * 0.7 / speed, rate_func=linear)
        for txt, col in notes[1:]:
            self.swap(txt, color=col)
            self.wait(5.0)
        for m in (pt, wh, rg, rd):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ar, pt, wh, rg, rd)), run_time=0.7)

    def construct(self):
        add_bg(self)
        title = Text("Trường vectơ: div và curl", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Mỗi điểm một mũi tên vận tốc.\nThả hạt bụi vào, chúng trôi theo", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        box = Rectangle(width=2 * BX * SC, height=2 * BY * SC, stroke_color=DIM, stroke_width=1.2).move_to(OC)
        self.add(box)
        self.beat("hook")
        self.wait(2.0)

        self.beat("rot")
        self.run_field(FIELDS["rot"], 2 * np.pi, 7.0, [
            ("Trường xoáy F = (−y, x). Bánh xe vàng đo độ xoáy,\nvòng tím đo độ giãn", WHITE),
            ("Bánh xe quay đều: curl = 2. Vòng xoay theo\nnhưng không to ra: div = 0", GOLD),
            ("Hạt chạy vòng tròn quanh gốc,\nvòng tím giữ đúng diện tích ban đầu", spectral(0.85)),
        ])

        self.beat("src")
        self.run_field(FIELDS["src"], 3.0, 3.6, [
            ("Trường nguồn F = 0.6·(x, y): mọi hạt\nchạy ra xa gốc", WHITE),
            ("Vòng phình ra theo e^(1.2t): div = 1.2.\nBánh xe đứng yên: curl = 0", spectral(0.85)),
            ("Không có xoáy: hạt chạy thẳng theo các tia\nxuất phát từ gốc", WHITE),
        ], clamp=1.0, ring_c=np.array([-0.6, -0.35]))

        self.beat("shear")
        self.run_field(FIELDS["shear"], 4.0, 6.0, [
            ("Trường trượt F = (y, 0): dòng chảy thẳng,\ntầng trên nhanh hơn tầng dưới", WHITE),
            ("Dòng thẳng mà bánh xe vẫn quay: curl = −1.\nVòng bị kéo méo, diện tích giữ nguyên", GOLD),
            ("Bánh xe quay vì nước phía trên đẩy mạnh hơn\nphía dưới: curl đo chênh lệch đó", GOLD),
        ], clamp=1.2, ring_c=np.array([0.8, -0.9]))

        self.beat("sink")
        self.run_field(FIELDS["sink"], 3.0, 4.0, [
            ("Trường giếng F = −0.5·(x, y): mọi hạt\nchảy dồn về gốc", WHITE),
            ("Vòng co lại theo e^(−t): div = −1 < 0.\nBánh xe vẫn đứng yên: curl = 0", spectral(0.85)),
            ("div âm: chất lỏng bị hút vào (giếng).\ndiv dương: chất lỏng phun ra (nguồn)", WHITE),
            ("Lượng chảy ra khỏi một vòng nhỏ ≈ div × diện tích:\nở đây âm, chất lỏng chỉ chảy vào", spectral(0.85)),
        ], clamp=1.4, ring_c=np.array([-1.0, -0.6]))

        self.beat("spiral")
        self.run_field(FIELDS["spiral"], 2 * np.pi, 6.0, [
            ("Ghép cả hai: F = (−0.3x − y, x − 0.3y).\nHạt xoắn ốc vào gốc", WHITE),
            ("Bánh xe quay: curl = 2. Vòng vừa xoay\nvừa co: div = −0.6", GOLD),
            ("Trường tuyến tính F = M·p:\ndiv = vết của M, curl = M₂₁ − M₁₂", spectral(0.5)),
        ], clamp=2.0, ring_c=np.array([1.0, -0.8]))

        self.beat("hyper")
        self.run_field(FIELDS["hyper"], 2.5, 3.0, [
            ("Trường yên ngựa F = (0.6x, −0.6y): kéo dãn\ntheo x, ép lại theo y", WHITE),
            ("Vòng bị kéo dài thành elip, nhưng diện tích\ngiữ nguyên: div = 0.6 − 0.6 = 0", spectral(0.85)),
            ("Bánh xe không quay: curl = 0.\nBiến dạng mạnh mà không giãn, không xoáy", GOLD),
        ], clamp=1.5, ring_c=np.array([-0.3, 1.0]))

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.play(FadeOut(box), run_time=0.5)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("F = (P, Q)", WHITE),
            ("div F = ∂P/∂x + ∂Q/∂y: tốc độ giãn diện tích", spectral(0.85)),
            ("curl F = ∂Q/∂x − ∂P/∂y: 2 × tốc độ quay", GOLD),
            ("xoáy: (0, 2);  nguồn: (1.2, 0);  trượt: (0, −1)", spectral(0.5)),
            ("giếng: (−1, 0);  xoắn ốc: (−0.6, 2);  yên ngựa: (0, 0)", spectral(0.3))]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.4, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: với F = (x − y, x + y), vòng chất lỏng\ngiãn hay co, bánh xe quay chiều nào?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
