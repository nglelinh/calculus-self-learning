"""Reel curl-circulation-square (chương 14, bài 14_01): curl là lưu thông trên một ô vuông nhỏ chia cho diện tích.

    REEL_LANG=vi|en  ~/teaching/.venv-manim/bin/manim -qh --frame_rate 30 --disable_caching curl_circulation_square.py CurlCirculationSquare
Phỏng theo reel tham khảo "旋度 Curl" (kênh B4 THÀNH NIÊN KÝ): bánh xe cánh quạt trong trường vectơ, đi một vòng kín quanh
hình vuông nhỏ, tách lưu thông thành 4 cạnh, thu nhỏ ô để tỉ số lưu thông/diện tích tiến tới curl = ∂Q/∂x − ∂P/∂y.
Lời dẫn và mốc giây: vo_scripts_curl_circulation_square.py.
"""
import os
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

LANG = os.environ.get("REEL_LANG", "vi")

def _t(vi, en):
    """vi is timed to the voiceover; en keeps the silent-reel pace."""
    return vi if LANG == "vi" else en

# ---------------------------------------------------------------- chữ theo ngôn ngữ
S = {
    "vi": dict(
        title="Curl: lưu thông trên ô nhỏ",
        hook="Ba bánh xe cánh quạt đang quay\ngiữa dòng chảy. Vì sao chúng quay?",
        loop="Cho một chấm sáng đi một vòng kín\nquanh hình vuông nhỏ, ngược chiều kim đồng hồ",
        proj="Trên mỗi đoạn nhỏ, chỉ phần của F\nđẩy theo hướng đi mới được cộng vào",
        sides=["Cạnh 1, đáy: F đẩy cùng hướng đi,\ncạnh này góp phần dương",
               "Cạnh 2, bên phải: đi lên, F cũng\nđẩy lên, lại góp phần dương",
               "Cạnh 3, trên: đi sang trái, F cũng\nđẩy sang trái, vẫn dương",
               "Cạnh 4, bên trái: đi xuống, F cũng\nđẩy xuống, vẫn dương"],
        oppose="Mỗi cạnh đều được dòng chảy đẩy\ntheo hướng đi: lưu thông dương",
        deriv="Cạnh trên và cạnh dưới: P đổi theo y.\nHai cạnh trái phải: Q đổi theo x",
        shrink="Thu nhỏ hình vuông: lưu thông và diện tích\ncùng giảm, nhưng tỉ số vẫn là 2",
        shear="Đổi sang dòng trượt F = (y, 0):\ndòng chảy thẳng, nhưng bánh xe quay ngược",
        shear2="Cạnh trên bị đẩy ngược hướng đi, cạnh dưới\ncũng bị đẩy ngược: lưu thông âm, tỉ số −1",
        summ="Tóm tắt",
        sum_lines=["Lưu thông quanh biên ô vuông cạnh h ≈ (Qₓ − Pᵧ)·h²",
                   "curl F = lim (lưu thông / diện tích) = ∂Q/∂x − ∂P/∂y",
                   "F = (−y, x): curl = 2      F = (y, 0): curl = −1"],
        puzzle="Đố bạn: với F = (2y, −x), tỉ số lưu thông / diện tích\ncủa ô vuông nhỏ tiến tới số nào?",
        leg_rot="F = (−y, x)", leg_shear="F = (y, 0)", dir="hướng đi", projlab="F·dr",
        lg_dr="dr: hướng đi trên cạnh", lg_F="F: trường vectơ tại điểm đó", lg_p="phần của F theo hướng đi (F·dr)",
        hook_bot="Ba bánh xe quay cùng chiều, cùng tốc độ",
        hook_ang="góc bánh xe",
        loop_bot="Chấm sáng đi một vòng kín, ngược chiều kim đồng hồ",
        e1="cạnh 1 (đáy)", e2="cạnh 2 (phải)", e3="cạnh 3 (trên)", e4="cạnh 4 (trái)",
        circ="lưu thông ∮ F·dr", area="diện tích h²", ratio="lưu thông / diện tích",
        hlab="cạnh h",
    ),
    "en": dict(
        title="Curl: circulation on a small square",
        hook="Three paddle wheels are spinning\nin the flow. Why do they spin?",
        loop="Send a glowing dot once around a small\nsquare, counter-clockwise",
        proj="On each tiny step, only the part of F\npushing along the path is added up",
        sides=["Edge 1, bottom: F pushes along the path,\nso this edge adds a positive amount",
               "Edge 2, right: going up, F also\npushes up, again positive",
               "Edge 3, top: going left, F also\npushes left, still positive",
               "Edge 4, left: going down, F also\npushes down, still positive"],
        oppose="Every edge is pushed by the flow\nalong the path: positive circulation",
        deriv="Top and bottom edges: P changes with y.\nLeft and right edges: Q changes with x",
        shrink="Shrink the square: circulation and area\nboth drop, but their ratio stays 2",
        shear="Switch to the shear flow F = (y, 0):\nstraight flow, yet the wheels spin backwards",
        shear2="The top edge is pushed against the path, and so is\nthe bottom: negative circulation, ratio −1",
        summ="Summary",
        sum_lines=["Circulation around a square of side h ≈ (Qₓ − Pᵧ)·h²",
                   "curl F = lim (circulation / area) = ∂Q/∂x − ∂P/∂y",
                   "F = (−y, x): curl = 2      F = (y, 0): curl = −1"],
        puzzle="Your turn: for F = (2y, −x), what number does the ratio\ncirculation / area of a small square approach?",
        leg_rot="F = (−y, x)", leg_shear="F = (y, 0)", dir="path", projlab="F·dr",
        lg_dr="dr: direction of travel along the edge", lg_F="F: the vector field at that point", lg_p="part of F along the path (F·dr)",
        hook_bot="The three wheels spin the same way,\nat the same speed",
        hook_ang="wheel angle",
        loop_bot="The glowing dot traces a closed loop, counter-clockwise",
        e1="edge 1 (bottom)", e2="edge 2 (right)", e3="edge 3 (top)", e4="edge 4 (left)",
        circ="circulation ∮ F·dr", area="area h²", ratio="circulation / area",
        hlab="side h",
    ),
}[LANG]

# ---------------------------------------------------------------- hình học
SC = 1.25
OC = np.array([0.0, 1.0, 0.0])
BX, BY = 2.45, 2.25
ROT = np.array([[0.0, -1.0], [1.0, 0.0]])
SHEAR = np.array([[0.0, 1.0], [0.0, 0.0]])
SIDE_COL = [spectral(0.0), spectral(0.33), spectral(0.62), spectral(1.0)]
WHEELS = [np.array([-1.65, 1.45]), np.array([1.6, 1.5]), np.array([1.55, -1.55])]
MAGENTA = "#e05cff"
rng = np.random.default_rng(7)
P0 = rng.uniform(-1, 1, (60, 2)) * [BX, BY]
PH = rng.uniform(0, 1, 60)


def W(p):
    return OC + SC * np.array([p[0], p[1], 0.0])


def expm2(M, t):
    out, term = np.eye(2), np.eye(2)
    for k in range(1, 30):
        term = term @ (M * t) / k
        out = out + term
    return out


def curl(M):
    return float(M[1, 0] - M[0, 1])


def side_contribs(M, h):
    """Lưu thông của F = M·p trên 4 cạnh hình vuông cạnh h tâm 0, ngược chiều kim đồng hồ (từ góc dưới trái)."""
    a = h / 2
    corners = [(-a, -a), (a, -a), (a, a), (-a, a)]
    out = []
    for k in range(4):
        p0 = np.array(corners[k], float)
        p1 = np.array(corners[(k + 1) % 4], float)
        mid = (p0 + p1) / 2
        out.append(float((M @ mid) @ (p1 - p0)))   # trường tuyến tính: trung điểm là chính xác
    return out


# kiểm tra số liệu
for h in (2.2, 1.5, 0.8):
    c = side_contribs(ROT, h)
    assert np.allclose(c, h * h / 2) and abs(sum(c) / h ** 2 - 2) < 1e-12
    c = side_contribs(SHEAR, h)
    assert abs(sum(c) / h ** 2 + 1) < 1e-12 and abs(c[1]) < 1e-12 and abs(c[3]) < 1e-12
PUZ = np.array([[0.0, 2.0], [-1.0, 0.0]])
assert abs(sum(side_contribs(PUZ, 1.3)) / 1.3 ** 2 + 3) < 1e-12


class CurlCirculationSquare(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=30, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    # ---------------------------------------------------- trường vectơ nền
    def arrows(self, M, opacity=0.8):
        gr = VGroup()
        for x in np.linspace(-2.1, 2.1, 9):
            for y in np.linspace(-1.95, 1.95, 9):
                v = M @ np.array([x, y])
                n = np.linalg.norm(v)
                if n < 1e-6:
                    continue
                L = 0.12 + 0.22 * min(n / 2.2, 1.0)
                q = W((x, y))
                ang = (np.arctan2(v[1], v[0]) + np.pi) / (2 * np.pi)
                gr.add(Arrow(q, q + L * np.array([*v / n, 0]), buff=0, color=spectral(0.15 + 0.7 * ang),
                             stroke_width=3.8, max_tip_length_to_length_ratio=0.35).set_opacity(opacity))
        return gr

    def particles(self, t):
        def parts():
            gr = VGroup()
            tt = t.get_value()
            M = self.cur_M
            for i in range(len(P0)):
                s = (tt / 6.0 + PH[i]) % 1.0
                p = expm2(M, s * 6.0) @ P0[i]
                if abs(p[0]) > BX or abs(p[1]) > BY:
                    continue
                if s * 6.0 < 0.25:
                    continue
                q = expm2(M, s * 6.0 - 0.25) @ P0[i]
                if abs(q[0]) > BX or abs(q[1]) > BY:
                    continue
                gr.add(Line(W(q), W(p), color=spectral(0.45), stroke_width=3.6).set_opacity(0.8))
                gr.add(Dot(W(p), radius=0.045, color=WHITE))
            return gr
        return always_redraw(parts)

    def wheels(self, t):
        def wh():
            gr = VGroup()
            ang = curl(self.cur_M) / 2 * t.get_value()
            for c0 in WHEELS:
                c = W(c0)
                r = 0.30
                gr.add(Circle(radius=r, color=MAGENTA, stroke_width=4.5).move_to(c))
                gr.add(Circle(radius=r, stroke_width=0, fill_color=MAGENTA, fill_opacity=0.18).move_to(c))
                for k in range(4):
                    d = np.array([np.cos(ang + k * np.pi / 2), np.sin(ang + k * np.pi / 2), 0])
                    gr.add(Line(c - 0.0 * d, c + r * d, color="#f3c6ff", stroke_width=5))
                    tip = c + r * d
                    side = np.array([-d[1], d[0], 0]) * 0.07
                    gr.add(Line(tip, tip - 0.09 * d + side, color="#f3c6ff", stroke_width=5))
                gr.add(Dot(c, radius=0.045, color=WHITE))
            return gr
        return always_redraw(wh)

    # ---------------------------------------------------- hình vuông + bút sáng
    def square_pts(self, h):
        a = h / 2
        return [W((-a, -a)), W((a, -a)), W((a, a)), W((-a, a)), W((-a, -a))]

    def square_outline(self, h, color=WHITE, opacity=0.6):
        return VMobject().set_points_as_corners(self.square_pts(h)).set_stroke(color, 3.5, opacity)

    def construct(self):
        add_bg(self)
        title = Text(S["title"], font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para(S["hook"], size=30, y=5.45, w=8.2)
        self.add(title, self.capt)
        box = Rectangle(width=2 * BX * SC, height=2 * BY * SC, stroke_color=DIM, stroke_width=2.2).move_to(OC)
        self.add(box)

        self.cur_M = ROT
        t = ValueTracker(0.0)
        t.add_updater(lambda m, dt: m.set_value(m.get_value() + dt))
        self.add(t)
        ar = self.arrows(ROT)
        pt = self.particles(t)
        wh = self.wheels(t)
        legend = Text(S["leg_rot"], font=FONT, font_size=29, color=spectral(0.2)).move_to([-2.35, 4.15, 0])
        self.beat("hook")
        self.play(FadeIn(ar), FadeIn(legend), run_time=0.8)
        self.add(pt, wh)

        def hook_readout():
            ang = np.degrees(curl(self.cur_M) / 2 * t.get_value())
            line1 = Text(S["hook_bot"], font=FONT, font_size=28, color=WHITE, line_spacing=1.1)
            if line1.width > 8.0:
                line1.scale_to_fit_width(8.0)
            line2 = Text(f"{S['hook_ang']} = {ang:+.0f}°", font=FONT, font_size=32, color=MAGENTA)
            return VGroup(line1, line2).arrange(DOWN, buff=0.28).move_to([0, -4.2, 0])
        hook_rd = always_redraw(hook_readout)
        self.add(hook_rd)
        self.wait(_t(18.21, 6.0))

        # ---------------- đi một vòng kín quanh hình vuông ----------------
        self.beat("loop")
        self.swap(S["loop"])
        H = 2.2
        sq = self.square_outline(H, WHITE, 0.6)
        hook_rd.clear_updaters()
        loop_bot = Text(S["loop_bot"], font=FONT, font_size=28, color=spectral(0.85))
        if loop_bot.width > 8.0:
            loop_bot.scale_to_fit_width(8.0)
        loop_bot.move_to([0, -4.2, 0])
        self.play(FadeOut(hook_rd), run_time=0.4)
        self.play(Create(sq), FadeIn(loop_bot), run_time=1.2)
        pts = self.square_pts(H)
        seg_len = [np.linalg.norm(pts[k + 1] - pts[k]) for k in range(4)]
        total = sum(seg_len)
        cum = np.concatenate([[0], np.cumsum(seg_len)]) / total

        def pos_u(u):
            u = min(max(u, 0.0), 1.0)
            k = min(int(np.searchsorted(cum, u, side="right") - 1), 3)
            f = (u - cum[k]) / (cum[k + 1] - cum[k])
            return pts[k] + (pts[k + 1] - pts[k]) * f

        u = ValueTracker(0.0)
        pen = glow_dot(pts[0], color=spectral(0.1), radius=0.058, halo=0.27)
        pen.add_updater(lambda m: m.move_to(pos_u(u.get_value())))
        trail = comet_trail(lambda s: pos_u(s), u, color=spectral(0.1), length=0.12, n=14, width=(7.0, 0.8))
        # cạnh đã đi sáng lên theo màu riêng
        lit = VGroup()
        for k in range(4):
            seg = Line(pts[k], pts[k + 1], color=SIDE_COL[k], stroke_width=9)
            seg.add_updater(lambda m, k=k: self._lit_update(m, k, pts, cum, u))
            lit.add(seg)
        self.add(lit, trail, pen)
        self.play(u.animate.set_value(1.0), run_time=_t(12.0, 8.0), rate_func=linear)
        self.play(flash(pts[0], color=WHITE, r_max=0.6), run_time=0.8)
        self.wait(_t(1.17, 1.0))

        # ---------------- F·dr: chiếu F lên hướng đi ----------------
        self.beat("proj")
        self.swap(S["proj"])
        pen.clear_updaters()
        self.remove(pen, trail)
        self.play(FadeOut(loop_bot), run_time=0.4)
        proj_grp = VGroup()
        pleg = VGroup(
            VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=WHITE, stroke_width=5),
                   Text(S["lg_dr"], font=FONT, font_size=28, color=WHITE)).arrange(RIGHT, buff=0.18),
            VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=spectral(0.35), stroke_width=8),
                   Text(S["lg_F"], font=FONT, font_size=28, color=spectral(0.35))).arrange(RIGHT, buff=0.18),
            VGroup(Line(LEFT * 0.25, RIGHT * 0.25, color=GOLD, stroke_width=14).set_opacity(0.8),
                   Text(S["lg_p"], font=FONT, font_size=28, color=GOLD)).arrange(RIGHT, buff=0.18),
        ).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        fitw(pleg, 7.8).move_to([0, -3.9, 0])

        def draw_proj(k, f):
            """Tại điểm q giữa cạnh k: dr = vectơ đơn vị hướng đi (trắng, ngay cạnh), F (màu, lệch vào trong).
            Hình chiếu của F lên dr được tô vàng (cùng chiều) hoặc đỏ (ngược chiều). Nhãn đặt ở phía đuôi mũi tên."""
            a, b = pts[k], pts[k + 1]
            q = a + (b - a) * f
            tang = (b - a) / np.linalg.norm(b - a)
            pm = (q - OC) / SC
            Fv = self.cur_M @ pm[:2]
            F3 = np.array([Fv[0], Fv[1], 0.0]) * 0.5
            proj = float(np.dot(F3, tang))
            inward = np.array([-tang[1], tang[0], 0.0])
            g = VGroup()
            # dr: mũi tên trắng mảnh, ngay trên cạnh, quanh q
            g.add(Arrow(q - tang * 0.4, q + tang * 0.4, buff=0, color=WHITE, stroke_width=5,
                        max_tip_length_to_length_ratio=0.3))
            # F nằm sát mép ngoài của cạnh, song song hướng đi
            b0 = q - inward * 0.16 - tang * 0.45
            F3 = F3 * 1.15
            proj = proj * 1.15
            tipF = b0 + F3
            col_p = GOLD if proj > 0 else RED
            if abs(proj) > 1e-3:
                g.add(Line(b0, b0 + tang * proj, color=col_p, stroke_width=16).set_opacity(0.75))
            g.add(Arrow(b0, tipF, buff=0, color=spectral(0.35), stroke_width=8, max_tip_length_to_length_ratio=0.22))
            # đường gióng vuông góc từ đầu F xuống đường thẳng của dr
            foot = b0 + tang * proj
            if np.linalg.norm(tipF - foot) > 1e-3:
                g.add(DashedLine(tipF, foot, color=DIM, stroke_width=2.6, dash_length=0.06))
            return g

        for k, f, pause in [(0, 0.5, _t(4.39, 4.0)), (1, 0.5, _t(4.39, 4.0))]:
            new = draw_proj(k, f)
            u.set_value(cum[k] + (cum[k + 1] - cum[k]) * f)
            if len(proj_grp):
                self.play(FadeTransform(proj_grp[0], new), run_time=0.8)
                proj_grp.remove(proj_grp[0])
            else:
                self.play(FadeIn(new), FadeIn(pleg), run_time=0.8)
            proj_grp.add(new)
            self.wait(pause)
        self.play(FadeOut(VGroup(proj_grp, pleg)), run_time=0.6)
        pen.add_updater(lambda m: m.move_to(pos_u(u.get_value())))
        self.add(trail, pen)

        # ---------------- bốn cạnh, cộng dồn lưu thông ----------------
        self.beat("sides")
        H_now = H
        contribs = side_contribs(ROT, H_now)
        rows = VGroup()
        labels = [S["e1"], S["e2"], S["e3"], S["e4"]]
        for k in range(4):
            rows.add(Text(f"{labels[k]}:  {contribs[k]:+.2f}", font=FONT, font_size=29, color=SIDE_COL[k]))
        rows.arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        tot_lab = Text(f"{S['circ']} = {sum(contribs):+.2f}", font=FONT, font_size=28, color=WHITE)
        tab = VGroup(rows, tot_lab).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0, -3.9, 0])
        fitw(tab, 8.0)
        for r in rows:
            r.set_opacity(0)
        tot_lab.set_opacity(0)
        self.add(rows, tot_lab)
        for k in range(4):
            self.swap(S["sides"][k])
            self.play(u.animate.set_value(cum[k]), run_time=0.3)
            self.play(u.animate.set_value(cum[k + 1]), run_time=_t(3.2, 4.2), rate_func=linear)
            self.play(rows[k].animate.set_opacity(1), flash(pts[(k + 1) % 4], color=SIDE_COL[k], r_max=0.5), run_time=0.7)
            self.wait(_t(0.3, 1.6))
        self.play(tot_lab.animate.set_opacity(1), run_time=0.6)
        self.beat("oppose")
        self.swap(S["oppose"], color=GOLD)
        self.wait(_t(5.02, 5.0))

        # ---------------- vì sao: P đổi theo y, Q đổi theo x ----------------
        self.beat("deriv")
        self.swap(S["deriv"])
        # so sánh cạnh trên / cạnh dưới: mũi tên P tại trung điểm hai cạnh
        a = H_now / 2
        cmp_grp = VGroup()
        comp_rows = []
        for k_side, (mx, my, col) in enumerate([(0, -a, SIDE_COL[0]), (a, 0, SIDE_COL[1]), (0, a, SIDE_COL[2]), (-a, 0, SIDE_COL[3])]):
            q = W((mx, my))
            Fv = ROT @ np.array([mx, my])
            F3 = np.array([Fv[0], Fv[1], 0.0]) * 0.55
            nrm = np.array([-mx, -my, 0.0])
            nrm = nrm / max(np.linalg.norm(nrm), 1e-9) * 0.5      # lệch vào trong ô vuông
            base = q + nrm
            cmp_grp.add(Arrow(base, base + F3, buff=0, color=col, stroke_width=10, max_tip_length_to_length_ratio=0.25))
            comp = "P" if abs(my) > 0 else "Q"
            val = Fv[0] if abs(my) > 0 else Fv[1]
            comp_rows.append(Text(f"{labels[k_side]}:  {comp} = {val:+.1f}", font=FONT, font_size=29, color=col))
        comp_tab = VGroup(*comp_rows).arrange_in_grid(rows=2, cols=2, buff=(0.9, 0.25), col_alignments="ll")
        fitw(comp_tab, 7.6).move_to([0, -5.75, 0])
        self.play(FadeIn(cmp_grp), FadeOut(VGroup(rows, tot_lab)), FadeIn(comp_tab), run_time=0.8)
        self.wait(_t(27.34, 7.0))
        self.play(FadeOut(VGroup(cmp_grp, comp_tab)), run_time=0.6)

        # ---------------- thu nhỏ hình vuông ----------------
        self.beat("shrink")
        self.swap(S["shrink"])
        h_tr = ValueTracker(H_now)
        sq_dyn = always_redraw(lambda: VMobject().set_points_as_corners(self.square_pts(h_tr.get_value())))
        for k in range(4):
            pass
        dyn_sides = VGroup()
        for k in range(4):
            seg = Line(ORIGIN, RIGHT, color=SIDE_COL[k], stroke_width=9)

            def upd(m, k=k):
                p = self.square_pts(h_tr.get_value())
                m.put_start_and_end_on(p[k], p[k + 1])
                m.set_stroke(SIDE_COL[k], 9)
            seg.add_updater(upd)
            dyn_sides.add(seg)
        for m in lit:
            m.clear_updaters()
        self.remove(sq, lit)
        self.add(dyn_sides)

        def stats():
            h = h_tr.get_value()
            c = sum(side_contribs(ROT, h))
            return VGroup(
                Text(f"{S['hlab']} = {h:.2f}     {S['area']} = {h * h:.2f}", font=FONT, font_size=29, color=spectral(0.85)),
                Text(f"{S['circ']} = {c:+.2f}", font=FONT, font_size=29, color=WHITE),
                Text(f"{S['ratio']} = {c / (h * h):+.2f}", font=FONT, font_size=30, color=GOLD),
            ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([0, -3.9, 0])
        st = always_redraw(stats)
        self.play(FadeOut(VGroup(rows, tot_lab)), FadeIn(st), run_time=0.7)
        # bút chạy vòng liên tục trong lúc ô co lại
        for m in (pen, trail):
            m.clear_updaters()
        loop_u = ValueTracker(0.0)

        def pos_dyn(uu):
            p = self.square_pts(h_tr.get_value())
            uu = uu % 1.0
            k = min(int(uu * 4), 3)
            f = uu * 4 - k
            return p[k] + (p[k + 1] - p[k]) * f
        pen2 = glow_dot(pos_dyn(0), color=WHITE, radius=0.058, halo=0.27)
        pen2.add_updater(lambda m: m.move_to(pos_dyn(loop_u.get_value())))
        trail2 = comet_trail(lambda s: pos_dyn(s), loop_u, color=spectral(0.1), length=0.1, n=14, width=(7.0, 0.8))
        self.remove(pen, trail)
        self.add(trail2, pen2)
        self.play(h_tr.animate.set_value(0.8), loop_u.animate.set_value(3.0), run_time=14.0, rate_func=linear)
        self.wait(3.0)

        # ---------------- dòng trượt ----------------
        self.beat("shear")
        self.cur_M = SHEAR
        ar2 = self.arrows(SHEAR)
        legend2 = Text(S["leg_shear"], font=FONT, font_size=29, color=spectral(0.2)).move_to(legend)
        self.play(FadeTransform(ar, ar2), FadeTransform(legend, legend2), run_time=1.2)
        ar = ar2
        self.swap(S["shear"])
        def stats_shear():
            h = h_tr.get_value()
            c = sum(side_contribs(SHEAR, h))
            return VGroup(
                Text(f"{S['hlab']} = {h:.2f}     {S['area']} = {h * h:.2f}", font=FONT, font_size=29, color=spectral(0.85)),
                Text(f"{S['circ']} = {c:+.2f}", font=FONT, font_size=29, color=WHITE),
                Text(f"{S['ratio']} = {c / (h * h):+.2f}", font=FONT, font_size=30, color=RED),
            ).arrange(DOWN, buff=0.24, aligned_edge=LEFT).move_to([0, -3.9, 0])
        st2 = always_redraw(stats_shear)
        self.remove(st)
        self.add(st2)
        self.play(h_tr.animate.set_value(2.0), loop_u.animate.set_value(5.0), run_time=7.0, rate_func=linear)
        # 4 cạnh của dòng trượt: đáy -, phải 0, trên -, trái 0
        cs = side_contribs(SHEAR, 2.0)
        srows = VGroup(*[Text(f"{labels[k]}:  {cs[k]:+.2f}", font=FONT, font_size=29, color=SIDE_COL[k] if abs(cs[k]) > 1e-9 else DIM)
                         for k in range(4)]).arrange_in_grid(rows=2, cols=2, buff=(0.8, 0.25), col_alignments="ll")
        fitw(srows, 8.0).move_to([0, -5.75, 0])
        self.beat("shear2")
        self.swap(S["shear2"])
        self.play(FadeIn(srows), run_time=0.6)
        self.play(loop_u.animate.set_value(7.0), run_time=7.0, rate_func=linear)
        self.wait(_t(12.83, 3.0))

        # ---------------- tóm tắt ----------------
        self.beat("summary")
        for m in (pen2, trail2, dyn_sides, st2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ar, pt, wh, legend2, dyn_sides, pen2, trail2, st2, srows, box)), run_time=0.8)
        self.swap(S["summ"], color=GOLD)
        cols = [WHITE, GOLD, spectral(0.5)]
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in zip(S["sum_lines"], cols)])
        lines.arrange(DOWN, buff=0.5, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.3, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(_t(19.06, 11.0))

        self.beat("puzzle")
        self.play(FadeOut(lines), run_time=0.7)
        puz = para(S["puzzle"], size=32, color=GOLD, y=1.3, w=8.2)
        self.play(FadeTransform(self.capt, puz), run_time=0.6)
        self.capt = puz
        self.wait(10.0)
        self.beat("end")

    def _lit_update(self, m, k, pts, cum, u):
        uu = u.get_value()
        if uu <= cum[k] + 1e-6:
            m.set_stroke(opacity=0)
            return
        f = min((uu - cum[k]) / (cum[k + 1] - cum[k]), 1.0)
        m.put_start_and_end_on(pts[k], pts[k] + (pts[k + 1] - pts[k]) * f)
        m.set_stroke(SIDE_COL[k], 9, 1.0)
