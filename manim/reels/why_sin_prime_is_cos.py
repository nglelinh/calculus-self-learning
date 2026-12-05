"""Reel why-sin-prime-is-cos (chương 2, bài 02_02): chuyển động tròn đều cho (sin t)' = cos t.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching why_sin_prime_is_cos.py WhySinPrimeIsCos
Điểm P(t) = (cos t, sin t) chạy đều trên đường tròn bán kính 1, tốc độ 1. Vận tốc (−sin t, cos t) vuông góc bán kính;
thành phần dọc cos t chính là tốc độ thay đổi của chiều cao sin t. Lời dẫn và mốc giây: vo_scripts_why_sin_prime_is_cos.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

C0, RR = np.array([-2.35, 2.35, 0.0]), 1.45
GX0, GW = -0.45, 4.35                      # t ∈ [0, 2π] → x ∈ [−0.45, 3.9]
GY1, GY2 = C0[1], -2.35                    # trục của đồ thị sin (trên) và đồ thị vận tốc dọc (dưới)
H_C, V_C, X_C, P_C = spectral(0.6), spectral(0.95), spectral(0.2), WHITE

# kiểm tra số liệu: vận tốc = đạo hàm của vị trí
ts = np.linspace(0, 2 * np.pi, 200)
h = 1e-6
assert np.allclose((np.sin(ts + h) - np.sin(ts - h)) / (2 * h), np.cos(ts), atol=1e-8)
assert np.allclose((np.cos(ts + h) - np.cos(ts - h)) / (2 * h), -np.sin(ts), atol=1e-8)
assert np.allclose(np.cos(ts) * (-np.sin(ts)) + np.sin(ts) * np.cos(ts), 0)        # vận tốc ⟂ bán kính
assert np.allclose(np.hypot(-np.sin(ts), np.cos(ts)), 1)                            # tốc độ 1
for tt_ in (0.5, 0.2, 0.05):                                                        # sin t / t → 1
    assert 1 - tt_ * tt_ / 6 <= np.sin(tt_) / tt_ <= 1
assert abs(np.sin(0.05) / 0.05 - 0.99958) < 1e-5
assert np.allclose(np.cos(ts), np.sin(ts + np.pi / 2))                              # cos = sin dịch π/2
assert np.allclose((np.sin(2 * (ts + h)) - np.sin(2 * (ts - h))) / (2 * h), 2 * np.cos(2 * ts), atol=1e-7)   # (sin 2t)' = 2 cos 2t
h2 = 1e-4
assert np.allclose((np.sin(ts + h2) - 2 * np.sin(ts) + np.sin(ts - h2)) / h2 ** 2, -np.sin(ts), atol=1e-5)   # (sin t)'' = −sin t
assert abs(np.pi / 180 - 0.017453) < 1e-6


def CP(t):
    return C0 + RR * np.array([np.cos(t), np.sin(t), 0.0])


def GT(t, y, base):
    return np.array([GX0 + (t % (2 * np.pi + 1e-9)) / (2 * np.pi) * GW, base + RR * y, 0.0])


class WhySinPrimeIsCos(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def axes(self, base, lab, col):
        g = VGroup(Line([GX0, base, 0], [GX0 + GW + 0.1, base, 0], color=DIM, stroke_width=1.3),
                   Line([GX0, base - RR - 0.15, 0], [GX0, base + RR + 0.15, 0], color=DIM, stroke_width=1.3))
        for k, s in ((1, "π"), (2, "2π")):
            x = GX0 + k / 2 * GW
            g.add(Line([x, base - 0.07, 0], [x, base + 0.07, 0], color=DIM, stroke_width=1.3),
                  Text(s, font=FONT, font_size=19, color=DIM).move_to([x + 0.15, base - 0.25, 0]))
        g.add(Text(lab, font=FONT, font_size=22, color=col).move_to([GX0 + GW / 2, base + RR + 0.35, 0]))
        return g

    def construct(self):
        add_bg(self)
        title = Text("Vì sao (sin t)' = cos t", font=TITLE_FONT, font_size=44, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một điểm chạy đều trên đường tròn bán kính 1.\nGóc tăng 1 radian mỗi giây", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        t = ValueTracker(0.0)
        circ_axes = VGroup(Line(C0 + LEFT * (RR + 0.25), C0 + RIGHT * (RR + 0.25), color=DIM, stroke_width=1.3),
                           Line(C0 + DOWN * (RR + 0.25), C0 + UP * (RR + 0.25), color=DIM, stroke_width=1.3))
        self.play(FadeIn(circ_axes), run_time=0.5)
        arc = always_redraw(lambda: ParametricFunction(CP, t_range=[0, max(t.get_value(), 1e-3)], color=WHITE, stroke_width=2.4))
        pen = always_redraw(lambda: glow_dot(CP(t.get_value()), color=P_C, radius=0.05, halo=0.22))
        self.add(arc, pen)
        self.play(t.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        arc.clear_updaters()
        t.set_value(0.0)
        radius = always_redraw(lambda: Line(C0, CP(t.get_value()), color=DIM, stroke_width=2))
        ang = always_redraw(lambda: VGroup(
            ParametricFunction(lambda s: C0 + 0.35 * np.array([np.cos(s), np.sin(s), 0]), t_range=[0, max(t.get_value() % (2 * np.pi), 1e-3)],
                               color=GOLD, stroke_width=2.2),
            Text("t", font=FONT, font_size=22, color=GOLD).move_to(C0 + 0.55 * np.array([np.cos(t.get_value() % (2 * np.pi) / 2), np.sin(t.get_value() % (2 * np.pi) / 2), 0]))))
        self.add(radius, ang)
        self.wait(1.0)

        # ---------- chiều cao = sin t ----------
        self.beat("height")
        self.swap("Chiều cao của điểm là sin t.\nChiếu sang phải, vẽ theo thời gian", color=H_C)
        ax1 = self.axes(GY1, "chiều cao  sin t", H_C)
        self.play(FadeIn(ax1), run_time=0.6)
        hbar = always_redraw(lambda: Line(C0 + np.array([RR * np.cos(t.get_value()), 0, 0]), CP(t.get_value()), color=H_C, stroke_width=5))
        proj = always_redraw(lambda: DashedLine(CP(t.get_value()), GT(t.get_value(), np.sin(t.get_value()), GY1), dash_length=0.07,
                                                color=H_C, stroke_width=1.4).set_opacity(0.6))
        trace1 = always_redraw(lambda: ParametricFunction(lambda s: GT(s, np.sin(s), GY1), t_range=[0, max(min(t.get_value(), 2 * np.pi), 1e-3)],
                                                          color=H_C, stroke_width=3))
        hdot = always_redraw(lambda: glow_dot(GT(min(t.get_value(), 2 * np.pi), np.sin(t.get_value()), GY1), color=H_C, radius=0.045))
        self.add(hbar, proj, trace1, hdot)
        self.play(t.animate.set_value(2 * np.pi), run_time=12.0, rate_func=linear)
        self.wait(3.0)
        trace1.clear_updaters()
        self.remove(hdot, proj)
        t.set_value(0.0)

        # ---------- vận tốc ----------
        self.beat("velocity")
        self.swap("Vận tốc của điểm: mũi tên tiếp tuyến,\nvuông góc bán kính, dài đúng 1", color=X_C)

        def vel():
            a = t.get_value()
            p = CP(a)
            v = RR * np.array([-np.sin(a), np.cos(a), 0])
            return Arrow(p, p + v, buff=0, color=X_C, stroke_width=5, max_tip_length_to_length_ratio=0.18)
        va = always_redraw(vel)
        self.play(GrowArrow(va), run_time=0.8)
        self.play(t.animate.set_value(np.pi / 3), run_time=3.0, rate_func=smooth)
        sq = always_redraw(lambda: Square(0.18, stroke_color=WHITE, stroke_width=1.5).rotate(t.get_value())
                           .move_to(CP(t.get_value()) + 0.13 * np.array([-np.cos(t.get_value()) - np.sin(t.get_value()), -np.sin(t.get_value()) + np.cos(t.get_value()), 0])))
        self.play(FadeIn(sq), run_time=0.5)
        self.wait(4.0)
        self.swap("Bán kính 1, góc tăng 1 rad/giây:\nmỗi giây đi được cung dài 1, tốc độ bằng 1", color=X_C)
        self.wait(5.0)

        # ---------- thành phần dọc ----------
        self.beat("vertical")
        self.swap("Tách vận tốc thành hai phần: ngang và dọc.\nPhần dọc là tốc độ lên xuống", color=V_C)

        def comps():
            a = t.get_value()
            p = CP(a)
            vx, vy = -np.sin(a), np.cos(a)
            g = VGroup(Arrow(p, p + RR * np.array([0, vy, 0]), buff=0, color=V_C, stroke_width=6, max_tip_length_to_length_ratio=0.2),
                       Arrow(p + RR * np.array([0, vy, 0]), p + RR * np.array([vx, vy, 0]), buff=0, color=DIM, stroke_width=3,
                             max_tip_length_to_length_ratio=0.2))
            return g
        cp = always_redraw(comps)
        self.play(FadeIn(cp), run_time=0.8)
        self.wait(1.5)
        self.swap("Mũi tên vận tốc lệch khỏi phương dọc\nđúng góc t, nên phần dọc dài cos t", color=V_C)
        tri_t = always_redraw(lambda: Text("t", font=FONT, font_size=22, color=GOLD).move_to(
            CP(t.get_value()) + 0.42 * RR * np.array([-np.sin(t.get_value()) * 0.4 - 0.12, np.cos(t.get_value()) * 0.6 + 0.1, 0])))
        self.play(FadeIn(tri_t), run_time=0.4)
        self.wait(4.0)
        self.play(t.animate.set_value(np.pi / 6), run_time=2.0)
        self.play(t.animate.set_value(np.pi / 3), run_time=2.0)
        self.play(FadeOut(tri_t), FadeOut(sq), run_time=0.4)
        self.remove(sq)
        sq.clear_updaters()
        tri_t.clear_updaters()

        # ---------- vẽ tốc độ dọc ----------
        self.beat("trace")
        self.swap("Vẽ chiều dài phần dọc theo thời gian\n(dương khi đi lên, âm khi đi xuống)", color=V_C)
        ax2 = self.axes(GY2, "tốc độ lên xuống  (sin t)'", V_C)
        self.play(FadeIn(ax2), t.animate.set_value(0.0), run_time=1.0)
        t0 = ValueTracker(0.0)
        trace2 = always_redraw(lambda: ParametricFunction(lambda s: GT(s, np.cos(s), GY2), t_range=[0, max(min(t.get_value(), 2 * np.pi), 1e-3)],
                                                          color=V_C, stroke_width=3))
        vdot = always_redraw(lambda: glow_dot(GT(min(t.get_value(), 2 * np.pi), np.cos(t.get_value()), GY2), color=V_C, radius=0.045))
        tang = always_redraw(lambda: Line(GT(t.get_value(), np.sin(t.get_value()), GY1) + 0.55 * np.array([-GW / (2 * np.pi), -RR * np.cos(t.get_value()), 0]) / np.hypot(GW / (2 * np.pi), RR * np.cos(t.get_value())) * 1.4,
                                          GT(t.get_value(), np.sin(t.get_value()), GY1) + 0.55 * np.array([GW / (2 * np.pi), RR * np.cos(t.get_value()), 0]) / np.hypot(GW / (2 * np.pi), RR * np.cos(t.get_value())) * 1.4,
                                          color=V_C, stroke_width=2.5))
        tdot = always_redraw(lambda: Dot(GT(t.get_value(), np.sin(t.get_value()), GY1), radius=0.05, color=V_C))
        ro = always_redraw(lambda: VGroup(*[Text(s, font=FONT, font_size=24, color=c) for s, c in [
            (f"t = {t.get_value():.2f}", WHITE),
            (f"sin t = {np.sin(t.get_value()):+.2f}", H_C),
            (f"phần dọc = {np.cos(t.get_value()):+.2f}", V_C)]]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-2.55, GY2, 0]))
        self.add(trace2, vdot, tang, tdot, ro)
        self.play(t.animate.set_value(np.pi), run_time=8.0, rate_func=linear)
        self.swap("Đường xanh trên đồ thị sin là tiếp tuyến:\nđộ dốc của nó bằng đúng phần dọc", color=V_C)
        self.play(t.animate.set_value(2 * np.pi * 0.999), run_time=8.0, rate_func=linear)
        self.wait(1.5)
        trace2.clear_updaters()
        cos_lab = Text("đúng là cos t", font=FONT, font_size=26, color=V_C).move_to([GX0 + GW * 0.62, GY2 + 0.55, 0])
        self.swap("Đường vừa vẽ chính là đồ thị cos t.\nVậy (sin t)' = cos t", color=GOLD)
        self.play(FadeIn(cos_lab), flash(GT(0, 1, GY2), color=V_C, r_max=0.7), run_time=1.0)
        self.wait(4.0)

        # ---------- phần ngang ----------
        self.beat("horizontal")
        self.play(FadeOut(VGroup(trace2, vdot, cos_lab, tang, tdot)), run_time=0.5)
        self.remove(trace2, vdot, tang, tdot)
        for m in (trace2, vdot, tang, tdot):
            m.clear_updaters()
        self.swap("Phần ngang thì sao? Hoành độ là cos t,\nphần ngang của vận tốc là −sin t", color=X_C)

        def comps_h():
            a = t.get_value()
            p = CP(a)
            return Arrow(p, p + RR * np.array([-np.sin(a), 0, 0]), buff=0, color=X_C, stroke_width=6, max_tip_length_to_length_ratio=0.2)
        ch = always_redraw(comps_h)
        trace3 = always_redraw(lambda: ParametricFunction(lambda s: GT(s, -np.sin(s), GY2), t_range=[0, max(min(t.get_value(), 2 * np.pi), 1e-3)],
                                                          color=X_C, stroke_width=3))
        ax2b = Text("tốc độ ngang  (cos t)'", font=FONT, font_size=22, color=X_C).move_to(ax2[-1])
        self.play(FadeIn(ch), FadeTransform(ax2[-1], ax2b), FadeOut(cp), run_time=0.8)
        ro.clear_updaters()
        self.remove(ro)
        ro2 = always_redraw(lambda: VGroup(*[Text(s, font=FONT, font_size=24, color=c) for s, c in [
            (f"t = {t.get_value():.2f}", WHITE),
            (f"cos t = {np.cos(t.get_value()):+.2f}", DIM),
            (f"phần ngang = {-np.sin(t.get_value()):+.2f}", X_C)]]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-2.55, GY2, 0]))
        t.set_value(0.0)
        self.add(trace3, ro2)
        self.play(t.animate.set_value(2 * np.pi * 0.999), run_time=12.0, rate_func=linear)
        self.swap("Ở nửa trên, điểm chạy sang trái: âm.\nVậy (cos t)' = −sin t", color=X_C)
        self.wait(5.0)

        # ---------- phóng to gần 0: sin t ≈ t ----------
        self.beat("zoom")
        for m in (trace3, ro2, ch):
            m.clear_updaters()
        self.play(FadeOut(VGroup(trace3, ro2, ch, ax2, ax2b)), t.animate.set_value(0.5), run_time=1.0)
        self.swap("Vì sao tốc độ ở t = 0 đúng bằng 1? Phóng to\ngần 0: cung dài t, chiều cao sin t", color=GOLD)
        zt = ValueTracker(0.5)
        ZX, ZY = 3.3, -5.0

        def zoom_mob():
            a = zt.get_value()
            Rz = 3.0 / a
            c = np.array([ZX - Rz, ZY, 0.0])
            q = c + Rz * np.array([np.cos(a), np.sin(a), 0])
            g = VGroup(ParametricFunction(lambda u: c + Rz * np.array([np.cos(u), np.sin(u), 0]), t_range=[0, a], color=GOLD, stroke_width=5),
                       Line(np.array([q[0], ZY, 0]), q, color=H_C, stroke_width=5),
                       Line(np.array([ZX - 4.2, ZY, 0]), np.array([ZX + 0.4, ZY, 0]), color=DIM, stroke_width=1.3),
                       Line(q, c, color=DIM, stroke_width=1.5).set_opacity(0.5),
                       Text("cung = t", font=FONT, font_size=24, color=GOLD).move_to(np.array([ZX + 0.25, ZY + 1.5, 0]) + RIGHT * 0.5),
                       Text("sin t", font=FONT, font_size=24, color=H_C).next_to(np.array([q[0], ZY + 1.2, 0]), LEFT, buff=0.15),
                       Text(f"t = {a:.3f}    sin t = {np.sin(a):.4f}    sin t / t = {np.sin(a) / a:.5f}", font=FONT, font_size=24,
                            color=WHITE).move_to([0, ZY - 0.7, 0]))
            return g
        zm = always_redraw(zoom_mob)
        self.add(zm)
        self.play(t.animate.set_value(0.05), zt.animate.set_value(0.05), run_time=8.0, rate_func=smooth)
        self.swap("Càng gần 0, chiều cao càng bằng cung:\nsin t / t → 1. Đó là độ dốc 1 tại gốc", color=H_C)
        self.wait(5.0)
        self.swap("Chỉ đúng khi t đo bằng radian. Đo bằng độ thì\ncung dài π/180 mỗi độ: (sin x°)' = (π/180)·cos x°", color=DIM)
        self.wait(6.0)
        zm.clear_updaters()
        self.play(FadeOut(zm), run_time=0.5)

        # ---------- gia tốc ----------
        self.beat("accel")
        self.swap("Đạo hàm thêm lần nữa: gia tốc chỉ vào tâm,\ndài 1. Phần dọc của nó là −sin t", color=spectral(0.85))
        A_C = spectral(0.85)
        ax3 = self.axes(GY2, "gia tốc dọc  (sin t)'' = −sin t", A_C)

        def acc():
            a = t.get_value()
            p = CP(a)
            return VGroup(Arrow(p, p - RR * np.array([np.cos(a), np.sin(a), 0]), buff=0, color=A_C, stroke_width=5, max_tip_length_to_length_ratio=0.18),
                          Arrow(p, p - RR * np.array([0, np.sin(a), 0]), buff=0, color=A_C, stroke_width=3, max_tip_length_to_length_ratio=0.25).set_opacity(0.6))
        acm = always_redraw(acc)
        t.set_value(0.0)
        trace4 = always_redraw(lambda: ParametricFunction(lambda s_: GT(s_, -np.sin(s_), GY2), t_range=[0, max(min(t.get_value(), 2 * np.pi), 1e-3)],
                                                          color=A_C, stroke_width=3))
        self.play(FadeIn(ax3), FadeIn(acm), run_time=0.8)
        self.add(trace4)
        self.play(t.animate.set_value(2 * np.pi * 0.999), run_time=10.0, rate_func=linear)
        self.swap("(sin t)'' = −sin t: gia tốc ngược chiều độ cao.\nĐó là phương trình của lò xo dao động", color=A_C)
        self.wait(5.0)
        for m in (acm, trace4):
            m.clear_updaters()
        self.play(FadeOut(VGroup(acm, trace4, ax3)), run_time=0.5)

        # ---------- dịch pha ----------
        self.beat("shift")
        self.swap("Thêm một cách nhìn: dịch đồ thị sin sang trái\nmột phần tư chu kỳ (π/2) thì được cos", color=V_C)
        ph = ValueTracker(0.0)
        shf = always_redraw(lambda: ParametricFunction(lambda s_: GT(s_, np.sin(s_ + ph.get_value()), GY1), t_range=[0, 2 * np.pi * 0.999],
                                                       color=V_C, stroke_width=3))
        phx = always_redraw(lambda: Text(f"sin(t + {ph.get_value():.2f})", font=FONT, font_size=24, color=V_C).move_to([GX0 + GW * 0.7, GY1 - RR - 0.45, 0]))
        self.add(shf, phx)
        self.play(ph.animate.set_value(np.pi / 2), run_time=4.0)
        self.swap("cos t = sin(t + π/2): lấy đạo hàm là đi trước\nmột phần tư vòng, vận tốc = bán kính quay 90°", color=V_C)
        self.wait(5.0)
        self.swap("Đạo hàm 4 lần thì quay đủ 4 × 90° = 360°:\nsin → cos → −sin → −cos → sin", color=GOLD)
        self.wait(5.5)
        for m in (shf, phx):
            m.clear_updaters()
        self.play(FadeOut(VGroup(shf, phx)), run_time=0.5)

        # ---------- chạy nhanh gấp đôi ----------
        self.beat("fast")
        F_C = GOLD
        self.swap("Nếu điểm chạy nhanh gấp đôi: góc là 2t.\nMỗi giây đi cung dài 2, tốc độ bằng 2", color=F_C)
        u = ValueTracker(0.0)
        ax5 = self.axes(GY2, "sin 2t (xanh)  và  (sin 2t)' = 2 cos 2t (hồng)", F_C)
        ax5[-1].move_to([GX0 + GW / 2, GY2 - 2 * RR - 0.4, 0])
        fdot = always_redraw(lambda: glow_dot(CP(2 * u.get_value()), color=F_C, radius=0.05, halo=0.22))
        s2 = always_redraw(lambda: ParametricFunction(lambda s_: GT(s_, np.sin(2 * s_), GY2), t_range=[0, max(min(u.get_value(), 2 * np.pi * 0.999), 1e-3)],
                                                      color=H_C, stroke_width=3))
        d2 = always_redraw(lambda: ParametricFunction(lambda s_: GT(s_, 2 * np.cos(2 * s_), GY2), t_range=[0, max(min(u.get_value(), 2 * np.pi * 0.999), 1e-3)],
                                                      color=V_C, stroke_width=3))
        self.play(FadeIn(ax5), FadeIn(fdot), run_time=0.8)
        self.add(s2, d2)
        self.play(u.animate.set_value(2 * np.pi * 0.999), run_time=10.0, rate_func=linear)
        self.swap("Chiều cao đổi nhanh gấp đôi: (sin 2t)' = 2 cos 2t.\nQuy tắc dây chuyền: nhân thêm đạo hàm của 2t", color=F_C)
        self.wait(5.5)
        for m in (fdot, s2, d2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ax5, fdot, s2, d2)), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (va, hbar, trace1):
            m.clear_updaters()
        self.play(FadeOut(VGroup(ax1, trace1, hbar, va)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=29, color=c) for s, c in [
            ("vị trí  P(t) = (cos t, sin t)", WHITE),
            ("vận tốc  (−sin t, cos t):  ⟂ bán kính, dài 1", X_C),
            ("(sin t)' = cos t", V_C),
            ("(cos t)' = −sin t", X_C),
            ("t đo bằng radian, vì sin t / t → 1", DIM),
            ("(sin t)'' = −sin t;  4 lần đạo hàm quay về sin", spectral(0.85)),
            ("(sin 2t)' = 2 cos 2t", GOLD)]]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.3, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.play(t.animate.set_value(2 * np.pi), run_time=8.0, rate_func=linear)
        self.wait(2.0)
        self.beat("puzzle")
        self.swap("Đố bạn: điểm chạy ngược chiều, góc là −t.\nĐạo hàm của sin(−t) bằng gì?", color=GOLD)
        self.play(t.animate.set_value(4 * np.pi), run_time=10.0, rate_func=linear)
        self.beat("end")
