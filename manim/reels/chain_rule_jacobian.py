"""Reel chain-rule-jacobian (chương 11, bài 11_01): một ô lưới nhỏ đi qua hai phép biến đổi liên tiếp; Jacobian của hợp là tích hai Jacobian.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching chain_rule_jacobian.py ChainRuleJacobian
Không gian (s, t) --G--> (x, y) --F--> (u, v), với G(s, t) = (s² − t², 2st) (det J_G = 4(s² + t²)) và
F(x, y) = (x + 0.3y², y + 0.2x²) (det J_F = 1 − 0.24xy). Mọi hình vẽ bằng always_redraw từ ValueTracker (không dùng TracedPath).
Lời dẫn: vo_scripts_chain_rule_jacobian.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT
import re as _re


def _mk(t):
    """J_G → J<sub>G</sub>, J_(F∘G) → J<sub>F∘G</sub>, z_r → z<sub>r</sub> (chỉ số dưới thật, không để lộ dấu _)."""
    t = _re.sub(r"_\(([^)]*)\)", r"<sub>\1</sub>", t)
    return _re.sub(r"_([A-Za-zθ])", r"<sub>\1</sub>", t)


def para(text, size=30, color=WHITE, y=0.0, x=0.0, w=7.8):
    m = MarkupText(_mk(text), font=FONT, font_size=size, color=color, line_spacing=1.1)
    if m.width > w:
        m.scale_to_fit_width(w)
    return m.move_to([x, y, 0])


def MT(text, **kw):
    return MarkupText(_mk(text), **kw)

S0, T0 = 0.8, 0.4                      # điểm gốc trong (s, t)
H = 0.25                               # cạnh ô vuông nhỏ
S1, T1 = 0.0, 1.3                      # miền lưới (s, t)
SC = 1.4
C1 = np.array([-1.6, 2.9, 0.0])
C2 = np.array([-1.6, 0.2, 0.0])
C3 = np.array([-1.6, -2.5, 0.0])
G_C, F_C = spectral(0.2), spectral(0.7)


def G(p):
    s, t = p
    return np.array([s * s - t * t, 2 * s * t])


def F(p):
    x, y = p
    return np.array([x + 0.3 * y * y, y + 0.2 * x * x])


def JG(p):
    s, t = p
    return np.array([[2 * s, -2 * t], [2 * t, 2 * s]])


def JF(p):
    x, y = p
    return np.array([[1.0, 0.6 * y], [0.4 * x, 1.0]])


P0 = np.array([S0, T0])
Q0 = G(P0)
R0 = F(Q0)
DG, DF = np.linalg.det(JG(P0)), np.linalg.det(JF(Q0))
assert abs(DG - 3.2) < 1e-12 and abs(DF - (1 - 0.24 * Q0[0] * Q0[1])) < 1e-12


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def cell_edge(p, h, n=12):
    s, t = p
    return ([(s + h * k / n, t) for k in range(n)] + [(s + h, t + h * k / n) for k in range(n)] +
            [(s + h - h * k / n, t + h) for k in range(n)] + [(s, t + h - h * k / n) for k in range(n)])


def poly_area(P):
    x, y = P[:, 0], P[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


class ChainRuleJacobian(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Quy tắc chuỗi và ma trận Jacobi", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Quy tắc chuỗi: khi biến này phụ thuộc biến kia,\nđạo hàm truyền qua từng tầng như thế nào?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        # ---------- một tham số: điểm chạy trên đường tròn ----------
        self.beat("one_param")
        self.swap("Điểm chạy trên đường tròn: x = cos t, y = sin t.\nĐộ cao z = x²y thay đổi nhanh thế nào theo t?", color=spectral(0.5))
        tt = ValueTracker(0.0)
        CP, RC = np.array([-1.9, 2.1, 0.0]), 1.35
        GO = np.array([-3.7, -2.6, 0.0])
        KT, KZ1 = 7.2 / TAU, 3.0

        def zt(t):
            return np.cos(t) ** 2 * np.sin(t)

        def dz_chain(t):
            x, y = np.cos(t), np.sin(t)
            return 2 * x * y * (-np.sin(t)) + x * x * np.cos(t)

        circ = Circle(radius=RC, color=DIM, stroke_width=2).move_to(CP)
        ax_t = VGroup(Arrow(GO + LEFT * 0.1, GO + RIGHT * 7.5, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                      Line(GO + DOWN * 1.3, GO + UP * 1.3, color=DIM, stroke_width=2),
                      Text("t", font=FONT, font_size=22, color=DIM).move_to(GO + RIGHT * 7.6 + DOWN * 0.25),
                      Text("z(t)", font=FONT, font_size=22, color=DIM).move_to(GO + UP * 1.5 + RIGHT * 0.3))

        def dyn():
            t = tt.get_value()
            g = VGroup()
            P = CP + RC * np.array([np.cos(t), np.sin(t), 0.0])
            g.add(Line(CP, P, color=spectral(0.5), stroke_width=2).set_stroke(opacity=0.6))
            g.add(Arrow(P, P + 0.9 * np.array([-np.sin(t), np.cos(t), 0.0]), buff=0, color=spectral(0.2), stroke_width=4, tip_length=0.15))
            g.add(glow_dot(color=WHITE, radius=0.05, halo=0.2).move_to(P))
            ts = np.linspace(0, max(t, 1e-3), 120)
            g.add(VMobject().set_points_as_corners([GO + np.array([KT * u, KZ1 * zt(u), 0.0]) for u in ts]).set_stroke(GOLD, 4))
            Q = GO + np.array([KT * t, KZ1 * zt(t), 0.0])
            m = dz_chain(t)
            d = np.array([KT, KZ1 * m, 0.0])
            d = d / np.linalg.norm(d) * 0.8
            g.add(Line(Q - d, Q + d, color=spectral(0.9), stroke_width=3))
            g.add(glow_dot(color=GOLD, radius=0.05, halo=0.18).move_to(Q))
            return g

        dg = always_redraw(dyn)
        info = always_redraw(lambda: VGroup(
            Text(f"t = {vn(tt.get_value())}", font=FONT, font_size=26, color=WHITE),
            Text(f"dz/dt = 2xy·(−sin t) + x²·cos t = {vn(dz_chain(tt.get_value()), 3)}", font=FONT, font_size=24, color=spectral(0.9)),
        ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([1.6, 2.1, 0]).scale_to_fit_width(4.0))
        self.play(Create(circ), FadeIn(ax_t), run_time=1.2)
        self.add(dg, info)
        self.play(tt.animate.set_value(PI), run_time=7.0, rate_func=linear)
        form = para("dz/dt = fₓ · dx/dt + fᵧ · dy/dt", size=32, color=GOLD, y=-5.0, w=8.0)
        self.play(FadeIn(form), run_time=0.8)
        self.swap("Độ dốc tiếp tuyến (đỏ) luôn bằng tổng hai đóng góp:\nfₓ nhân tốc độ của x, cộng fᵧ nhân tốc độ của y", color=GOLD)
        self.play(tt.animate.set_value(TAU), run_time=7.0, rate_func=linear)
        chk = para("kiểm tra: z = cos²t · sin t, đạo hàm trực tiếp cho cùng kết quả", size=26, color=WHITE, y=-5.9, w=8.0)
        self.play(FadeIn(chk), run_time=0.8)
        self.wait(3.0)
        for m in (dg, info):
            m.clear_updaters()
        self.play(FadeOut(VGroup(circ, ax_t, dg, info, form, chk)), run_time=0.8)
        self.swap("Giờ thay một điểm bằng cả một ô lưới nhỏ,\nđi qua hai phép biến đổi liên tiếp", color=WHITE)

        m1, m2 = ValueTracker(0.0), ValueTracker(0.0)     # mức biến dạng G, F (0: chưa, 1: xong)
        par = ValueTracker(0.0)                           # ô lớn → ô nhỏ dần (tiếp tuyến hoá)
        show1, show2, show3 = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0)

        def to(C, q):
            return C + SC * np.array([q[0], q[1], 0.0])

        def img1(p):
            mv = m1.get_value()
            return (1 - mv) * np.asarray(p, float) + mv * G(p)

        def img2(q):
            mv = m2.get_value()
            return (1 - mv) * np.asarray(q, float) + mv * F(q)

        def grid(C, img, rng_a, rng_b, col, n=9):
            gr = VGroup()
            for a in np.linspace(*rng_a, n):
                gr.add(VMobject().set_points_as_corners([to(C, img((a, b))) for b in np.linspace(*rng_b, 40)])
                       .set_stroke(col, 1.3, opacity=0.55))
            for b in np.linspace(*rng_b, n):
                gr.add(VMobject().set_points_as_corners([to(C, img((a, b))) for a in np.linspace(*rng_a, 40)])
                       .set_stroke(col, 1.3, opacity=0.55))
            return gr

        def cell(C, img, h, col):
            pts = [to(C, img(e)) for e in cell_edge(P0, h)]
            return Polygon(*pts, stroke_color=col, stroke_width=3, fill_color=col, fill_opacity=0.55)

        hh = lambda: H * (1 - par.get_value()) + 0.06 * par.get_value()

        p1 = always_redraw(lambda: VGroup(grid(C1, lambda p: np.asarray(p, float), (S1, T1), (S1, T1), spectral(0.5)),
                                          cell(C1, lambda p: np.asarray(p, float), hh(), GOLD)) if show1.get_value() > 0 else VGroup())
        p2 = always_redraw(lambda: VGroup(grid(C2, img1, (S1, T1), (S1, T1), G_C),
                                          cell(C2, img1, hh(), GOLD)) if show2.get_value() > 0 else VGroup())
        p3 = always_redraw(lambda: VGroup(grid(C3, lambda p: img2(img1(p)), (S1, T1), (S1, T1), F_C),
                                          cell(C3, lambda p: img2(img1(p)), hh(), GOLD)) if show3.get_value() > 0 else VGroup())
        lab1 = Text("không gian (s, t)", font=FONT, font_size=24, color=spectral(0.5)).move_to([2.3, 4.3, 0])
        lab2 = Text("không gian (x, y)  =  G(s, t)", font=FONT, font_size=24, color=G_C).move_to([2.3, 1.6, 0])
        lab3 = Text("không gian (u, v)  =  F(x, y)", font=FONT, font_size=24, color=F_C).move_to([2.3, -1.1, 0])
        for _lb in (lab1, lab2, lab3):
            fitw(_lb, 3.9)
            _lb.shift(RIGHT * (4.3 - _lb.get_right()[0]))
        for l in (lab1, lab2, lab3):
            fitw(l, 3.6)
        self.add(p1, p2, p3)
        self.play(show1.animate.set_value(1.0), FadeIn(lab1), run_time=1.5)
        self.wait(2.0)
        self.swap("Ô vuông vàng nhỏ cạnh 0,25 nằm ở\n(s, t) = (0,8, 0,4)", color=GOLD)
        self.wait(2.5)

        # ---------- biến đổi G ----------
        self.beat("G")
        self.swap("Phép G: (s, t) ↦ (s² − t², 2st).\nLưới vuông bị uốn cong", color=G_C)
        self.play(show2.animate.set_value(1.0), FadeIn(lab2), run_time=0.8)
        self.play(m1.animate.set_value(1.0), run_time=5.0)
        self.wait(2.0)
        a_g = para(f"ô vàng phóng to ≈ det J_G = 4(s² + t²) = {vn(DG, 1)} lần", size=24, color=G_C, y=-4.9, w=8.0)
        self.play(FadeIn(a_g), run_time=0.8)
        self.wait(3.5)

        # ---------- biến đổi F ----------
        self.beat("F")
        self.swap("Tiếp theo, phép F: (x, y) ↦ (x + 0,3y², y + 0,2x²)\ntác động lên kết quả của G", color=F_C)
        self.play(show3.animate.set_value(1.0), FadeIn(lab3), run_time=0.8)
        self.play(m2.animate.set_value(1.0), run_time=5.0)
        self.wait(2.0)
        a_f = para(f"bước này phóng ≈ det J_F = 1 − 0,24xy = {vn(DF)} lần", size=24, color=F_C, y=-5.5, w=8.0)
        self.play(FadeIn(a_f), run_time=0.8)
        self.wait(3.5)

        # ---------- hợp ----------
        self.beat("compose")
        tot = DG * DF
        self.swap("Đi thẳng từ (s, t) đến (u, v): hợp F ∘ G.\nHệ số phóng diện tích là tích hai hệ số", color=GOLD)
        a_t = para(f"tổng cộng: {vn(DG, 1)} × {vn(DF)} ≈ {vn(tot)} lần  =  det(J_F J_G)", size=27, color=GOLD, y=-6.15, w=8.0)
        self.play(FadeIn(a_t), run_time=0.8)
        self.wait(4.5)

        # ---------- thu nhỏ ô ----------
        self.beat("shrink")
        self.swap("Thu nhỏ ô vuông: các ảnh cong dần\nthành hình bình hành của ánh xạ tuyến tính", color=WHITE)
        self.play(par.animate.set_value(1.0), run_time=5.0)
        self.wait(2.0)
        self.swap("Với ô vô cùng nhỏ, xấp xỉ tuyến tính là chính xác:\nJ_(F∘G) = J_F · J_G   (quy tắc chuỗi dạng ma trận)", color=GOLD)
        self.wait(5.0)

        # ---------- kiểm tra số ----------
        self.beat("numeric")
        self.swap("Kiểm tra bằng số: đo diện tích ảnh của ô cạnh h\nqua F ∘ G, chia cho h²", color=GOLD)
        keep0 = [p1, p2, p3, lab1, lab2, lab3, a_g, a_f, a_t]
        for m in keep0:
            m.clear_updaters()
        self.play(*[FadeOut(m) for m in keep0], run_time=0.8)
        hs = [0.4, 0.2, 0.1, 0.05, 0.025]
        rows_n = VGroup()
        BX = -3.6
        BSC = 2.0
        ref = DashedLine([BX + BSC * tot, 3.2, 0], [BX + BSC * tot, -2.2, 0], dash_length=0.08, color=GOLD, stroke_width=2)
        ref_l = Text(f"{vn(tot)}", font=FONT, font_size=24, color=GOLD).next_to(ref, DOWN, buff=0.1)
        self.play(Create(ref), FadeIn(ref_l), run_time=0.8)
        for k, h in enumerate(hs):
            P = np.array([F(G(e)) for e in cell_edge(P0, h, 40)])
            r = poly_area(P) / (h * h)
            y = 2.8 - 1.1 * k
            bar = Rectangle(width=BSC * r, height=0.32, stroke_width=0, fill_color=spectral(0.15 + 0.17 * k), fill_opacity=0.85)
            bar.move_to([BX + BSC * r / 2, y, 0])
            lab = Text(f"h = {vn(h, 3)}:  tỉ số = {vn(r, 3)}", font=FONT, font_size=24, color=WHITE).move_to([0, y - 0.42, 0])
            rows_n.add(bar, lab)
            self.play(GrowFromEdge(bar, LEFT), FadeIn(lab), run_time=1.0)
            self.wait(1.6)
        self.swap("h càng nhỏ, tỉ số càng tiến về 3,2 × 0,93 ≈ 2,96:\nđúng bằng det J_F · det J_G", color=GOLD)
        self.wait(3.5)
        self.play(FadeOut(VGroup(rows_n, ref, ref_l)), run_time=0.6)

        # ---------- sơ đồ đường đi ----------
        self.beat("paths")
        self.swap("Vì sao nhân ma trận? Vẽ sơ đồ phụ thuộc:\ns, t → x, y → z", color=WHITE)
        pos = {"s": np.array([-3.0, 2.6, 0]), "t": np.array([-3.0, -0.6, 0]),
               "x": np.array([0.0, 2.6, 0]), "y": np.array([0.0, -0.6, 0]), "z": np.array([3.0, 1.0, 0])}
        nodes = VGroup()
        for k_, pnt in pos.items():
            nodes.add(VGroup(Circle(radius=0.42, color=spectral(0.5), stroke_width=3).move_to(pnt),
                             Text(k_, font=FONT, font_size=34, color=WHITE).move_to(pnt)))
        edges = {}
        for a_, b_ in (("s", "x"), ("s", "y"), ("t", "x"), ("t", "y"), ("x", "z"), ("y", "z")):
            d = pos[b_] - pos[a_]
            d = d / np.linalg.norm(d)
            edges[(a_, b_)] = Line(pos[a_] + d * 0.45, pos[b_] - d * 0.45, color=DIM, stroke_width=3)
        elab = VGroup(
            MT("x_s", font=FONT, font_size=24, color=G_C).move_to((pos["s"] + pos["x"]) / 2 + UP * 0.3),
            MT("y_s", font=FONT, font_size=24, color=G_C).move_to((pos["s"] * 0.7 + pos["y"] * 0.3) + RIGHT * 0.5),
            MT("f_x", font=FONT, font_size=24, color=F_C).move_to((pos["x"] + pos["z"]) / 2 + UP * 0.3),
            MT("f_y", font=FONT, font_size=24, color=F_C).move_to((pos["y"] + pos["z"]) / 2 + DOWN * 0.3),
        )
        self.play(FadeIn(nodes), *[Create(e) for e in edges.values()], run_time=1.5)
        self.play(FadeIn(elab), run_time=0.8)
        pr_ = ValueTracker(0.0)

        def pulses():
            u = pr_.get_value()
            g = VGroup()
            for route, col in ((("s", "x", "z"), GOLD), (("s", "y", "z"), spectral(0.9))):
                a_, b_, c_ = (pos[k] for k in route)
                q = a_ + (b_ - a_) * min(u, 1) * 2 if u < 0.5 else b_ + (c_ - b_) * (u - 0.5) * 2
                if u < 0.5:
                    q = a_ + (b_ - a_) * (u * 2)
                g.add(glow_dot(color=col, radius=0.07, halo=0.25).move_to(q))
            return g

        pl = always_redraw(pulses)
        self.add(pl)
        for _ in range(2):
            pr_.set_value(0.0)
            self.play(pr_.animate.set_value(1.0), run_time=3.0, rate_func=linear)
        res = para("z_s = f_x · x_s + f_y · y_s   (cộng theo mọi đường từ s tới z)", size=27, color=GOLD, y=-2.6, w=8.2)
        self.play(FadeIn(res), run_time=0.8)
        self.swap("Mỗi đường đi: nhân các đạo hàm trên cạnh.\nCộng mọi đường: đó chính là hàng nhân cột", color=GOLD)
        self.wait(4.0)
        pl.clear_updaters()
        self.play(FadeOut(VGroup(nodes, elab, pl, res, *edges.values())), run_time=0.8)

        # ---------- nhân hai ma trận Jacobi ----------
        self.beat("matrices")
        self.swap("Viết rõ hai ma trận Jacobi tại điểm đang xét", color=WHITE)

        def mat(entries, color=WHITE, size=30):
            cols = []
            n_rows = len(entries)
            n_cols = len(entries[0])
            grid = [[Text(e, font=FONT, font_size=size, color=color) for e in row] for row in entries]
            widths = [max(grid[i][j].width for i in range(n_rows)) for j in range(n_cols)]
            heights = [max(grid[i][j].height for j in range(n_cols)) for i in range(n_rows)]
            g = VGroup()
            y = 0
            for i in range(n_rows):
                x = 0
                for j in range(n_cols):
                    grid[i][j].move_to([x + widths[j] / 2, y, 0])
                    g.add(grid[i][j])
                    x += widths[j] + 0.45
                y -= heights[i] + 0.3
            w, h = g.width, g.height
            lb = VGroup(Line([0, 0, 0], [0, -h - 0.2, 0]), Line([0, 0, 0], [0.15, 0, 0]), Line([0, -h - 0.2, 0], [0.15, -h - 0.2, 0])).set_stroke(color, 2.5)
            rb = VGroup(Line([0, 0, 0], [0, -h - 0.2, 0]), Line([0, 0, 0], [-0.15, 0, 0]), Line([0, -h - 0.2, 0], [-0.15, -h - 0.2, 0])).set_stroke(color, 2.5)
            lb.move_to([g.get_left()[0] - 0.15, g.get_center()[1], 0])
            rb.move_to([g.get_right()[0] + 0.15, g.get_center()[1], 0])
            return VGroup(lb, g, rb)

        JG0, JF0 = JG(P0), JF(Q0)
        Jprod = JF0 @ JG0
        mg = mat([[vn(JG0[0, 0], 1), vn(JG0[0, 1], 1)], [vn(JG0[1, 0], 1), vn(JG0[1, 1], 1)]], G_C)
        mf = mat([[vn(JF0[0, 0], 3), vn(JF0[0, 1], 3)], [vn(JF0[1, 0], 3), vn(JF0[1, 1], 3)]], F_C)
        lg_ = MT("J_G(0,8; 0,4) =", font=FONT, font_size=28, color=G_C)
        lf_ = MT("J_F(G) =", font=FONT, font_size=28, color=F_C)
        row_g = VGroup(lg_, mg).arrange(RIGHT, buff=0.3).move_to([0, 2.6, 0])
        row_f = VGroup(lf_, mf).arrange(RIGHT, buff=0.3).move_to([0, 0.6, 0])
        self.play(FadeIn(row_g), run_time=1.0)
        self.wait(2.5)
        self.play(FadeIn(row_f), run_time=1.0)
        self.wait(2.5)
        mp = mat([[vn(Jprod[0, 0], 3), vn(Jprod[0, 1], 3)], [vn(Jprod[1, 0], 3), vn(Jprod[1, 1], 3)]], GOLD)
        lp_ = MT("J_F · J_G =", font=FONT, font_size=28, color=GOLD)
        row_p = VGroup(lp_, mp).arrange(RIGHT, buff=0.3).move_to([0, -1.6, 0])
        self.swap("Nhân hai ma trận: mỗi phần tử là tích vô hướng\nmột hàng của J_F với một cột của J_G", color=GOLD)
        self.play(FadeIn(row_p), run_time=1.2)
        self.wait(3.5)
        det_line = para(f"det(J_F · J_G) = det J_F · det J_G = {vn(DF)} × {vn(DG, 1)} ≈ {vn(tot)}", size=28, color=GOLD, y=-3.8, w=8.0)
        self.play(FadeIn(det_line), run_time=0.8)
        self.swap("Định thức của tích bằng tích các định thức:\nhệ số phóng diện tích nhân với nhau", color=GOLD)
        self.wait(4.5)

        # ---------- toạ độ cực ----------
        self.beat("polar")
        self.play(FadeOut(VGroup(row_g, row_f, row_p, det_line)), run_time=0.8)
        self.swap("Ví dụ trong bài: toạ độ cực G(r, θ) = (r cos θ, r sin θ),\nrồi hàm z = f(x, y). Khi đó (z_r, z_θ) = (fₓ, fᵧ) · J_G", color=spectral(0.5))
        pol = VGroup(
            VGroup(MT("J_G =", font=FONT, font_size=29, color=spectral(0.5)),
                   mat([["cos θ", "−r sin θ"], ["sin θ", "r cos θ"]], spectral(0.5), 28),
                   MT(",   det J_G = r", font=FONT, font_size=29, color=spectral(0.5))).arrange(RIGHT, buff=0.25),
            MT("z_r = fₓ cos θ + fᵧ sin θ", font=FONT, font_size=29, color=WHITE),
            MT("z_θ = −fₓ r sin θ + fᵧ r cos θ", font=FONT, font_size=29, color=WHITE),
            MT("với f = x² + y²:  z_r = 2r,  z_θ = 0   (vì z = r²)", font=FONT, font_size=29, color=GOLD),
        ).arrange(DOWN, buff=0.6).move_to([0, 1.0, 0])
        for m in pol:
            fitw(m, 8.2)
        for m in pol:
            self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.8)
            self.wait(3.0)
        self.wait(2.0)
        self.play(FadeOut(pol), run_time=0.6)

        # ---------- thứ tự ----------
        self.beat("order")
        self.swap("Thứ tự nhân ma trận quan trọng: J_F · J_G\nthường khác J_G · J_F, giống như G rồi F khác F rồi G", color=WHITE)
        Jrev = JG0 @ JF0
        m1 = mat([[vn(Jprod[0, 0], 3), vn(Jprod[0, 1], 3)], [vn(Jprod[1, 0], 3), vn(Jprod[1, 1], 3)]], GOLD, 28)
        m2 = mat([[vn(Jrev[0, 0], 3), vn(Jrev[0, 1], 3)], [vn(Jrev[1, 0], 3), vn(Jrev[1, 1], 3)]], spectral(0.85), 28)
        o1 = VGroup(MT("J_F · J_G =", font=FONT, font_size=28, color=GOLD), m1).arrange(RIGHT, buff=0.3).move_to([0, 2.4, 0])
        o2 = VGroup(MT("J_G · J_F =", font=FONT, font_size=28, color=spectral(0.85)), m2).arrange(RIGHT, buff=0.3).move_to([0, 0.2, 0])
        o3 = para("hai đường chéo đổi chỗ: kết quả khác nhau\n(nhưng định thức vẫn bằng nhau ≈ " + vn(tot) + ")", size=27, color=WHITE, y=-1.9, w=8.0)
        self.play(FadeIn(o1), run_time=0.8)
        self.wait(1.5)
        self.play(FadeIn(o2), run_time=0.8)
        self.wait(2.0)
        self.play(FadeIn(o3), run_time=0.8)
        self.wait(3.5)
        self.play(FadeOut(VGroup(o1, o2, o3)), run_time=0.6)

        # ---------- ứng dụng kinh tế ----------
        self.beat("growth")
        self.swap("Ứng dụng: sản lượng Y = A·K<sup>0,3</sup>·L<sup>0,7</sup>.\nQuy tắc chuỗi theo thời gian cho tốc độ tăng trưởng", color=spectral(0.85))
        gl = para("Y′/Y = A′/A + 0,3·K′/K + 0,7·L′/L", size=32, color=GOLD, y=3.0, w=8.0)
        self.play(FadeIn(gl), run_time=0.8)
        parts = [("A tăng 1%", 1.0, spectral(0.2)), ("0,3 × K tăng 4% = 1,2%", 1.2, spectral(0.5)), ("0,7 × L tăng 1% = 0,7%", 0.7, spectral(0.8))]
        x0 = -3.6
        GS_ = 2.2
        segs = VGroup()
        labs = VGroup()
        for k, (txt, v, col) in enumerate(parts):
            r = Rectangle(width=GS_ * v, height=0.6, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x0 + GS_ * v / 2, 0.6, 0])
            t_ = Text(txt, font=FONT, font_size=24, color=col).move_to([0, -0.5 - 0.55 * k, 0])
            self.play(GrowFromEdge(r, LEFT), FadeIn(t_), run_time=1.0)
            self.wait(1.4)
            segs.add(r)
            labs.add(t_)
            x0 += GS_ * v
        tot_l = Text("Y tăng ≈ 1 + 1,2 + 0,7 = 2,9% mỗi năm", font=FONT, font_size=30, color=GOLD).move_to([0, -2.6, 0])
        fitw(tot_l, 8.0)
        self.play(FadeIn(tot_l, shift=UP * 0.2), run_time=0.8)
        self.wait(3.5)
        self.play(FadeOut(VGroup(gl, segs, labs, tot_l)), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        fade = ValueTracker(1.0)
        keep = [p1, p2, p3, lab1, lab2, lab3, a_g, a_f, a_t]

        def fade_keep(mm, base=None):
            pass

        ups = []
        for m in keep:
            base = [(sub, sub.get_stroke_opacity(), sub.get_fill_opacity()) for sub in m.get_family()]

            def fk(mm, base=base):
                v = fade.get_value()
                for sub, so, fo in base:
                    sub.set_stroke(opacity=so * v)
                    sub.set_fill(opacity=fo * v)

            m.add_updater(fk)
        self.play(fade.animate.set_value(0.0), run_time=0.8)
        self.remove(*keep)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("ma trận Jacobi J là ánh xạ tuyến tính xấp xỉ", WHITE),
            ("tốt nhất một phép biến đổi gần một điểm", WHITE),
            ("|det J| = hệ số phóng diện tích", GOLD),
            ("hai phép liên tiếp: hệ số phóng nhân với nhau", spectral(0.7)),
            ("J_(F∘G)(a) = J_F(G(a)) · J_G(a)", GOLD),
        ]
        sm = VGroup(*[MT(s, font=FONT, font_size=29, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: G phóng diện tích 3 lần, F phóng 2 lần.\nHợp F ∘ G phóng bao nhiêu lần?\nCòn G ∘ F?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
