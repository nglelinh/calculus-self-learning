"""Reel green-theorem-cancellation (chương 14, bài 14_05): lưới các vòng tuần hoàn nhỏ, cạnh trong triệt tiêu, chỉ còn vòng ngoài.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching green_theorem_cancellation.py GreenTheoremCancellation
Trường F = (−y, x) (xoáy ngược chiều kim đồng hồ). Mỗi ô vuông cạnh 1 có lưu số ∮ = 2 (Qx − Py = 2).
Hai ô kề nhau: cạnh chung được đi hai lần ngược chiều → triệt tiêu. Lưới n×n: mọi cạnh trong triệt tiêu, chỉ còn biên ngoài,
tổng lưu số = 2·n² = ∬ (Qx − Py) dA. Lưới bậc thang xấp xỉ hình tròn. Lời dẫn: vo_scripts_green_theorem_cancellation.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

CELL_C, OUT_C, CANCEL_C, FIELD_C = spectral(0.55), GOLD, spectral(0.95), spectral(0.2)
S = 1.0                      # cạnh một ô (đơn vị màn hình)
GC = np.array([0.0, 1.4, 0.0])   # tâm lưới


def vn(v, k=0):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


class GreenTheoremCancellation(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    # ---------- ô lưới ----------
    def corner(self, i, j, n):
        """Góc (i, j) của lưới n×n (i theo x, j theo y), tâm lưới ở GC."""
        return GC + np.array([(i - n / 2) * S, (j - n / 2) * S, 0.0])

    def edge(self, p, q, color, width=4, tip=True):
        if tip:
            return Arrow(p, q, buff=0, color=color, stroke_width=width, tip_length=0.16, max_tip_length_to_length_ratio=0.3)
        return Line(p, q, color=color, stroke_width=width)

    def cell_edges(self, i, j, n, color=CELL_C, width=4):
        """4 cạnh của ô (i, j), ngược chiều kim đồng hồ: dưới →, phải ↑, trên ←, trái ↓."""
        a, b = self.corner(i, j, n), self.corner(i + 1, j, n)
        c, d = self.corner(i + 1, j + 1, n), self.corner(i, j + 1, n)
        return {"bottom": self.edge(a, b, color, width), "right": self.edge(b, c, color, width),
                "top": self.edge(c, d, color, width), "left": self.edge(d, a, color, width)}

    def cell_center(self, i, j, n):
        return GC + np.array([(i + 0.5 - n / 2) * S, (j + 0.5 - n / 2) * S, 0.0])

    def construct(self):
        add_bg(self)
        title = Text("Định lý Green: triệt tiêu cạnh trong", font=TITLE_FONT, font_size=38, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Tích phân đường quanh biên\nvà tích phân kép bên trong liên hệ thế nào?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        # trường vectơ nền (−y, x)
        field = VGroup()
        for i in range(-5, 6):
            for j in range(-6, 7):
                p = np.array([i * 0.8, j * 0.8, 0.0])
                v = np.array([-p[1], p[0], 0.0])
                nv = np.linalg.norm(v)
                if nv < 1e-6:
                    continue
                v = v / nv * 0.26
                field.add(Arrow(p - v / 2, p + v / 2, buff=0, color=FIELD_C, stroke_width=1.6, tip_length=0.08,
                                max_tip_length_to_length_ratio=0.4).set_opacity(0.28))
        self.play(FadeIn(field), run_time=1.2)
        self.swap("Trường F = (−y, x) xoáy ngược chiều kim đồng hồ.\nĐo \"độ xoáy\" bằng lưu số quanh một vòng kín", color=WHITE)
        self.wait(4.0)

        # ---------- một ô ----------
        self.beat("one_cell")
        n = 1
        e1 = self.cell_edges(0, 0, 1, CELL_C, 5)
        cell1 = VGroup(*e1.values())
        lab1 = Text("lưu số = 2", font=FONT, font_size=26, color=CELL_C).move_to(GC)
        self.play(LaggedStart(*[GrowArrow(m) for m in (e1["bottom"], e1["right"], e1["top"], e1["left"])], lag_ratio=0.4), run_time=2.5)
        self.play(FadeIn(lab1), run_time=0.5)
        self.swap("Một ô vuông cạnh 1: đi ngược chiều kim đồng hồ\nthuận theo dòng xoáy. Lưu số = 2", color=CELL_C)
        self.wait(4.0)

        # ---------- hai ô ----------
        self.beat("two_cells")
        n = 2
        # ô trái (0,0) và ô phải (1,0) trong lưới 2×1? dùng lưới 2×2 nhưng chỉ hai ô trên hàng dưới
        L = self.cell_edges(0, 0, 2, CELL_C, 5)
        R = self.cell_edges(1, 0, 2, spectral(0.75), 5)
        left_cell = VGroup(*L.values())
        right_cell = VGroup(*R.values())
        labL = Text("2", font=FONT, font_size=28, color=CELL_C).move_to(self.cell_center(0, 0, 2))
        labR = Text("2", font=FONT, font_size=28, color=spectral(0.75)).move_to(self.cell_center(1, 0, 2))
        self.play(FadeOut(lab1), FadeOut(cell1), FadeIn(left_cell), run_time=1.2)
        self.play(LaggedStart(*[GrowArrow(m) for m in (R["bottom"], R["right"], R["top"], R["left"])], lag_ratio=0.3),
                  FadeIn(labL), FadeIn(labR), run_time=2.2)
        self.swap("Đặt thêm một ô bên cạnh.\nCạnh chung được đi hai lần, ngược chiều nhau", color=WHITE)
        self.wait(3.0)
        # cạnh chung: ô trái đi lên (right), ô phải đi xuống (left)
        shared_up = L["right"]
        shared_dn = R["left"]
        self.play(shared_up.animate.set_color(CANCEL_C).set_stroke(width=7), shared_dn.animate.set_color(CANCEL_C).set_stroke(width=7), run_time=0.8)
        self.swap("Hai chiều ngược nhau triệt tiêu.\nCạnh chung biến mất", color=CANCEL_C)
        self.wait(2.5)
        self.play(FadeOut(shared_up), FadeOut(shared_dn), run_time=1.0)
        outer = VGroup(*[m for k, m in L.items() if k != "right"], *[m for k, m in R.items() if k != "left"])
        self.play(outer.animate.set_color(OUT_C), run_time=0.8)
        total = Text("tổng lưu số = 2 + 2 = 4 = lưu số quanh biên ngoài", font=FONT, font_size=25, color=OUT_C)
        fitw(total, 8.2).move_to([0, -1.3, 0])
        self.play(FadeIn(total), run_time=0.6)
        self.swap("Chỉ còn biên ngoài của hình chữ nhật.\nTổng lưu số hai ô = lưu số quanh biên ngoài", color=OUT_C)
        self.wait(4.5)

        # ---------- lưới n×n ----------
        self.beat("grid")
        self.play(FadeOut(left_cell), FadeOut(right_cell), FadeOut(labL), FadeOut(labR), FadeOut(total), run_time=0.7)
        self.swap("Chia miền thành lưới các ô nhỏ.\nMỗi ô đóng góp lưu số 2", color=WHITE)

        def build_grid(n, cells=None, S_=None):
            """Trả về (cạnh trong, cạnh ngoài). Cạnh trong = cạnh dùng chung của 2 ô (triệt tiêu)."""
            S_ = S if S_ is None else S_

            def cn(i, j):
                return GC + np.array([(i - n / 2) * S_, (j - n / 2) * S_, 0.0])

            if cells is None:
                cells = {(i, j) for i in range(n) for j in range(n)}
            # mỗi cạnh định hướng ngược chiều kim đồng hồ của ô sở hữu; đếm số ô dùng cạnh (không kể hướng)
            undirected = {}
            for (i, j) in cells:
                a_, b_ = cn(i, j), cn(i + 1, j)
                c_, d_ = cn(i + 1, j + 1), cn(i, j + 1)
                for key, seg in {("h", i, j): (a_, b_), ("v", i + 1, j): (b_, c_), ("h", i, j + 1): (c_, d_), ("v", i, j): (d_, a_)}.items():
                    undirected.setdefault(key, []).append(seg)
            inner, outer_ = VGroup(), VGroup()
            for key, lst in undirected.items():
                p_, q_ = lst[0]
                if len(lst) == 2:
                    inner.add(Line(p_, q_, color=CANCEL_C, stroke_width=3))
                else:
                    outer_.add(self.edge(p_, q_, OUT_C, 5))
            return inner, outer_

        grid_n = 2
        inner, outer_ = build_grid(2)
        labels = VGroup(*[Text("2", font=FONT, font_size=22, color=CELL_C).move_to(self.cell_center(i, j, 2)) for i in range(2) for j in range(2)])
        self.play(LaggedStart(*[Create(m) for m in outer_], lag_ratio=0.1), FadeIn(inner), FadeIn(labels), run_time=2.0)
        self.wait(2.0)
        for n in (3, 4, 6):
            inner_n, outer_n = build_grid(n)
            labels_n = VGroup(*[Text("2", font=FONT, font_size=max(20 - 2 * (n - 3), 13), color=CELL_C).move_to(self.cell_center(i, j, n))
                                for i in range(n) for j in range(n)])
            self.play(Transform(inner, inner_n), Transform(outer_, outer_n), FadeTransform(labels, labels_n), run_time=1.8)
            labels = labels_n
            self.wait(1.5)
        self.swap("Lưới càng mịn, các cạnh trong (đỏ)\nvẫn triệt tiêu từng đôi một", color=CANCEL_C)
        self.wait(3.0)
        self.beat("cancel")
        self.play(FadeOut(inner), run_time=1.5)
        n = 6
        formula = Text(f"tổng = 2 × {n * n} ô = {2 * n * n} = lưu số quanh biên ngoài", font=FONT, font_size=26, color=OUT_C)
        fitw(formula, 8.2).move_to([0, -2.5, 0])
        self.play(FadeIn(formula), run_time=0.6)
        self.swap("Xoá các cạnh trong: chỉ còn vòng ngoài.\nTổng lưu số = lưu số quanh biên", color=OUT_C)
        self.wait(4.5)
        gf = para("∮C P dx + Q dy = ∬D (Qₓ − Pᵧ) dA\nở đây Qₓ − Pᵧ = 2", size=30, color=GOLD, y=-3.7, w=8.0)
        self.play(FadeIn(gf), run_time=0.8)
        self.wait(4.5)

        # ---------- bậc thang xấp xỉ hình tròn ----------
        self.beat("circle")
        self.play(FadeOut(outer_), FadeOut(labels), FadeOut(formula), FadeOut(gf), run_time=0.7)
        self.swap("Miền cong? Dùng lưới bậc thang\nxấp xỉ hình tròn", color=WHITE)
        n = 12
        R = 5.2   # bán kính tính theo ô

        def disk_cells(n, R):
            cells = set()
            for i in range(n):
                for j in range(n):
                    cx, cy = i + 0.5 - n / 2, j + 0.5 - n / 2
                    if cx * cx + cy * cy <= R * R:
                        cells.add((i, j))
            return cells

        cells = disk_cells(n, R)
        # cạnh ô nhỏ hơn cho vừa khung
        SC_ = 0.56
        inner_c, outer_c = build_grid(n, cells, SC_)
        circ = Circle(radius=R * SC_, color=CELL_C, stroke_width=2).move_to(GC).set_stroke(opacity=0.7)
        self.play(Create(circ), run_time=0.8)
        self.play(FadeIn(inner_c), LaggedStart(*[Create(m) for m in outer_c], lag_ratio=0.02), run_time=2.5)
        k = len(cells)
        rd = Text(f"{k} ô × 2 = {2 * k}    (hình tròn bán kính {vn(R, 1)} ô: 2πr² ≈ {vn(2 * PI * R * R, 1)})", font=FONT, font_size=24, color=OUT_C)
        fitw(rd, 8.2).move_to([0, -4.2, 0])
        self.play(FadeIn(rd), run_time=0.6)
        self.wait(3.0)
        self.play(FadeOut(inner_c), run_time=1.2)
        self.swap("Cạnh trong lại triệt tiêu, chỉ còn biên bậc thang\nbám theo đường tròn", color=OUT_C)
        self.wait(4.0)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.play(FadeOut(outer_c), FadeOut(circ), FadeOut(rd), FadeOut(field), run_time=0.7)
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("chia miền D thành nhiều ô nhỏ", WHITE),
            ("mỗi ô: lưu số ≈ (Qₓ − Pᵧ) × diện tích ô", CELL_C),
            ("cạnh chung của hai ô kề nhau: đi ngược chiều → triệt tiêu", CANCEL_C),
            ("chỉ còn biên ngoài C", OUT_C),
            ("∮C P dx + Q dy = ∬D (Qₓ − Pᵧ) dA", GOLD),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: lưới 3 × 3 ô, mỗi ô lưu số 2.\nCó bao nhiêu cạnh trong bị triệt tiêu?\nLưu số quanh biên ngoài bằng bao nhiêu?", color=GOLD)
        p_in, p_out = build_grid(3, S_=0.8)
        p_lab = VGroup(*[Text("2", font=FONT, font_size=22, color=CELL_C).move_to(
            GC + np.array([(i + 0.5 - 1.5) * 0.8, (j + 0.5 - 1.5) * 0.8, 0.0])) for i in range(3) for j in range(3)])
        self.play(LaggedStart(*[Create(m) for m in p_out], lag_ratio=0.08), FadeIn(p_in), FadeIn(p_lab), run_time=2.0)
        self.wait(8.0)
        self.beat("end")
