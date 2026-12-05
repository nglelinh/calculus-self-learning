"""Reel optimal-can (chương 3, bài 03_04): lon trụ thể tích 330 cm³, kéo bán kính để tốn ít kim loại nhất.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching optimal_can.py OptimalCan
A(r) = 2πr² + 2V/r, A'(r) = 4πr − 2V/r² = 0 tại r* = (V/2π)^(1/3) ≈ 3.74 cm, khi đó h = 2r (chiều cao bằng đường kính).
Hình trụ 3D giả lập bằng elip (chưa có fx3d.py). Lời dẫn và mốc giây: vo_scripts_optimal_can.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

V = 330.0
R_STAR = (V / (2 * np.pi)) ** (1 / 3)
CYL_C, CS, TILT = np.array([-1.75, 2.7, 0.0]), 0.15, 0.32
R0, R1 = 2.2, 6.5
GX0, GX1 = -3.3, 3.5
AY0, AS = -3.0, 2.4 / 130          # A = 250 → y −3.0
DY0, DS = -4.95, 1.0 / 95          # A' = 0 → y −4.95
CAP_C, SIDE_C, A_C, D_C = spectral(0.15), spectral(0.55), GOLD, spectral(0.95)


def h_of(r, Vv=V):
    return Vv / (np.pi * r * r)


def A(r):
    return 2 * np.pi * r * r + 2 * V / r


def dA(r):
    return 4 * np.pi * r - 2 * V / r ** 2


# kiểm tra số liệu
assert abs(R_STAR - 3.745) < 1e-3 and abs(h_of(R_STAR) - 2 * R_STAR) < 1e-9
assert abs(dA(R_STAR)) < 1e-9 and abs(A(R_STAR) - 264.4) < 0.1
rs = np.linspace(R0, R1, 2001)
assert np.all(A(rs) >= A(R_STAR) - 1e-9)
assert abs(A(R0) - 330.4) < 0.1 and abs(A(R1) - 367.0) < 0.2
# câu đố (lon không nắp): A = πr² + 2V/r → A' = 0 khi h = r


def d2A(r):
    return 4 * np.pi + 4 * V / r ** 3


def Ac(r):                      # nắp giá gấp đôi
    return 4 * np.pi * r * r + 2 * V / r


R_COST = (V / (4 * np.pi)) ** (1 / 3)
assert np.all(d2A(rs) > 0) and abs(d2A(R_STAR) - 12 * np.pi) < 1e-9
assert abs(R_COST - 2.972) < 1e-3 and abs(h_of(R_COST) - 4 * R_COST) < 1e-9 and np.all(Ac(rs) >= Ac(R_COST) - 1e-9)
for Vv in (330, 500, 1000):
    rv = (Vv / (2 * np.pi)) ** (1 / 3)
    assert abs(h_of(rv, Vv) - 2 * rv) < 1e-9
CUBE = 6 * V ** (2 / 3)
SPHERE = 4 * np.pi * (3 * V / (4 * np.pi)) ** (2 / 3)
_q = lambda x: A(x * R_STAR) / A(R_STAR) - 1
assert abs(_q(0.9) - 0.0108) < 2e-4 and abs(_q(1.1) - 0.0094) < 2e-4 and abs(_q(0.8) - 0.0467) < 2e-4
assert abs(0.5 * d2A(R_STAR) * (0.1 * R_STAR) ** 2 / A(R_STAR) - 0.01) < 5e-4
assert abs(CUBE - 286.5) < 0.1 and abs(SPHERE - 230.8) < 0.2 and SPHERE < A(R_STAR) < CUBE


def GA(r, a):
    return np.array([GX0 + (r - 2.0) / 5.0 * (GX1 - GX0), AY0 + (a - 250) * AS, 0.0])


def GD(r, d):
    return np.array([GX0 + (r - 2.0) / 5.0 * (GX1 - GX0), DY0 + d * DS, 0.0])


def cylinder(r, Vv=V):
    h = h_of(r, Vv)
    w, hh = r * CS, h * CS
    top, bot = CYL_C + UP * hh / 2, CYL_C + DOWN * hh / 2
    ew = 2 * w * TILT
    side = Polygon(top + LEFT * w, top + RIGHT * w, bot + RIGHT * w, bot + LEFT * w, stroke_width=0, fill_color=SIDE_C, fill_opacity=0.28)
    front = Arc(radius=1, start_angle=PI, angle=PI).stretch(w, 0).stretch(w * TILT, 1).move_to(bot + DOWN * w * TILT / 2)
    front.set_stroke(SIDE_C, 2.5)
    back = DashedVMobject(Arc(radius=1, start_angle=0, angle=PI).stretch(w, 0).stretch(w * TILT, 1).move_to(bot + UP * w * TILT / 2),
                          num_dashes=12).set_stroke(SIDE_C, 1.5, opacity=0.6)
    lid = Ellipse(width=2 * w, height=ew, stroke_color=CAP_C, stroke_width=2.5, fill_color=CAP_C, fill_opacity=0.35).move_to(top)
    return VGroup(side, back, front, Line(top + LEFT * w, bot + LEFT * w, color=SIDE_C, stroke_width=2.5),
                  Line(top + RIGHT * w, bot + RIGHT * w, color=SIDE_C, stroke_width=2.5), lid)


class OptimalCan(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Lon nước tiết kiệm nhất", font=TITLE_FONT, font_size=44, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Lon hình trụ đựng đúng 330 cm³.\nLàm sao tốn ít kim loại nhất?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        r = ValueTracker(3.0)
        cyl = always_redraw(lambda: cylinder(r.get_value()))
        self.play(FadeIn(cyl), run_time=1.2)

        def readout():
            rv = r.get_value()
            return VGroup(*[Text(s, font=FONT, font_size=25, color=c) for s, c in [
                ("V = 330 cm³ (cố định)", WHITE),
                (f"r = {rv:.2f} cm", SIDE_C),
                (f"h = {h_of(rv):.2f} cm", SIDE_C),
                (f"hai đáy  2πr² = {2 * np.pi * rv * rv:.1f}", CAP_C),
                (f"thân  2πrh = {2 * V / rv:.1f}", SIDE_C),
                (f"A = {A(rv):.1f} cm²", A_C)]]).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([1.85, 2.7, 0])
        ro = always_redraw(readout)
        self.play(FadeIn(ro), run_time=0.6)
        self.wait(3.5)

        # ---------- kéo bán kính ----------
        self.beat("squeeze")
        self.swap("Bán kính nhỏ: lon cao, gầy, thân rất tốn.\nThể tích vẫn giữ 330", color=SIDE_C)
        self.play(r.animate.set_value(R0), run_time=3.5)
        self.wait(3.0)
        self.swap("Bán kính lớn: lon lùn, bè,\nhai nắp tròn lại rất tốn", color=CAP_C)
        self.play(r.animate.set_value(R1), run_time=4.5)
        self.wait(3.0)
        self.swap("Hai phần kéo ngược nhau.\nỞ giữa phải có chỗ tốt nhất", color=A_C)
        self.play(r.animate.set_value(3.0), run_time=3.0)
        self.wait(1.5)

        # ---------- công thức ----------
        self.beat("formula")
        self.swap("Thể tích πr²h = 330 nên h = 330 / (πr²).\nThay vào: A(r) = 2πr² + 660 / r", color=A_C)
        self.play(r.animate.set_value(4.5), run_time=2.5)
        self.play(r.animate.set_value(2.6), run_time=2.5)
        self.wait(4.5)

        # ---------- đồ thị A(r) ----------
        self.beat("graph")
        self.swap("Vẽ A theo r. Kéo bán kính,\nđiểm vàng chạy trên đồ thị", color=A_C)
        axA = VGroup(Line(GA(2.0, 250), GA(7.05, 250), color=DIM, stroke_width=1.3), Line(GA(2.0, 250), GA(2.0, 382), color=DIM, stroke_width=1.3),
                     Text("A(r)", font=FONT, font_size=22, color=A_C).move_to(GA(2.0, 382) + RIGHT * 0.45),
                     Text("250", font=FONT, font_size=17, color=DIM).move_to(GA(2.0, 250) + LEFT * 0.3),
                     Text("350", font=FONT, font_size=17, color=DIM).move_to(GA(2.0, 350) + LEFT * 0.3))
        for rv in (3, 4, 5, 6, 7):
            axA.add(Text(str(rv), font=FONT, font_size=17, color=DIM).move_to(GA(rv, 250) + DOWN * 0.22))
        self.play(FadeIn(axA), r.animate.set_value(R0), run_time=1.0)
        lo = ValueTracker(R0)
        trA = always_redraw(lambda: ParametricFunction(lambda u: GA(u, A(u)), t_range=[R0, max(r.get_value(), R0 + 1e-3)], color=A_C, stroke_width=3))

        def tang():
            rv = r.get_value()
            p = GA(rv, A(rv))
            d = GA(rv + 0.01, A(rv) + dA(rv) * 0.01) - p
            d = d / np.linalg.norm(d)
            return Line(p - 0.9 * d, p + 0.9 * d, color=D_C, stroke_width=2.5)
        tg = always_redraw(tang)
        gd = always_redraw(lambda: glow_dot(GA(r.get_value(), A(r.get_value())), color=A_C, radius=0.05))
        self.add(trA, gd)
        self.play(r.animate.set_value(R1), run_time=10.0, rate_func=linear)
        trA.clear_updaters()
        self.swap("Đáy của đồ thị là lon tốt nhất.\nTìm nó thế nào cho chính xác?", color=A_C)
        self.play(r.animate.set_value(5.0), run_time=2.5)
        self.wait(1.5)

        # ---------- đạo hàm ----------
        self.beat("derivative")
        self.swap("Tiếp tuyến hồng: độ dốc là A'(r).\nVẽ độ dốc đó ở đồ thị dưới", color=D_C)
        axD = VGroup(Line(GD(2.0, 0), GD(7.05, 0), color=DIM, stroke_width=1.3), Line(GD(2.0, -112), GD(2.0, 75), color=DIM, stroke_width=1.3),
                     Text("A'(r)", font=FONT, font_size=22, color=D_C).move_to(GD(2.0, 75) + RIGHT * 0.5),
                     Text("0", font=FONT, font_size=17, color=DIM).move_to(GD(2.0, 0) + LEFT * 0.25))
        self.play(FadeIn(axD), FadeIn(tg), r.animate.set_value(R0), run_time=1.2)
        trD = always_redraw(lambda: ParametricFunction(lambda u: GD(u, dA(u)), t_range=[R0, max(r.get_value(), R0 + 1e-3)], color=D_C, stroke_width=3))
        dd = always_redraw(lambda: glow_dot(GD(r.get_value(), dA(r.get_value())), color=D_C, radius=0.05))
        link = always_redraw(lambda: DashedLine(GA(r.get_value(), A(r.get_value())), GD(r.get_value(), dA(r.get_value())), dash_length=0.07,
                                                color=WHITE, stroke_width=1.2).set_opacity(0.4))
        self.add(trD, dd, link)
        self.play(r.animate.set_value(3.2), run_time=5.0, rate_func=linear)
        self.swap("Bên trái: dốc xuống, A' âm.\nTới đáy thì tiếp tuyến nằm ngang", color=D_C)
        self.play(r.animate.set_value(R_STAR), run_time=4.0, rate_func=linear)
        self.play(flash(GD(R_STAR, 0), color=D_C), flash(GA(R_STAR, A(R_STAR)), color=A_C), run_time=0.9)
        self.wait(3.0)
        self.swap("Qua đáy, A' đổi sang dương:\nlon to thêm lại tốn hơn", color=D_C)
        self.play(r.animate.set_value(R1), run_time=4.0, rate_func=linear)
        trD.clear_updaters()
        self.wait(1.5)

        # ---------- điểm tối ưu ----------
        self.beat("optimum")
        self.swap("A'(r) = 4πr − 660 / r² = 0\n⇒ r³ = 330 / (2π), r ≈ 3.74 cm", color=GOLD)
        self.play(r.animate.set_value(R_STAR), run_time=3.0)
        self.wait(4.5)

        def hmark():
            hh = h_of(r.get_value()) * CS
            w = r.get_value() * CS
            return VGroup(DoubleArrow(CYL_C + LEFT * (w + 0.25) + UP * hh / 2, CYL_C + LEFT * (w + 0.25) + DOWN * hh / 2, buff=0,
                                      color=GOLD, stroke_width=2.5, tip_length=0.15),
                          DoubleArrow(CYL_C + LEFT * w + DOWN * (hh / 2 + w * TILT + 0.25), CYL_C + RIGHT * w + DOWN * (hh / 2 + w * TILT + 0.25),
                                      buff=0, color=GOLD, stroke_width=2.5, tip_length=0.15))
        hm = always_redraw(hmark)
        self.play(FadeIn(hm), run_time=0.6)
        self.swap("Khi đó h = 7.49 cm = 2r:\nchiều cao bằng đúng đường kính", color=GOLD)
        self.wait(5.0)
        self.swap("Lon thật thường cao hơn: mép gấp và nắp dày\ncũng tốn kim loại, nên tối ưu lệch đi", color=WHITE)
        self.play(r.animate.set_value(3.3), run_time=2.0)
        self.play(r.animate.set_value(R_STAR), run_time=2.0)
        self.wait(2.0)

        # ---------- đạo hàm cấp hai ----------
        self.beat("second")
        self.swap("Chắc chắn là nhỏ nhất? Đồ thị A' đi lên suốt:\nA'' > 0, đồ thị A cong lên như cái bát", color=D_C)
        d2t = always_redraw(lambda: Text(f"A''(r) = 4π + 1320/r³ = {d2A(r.get_value()):.1f} > 0", font=FONT, font_size=25,
                                         color=D_C).move_to([0, -6.6, 0]))
        self.add(d2t)
        self.play(r.animate.set_value(R0), run_time=3.0)
        self.play(r.animate.set_value(R1), run_time=5.0, rate_func=linear)
        self.swap("Tiếp tuyến quay ngược chiều kim đồng hồ đều đặn:\nchỉ có một đáy, và đó là cực tiểu", color=D_C)
        self.play(r.animate.set_value(R_STAR), run_time=3.0)
        self.wait(2.5)
        for m in (dd, link, tg, d2t):
            m.clear_updaters()
        self.play(FadeOut(VGroup(axD, trD, dd, link, tg, d2t)), run_time=0.6)

        # ---------- nắp đắt gấp đôi ----------
        self.beat("cost")
        self.swap("Nắp lon dày hơn thân: giả sử giá kim loại nắp\ngấp đôi. Chi phí ∝ 4πr² + 660/r", color=CAP_C)
        trC = ParametricFunction(lambda u: GA(u, Ac(u)), t_range=[R0, 4.1], color=CAP_C, stroke_width=3)
        self.play(Create(trC), run_time=2.0)
        cdot = glow_dot(GA(R_COST, Ac(R_COST)), color=CAP_C, radius=0.06, halo=0.24)
        self.play(FadeIn(cdot), flash(GA(R_COST, Ac(R_COST)), color=CAP_C), run_time=0.9)
        ctx = VGroup(*[Text(t_, font=FONT, font_size=25, color=c_) for t_, c_ in [
            ("đạo hàm = 0:  8πr = 660/r²  ⇒  r = (V/4π)^(1/3) ≈ 2.97 cm", CAP_C),
            ("h ≈ 11.9 cm = 4r: lon cao gấp đôi đường kính", GOLD)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(ctx, 8.3).move_to([0, -4.6, 0])
        self.play(FadeIn(ctx[0], shift=UP * 0.12), r.animate.set_value(R_COST), run_time=2.5)
        self.play(FadeIn(ctx[1], shift=UP * 0.12), run_time=0.6)
        self.swap("Đáy dịch sang trái, lon cao hẳn lên:\ngần với lon nước ngọt ngoài đời", color=CAP_C)
        self.wait(5.0)
        hm.clear_updaters()
        ro.clear_updaters()
        self.play(FadeOut(VGroup(trC, cdot, ctx, hm, ro)), r.animate.set_value(R_STAR), run_time=1.2)

        # ---------- đổi thể tích ----------
        self.beat("volume")
        Vt = ValueTracker(V)
        self.remove(cyl)
        cyl.clear_updaters()

        def rv_of(Vv):
            return (Vv / (2 * np.pi)) ** (1 / 3)
        cyl = always_redraw(lambda: cylinder(rv_of(Vt.get_value()), Vt.get_value()))
        vtx = always_redraw(lambda: VGroup(*[Text(t_, font=FONT, font_size=25, color=c_) for t_, c_ in [
            (f"V = {Vt.get_value():.0f} cm³", WHITE),
            (f"r* = {rv_of(Vt.get_value()):.2f} cm", SIDE_C),
            (f"h* = {h_of(rv_of(Vt.get_value()), Vt.get_value()):.2f} cm", SIDE_C),
            ("h* / r* = 2.00", GOLD)]]).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([1.85, 2.7, 0]))
        self.add(cyl, vtx)
        self.swap("Đổi thể tích: 500 cm³, 1 lít. r* = (V/2π)^(1/3)\nthay đổi, nhưng h = 2r vẫn giữ nguyên", color=SIDE_C)
        self.play(Vt.animate.set_value(500), run_time=2.5)
        self.wait(1.5)
        self.play(Vt.animate.set_value(1000), run_time=2.5)
        self.wait(2.0)
        self.swap("Hình dạng tối ưu không phụ thuộc kích cỡ:\nchỉ phóng to, thu nhỏ", color=GOLD)
        self.play(Vt.animate.set_value(V), run_time=2.5)
        self.wait(2.0)

        # ---------- so với các hình khác ----------
        self.beat("shapes")
        self.swap("So với hình khác cùng 330 cm³: hộp lập phương\ntốn hơn, quả cầu tốn ít nhất", color=WHITE)
        cmp_ = VGroup(*[Text(t_, font=FONT, font_size=26, color=c_) for t_, c_ in [
            (f"lập phương cạnh 6.91 cm:  {CUBE:.1f} cm²", spectral(0.85)),
            (f"lon tối ưu r = 3.74, h = 7.49:  {A(R_STAR):.1f} cm²", GOLD),
            (f"quả cầu bán kính 4.29 cm:  {SPHERE:.1f} cm²", spectral(0.3))]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fitw(cmp_, 8.2).move_to([0, -4.7, 0])
        for l_ in cmp_:
            self.play(FadeIn(l_, shift=UP * 0.12), run_time=0.6)
            self.wait(1.8)
        self.swap("Cầu khó xếp, khó cầm. Lon trụ là thỏa hiệp\ngiữa ít kim loại và dễ chế tạo", color=GOLD)
        self.wait(5.0)
        cyl.clear_updaters()
        vtx.clear_updaters()
        self.play(FadeOut(VGroup(cmp_, vtx)), run_time=0.5)
        hm = VGroup()
        ro = VGroup()

        # ---------- đáy phẳng: lệch nhỏ tốn rất ít ----------
        self.beat("flat")
        self.swap("Đáy bát rất phẳng: lệch bán kính 10%\nchỉ tốn thêm khoảng 1% kim loại", color=A_C)

        def flat_txt():
            rv = r.get_value()
            s_ = f"r = {rv:.2f} cm ({100 * (rv / R_STAR - 1):+.0f}%)    A = {A(rv):.1f} cm² ({100 * (A(rv) / A(R_STAR) - 1):+.1f}%)"
            return fitw(Text(s_.replace("-", "−"), font=FONT, font_size=26, color=A_C), 8.2).move_to([0, -4.6, 0])
        ftx = always_redraw(flat_txt)
        self.add(ftx)
        self.play(r.animate.set_value(0.9 * R_STAR), run_time=2.0)
        self.wait(1.0)
        self.play(r.animate.set_value(1.1 * R_STAR), run_time=2.5)
        marks = VGroup(*[DashedLine(GA(k * R_STAR, 250), GA(k * R_STAR, A(k * R_STAR)), dash_length=0.06, color=A_C, stroke_width=1.6) for k in (0.9, 1.1)])
        self.play(Create(marks), run_time=0.6)
        self.wait(1.0)
        self.swap("Quanh đáy A ≈ A* + ½A''(r*)(r − r*)²:\nlệch x thì tốn thêm cỡ x², rất ít", color=A_C)
        self.wait(3.0)
        self.swap("Lệch 20% thì tốn thêm 4.7%:\ngấp đôi độ lệch, phần tốn gấp khoảng bốn", color=A_C)
        self.play(r.animate.set_value(0.8 * R_STAR), run_time=2.0)
        self.wait(2.5)
        self.play(r.animate.set_value(R_STAR), run_time=1.5)
        ftx.clear_updaters()
        self.play(FadeOut(VGroup(ftx, marks)), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (gd,):
            m.clear_updaters()
        self.play(FadeOut(VGroup(axA, trA, gd)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in [
            ("ràng buộc πr²h = V ⇒ A(r) = 2πr² + 2V/r", WHITE),
            ("tối ưu khi A'(r) = 0: tiếp tuyến nằm ngang", D_C),
            ("A' đổi dấu từ âm sang dương: cực tiểu", D_C),
            ("r* = (V/2π)^(1/3),  h = 2r*", GOLD),
            ("nắp đắt gấp đôi ⇒ h = 4r;  A'' > 0 xác nhận cực tiểu", CAP_C)]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -3.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: cốc hình trụ không nắp, thể tích cố định.\nTỉ số h / r tốt nhất bằng bao nhiêu?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
