"""Reel gabriel-horn (chương 5, bài 05_05): sừng Gabriel, quay y = 1/x (x ≥ 1) quanh trục hoành.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gabriel_horn.py GabrielHorn
Thể tích tới X là π(1 − 1/X) → π; diện tích mặt A(X) = 2π∫₁^X (1/x)√(1 + 1/x⁴) dx ≥ 2π ln X → ∞.
Hình 3D giả lập bằng các vòng elip (chưa có fx3d.py trong repo). Lời dẫn: vo_scripts_gabriel_horn.py.
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

HX0, HSX, HCY, HS, TILT = -3.7, 0.88, 2.35, 1.5, 0.3      # x ∈ [1, 9] → màn hình; bán kính 1 → 1.5
XMAX_DRAW = 9.0
VOL_C = spectral(0.62)
AREA_C = spectral(1.0)
HORN_C = spectral(0.2)
GX0, GSC = -3.6, 1.75                                     # thước đo: giá trị 0..4 → rộng 7

# A(X) bằng tích phân số trên lưới log, so với cận dưới 2π ln X
LX = np.linspace(0, 6, 3001)
XG = 10 ** LX
integrand = 2 * np.pi / XG * np.sqrt(1 + XG ** -4) * XG * np.log(10)     # d/d(lx)
AREA = np.concatenate([[0], np.cumsum((integrand[1:] + integrand[:-1]) / 2 * np.diff(LX))])


def vol(X):
    return np.pi * (1 - 1 / X)


def area(X):
    return float(np.interp(np.log10(X), LX, AREA))


# kiểm tra số liệu
assert abs(vol(1e6) - np.pi) < 1e-5
assert all(area(X) >= 2 * np.pi * np.log(X) - 1e-9 for X in (2, 10, 1e3, 1e6))
assert abs(area(1e6) - 2 * np.pi * np.log(1e6) - 1.0) < 0.3      # hằng số dư cỡ 0.9 (tích phân số)


def sx(x):
    return HX0 + (x - 1) * HSX


def ring(x, color=HORN_C, op=0.55, width=1.6):
    r = HS / x
    return Ellipse(width=2 * r * TILT, height=2 * r, color=color, stroke_width=width).move_to([sx(x), HCY, 0]).set_stroke(opacity=op)


class GabrielHorn(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Sừng Gabriel", font=TITLE_FONT, font_size=44, color=GOLD)
        title.move_to([0, 6.45, 0])
        self.capt = para("Quay y = 1/x (x ≥ 1) quanh trục hoành…", size=27, y=5.45, w=8.2)

        # ---------- mở đầu: vẽ biên dạng rồi quay ----------
        prof = ValueTracker(1.0)
        top = always_redraw(lambda: VMobject().set_points_smoothly([[sx(x), HCY + HS / x, 0] for x in np.linspace(1, max(prof.get_value(), 1.001), 80)]).set_stroke(HORN_C, 3))
        bot = always_redraw(lambda: VMobject().set_points_smoothly([[sx(x), HCY - HS / x, 0] for x in np.linspace(1, max(prof.get_value(), 1.001), 80)]).set_stroke(HORN_C, 3).set_stroke(opacity=0.0 if prof.get_value() < 1.01 else 1.0))
        axis = DashedLine([sx(0.6), HCY, 0], [sx(9.4), HCY, 0], dash_length=0.08, stroke_width=1.2, color=DIM).set_opacity(0.5)
        pen = glow_dot(color=HORN_C, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to([sx(prof.get_value()), HCY + HS / prof.get_value(), 0]))
        trail = comet_trail(lambda x: np.array([sx(x), HCY + HS / x, 0]), prof, color=HORN_C, length=0.8, n=14)
        self.add(axis)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(axis), run_time=1.0)
        self.beat("hook")
        self.add(top, trail, pen)
        self.play(prof.animate.set_value(XMAX_DRAW), run_time=4.0, rate_func=linear)
        self.remove(trail, pen)
        xs_r = [1, 1.25, 1.5, 1.8, 2.2, 2.7, 3.3, 4, 4.8, 5.7, 6.7, 7.8, 9]
        rings = VGroup(*[ring(x) for x in xs_r])
        self.add(bot)
        spin = ValueTracker(0.0)
        rp = glow_dot(color=WHITE, radius=0.04, halo=0.16)
        rp.add_updater(lambda m: m.move_to([sx(1) + HS * TILT * np.sin(2 * np.pi * spin.get_value()), HCY + HS * np.cos(2 * np.pi * spin.get_value()), 0]))
        self.add(rp)
        self.play(spin.animate.set_value(1.0), LaggedStart(*[Create(r) for r in rings], lag_ratio=0.15), run_time=4.0, rate_func=linear)
        self.remove(rp)
        fade_tail = VGroup(*[Line([sx(9) + 0.12 * k, HCY + HS / 9 * (1 - 0.1 * k), 0], [sx(9) + 0.12 * (k + 1), HCY + HS / 9 * (1 - 0.1 * (k + 1)), 0],
                                  color=HORN_C, stroke_width=3).set_opacity(1 - 0.15 * k) for k in range(5)])
        self.play(FadeIn(fade_tail), run_time=0.6)
        self.swap("…được một cái sừng dài vô tận.\nCần bao nhiêu sơn?", color=HORN_C)
        self.wait(3.0)

        # thước đo
        lx = ValueTracker(0.0)
        show = {"V": False, "A": False}
        X = lambda: 10 ** lx.get_value()

        def gauge():
            g = VGroup()
            base = VGroup(Line([GX0, -1.2, 0], [GX0 + 4 * GSC, -1.2, 0], color=DIM, stroke_width=1.4))
            for v in range(5):
                base.add(Line([GX0 + v * GSC, -1.3, 0], [GX0 + v * GSC, -1.1, 0], color=DIM, stroke_width=1.4))
                base.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to([GX0 + v * GSC, -1.5, 0]))
            g.add(base)
            pi_x = GX0 + np.pi * GSC
            g.add(DashedLine([pi_x, -0.75, 0], [pi_x, -3.05, 0], dash_length=0.08, stroke_width=1.6, color=VOL_C).set_opacity(0.8))
            g.add(Text("π", font=FONT, font_size=26, color=VOL_C).move_to([pi_x, -0.5, 0]))
            Xv = X()
            xs_txt = f"{Xv:,.0f}".replace(",", ".") if Xv >= 10 else f"{Xv:.2f}"
            g.add(Text(f"X = {xs_txt}", font=FONT, font_size=28, color=WHITE).move_to([0, -2.05, 0]))
            if show["V"]:
                v = vol(Xv)
                w = max(v * GSC, 0.01)
                g.add(Rectangle(width=w, height=0.42, stroke_width=0, fill_color=VOL_C, fill_opacity=0.85).move_to([GX0 + w / 2, -2.8, 0]))
                g.add(Text(f"thể tích = π(1 − 1/X) = {v:.5f}", font=FONT, font_size=24, color=VOL_C).move_to([0, -3.3, 0]))
            if show["A"]:
                a = area(Xv)
                AS = 7.0 / 100                       # thước riêng cho diện tích: 0..100
                w = max(min(a * AS, 7.3), 0.01)
                g.add(Rectangle(width=w, height=0.42, stroke_width=0, fill_color=AREA_C, fill_opacity=0.85).move_to([GX0 + w / 2, -4.0, 0]))
                g.add(Line([GX0, -4.35, 0], [GX0 + 7.0, -4.35, 0], color=DIM, stroke_width=1.2))
                for v in (0, 25, 50, 75, 100):
                    g.add(Text(str(v), font=FONT, font_size=18, color=DIM).move_to([GX0 + v * AS, -4.58, 0]))
                g.add(Line([GX0 + np.pi * AS, -4.25, 0], [GX0 + np.pi * AS, -3.75, 0], color=VOL_C, stroke_width=2.5))
                g.add(Text(f"diện tích mặt ≥ 2π ln X = {2 * np.pi * np.log(Xv):.1f}  (thật: {a:.1f})", font=FONT, font_size=24, color=AREA_C).move_to([0, -5.05, 0]))
                g.add(Text("(thước 0–100; vạch vàng = π)", font=FONT, font_size=20, color=DIM).move_to([0, -5.5, 0]))
            return g
        gz = always_redraw(gauge)

        # sơn đổ vào sừng tới mức X (trên hình chỉ vẽ tới 9)
        def paint():
            xe = min(X(), XMAX_DRAW)
            if xe <= 1.001 or not show["V"]:
                return VGroup()
            xs = np.linspace(1, xe, 60)
            pts = [[sx(x), HCY + HS / x, 0] for x in xs] + [[sx(x), HCY - HS / x, 0] for x in xs[::-1]]
            return VGroup(Polygon(*pts, stroke_width=0, fill_color=VOL_C, fill_opacity=0.35), ring(xe, VOL_C, 0.9, 2.4))
        pz = always_redraw(paint)

        # ---------- thể tích ----------
        self.beat("volume")
        self.swap("Đổ sơn vào sừng. Mỗi lát mỏng là một đĩa\ndiện tích π/x²", color=VOL_C)
        show["V"] = True
        self.add(pz, gz)
        self.wait(0.6)
        self.play(lx.animate.set_value(np.log10(XMAX_DRAW)), run_time=9.0, rate_func=linear)
        self.swap("Sừng còn dài mãi, nhưng lượng sơn\nchỉ tiến sát π, không vượt qua", color=VOL_C)
        self.play(lx.animate.set_value(6.0), run_time=10.0, rate_func=linear)
        self.play(flash([GX0 + np.pi * GSC, -2.8, 0], color=VOL_C, r_max=0.8), run_time=0.9)
        self.wait(4.5)

        # ---------- diện tích ----------
        self.beat("area")
        self.swap("Giờ sơn mặt trong. Diện tích mặt lớn hơn\n2π ln X (thước dài hơn 25 lần)", color=AREA_C)
        show["V"] = False
        lx.set_value(0.0)
        show["A"] = True
        sweep = ValueTracker(0.0)
        lit = always_redraw(lambda: VGroup(*[ring(x, AREA_C, 0.95, 2.6) for x in xs_r if np.log10(x) <= lx.get_value() + 1e-9]))
        self.add(lit)
        self.play(lx.animate.set_value(np.log10(XMAX_DRAW)), run_time=8.0, rate_func=linear)
        self.swap("ln X không bị chặn: X càng lớn,\ndiện tích càng lớn, không giới hạn", color=AREA_C)
        self.play(lx.animate.set_value(6.0), run_time=10.0, rate_func=linear)
        self.play(flash([GX0 + area(1e6) * 0.07, -4.0, 0], color=AREA_C, r_max=0.8), run_time=0.9)
        self.wait(3.0)

        # ---------- cả hai ----------
        self.beat("both")
        self.swap("Cùng một cái sừng: thể tích hữu hạn,\ndiện tích vô hạn", color=GOLD)
        show["V"] = True
        lx.set_value(0.0)
        self.play(lx.animate.set_value(6.0), run_time=16.0, rate_func=linear)
        self.wait(4.0)

        # ---------- nghịch lý người thợ sơn ----------
        self.beat("paradox")
        self.swap("Nghịch lý: đổ đầy được bằng π lít sơn,\nmà không đủ sơn để quét mặt trong?", color=RED)
        self.wait(4.0)
        th = 0.25                                 # độ dày lớp sơn (đơn vị như bán kính)
        x_thin = 1 / th
        thick = VGroup()
        for sgn in (1, -1):
            xs = np.linspace(1, x_thin, 40)
            pts = [[sx(x), HCY + sgn * HS / x, 0] for x in xs] + [[sx(x), HCY + sgn * HS * (1 / x - th), 0] for x in xs[::-1]]
            thick.add(Polygon(*pts, stroke_width=0, fill_color=AREA_C, fill_opacity=0.55))
        xs = np.linspace(x_thin, XMAX_DRAW, 30)
        clog = Polygon(*([[sx(x), HCY + HS / x, 0] for x in xs] + [[sx(x), HCY - HS / x, 0] for x in xs[::-1]]),
                       stroke_width=0, fill_color=RED, fill_opacity=0.5)
        lit.clear_updaters()
        self.play(FadeOut(lit), FadeIn(thick), run_time=1.5)
        self.swap("Lớp sơn thật có độ dày. Từ chỗ sừng mảnh\nhơn lớp sơn, sơn lấp kín cả lòng sừng", color=AREA_C)
        self.play(FadeIn(clog), run_time=1.5)
        self.play(flash([sx(x_thin), HCY, 0], color=RED, r_max=0.8), run_time=0.9)
        self.wait(4.0)
        self.swap("Nên “diện tích × độ dày” không còn đúng:\nkhông có mâu thuẫn", color=GOLD)
        self.wait(4.0)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        gz.clear_updaters()
        self.play(FadeOut(VGroup(gz, thick, clog)), run_time=0.8)
        self.remove(gz)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("thể tích = π · ∫ dx/x² trên [1, ∞) = π", VOL_C),
            ("diện tích = 2π · ∫ (1/x)√(1 + 1/x⁴) dx trên [1, ∞)", AREA_C),
            ("≥ 2π · ∫ dx/x trên [1, ∞) = ∞", AREA_C),
            ("∫ 1/x² hội tụ, ∫ 1/x phân kỳ", WHITE)]]).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        lines[2].shift(RIGHT * (Text("diện tích = ", font=FONT, font_size=30).width + 0.12))     # thụt lề dưới "2π"
        fitw(lines, 8.0).move_to([0, -2.4, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(9.0)
        self.beat("puzzle")
        self.swap("Đố bạn: quay y = 1/x² thì diện tích mặt\nhữu hạn hay vô hạn?", color=GOLD)
        self.wait(7.0)
        self.beat("end")
