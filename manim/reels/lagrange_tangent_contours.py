"""Reel lagrange-tangent-contours (chương 12, bài 12_03): cực đại xy trên elip x²/4 + y² = 1.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching lagrange_tangent_contours.py LagrangeTangentContours
Người đi bộ trên elip, đồ thị f theo vị trí bên dưới; đường mức xy = c phồng dần tới khi vừa chạm elip (c = 1),
tại đó ∇f // ∇g. Lời dẫn và mốc giây: vo_scripts_lagrange_tangent_contours.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

S, O = 1.3, np.array([0.0, 2.0, 0.0])
XB, YB = 2.6, 1.85
PX0, PW, PY0, PH = -3.4, 6.8, -3.7, 1.25     # đồ thị f(t) = sin 2t, t ∈ [0, 2π]
G_C = spectral(0.55)
F_C = spectral(0.1)
TANG = np.array([np.sqrt(2), 1 / np.sqrt(2)])


def f(x, y):
    return x * y


def ell(t):
    return np.array([2 * np.cos(t), np.sin(t)])


def gradf(p):
    return np.array([p[1], p[0]])


def gradg(p):
    return np.array([p[0] / 2, 2 * p[1]])


# kiểm tra số liệu
ts = np.linspace(0, 2 * np.pi, 200001)
vals = 2 * np.cos(ts) * np.sin(ts)
assert abs(vals.max() - 1) < 1e-9 and abs(ts[np.argmax(vals)] - np.pi / 4) < 1e-4
assert np.allclose(ell(np.pi / 4), TANG) and np.allclose(gradf(TANG), gradg(TANG))      # λ = 1
assert abs(np.sqrt(2) - max(np.cos(ts) + np.sin(ts))) < 1e-9                             # câu đố: √2
assert abs(vals.min() + 1) < 1e-9
PMIN = np.array([np.sqrt(2), -1 / np.sqrt(2)])
assert np.allclose(gradf(PMIN), -1 * gradg(PMIN))                                          # λ = −1 ở cực tiểu
for k in (1.0, 1.2, 1.5):                                                                  # max xy trên x²/4 + y² = k là k
    assert abs((2 * np.sqrt(k) * np.cos(ts) * np.sqrt(k) * np.sin(ts)).max() - k) < 1e-6
xl = np.linspace(-1, 3, 400001)                                                            # max xy trên x + 2y = 2
assert abs((xl * (2 - xl) / 2).max() - 0.5) < 1e-9 and abs(xl[np.argmax(xl * (2 - xl) / 2)] - 1) < 1e-4


def W(x, y):
    return O + S * np.array([x, y, 0.0])


def PP(t, v):
    return np.array([PX0 + t / (2 * np.pi) * PW, PY0 + v * PH, 0.0])


def hyper(c, color, width=3.0, opacity=1.0):
    gr = VGroup()
    if abs(c) < 1e-3:
        return gr
    for sg in (1, -1):
        xs = np.linspace(abs(c) / YB, XB, 160)
        gr.add(VMobject().set_points_smoothly([W(sg * x, sg * c / x) for x in xs]).set_stroke(color, width, opacity))
    return gr


class LagrangeTangentContours(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Lagrange: chạm vừa khít", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Chỉ được đi trên con đường elip x²/4 + y² = 1.\nỞ đâu tích f = xy lớn nhất?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axes = VGroup(Line(W(-XB, 0), W(XB, 0), color=DIM, stroke_width=1.2), Line(W(0, -YB), W(0, YB), color=DIM, stroke_width=1.2))
        axes.add(Text("x", font=FONT, font_size=22, color=DIM).move_to(W(XB, 0) + UP * 0.25 + LEFT * 0.1),
                 Text("y", font=FONT, font_size=22, color=DIM).move_to(W(0, YB) + RIGHT * 0.25))
        self.play(FadeIn(axes), run_time=0.6)
        dr = ValueTracker(0.0)
        road = always_redraw(lambda: VMobject().set_points_smoothly(
            [W(*ell(t)) for t in np.linspace(0, max(dr.get_value(), 1e-3), 160)]).set_stroke(G_C, 4.0))
        pen = glow_dot(color=G_C, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(W(*ell(dr.get_value()))))
        trail = comet_trail(lambda t: W(*ell(t)), dr, color=G_C, length=0.8)
        self.add(road, trail, pen)
        self.play(dr.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        self.remove(trail, pen)
        road.clear_updaters()
        self.wait(2.5)

        # ---------- đi bộ ----------
        self.beat("walk")
        self.swap("Đi một vòng và đo f = xy.\nĐồ thị bên dưới ghi lại f theo vị trí", color=F_C)
        pax = VGroup(Line(PP(0, 0), PP(2 * np.pi, 0), color=DIM, stroke_width=1.2),
                     Line(PP(0, -1.1), PP(0, 1.1), color=DIM, stroke_width=1.2),
                     DashedLine(PP(0, 1), PP(2 * np.pi, 1), dash_length=0.08, color=GOLD, stroke_width=1.2).set_opacity(0.5),
                     Text("1", font=FONT, font_size=20, color=GOLD).move_to(PP(0, 1) + LEFT * 0.25),
                     Text("−1", font=FONT, font_size=20, color=DIM).move_to(PP(0, -1) + LEFT * 0.3),
                     Text("f trên đường elip", font=FONT, font_size=22, color=DIM).move_to(PP(np.pi, 0) + UP * 1.75))
        self.play(FadeIn(pax), run_time=0.6)
        wt = ValueTracker(0.0)
        walker = glow_dot(color=WHITE, radius=0.06, halo=0.26).add_updater(lambda m: m.move_to(W(*ell(wt.get_value()))))
        plot = always_redraw(lambda: VMobject().set_points_smoothly(
            [PP(t, f(*ell(t))) for t in np.linspace(0, max(wt.get_value(), 1e-3), 200)]).set_stroke(F_C, 3.2))
        pdot = glow_dot(color=F_C, radius=0.05, halo=0.2).add_updater(lambda m: m.move_to(PP(wt.get_value(), f(*ell(wt.get_value())))))
        rd = always_redraw(lambda: Text(f"f = {f(*ell(wt.get_value())):+.2f}", font=FONT, font_size=26, color=F_C)
                           .move_to([2.6, -1.0, 0]))
        self.add(plot, walker, pdot, rd)
        self.play(wt.animate.set_value(2 * np.pi), run_time=16.0, rate_func=linear)
        self.swap("Lớn nhất bằng 1, hai lần mỗi vòng.\nNhưng làm sao tìm ra mà không phải đi thử?", color=F_C)
        self.wait(4.0)

        # ---------- đường mức phồng lên ----------
        self.beat("contours")
        for m in (walker, pdot, rd):
            m.clear_updaters()
        self.play(FadeOut(walker), FadeOut(pdot), FadeOut(rd), run_time=0.5)
        self.swap("Vẽ đường mức xy = c. Tăng c:\nđường mức trượt dần ra xa gốc", color=F_C)
        cc = ValueTracker(0.1)

        def live():
            c = cc.get_value()
            gr = hyper(c, F_C, 3.4)
            # giao điểm với elip: 2 cos t sin t = c → sin 2t = c
            if c < 1:
                a = np.arcsin(c) / 2
                for t in (a, np.pi / 2 - a, np.pi + a, 3 * np.pi / 2 - a):
                    gr.add(Dot(W(*ell(t)), radius=0.06, color=WHITE))
            return gr

        lv = always_redraw(live)
        cl = always_redraw(lambda: Text(f"c = {cc.get_value():.2f}", font=FONT, font_size=28, color=F_C).move_to([-2.9, 4.1, 0]))
        cline = always_redraw(lambda: DashedLine(PP(0, cc.get_value()), PP(2 * np.pi, cc.get_value()), dash_length=0.08,
                                                 color=F_C, stroke_width=1.6).set_opacity(0.8))
        self.add(lv, cl, cline)
        ghosts = VGroup()
        self.add(ghosts)
        for c in (0.25, 0.5, 0.75):
            self.play(cc.animate.set_value(c), run_time=2.8)
            ghosts.add(hyper(c, F_C, 1.6, 0.35))
            self.wait(2.0)
        self.swap("Còn cắt elip tại 2 điểm (mỗi nhánh) thì\nvẫn đi tiếp được tới chỗ f lớn hơn", color=WHITE)
        self.wait(3.0)
        self.play(cc.animate.set_value(1.0), run_time=3.0)
        self.play(flash(W(*TANG), color=GOLD, r_max=0.6), flash(W(*-TANG), color=GOLD, r_max=0.6), run_time=0.8)
        self.swap("c = 1: hai giao điểm nhập làm một.\nĐường mức vừa chạm, tiếp xúc với elip", color=GOLD)
        self.wait(4.0)
        self.play(cc.animate.set_value(1.35), run_time=2.0)
        self.swap("c lớn hơn nữa: không còn chạm.\nVậy giá trị lớn nhất là 1", color=F_C)
        self.wait(3.0)
        self.play(cc.animate.set_value(1.0), run_time=1.5)

        # ---------- hai gradient ----------
        self.beat("gradients")
        self.swap("Tại điểm chạm: ∇f (đỏ) và ∇g (xanh)\ncùng phương, vì cùng vuông góc tiếp tuyến", color=GOLD)

        def arrows_at(p, k=0.75):
            q = W(*p)
            gf, gg = gradf(p), gradg(p)
            nf = gf / np.linalg.norm(gf)
            off = 0.09 * np.array([-nf[1], nf[0], 0])      # tách hai mũi tên song song cho dễ nhìn
            qf, q = q + off, q - off
            return VGroup(Arrow(qf, qf + k * S * np.array([*gf / np.linalg.norm(gf), 0]), buff=0, color=F_C, stroke_width=6,
                                max_tip_length_to_length_ratio=0.25),
                          Arrow(q, q + 1.25 * k * S * np.array([*gg / np.linalg.norm(gg), 0]), buff=0, color=G_C, stroke_width=4,
                                max_tip_length_to_length_ratio=0.2))

        ga = arrows_at(TANG)
        self.play(GrowArrow(ga[0]), GrowArrow(ga[1]), run_time=1.0)
        self.wait(4.5)
        self.swap("So với một điểm cắt thường (c = 0.5):\nhai mũi tên lệch nhau, còn đường để leo", color=WHITE)
        a = np.arcsin(0.5) / 2
        pb = ell(a)
        gb = arrows_at(pb)
        self.play(cc.animate.set_value(0.5), GrowArrow(gb[0]), GrowArrow(gb[1]), run_time=1.5)
        self.wait(4.5)
        self.play(FadeOut(gb), cc.animate.set_value(1.0), run_time=1.0)
        sys_txt = VGroup(*[Text(s, font=FONT, font_size=26, color=c) for s, c in [
            ("∇f = λ∇g:   y = λ·x/2,   x = λ·2y", GOLD),
            ("cùng x²/4 + y² = 1  ⇒  λ = 1, x = √2, y = 1/√2", WHITE),
            ("f lớn nhất = √2 · 1/√2 = 1", F_C)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(sys_txt, 8.0).move_to([0, -1.25, 0])
        self.play(FadeOut(pax), FadeOut(cline), FadeOut(plot), run_time=0.5)
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in sys_txt], lag_ratio=0.5), run_time=2.5)
        self.wait(8.0)

        # ---------- cực tiểu: λ âm ----------
        self.beat("minimum")
        self.play(FadeOut(sys_txt), FadeOut(ga), FadeOut(ghosts), run_time=0.6)
        self.swap("Còn nhỏ nhất? Cho c giảm qua 0 xuống âm:\nđường mức xy = c chuyển sang góc phần tư II, IV", color=G_C)
        self.play(cc.animate.set_value(-0.5), run_time=4.0)
        self.wait(1.0)
        self.play(cc.animate.set_value(-1.0), run_time=2.5)
        self.play(flash(W(*PMIN), color=GOLD, r_max=0.6), flash(W(*-PMIN), color=GOLD, r_max=0.6), run_time=0.8)
        gm = arrows_at(PMIN)
        self.play(GrowArrow(gm[0]), GrowArrow(gm[1]), run_time=1.0)
        mtxt = VGroup(*[Text(t_, font=FONT, font_size=26, color=c_) for t_, c_ in [
            ("tại (√2, −1/√2):  ∇f = (−1/√2, √2),  ∇g = (1/√2, −√2)", WHITE),
            ("∇f = −1 · ∇g:  λ = −1,  f nhỏ nhất = −1", G_C)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(mtxt, 8.2).move_to([0, -1.25, 0])
        self.play(FadeIn(mtxt, shift=UP * 0.12), run_time=0.8)
        self.swap("Lại tiếp xúc ở c = −1, hai mũi tên ngược chiều:\nλ âm. Cùng một phương trình cho cả max lẫn min", color=GOLD)
        self.wait(6.0)
        self.play(FadeOut(gm), FadeOut(mtxt), cc.animate.set_value(1.0), run_time=2.0)

        # ---------- ý nghĩa của λ ----------
        self.beat("lambda")
        kk = ValueTracker(1.0)
        self.remove(road)
        kroad = always_redraw(lambda: ParametricFunction(lambda u: W(2 * np.sqrt(kk.get_value()) * np.cos(u), np.sqrt(kk.get_value()) * np.sin(u)),
                                                         t_range=[0, 2 * np.pi], color=G_C, stroke_width=4.0))
        self.add(kroad)
        lv.clear_updaters()
        cl.clear_updaters()
        self.remove(lv, cl)
        lv = always_redraw(lambda: hyper(kk.get_value(), F_C, 3.4))
        tp = always_redraw(lambda: glow_dot(W(*(np.sqrt(kk.get_value()) * TANG)), color=GOLD, radius=0.06, halo=0.24))
        ktx = always_redraw(lambda: VGroup(
            Text(f"ràng buộc x²/4 + y² = k,   k = {kk.get_value():.2f}", font=FONT, font_size=26, color=G_C),
            Text(f"max f = {kk.get_value():.2f}     Δ(max f) / Δk = λ = 1", font=FONT, font_size=26, color=GOLD),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, -1.25, 0]))
        self.add(lv, tp, ktx)
        self.swap("λ có nghĩa gì? Nới ràng buộc: x²/4 + y² = k.\nElip to ra, đường mức chạm ở c lớn hơn", color=G_C)
        self.play(kk.animate.set_value(1.5), run_time=5.0)
        self.swap("max f = k: tăng k thêm 1 thì max f tăng thêm 1,\nđúng bằng λ = 1. λ là \"giá\" của ràng buộc", color=GOLD)
        self.wait(2.0)
        self.play(kk.animate.set_value(0.5), run_time=3.5)
        self.swap("Thắt chặt: k = 0.5 thì max f = 0.5.\nKinh tế học gọi λ là giá bóng (shadow price)", color=G_C)
        self.wait(3.0)
        self.swap("k → 0: elip co về gốc, max f → 0.\nĐồ thị max f theo k là đường thẳng dốc λ = 1", color=G_C)
        self.play(kk.animate.set_value(0.15), run_time=2.0)
        self.wait(2.0)
        self.play(kk.animate.set_value(1.0), run_time=2.5)
        self.wait(2.0)
        for m in (kroad, lv, tp, ktx):
            m.clear_updaters()
        self.play(FadeOut(VGroup(kroad, lv, tp, ktx)), run_time=0.6)

        # ---------- ràng buộc thẳng: hàng rào ----------
        self.beat("fence")
        LN_C = spectral(0.75)
        fence = Line(W(-0.6, 1.3), W(2.6, -0.3), color=LN_C, stroke_width=4)
        self.swap("Ràng buộc thẳng: x + 2y = 2 (x, y > 0).\nTìm hình chữ nhật x × y có diện tích lớn nhất", color=LN_C)
        self.play(Create(fence), run_time=1.0)
        fc = ValueTracker(0.1)

        def fence_live():
            c = fc.get_value()
            gr = hyper(c, F_C, 3.2)
            # giao điểm x(2 − x)/2 = c
            if c < 0.5:
                r = np.sqrt(1 - 2 * c)
                for x in (1 - r, 1 + r):
                    gr.add(Dot(W(x, (2 - x) / 2), radius=0.06, color=WHITE))
            x0 = 1 - np.sqrt(max(1 - 2 * min(c, 0.5), 0)) if c < 0.5 else 1.0
            gr.add(Rectangle(width=S * x0, height=S * (2 - x0) / 2, stroke_color=GOLD, stroke_width=2, fill_color=GOLD,
                             fill_opacity=0.15).move_to(W(x0 / 2, (2 - x0) / 4)))
            gr.add(Text(f"xy = c = {c:.2f}", font=FONT, font_size=26, color=F_C).move_to([2.3, -0.75, 0]))
            return gr

        fl = always_redraw(fence_live)
        self.add(fl)
        self.play(fc.animate.set_value(0.3), run_time=3.0)
        self.swap("c = 0.3: cắt đường thẳng tại 2 điểm,\nhình chữ nhật còn to thêm được", color=WHITE)
        self.wait(3.0)
        self.play(fc.animate.set_value(0.5), run_time=2.5)
        fl.clear_updaters()
        self.play(flash(W(1, 0.5), color=GOLD, r_max=0.6), run_time=0.8)
        ftx = VGroup(*[Text(t_, font=FONT, font_size=26, color=c_) for t_, c_ in [
            ("∇f = (y, x),  ∇g = (1, 2):  y = λ,  x = 2λ", GOLD),
            ("x + 2y = 4λ = 2  ⇒  λ = 1/2,  x = 1,  y = 1/2", WHITE),
            ("diện tích lớn nhất = 1/2", F_C),
            ("kiểm tra: x = 0.8 hay 1.2 → diện tích 0.48 < 0.5", DIM)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(ftx, 8.0).move_to([0, -2.45, 0])
        self.swap("Chạm ở c = 1/2, tại (1, 1/2):\nhai điểm cắt nhập làm một", color=GOLD)
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.12) for l in ftx], lag_ratio=0.5), run_time=3.0)
        self.wait(5.0)
        self.swap("Đời thường: rào 2 m lưới cho chuồng tựa tường,\nmột cạnh x, hai cạnh y. Chuồng to nhất 1 × 1/2", color=LN_C)
        self.wait(5.0)
        self.play(FadeOut(VGroup(fence, fl, ftx)), run_time=0.6)
        road = ParametricFunction(lambda u: W(*ell(u)), t_range=[0, 2 * np.pi], color=G_C, stroke_width=4.0)
        cl = hyper(1.0, F_C, 3.4)
        self.play(FadeIn(road), FadeIn(cl), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("cực trị f(x, y) với ràng buộc g(x, y) = k", WHITE),
            ("tại cực trị, đường mức của f tiếp xúc g = k", F_C),
            ("nên ∇f = λ ∇g  và  g = k", GOLD),
            ("ví dụ: max xy trên x²/4 + y² = 1 là 1, min là −1", G_C),
            ("λ = tốc độ đổi của giá trị tối ưu theo k", spectral(0.75))]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.4, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(12.0)
        self.beat("puzzle")
        self.swap("Đố bạn: trên đường tròn x² + y² = 1,\nx + y lớn nhất bằng bao nhiêu, tại đâu?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
