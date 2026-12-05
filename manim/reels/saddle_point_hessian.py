"""Reel saddle-point-hessian (chương 12, bài 12_01): mặt yên ngựa, hai lát cắt cong ngược chiều, hai trị riêng của Hessian trái dấu.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching saddle_point_hessian.py SaddlePointHessian
Mặt z = x² − y² (H = diag(2, −2)); lát cắt theo hướng θ có độ cong uᵀHu = 2cos 2θ; chuyển dạng giữa bát úp, chỏm, yên ngựa;
z = xy (trị riêng ±1 theo đường chéo); ví dụ 1 của bài f = x³ − 3x + y² với (1, 0) cực tiểu, (−1, 0) yên ngựa.
Chiếu trực giao tự viết; mọi hình động dựng lại từ ValueTracker bằng always_redraw (không dùng TracedPath).
Lời dẫn: vo_scripts_saddle_point_hessian.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

S3 = 1.45
C3 = np.array([0.0, 0.9, 0.0])
DD = 1.6
NG = 25
UP_C, DN_C = spectral(0.15), spectral(0.85)


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def quad(a, b, c):
    return lambda x, y: a * x * x + b * y * y + c * x * y


SAD = quad(1, -1, 0)
assert abs(SAD(1, 0) - 1) < 1e-12 and abs(SAD(0, 1) + 1) < 1e-12
assert np.allclose(np.linalg.eigvalsh(np.array([[0, 1], [1, 0]])), [-1, 1])
# ví dụ 1: f = x³ − 3x + y², ∇f = 0 tại (±1, 0); H = diag(6x, 2)
assert abs(3 * 1 - 3) < 1e-12


class SaddlePointHessian(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Điểm yên ngựa và ma trận Hessian", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Gradient bằng 0 tại gốc. Đó là đỉnh,\nđáy, hay một thứ khác?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(-0.7), ValueTracker(0.45)
        KS = ValueTracker(0.75)
        mrph = ValueTracker(1.0)
        funcs = [SAD, SAD]       # [cũ, mới]; z = (1 − m)·cũ + m·mới
        grow = ValueTracker(0.0)

        def fz(x, y):
            m = mrph.get_value()
            return grow.get_value() * ((1 - m) * funcs[0](x, y) + m * funcs[1](x, y))

        def pr(x, y, z):
            a, e = az.get_value(), el.get_value()
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e) + KS.get_value() * z * np.cos(e), 0.0])

        G = np.linspace(-DD, DD, NG)

        def surface():
            gr = VGroup()
            for yy in G[::2]:
                gr.add(VMobject().set_points_as_corners([pr(x, yy, fz(x, yy)) for x in G])
                       .set_stroke(spectral(0.3 + 0.3 * (yy + DD) / (2 * DD)), 1.4, opacity=0.55))
            for xx in G[::2]:
                gr.add(VMobject().set_points_as_corners([pr(xx, y, fz(xx, y)) for y in G])
                       .set_stroke(spectral(0.3 + 0.3 * (xx + DD) / (2 * DD)), 1.4, opacity=0.55))
            return gr

        def morph_to(newf, rt=3.0, **extra):
            funcs[0] = (lambda f0, f1, m: (lambda x, y: (1 - m) * f0(x, y) + m * f1(x, y)))(funcs[0], funcs[1], mrph.get_value())
            funcs[1] = newf
            mrph.set_value(0.0)
            self.play(mrph.animate.set_value(1.0), run_time=rt, **extra)

        surf = always_redraw(surface)
        self.add(surf)
        self.play(grow.animate.set_value(1.0), run_time=3.0)
        self.play(az.animate.set_value(0.3), run_time=4.0, rate_func=linear)
        dot0 = always_redraw(lambda: glow_dot(color=WHITE, radius=0.05, halo=0.22).move_to(pr(0, 0, fz(0, 0))))
        self.add(dot0)
        self.swap("Mặt z = x² − y². Tại gốc O, cả hai đạo hàm riêng\nbằng 0: mặt phẳng tiếp xúc nằm ngang", color=WHITE)
        flat = always_redraw(lambda: Polygon(*[pr(x, y, 0) for x, y in ((-0.7, -0.7), (0.7, -0.7), (0.7, 0.7), (-0.7, 0.7))],
                                             stroke_color=GOLD, stroke_width=1.5, fill_color=GOLD, fill_opacity=0.18))
        self.play(FadeIn(flat), run_time=1.0)
        self.play(az.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.wait(1.5)

        # ---------- hai lát cắt ----------
        self.beat("slices")
        self.swap("Cắt theo trục x (y = 0): z = x², cong lên.\nO là đáy của lát cắt này", color=UP_C)
        sx_t, sy_t = ValueTracker(0.0), ValueTracker(0.0)

        def slice_x():
            t = sx_t.get_value()
            if t <= 0:
                return VGroup()
            xs = np.linspace(-DD, -DD + 2 * DD * t, 60)
            return VMobject().set_points_as_corners([pr(x, 0, fz(x, 0)) for x in xs]).set_stroke(UP_C, 5)

        def slice_y():
            t = sy_t.get_value()
            if t <= 0:
                return VGroup()
            ys = np.linspace(-DD, -DD + 2 * DD * t, 60)
            return VMobject().set_points_as_corners([pr(0, y, fz(0, y)) for y in ys]).set_stroke(DN_C, 5)

        slx, sly = always_redraw(slice_x), always_redraw(slice_y)
        self.add(slx, sly)
        self.play(sx_t.animate.set_value(1.0), run_time=2.5)
        self.wait(2.0)
        self.swap("Cắt theo trục y (x = 0): z = −y², cong xuống.\nO là đỉnh của lát cắt này", color=DN_C)
        self.play(sy_t.animate.set_value(1.0), run_time=2.5)
        self.play(az.animate.set_value(1.9), run_time=5.0, rate_func=linear)
        self.swap("Đáy theo hướng này, đỉnh theo hướng kia:\nđó là điểm yên ngựa, không phải cực trị", color=GOLD)
        self.wait(3.5)

        # ---------- Hessian ----------
        self.beat("hessian")
        hes = VGroup(
            Text("Ma trận Hessian (các đạo hàm cấp hai):", font=FONT, font_size=26, color=WHITE),
            Text("H = [ fₓₓ  fₓᵧ ; fᵧₓ  fᵧᵧ ] = [ 2  0 ; 0  −2 ]", font=FONT, font_size=30, color=GOLD),
            Text("trị riêng 2 (hướng x, cong lên) và −2 (hướng y, cong xuống)", font=FONT, font_size=24, color=WHITE),
        ).arrange(DOWN, buff=0.3).move_to([0, -4.6, 0])
        for m in hes:
            fitw(m, 8.2)
        self.play(FadeIn(hes[0]), FadeIn(hes[1]), run_time=1.0)
        self.wait(2.5)
        self.play(FadeIn(hes[2]), run_time=0.8)
        self.swap("Hai trị riêng trái dấu ⇒ điểm yên ngựa", color=GOLD)
        self.wait(3.5)

        # ---------- quay hướng cắt ----------
        self.beat("direction")
        self.play(FadeOut(hes), run_time=0.5)
        self.swap("Cắt theo hướng u = (cos θ, sin θ) bất kỳ:\nđộ cong của lát cắt là uᵀHu = 2cos 2θ", color=WHITE)
        th = ValueTracker(0.0)
        self.play(sx_t.animate.set_value(0.0), sy_t.animate.set_value(0.0), run_time=0.6)

        def slice_th():
            t = th.get_value()
            u = np.array([np.cos(t), np.sin(t)])
            k = 2 * np.cos(2 * t)
            col = spectral(0.85 - 0.7 * (k + 2) / 4)
            rs = np.linspace(-DD, DD, 60)
            g = VGroup(VMobject().set_points_as_corners([pr(r * u[0], r * u[1], fz(r * u[0], r * u[1])) for r in rs]).set_stroke(col, 5))
            g.add(DashedLine(pr(-DD * u[0], -DD * u[1], 0), pr(DD * u[0], DD * u[1], 0), dash_length=0.08, color=col, stroke_width=2))
            return g

        sth = always_redraw(slice_th)
        # đồ thị độ cong theo θ
        PO = np.array([-3.4, -4.6, 0.0])
        KX2, KY2 = 6.8 / PI, 0.45
        ax2 = VGroup(Arrow(PO, PO + RIGHT * 7.1, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                     Line(PO + DOWN * 1.0, PO + UP * 1.0, color=DIM, stroke_width=2),
                     Text("θ", font=FONT, font_size=22, color=DIM).move_to(PO + RIGHT * 7.25),
                     Text("π/2", font=FONT, font_size=20, color=DIM).move_to(PO + RIGHT * KX2 * PI / 2 + DOWN * 0.3),
                     Text("π", font=FONT, font_size=20, color=DIM).move_to(PO + RIGHT * KX2 * PI + DOWN * 0.3))

        def kgraph():
            t = th.get_value()
            ts = np.linspace(0, max(t, 1e-3), 100)
            g = VGroup(VMobject().set_points_as_corners([PO + np.array([KX2 * s, KY2 * 2 * np.cos(2 * s), 0]) for s in ts]).set_stroke(GOLD, 3))
            g.add(glow_dot(color=GOLD, radius=0.05, halo=0.18).move_to(PO + np.array([KX2 * t, KY2 * 2 * np.cos(2 * t), 0])))
            g.add(Text(f"θ = {vn(np.degrees(t), 0)}°   độ cong = {vn(2 * np.cos(2 * t))}", font=FONT, font_size=24, color=WHITE)
                  .move_to(PO + np.array([3.5, 1.35, 0])))
            return g

        kg = always_redraw(kgraph)
        self.add(sth)
        self.play(FadeIn(ax2), run_time=0.6)
        self.add(kg)
        self.play(th.animate.set_value(PI / 4), az.animate.set_value(1.4), run_time=4.0, rate_func=linear)
        self.swap("θ = 45°: độ cong bằng 0. Lát cắt là\nđường thẳng nằm hẳn trên mặt", color=WHITE)
        self.wait(2.5)
        self.play(th.animate.set_value(PI / 2), run_time=3.5, rate_func=linear)
        self.swap("θ = 90°: độ cong −2, nhỏ nhất.\nCực đại và cực tiểu của độ cong là hai trị riêng", color=DN_C)
        self.wait(2.0)
        self.play(th.animate.set_value(PI), az.animate.set_value(0.6), run_time=5.0, rate_func=linear)
        self.wait(2.0)
        sth.clear_updaters()
        kg.clear_updaters()
        self.play(FadeOut(VGroup(sth, kg, ax2)), run_time=0.6)

        # ---------- ba loại điểm tới hạn ----------
        self.beat("three_kinds")
        lab = Text("", font=FONT, font_size=28)
        self.swap("Đổi dấu hai trị riêng để so sánh ba trường hợp", color=WHITE)

        def kind_label(txt, col):
            return para(txt, size=28, color=col, y=-4.6, w=8.0)

        cur = kind_label("x² + y²: trị riêng 2, 2 (cùng dương) ⇒ cực tiểu", UP_C)
        morph_to(quad(1, 1, 0), 3.0)
        self.play(FadeIn(cur), az.animate.increment_value(0.5), run_time=1.5)
        self.wait(2.5)
        nxt = kind_label("−x² − y²: trị riêng −2, −2 (cùng âm) ⇒ cực đại", DN_C)
        morph_to(quad(-1, -1, 0), 3.0)
        self.play(FadeTransform(cur, nxt), az.animate.increment_value(0.5), run_time=1.5)
        cur = nxt
        self.wait(2.5)
        nxt = kind_label("x² − y²: trị riêng 2, −2 (trái dấu) ⇒ yên ngựa", GOLD)
        morph_to(quad(1, -1, 0), 3.0)
        self.play(FadeTransform(cur, nxt), az.animate.increment_value(0.5), run_time=1.5)
        cur = nxt
        self.wait(2.5)

        # ---------- z = xy ----------
        self.beat("xy")
        nxt = kind_label("z = xy: H = [0 1; 1 0], trị riêng 1 và −1", GOLD)
        morph_to(quad(0, 0, 1.0), 3.0)
        self.play(FadeTransform(cur, nxt), run_time=0.8)
        cur = nxt
        self.swap("z = xy là yên ngựa xoay 45°: hai lát cắt\ntheo hai trục đều là đường thẳng!", color=WHITE)
        self.play(sx_t.animate.set_value(1.0), sy_t.animate.set_value(1.0), run_time=2.0)
        self.wait(2.0)
        th.set_value(PI / 4)
        sd = always_redraw(slice_th)
        th2 = ValueTracker(3 * PI / 4)

        def slice_th2():
            t = th2.get_value()
            u = np.array([np.cos(t), np.sin(t)])
            rs = np.linspace(-DD, DD, 60)
            return VMobject().set_points_as_corners([pr(r * u[0], r * u[1], fz(r * u[0], r * u[1])) for r in rs]).set_stroke(DN_C, 5)

        sd2 = always_redraw(slice_th2)
        self.play(sx_t.animate.set_value(0.0), sy_t.animate.set_value(0.0), FadeIn(sd), FadeIn(sd2), run_time=1.2)
        self.swap("Theo đường chéo y = x: cong lên. Theo y = −x: cong xuống.\nHướng riêng của H chỉ đúng hai đường chéo này", color=GOLD)
        self.play(az.animate.increment_value(1.2), run_time=6.0, rate_func=linear)
        self.wait(1.5)
        for m in (sd, sd2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(sd, sd2, cur)), run_time=0.6)

        # ---------- kiểm tra D ----------
        self.beat("test")
        flat.clear_updaters()
        dot0.clear_updaters()
        self.play(FadeOut(flat), FadeOut(dot0), run_time=0.4)
        surf_snap = surf
        self.swap("Kiểm tra đạo hàm cấp hai: D = fₓₓ fᵧᵧ − fₓᵧ²\n= tích hai trị riêng = det H", color=GOLD)
        surf.clear_updaters()
        self.play(FadeOut(surf), run_time=0.6)
        tb = VGroup(
            Text("D > 0 và fₓₓ > 0  ⇒  cực tiểu", font=FONT, font_size=30, color=UP_C),
            Text("D > 0 và fₓₓ < 0  ⇒  cực đại", font=FONT, font_size=30, color=DN_C),
            Text("D < 0  ⇒  điểm yên ngựa", font=FONT, font_size=30, color=GOLD),
            Text("D = 0  ⇒  chưa kết luận được", font=FONT, font_size=30, color=DIM),
        ).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 1.4, 0])
        for m in tb:
            self.play(FadeIn(m, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(1.8)
        ex0 = para("ví dụ: x⁴ + y⁴ (cực tiểu) và x⁴ − y⁴ (yên ngựa)\nđều có D = 0 tại gốc", size=26, color=DIM, y=-2.6, w=8.0)
        self.play(FadeIn(ex0), run_time=0.8)
        self.wait(3.5)
        self.play(FadeOut(VGroup(tb, ex0)), run_time=0.6)

        # ---------- ví dụ 1 của bài ----------
        self.beat("example")
        self.swap("Ví dụ: f = x³ − 3x + y². ∇f = (3x² − 3, 2y) = 0\ntại hai điểm (1, 0) và (−1, 0)", color=WHITE)
        EX = lambda x, y: 0.35 * (x ** 3 - 3 * x + y * y)
        D2 = 2.0

        def surf2():
            gr = VGroup()
            G2 = np.linspace(-D2, D2, 27)
            for yy in G2[::2]:
                gr.add(VMobject().set_points_as_corners([pr(0.8 * x, 0.8 * yy, EX(x, yy)) for x in G2])
                       .set_stroke(spectral(0.3 + 0.3 * (yy + D2) / (2 * D2)), 1.4, opacity=0.55))
            for xx in G2[::2]:
                gr.add(VMobject().set_points_as_corners([pr(0.8 * xx, 0.8 * y, EX(xx, y)) for y in G2])
                       .set_stroke(spectral(0.3 + 0.3 * (xx + D2) / (2 * D2)), 1.4, opacity=0.55))
            gr.add(glow_dot(color=UP_C, radius=0.07, halo=0.25).move_to(pr(0.8, 0, EX(1, 0))))
            gr.add(glow_dot(color=GOLD, radius=0.07, halo=0.25).move_to(pr(-0.8, 0, EX(-1, 0))))
            return gr

        s2 = always_redraw(surf2)
        self.play(FadeIn(s2), run_time=1.0)
        self.play(az.animate.increment_value(0.8), run_time=4.0, rate_func=linear)
        e1 = para("tại (1, 0): H = [6 0; 0 2], D = 12 > 0, fₓₓ > 0 ⇒ cực tiểu", size=26, color=UP_C, y=-4.3, w=8.2)
        e2 = para("tại (−1, 0): H = [−6 0; 0 2], D = −12 < 0 ⇒ yên ngựa", size=26, color=GOLD, y=-5.0, w=8.2)
        self.play(FadeIn(e1), run_time=0.8)
        self.wait(2.5)
        self.play(FadeIn(e2), run_time=0.8)
        self.play(az.animate.increment_value(1.0), run_time=5.0, rate_func=linear)
        self.wait(2.0)
        s2.clear_updaters()
        self.play(FadeOut(VGroup(s2, e1, e2)), run_time=0.6)

        # ---------- viên bi lăn trên yên ngựa ----------
        self.beat("ball")
        self.swap("Thả bi lăn theo hướng dốc nhất (−∇f) trên z = x² − y²,\nbắt đầu gần trục x", color=WHITE)
        az.set_value(0.5)
        T = ValueTracker(0.0)
        BL = [(1.55, 0.0, WHITE), (1.55, 0.012, UP_C), (1.55, -0.012, DN_C)]

        def bpos(x0, y0, t):
            return x0 * np.exp(-2 * t), float(np.clip(y0 * np.exp(2 * t), -DD, DD))

        def ball_scene():
            gr = VGroup()
            for yy in G[::2]:
                gr.add(VMobject().set_points_as_corners([pr(x, yy, SAD(x, yy)) for x in G])
                       .set_stroke(spectral(0.3 + 0.3 * (yy + DD) / (2 * DD)), 1.2, opacity=0.4))
            for xx in G[::2]:
                gr.add(VMobject().set_points_as_corners([pr(xx, y, SAD(xx, y)) for y in G])
                       .set_stroke(spectral(0.3 + 0.3 * (xx + DD) / (2 * DD)), 1.2, opacity=0.4))
            t = T.get_value()
            for x0, y0, col in BL:
                ts = np.linspace(0, t, max(2, int(60 * t) + 2))
                pts = [pr(*bpos(x0, y0, u), SAD(*bpos(x0, y0, u))) for u in ts]
                gr.add(VMobject().set_points_as_corners(pts).set_stroke(col, 3, opacity=0.9))
                bx, by = bpos(x0, y0, t)
                gr.add(glow_dot(color=col, radius=0.06, halo=0.22).move_to(pr(bx, by, SAD(bx, by))))
            return gr

        bs = always_redraw(ball_scene)
        self.play(FadeIn(bs), run_time=0.8)
        self.play(T.animate.set_value(1.6), run_time=5.0, rate_func=linear)
        self.swap("Bi lăn về gần O, chậm dần... rồi lệch một chút\nlà trượt mất theo hướng y: cân bằng không bền", color=GOLD)
        self.play(T.animate.set_value(2.55), az.animate.set_value(0.9), run_time=5.0, rate_func=linear)
        self.wait(1.5)
        bl = para("bi trắng (đúng trên trục x) dừng tại O mãi mãi,\nhai bi lệch 0,012 trôi về hai phía", size=26, color=WHITE, y=-4.3, w=8.0)
        self.play(FadeIn(bl), run_time=0.6)
        self.wait(2.5)
        bl2 = para("vì x(t) = x₀e⁻²ᵗ co lại, còn y(t) = y₀e²ᵗ phình ra:\nhai trị riêng 2 và −2 của H quyết định", size=26, color=GOLD, y=-5.6, w=8.0)
        self.play(FadeIn(bl2), run_time=0.6)
        self.wait(4.0)
        self.swap("Ngoài đời: đèo giữa hai ngọn núi là điểm yên ngựa.\nHọc máy: gradient descent hay bị chậm lại gần yên ngựa", color=spectral(0.6))
        self.wait(4.5)
        bs.clear_updaters()
        self.play(FadeOut(VGroup(bs, bl, bl2)), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("điểm tới hạn: ∇f = 0, mặt phẳng tiếp xúc nằm ngang", WHITE),
            ("độ cong theo hướng u là uᵀHu", GOLD),
            ("trị riêng của H: độ cong lớn nhất và nhỏ nhất", WHITE),
            ("cùng dương: cực tiểu; cùng âm: cực đại", UP_C),
            ("trái dấu (D < 0): điểm yên ngựa", DN_C),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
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
        self.swap("Đố bạn: f = x³ + y³ − 3xy có hai điểm tới hạn\n(0, 0) và (1, 1). Điểm nào là yên ngựa?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
