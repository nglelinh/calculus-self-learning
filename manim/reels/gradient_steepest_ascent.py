"""Reel gradient-steepest-ascent (chương 11, bài 11_02): quả bóng trên đồi, gradient vuông góc đường mức,
xoay hướng u để thấy đạo hàm theo hướng D_u f = ∇f · u, rồi leo dốc theo gradient.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gradient_steepest_ascent.py GradientSteepestAscent
Dùng lại ngọn đồi, phép chiếu và marching squares của surface_and_level_curves.py (không có fx3d.py).
Lời dẫn và mốc giây: vo_scripts_gradient_steepest_ascent.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT
from surface_and_level_curves import hill, march, seg_mob, GX, ZH, D, NG

S3, C3 = 0.95, np.array([0.0, 1.45, 0.0])
SM, CM = 0.84, np.array([-0.55, -3.75, 0.0])
GZ_X, GZ_Y0, GZ_H = 3.35, -3.75, 3.2          # thước D_u f (dọc), tâm = 0
LEVELS = [0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4]
P0 = np.array([0.15, -0.55])
GRAD_C = spectral(0.05)
U_C = spectral(0.55)


def grad(x, y):
    t1 = 1.6 * np.exp(-((x - 0.8) ** 2 + (y - 0.3) ** 2) / 0.6)
    t2 = 1.0 * np.exp(-((x + 1.0) ** 2 + (y + 0.7) ** 2) / 0.5)
    return np.array([-2 * (x - 0.8) / 0.6 * t1 - 2 * (x + 1.0) / 0.5 * t2,
                     -2 * (y - 0.3) / 0.6 * t1 - 2 * (y + 0.7) / 0.5 * t2])


def ascent(p, h=0.01, n=4000):
    pts = [np.array(p, float)]
    for _ in range(n):
        g = grad(*pts[-1])
        if np.linalg.norm(g) < 1e-3:
            break
        pts.append(pts[-1] + h * g / max(np.linalg.norm(g), 0.4))
    return np.array(pts)


G0 = grad(*P0)
NG0 = float(np.linalg.norm(G0))
PATH = ascent(P0)
P1 = np.array([-1.9, -1.6])
PATH1 = ascent(P1)
# kiểm tra số liệu: gradient khớp sai phân, D_u lớn nhất theo hướng gradient, đường leo tới đỉnh cao
e = 1e-6
assert np.allclose(G0, [(hill(P0[0] + e, P0[1]) - hill(P0[0] - e, P0[1])) / (2 * e),
                        (hill(P0[0], P0[1] + e) - hill(P0[0], P0[1] - e)) / (2 * e)], atol=1e-6)
angs = np.linspace(0, 2 * np.pi, 3601)
du = G0[0] * np.cos(angs) + G0[1] * np.sin(angs)
assert abs(du.max() - NG0) < 1e-5 and abs(du.min() + NG0) < 1e-5
assert np.linalg.norm(PATH[-1] - [0.8, 0.3]) < 0.1 and hill(*PATH[-1]) > 1.55
assert np.linalg.norm(PATH1[-1] - [-1.0, -0.7]) < 0.12 and hill(*PATH1[-1]) < 1.1   # kẹt ở đỉnh thấp
assert abs(np.sqrt(2 ** 2 + 4 ** 2) - 2 * np.sqrt(5)) < 1e-12        # câu đố: x² + y² tại (1, 2)


# bát elip f = x² + 3y²: ∇f = (2x, 6y)
def fb(x, y):
    return x * x + 3 * y * y


def gb_(x, y):
    return np.array([2 * x, 6 * y])


BOWL_LV = [1.0, 2.5, 4.5, 7.0, 9.0]
QB = np.array([2.0, 1.0])
assert fb(*QB) == 7.0 and np.allclose(gb_(*QB), [4, 6]) and abs(np.linalg.norm(gb_(*QB)) - np.sqrt(52)) < 1e-12
assert abs(np.dot(gb_(*QB), [1, 1]) / np.sqrt(2) - 7.07) < 0.01 and np.dot(gb_(*QB), [0, 1]) == 6


def descend(p, eta, n):
    pts = [np.array(p, float)]
    for _ in range(n):
        pts.append(pts[-1] - eta * gb_(*pts[-1]))
    return np.array(pts)


D_START = np.array([2.8, 1.5])
DS1, DS2, DS3 = descend(D_START, 0.1, 14), descend(D_START, 0.3, 14), descend(D_START, 0.35, 3)
assert fb(*DS1[-1]) < 0.06 and fb(*DS2[-1]) < 0.2 and np.all(np.sign(DS2[1:6, 1]) == [-1, 1, -1, 1, -1])
assert abs(DS3[-1, 1]) > abs(D_START[1]) and np.all(np.abs(DS3[:, 1]) <= 2.0)


class GradientSteepestAscent(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Gradient: hướng dốc nhất", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một quả bóng đứng trên sườn đồi.\nĐi hướng nào thì lên cao nhanh nhất?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(1.9), ValueTracker(0.5)

        def pr(x, y, z):
            a, e_ = az.get_value(), el.get_value()
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e_) + z * np.cos(e_), 0.0])

        def M(x, y):
            return CM + SM * np.array([x, y, 0.0])

        def surface():
            gr = VGroup()
            for i in range(0, NG, 4):
                gr.add(VMobject().set_points_as_corners([pr(GX[j], GX[i], ZH[i, j]) for j in range(NG)])
                       .set_stroke(spectral(0.15 + 0.6 * i / NG), 1.3, opacity=0.6))
            for j in range(0, NG, 4):
                gr.add(VMobject().set_points_as_corners([pr(GX[j], GX[i], ZH[i, j]) for i in range(NG)])
                       .set_stroke(spectral(0.15 + 0.6 * j / NG), 1.3, opacity=0.6))
            return gr

        surf = always_redraw(surface)
        frame_map = Square(side_length=2 * D * SM, stroke_color=DIM, stroke_width=1.4).move_to(CM)
        conts = VGroup(*[seg_mob([(M(s[0], s[1]), M(s[2], s[3])) for s in march(ZH, c)],
                                 spectral(0.1 + 0.8 * k / (len(LEVELS) - 1)), 2.0, 0.8) for k, c in enumerate(LEVELS)])
        self.add(surf)
        self.play(FadeIn(frame_map), LaggedStart(*[Create(c) for c in conts], lag_ratio=0.2), az.animate.set_value(2.4), run_time=3.5)
        ball3 = glow_dot(pr(*P0, hill(*P0)), color=WHITE, radius=0.07, halo=0.28)
        ball3.add_updater(lambda m: m.move_to(pr(*P0, hill(*P0))))
        ball2 = glow_dot(M(*P0), color=WHITE, radius=0.06, halo=0.24)
        self.play(FadeIn(ball3), FadeIn(ball2), az.animate.set_value(2.8), run_time=2.0)
        self.wait(3.0)

        # ---------- xoay hướng u ----------
        self.beat("direction")
        self.swap("Chọn một hướng u (mũi tên xanh). Độ dốc\ntheo hướng đó là đạo hàm theo hướng D_u f", color=U_C)
        ang = ValueTracker(np.pi)
        AL = 1.0

        def u_arrow():
            a = ang.get_value()
            p = M(*P0)
            return Arrow(p, p + AL * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=U_C, stroke_width=5,
                         max_tip_length_to_length_ratio=0.22)

        def du_val():
            a = ang.get_value()
            return float(G0[0] * np.cos(a) + G0[1] * np.sin(a))

        gauge = VGroup(Line([GZ_X, GZ_Y0 - GZ_H / 2, 0], [GZ_X, GZ_Y0 + GZ_H / 2, 0], color=DIM, stroke_width=2),
                       Line([GZ_X - 0.15, GZ_Y0, 0], [GZ_X + 0.15, GZ_Y0, 0], color=DIM, stroke_width=2),
                       Text("0", font=FONT, font_size=20, color=DIM).move_to([GZ_X + 0.35, GZ_Y0, 0]),
                       Text("D_u f", font=FONT, font_size=22, color=U_C).move_to([GZ_X, GZ_Y0 + GZ_H / 2 + 0.3, 0]))
        GS = (GZ_H / 2 - 0.1) / NG0

        def gauge_bar():
            v = du_val()
            c = U_C if v >= 0 else spectral(0.95)
            return VGroup(Rectangle(width=0.32, height=max(abs(v) * GS, 1e-3), stroke_width=0, fill_color=c, fill_opacity=0.85)
                          .move_to([GZ_X, GZ_Y0 + v * GS / 2, 0]),
                          Text(f"{v:+.2f}", font=FONT, font_size=22, color=c).move_to([GZ_X, GZ_Y0 - GZ_H / 2 - 0.3, 0]))

        ua = always_redraw(u_arrow)
        gb = always_redraw(gauge_bar)
        self.play(FadeIn(gauge), run_time=0.6)
        self.add(ua, gb)
        self.play(ang.animate.set_value(np.pi + 2 * np.pi), run_time=12.0, rate_func=linear)
        self.swap("Dốc nhất lên ở một hướng, dốc nhất xuống\nở hướng ngược lại, và bằng 0 dọc đường mức", color=U_C)
        g_ang = float(np.arctan2(G0[1], G0[0]))
        self.play(ang.animate.set_value(g_ang + 2 * np.pi), run_time=2.5)
        self.wait(3.0)

        # ---------- gradient ----------
        self.beat("gradient")
        p = M(*P0)
        g_arrow = Arrow(p, p + 0.9 * np.array([*G0, 0]) / NG0 * 1.25, buff=0, color=GRAD_C, stroke_width=7,
                        max_tip_length_to_length_ratio=0.25)
        g_lab = Text("∇f", font=FONT, font_size=30, color=GRAD_C).next_to(g_arrow.get_end(), UP + LEFT * 0.3, buff=0.08)
        self.play(GrowArrow(g_arrow), FadeIn(g_lab), run_time=1.0)
        self.play(flash(g_arrow.get_end(), color=GRAD_C, r_max=0.5), run_time=0.6)
        self.swap(f"Hướng đó là gradient ∇f = (f_x, f_y).\nĐộ dốc lớn nhất = |∇f| = {NG0:.2f}", color=GRAD_C)
        self.wait(4.0)
        self.swap("D_u f = ∇f · u = |∇f| cos α:\nlệch góc α thì dốc giảm theo cos α", color=U_C)
        self.play(ang.animate.set_value(g_ang + 2 * np.pi + np.pi / 3), run_time=2.0)
        self.wait(2.0)
        self.play(ang.animate.set_value(g_ang + 2 * np.pi + np.pi / 2), run_time=1.5)
        self.swap("α = 90°: đi dọc đường mức, không lên không xuống.\nVậy ∇f vuông góc với đường mức", color=GOLD)
        self.wait(4.5)

        # ---------- trường gradient ----------
        self.beat("field")
        ua.clear_updaters()
        gb.clear_updaters()
        self.play(FadeOut(ua), FadeOut(gb), FadeOut(gauge), run_time=0.6)
        self.swap("Vẽ ∇f ở khắp nơi: mũi tên nào cũng cắt\nvuông góc đường mức, chỉ về phía cao", color=GRAD_C)
        field = VGroup()
        for x in np.linspace(-1.9, 1.9, 9):
            for y in np.linspace(-1.9, 1.9, 9):
                gv = grad(x, y)
                n = np.linalg.norm(gv)
                if n < 0.05:
                    continue
                L = 0.12 + 0.3 * min(n / 2.0, 1.0)
                q = M(x, y)
                field.add(Arrow(q, q + L * np.array([*gv, 0]) / n, buff=0, color=GRAD_C, stroke_width=2.5,
                                max_tip_length_to_length_ratio=0.35).set_opacity(0.85))
        self.play(LaggedStart(*[GrowArrow(a) for a in field], lag_ratio=0.03), run_time=4.5)
        self.wait(5.0)

        # ---------- leo dốc ----------
        self.beat("climb")
        self.swap("Thả bóng đi theo ∇f từng bước nhỏ:\nleo dốc nhanh nhất, tới đỉnh cao", color=GOLD)
        ball3.clear_updaters()
        self.play(FadeOut(g_arrow), FadeOut(g_lab), field.animate.set_opacity(0.35), run_time=0.6)
        t = ValueTracker(0.0)
        N = len(PATH) - 1

        def at(s):
            return PATH[int(round(min(max(s, 0), 1) * N))]

        ball3.add_updater(lambda m: m.move_to(pr(*at(t.get_value()), hill(*at(t.get_value())))))
        ball2.add_updater(lambda m: m.move_to(M(*at(t.get_value()))))
        lit2 = always_redraw(lambda: VMobject().set_points_as_corners(
            [M(*q) for q in PATH[:max(2, int(t.get_value() * N) + 1)]]).set_stroke(GOLD, 3.5))
        lit3 = always_redraw(lambda: VMobject().set_points_as_corners(
            [pr(*q, hill(*q)) for q in PATH[:max(2, int(t.get_value() * N) + 1):4]]).set_stroke(GOLD, 3.5))
        hr = always_redraw(lambda: Text(f"độ cao {hill(*at(t.get_value())):.2f}", font=FONT, font_size=24, color=GOLD)
                           .move_to([GZ_X - 0.2, -1.35, 0]))
        self.add(lit2, lit3, hr)
        self.play(t.animate.set_value(1.0), az.animate.increment_value(0.8), run_time=12.0, rate_func=linear)
        self.play(flash(ball2.get_center(), color=GOLD, r_max=0.6), flash(ball3.get_center(), color=GOLD, r_max=0.6), run_time=0.8)
        self.swap("Tại đỉnh ∇f = 0: không còn hướng nào đi lên", color=GOLD)
        self.wait(3.5)

        # ---------- kẹt ở đỉnh thấp ----------
        self.beat("local")
        hr.clear_updaters()
        self.remove(hr)
        self.swap("Thả từ chỗ khác: bóng leo lên đỉnh thấp\nrồi dừng. ∇f chỉ nhìn thấy dốc ngay dưới chân", color=spectral(0.85))
        t1 = ValueTracker(0.0)
        N1 = len(PATH1) - 1

        def at1(s_):
            return PATH1[int(round(min(max(s_, 0), 1) * N1))]

        b3 = glow_dot(color=spectral(0.85), radius=0.07, halo=0.28).add_updater(lambda m: m.move_to(pr(*at1(t1.get_value()), hill(*at1(t1.get_value())))))
        b2 = glow_dot(color=spectral(0.85), radius=0.06, halo=0.24).add_updater(lambda m: m.move_to(M(*at1(t1.get_value()))))
        l2 = always_redraw(lambda: VMobject().set_points_as_corners(
            [M(*q) for q in PATH1[:max(2, int(t1.get_value() * N1) + 1)]]).set_stroke(spectral(0.85), 3.5))
        self.add(l2, b3, b2)
        self.play(t1.animate.set_value(1.0), az.animate.increment_value(0.5), run_time=7.0, rate_func=linear)
        self.play(flash(b2.get_center(), color=spectral(0.85), r_max=0.5), run_time=0.7)
        self.swap("Đỉnh thấp cũng có ∇f = 0: cực đại địa phương", color=spectral(0.85))
        self.wait(3.5)
        for m in (b3, b2, l2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(b3, b2, l2)), run_time=0.5)

        # ---------- bát elip: tính gradient bằng tay ----------
        self.beat("bowl")
        for m in (surf, ball3, ball2, lit2, lit3, hr):
            m.clear_updaters()
        self.play(FadeOut(VGroup(surf, ball3, lit3, ball2, lit2, conts, frame_map, field)), run_time=0.8)
        SB, CB = 1.1, np.array([0.0, 0.6, 0.0])

        def B(x, y):
            return CB + SB * np.array([x, y, 0.0])

        bx = VGroup(Line(B(-3.1, 0), B(3.1, 0), color=DIM, stroke_width=1.2), Line(B(0, -2.0), B(0, 2.0), color=DIM, stroke_width=1.2))
        ells = VGroup(*[ParametricFunction(lambda u, c=c: B(np.sqrt(c) * np.cos(u), np.sqrt(c / 3) * np.sin(u)), t_range=[0, 2 * np.pi],
                                           color=spectral(0.1 + 0.8 * k / (len(BOWL_LV) - 1)), stroke_width=2.2)
                        for k, c in enumerate(BOWL_LV)])
        self.swap("Tính tay: f = x² + 3y², đường mức là các elip.\n∇f = (2x, 6y)", color=GRAD_C)
        self.play(FadeIn(bx), LaggedStart(*[Create(e_) for e_ in ells], lag_ratio=0.2), run_time=2.0)
        bfield = VGroup()
        for x in np.linspace(-2.5, 2.5, 5):
            for y in np.linspace(-1.5, 1.5, 5):
                gv = gb_(x, y)
                n = np.linalg.norm(gv)
                if n < 1e-6:
                    continue
                q = B(x, y)
                bfield.add(Arrow(q, q + min(0.06 * n, 0.75) * np.array([*gv / n, 0]), buff=0, color=GRAD_C, stroke_width=2.6,
                                 max_tip_length_to_length_ratio=0.3).set_opacity(0.8))
        self.play(LaggedStart(*[GrowArrow(a) for a in bfield], lag_ratio=0.04), run_time=2.5)
        self.swap("Mũi tên dài hơn theo phương y: elip xếp sát nhau\nhơn, nên dốc hơn. |∇f| lớn ⇔ đường mức dày", color=GRAD_C)
        self.wait(4.5)
        qd = glow_dot(B(*QB), color=WHITE, radius=0.06, halo=0.24)
        qa = Arrow(B(*QB), B(*QB) + 0.2 * np.array([4, 6, 0]), buff=0, color=GRAD_C, stroke_width=6, max_tip_length_to_length_ratio=0.2)
        self.play(bfield.animate.set_opacity(0.25), FadeIn(qd), GrowArrow(qa), run_time=1.0)
        calc = VGroup(*[Text(t_, font=FONT, font_size=26, color=c_) for t_, c_ in [
            ("tại (2, 1):  ∇f = (4, 6),  |∇f| = √52 ≈ 7.21", GRAD_C),
            ("u = (1, 0):  D_u f = 4;   u = (0, 1):  D_u f = 6", U_C),
            ("u = (1, 1)/√2:  D_u f = 10/√2 ≈ 7.07  (gần ∇f)", U_C)]]).arrange(DOWN, buff=0.28, aligned_edge=LEFT)
        fitw(calc, 8.2).move_to([0, -2.9, 0])
        self.swap("Tại (2, 1): hướng dốc nhất là (4, 6),\nđộ dốc lớn nhất √52", color=GRAD_C)
        for c_ in calc:
            self.play(FadeIn(c_, shift=UP * 0.12), run_time=0.6)
            self.wait(2.4)
        self.swap("Mọi hướng khác đều cho D_u f < √52:\n∇f thắng tất cả", color=U_C)
        self.wait(3.0)

        # ---------- đi dọc đường mức ----------
        self.beat("contour_walk")
        self.play(FadeOut(calc), FadeOut(qa), FadeOut(qd), run_time=0.5)
        self.swap("Đi dọc elip f = 7: hướng đi luôn vuông góc ∇f,\nnên độ cao không đổi", color=GOLD)
        th = ValueTracker(np.arctan2(1 * np.sqrt(3 / 7), 2 / np.sqrt(7)))

        def walk_parts():
            a = th.get_value()
            x, y = np.sqrt(7) * np.cos(a), np.sqrt(7 / 3) * np.sin(a)
            g = gb_(x, y)
            tv = np.array([-np.sqrt(7) * np.sin(a), np.sqrt(7 / 3) * np.cos(a)])
            tv = tv / np.linalg.norm(tv)
            q = B(x, y)
            return VGroup(Arrow(q, q + 0.75 * np.array([*g / np.linalg.norm(g), 0]), buff=0, color=GRAD_C, stroke_width=5,
                                max_tip_length_to_length_ratio=0.25),
                          Arrow(q, q + 0.75 * np.array([*tv, 0]), buff=0, color=U_C, stroke_width=5, max_tip_length_to_length_ratio=0.25),
                          glow_dot(q, color=WHITE, radius=0.06, halo=0.22),
                          Text(f"f = {fb(x, y):.2f}     ∇f · u = {round(float(np.dot(g, tv)), 2) + 0.0:.2f}     |∇f| = {np.linalg.norm(g):.2f}",
                               font=FONT, font_size=25, color=GOLD).move_to([0, -2.6, 0]))
        wp = always_redraw(walk_parts)
        self.add(wp)
        self.play(th.animate.increment_value(2 * np.pi), run_time=9.0, rate_func=linear)
        wp.clear_updaters()
        self.swap("f đứng yên ở 7, ∇f · u = 0 suốt chặng.\n|∇f| đổi: lớn nhất ở đỉnh trên, dưới elip", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(wp), run_time=0.5)

        # ---------- gradient descent ----------
        self.beat("descent")
        self.swap("Đi ngược ∇f để xuống đáy: gradient descent,\nx ← x − η·∇f. Bước η = 0.1", color=spectral(0.6))

        def run_path(P, col, rt):
            dots = VGroup(*[Dot(B(*q), radius=0.045, color=col) for q in P])
            segs = VGroup(*[Line(B(*P[k]), B(*P[k + 1]), color=col, stroke_width=3) for k in range(len(P) - 1)])
            self.play(FadeIn(dots[0]), run_time=0.3)
            self.play(LaggedStart(*[AnimationGroup(Create(segs[k]), FadeIn(dots[k + 1])) for k in range(len(segs))], lag_ratio=0.85),
                      run_time=rt)
            return VGroup(dots, segs)

        def val_txt(P, eta, col, y):
            return Text(f"η = {eta}:  sau {len(P) - 1} bước f = {fb(*P[-1]):.3f}" if fb(*P[-1]) < 50 else f"η = {eta}: phân kỳ",
                        font=FONT, font_size=25, color=col).move_to([0, y, 0])
        p1 = run_path(DS1, spectral(0.6), 5.0)
        v1 = val_txt(DS1, 0.1, spectral(0.6), -2.4)
        self.play(FadeIn(v1), run_time=0.5)
        self.wait(1.5)
        self.swap("Gần đáy ∇f nhỏ dần nên các bước tự ngắn lại,\ndù η giữ nguyên", color=spectral(0.6))
        self.wait(4.0)
        self.swap("η = 0.3: theo phương y bước quá đà,\nđường đi zíc zắc qua lại", color=spectral(0.85))
        p2 = run_path(DS2, spectral(0.85), 5.0)
        v2 = val_txt(DS2, 0.3, spectral(0.85), -2.95)
        self.play(FadeIn(v2), run_time=0.5)
        self.wait(1.5)
        self.swap("η = 0.35: mỗi bước theo y bị phóng to 1.1 lần,\nbóng văng ra ngoài: phân kỳ", color=spectral(0.98))
        p3 = run_path(DS3, spectral(0.98), 2.5)
        v3 = Text("η = 0.35:  |y| tăng 1.5 → 1.65 → 1.82 → 2.00: phân kỳ", font=FONT, font_size=25, color=spectral(0.98)).move_to([0, -3.5, 0])
        fitw(v3, 8.2)
        self.play(FadeIn(v3), run_time=0.5)
        self.swap("Đó là cách máy học huấn luyện mô hình:\nchọn bước η vừa phải là cả một nghệ thuật", color=GOLD)
        self.wait(5.0)
        self.play(FadeOut(VGroup(bx, ells, bfield, p1, p2, p3, v1, v2, v3)), run_time=0.7)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("∇f = (∂f/∂x, ∂f/∂y)", GRAD_C),
            ("D_u f = ∇f · u = |∇f| cos α   (|u| = 1)", U_C),
            ("lớn nhất = |∇f| khi u cùng hướng ∇f", WHITE),
            ("∇f ⊥ đường mức;  ∇f = 0 tại đỉnh", GOLD),
            ("gradient descent: x ← x − η·∇f, η vừa phải", spectral(0.6))]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.6, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(12.0)
        self.beat("puzzle")
        self.swap("Đố bạn: f = x² + y² tại (1, 2) tăng nhanh nhất\ntheo hướng nào, với tốc độ bao nhiêu?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
