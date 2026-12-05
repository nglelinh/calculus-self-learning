"""Reel unit-circle-trig (chương 0, bài 00_03): điểm chạy trên đường tròn đơn vị vẽ ra sin và cos.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching unit_circle_trig.py UnitCircleTrig
Kiểu glow-pen (fx_glow.py), nền reel_bg.py. Mọi chuyển động theo ValueTracker th (radian), tuyến tính.
Lời dẫn và mốc giây: vo_scripts_unit_circle_trig.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, TimedPulse, flash
from reel_bg import add_bg, TITLE_FONT

TAU = 2 * np.pi
C = np.array([-2.3, 2.6, 0.0])   # tâm đường tròn
R = 1.5                          # bán kính vẽ (đường tròn "đơn vị")
X0 = -0.35                       # gốc trục θ của đồ thị sin
K = 4.4 / TAU                    # đơn vị ngang của θ (2π dài 4.4)
Y0 = C[1] - R - 0.45             # gốc trục θ của đồ thị cos (chạy xuống)
SIN_C = spectral(0.62)           # vàng
COS_C = spectral(0.18)           # cyan
ROSE = spectral(1.0)
LOOP = 16.0                      # giây cho một vòng

# kiểm tra số liệu
assert abs(np.cos(np.pi / 3) - 0.5) < 1e-12 and abs(np.sin(np.pi / 4) - np.cos(np.pi / 4)) < 1e-12
assert abs(np.sin(np.pi / 6) - 0.5) < 1e-12 and abs(np.sin(np.pi / 3) - np.sqrt(3) / 2) < 1e-12 and abs(np.sqrt(2) / 2 - 0.7071) < 1e-4
assert abs(np.tan(np.pi / 4) - 1) < 1e-12 and abs(np.arctan(1.5) - 0.9828) < 1e-4
_th = np.linspace(0, TAU, 50)
assert np.allclose(np.sin(-_th), -np.sin(_th)) and np.allclose(np.cos(-_th), np.cos(_th))


def on_circle(a):
    return C + R * np.array([np.cos(a), np.sin(a), 0])


def sin_pt(phi, amp_fn=np.sin):
    return np.array([X0 + K * phi, C[1] + R * amp_fn(phi), 0])


def cos_pt(phi):
    return np.array([C[0] + R * np.cos(phi), Y0 - K * phi, 0])


def curve(fn, a, b, n=240):
    m = VMobject()
    if b - a < 1e-4:
        return m
    m.set_points_smoothly([fn(p) for p in np.linspace(a, b, max(int(n * (b - a) / TAU), 4))])
    return m


class UnitCircleTrig(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Đường tròn đơn vị vẽ ra sin và cos", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.capt = para("Một điểm chạy đều trên đường tròn…", size=27, y=5.45, w=8.2)
        th = ValueTracker(-TAU)
        dim = ValueTracker(1.0)
        dv = lambda: dim.get_value()
        st = {"cos_num": False}

        circle = Circle(radius=R, color=spectral(0.35), stroke_width=2.4).move_to(C).set_stroke(opacity=0.55)
        h_axis = Line(C + LEFT * (R + 0.3), [X0 + K * TAU + 0.25, C[1], 0], stroke_width=1.4, color=DIM).set_opacity(0.45)
        v_axis = Line(C + DOWN * (R + 0.3) + UP * 0 , C + UP * (R + 0.3), stroke_width=1.4, color=DIM).set_opacity(0.45)
        cos_axis = Line([C[0], Y0 + 0.15, 0], [C[0], Y0 - K * TAU - 0.25, 0], stroke_width=1.4, color=DIM).set_opacity(0.45)
        sin_box = VGroup(*[DashedLine([X0, C[1] + s * R, 0], [X0 + K * TAU, C[1] + s * R, 0], dash_length=0.06,
                                      stroke_width=1, color=DIM).set_opacity(0.35) for s in (1, -1)])
        cos_box = VGroup(*[DashedLine([C[0] + s * R, Y0, 0], [C[0] + s * R, Y0 - K * TAU, 0], dash_length=0.06,
                                      stroke_width=1, color=DIM).set_opacity(0.35) for s in (1, -1)])

        a = lambda: th.get_value()
        pen = glow_dot(on_circle(0), color=WHITE, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(on_circle(a())))
        trail = comet_trail(on_circle, th, color=spectral(0.45), length=1.3, n=18, width=(5, 0.4))
        radius = always_redraw(lambda: Line(C, on_circle(a()), stroke_width=2, color=WHITE).set_stroke(opacity=0.55 * dv()))

        def angle_arc():
            ph = a() % TAU if a() >= 0 else 0.0
            if ph < 1e-3:
                return VMobject()
            return Arc(radius=0.38, start_angle=0, angle=ph, arc_center=C, color=ROSE, stroke_width=3)
        arc = always_redraw(angle_arc)

        self.add(circle, h_axis, v_axis)
        self.play(FadeIn(title), FadeIn(self.capt), Create(circle), run_time=1.5)
        self.add(trail, radius, pen)
        self.beat("hook")
        self.play(th.animate.set_value(-TAU / 2), run_time=3.0, rate_func=linear)
        self.swap("…bóng của nó sẽ vẽ ra đường gì?")
        self.play(th.animate.set_value(0), run_time=3.0, rate_func=linear)

        # ---------- phần 1: sin = chiều cao ----------
        self.beat("sin")
        self.swap("Chiều cao của điểm chính là sin θ", color=SIN_C)
        phi = lambda: min(max(a(), 0.0), TAU)
        sin_trace = always_redraw(lambda: curve(sin_pt, 0, phi()).set_stroke(SIN_C, 3.2))
        sin_pen = glow_dot(sin_pt(0), color=SIN_C, radius=0.04, halo=0.18)
        sin_pen.add_updater(lambda m: m.move_to(sin_pt(a() % TAU if a() >= 0 else 0)))
        sin_bar = always_redraw(lambda: Line([on_circle(a())[0], C[1], 0], on_circle(a()), stroke_width=4, color=SIN_C).set_stroke(opacity=dv()))
        sin_link = always_redraw(lambda: DashedLine(on_circle(a()), sin_pt(a() % TAU), dash_length=0.08,
                                                      stroke_width=1.4, color=SIN_C).set_stroke(opacity=0.6 * dv()))

        def readout():
            v = a()
            ph = v % TAU
            l1 = Text(f"θ = {ph:.2f} rad = {np.degrees(ph):.0f}°", font=FONT, font_size=30, color=ROSE)
            parts = [Text(f"sin θ = {round(np.sin(v), 2) + 0.0:+.2f}", font=FONT, font_size=30, color=SIN_C)]
            if st["cos_num"]:
                parts.append(Text(f"cos θ = {round(np.cos(v), 2) + 0.0:+.2f}", font=FONT, font_size=30, color=COS_C))
            l2 = VGroup(*parts).arrange(RIGHT, buff=0.6)
            return VGroup(l1, l2).arrange(DOWN, buff=0.25).move_to([0, -4.95, 0])
        nums = always_redraw(readout)
        self.play(FadeIn(sin_box), FadeIn(arc), run_time=0.6)
        self.add(sin_trace, sin_bar, sin_link, sin_pen, nums)
        self.play(th.animate.set_value(TAU / 2), run_time=LOOP / 2, rate_func=linear)
        self.swap("Trên trục hoành, chiều cao âm: sin θ < 0", color=SIN_C)
        self.play(th.animate.set_value(TAU), run_time=LOOP / 2, rate_func=linear)

        # ---------- phần 2: cos = hoành độ ----------
        self.beat("cos")
        self.swap("Hoành độ của điểm chính là cos θ", color=COS_C)
        st["cos_num"] = True
        psi = lambda: min(max(a() - TAU, 0.0), TAU)
        cos_trace = always_redraw(lambda: curve(cos_pt, 0, psi()).set_stroke(COS_C, 3.2))
        cos_pen = glow_dot(cos_pt(0), color=COS_C, radius=0.04, halo=0.18)
        cos_pen.add_updater(lambda m: m.move_to(cos_pt(a() % TAU)))
        cos_bar = always_redraw(lambda: Line(C, [on_circle(a())[0], C[1], 0], stroke_width=4, color=COS_C).set_stroke(opacity=dv()))
        cos_link = always_redraw(lambda: DashedLine(on_circle(a()), cos_pt(a() % TAU), dash_length=0.08,
                                                      stroke_width=1.4, color=COS_C).set_stroke(opacity=0.6 * dv()))
        self.play(FadeIn(cos_axis), FadeIn(cos_box), run_time=0.6)
        self.add(cos_trace, cos_bar, cos_link, cos_pen)
        self.play(th.animate.set_value(TAU * 1.5), run_time=LOOP / 2, rate_func=linear)
        self.swap("Đồ thị cos vẽ xuống dưới, cùng nhịp với sin", color=COS_C)
        self.play(th.animate.set_value(2 * TAU), run_time=LOOP / 2, rate_func=linear)
        sin_full = curve(sin_pt, 0, TAU).set_stroke(SIN_C, 3.2)
        cos_full = curve(cos_pt, 0, TAU).set_stroke(COS_C, 3.2)
        self.remove(sin_trace, cos_trace)
        self.add(sin_full, cos_full)

        # ---------- phần 3: chu kỳ 2π và các góc đặc biệt ----------
        self.beat("period")
        self.swap("Qua 2π, điểm về chỗ cũ: mọi thứ lặp lại")
        ticks = VGroup()
        cticks = VGroup()
        for j, lab in enumerate(["π/2", "π", "3π/2", "2π"], start=1):
            p = sin_pt(j * np.pi / 2)
            ticks.add(Line([p[0], C[1] - 0.07, 0], [p[0], C[1] + 0.07, 0], color=WHITE, stroke_width=1.6))
            ticks.add(Text(lab, font=FONT, font_size=22, color=DIM).move_to([p[0], C[1] - R - 0.25, 0]))
            q = cos_pt(j * np.pi / 2)
            cticks.add(Line([C[0] - 0.07, q[1], 0], [C[0] + 0.07, q[1], 0], color=WHITE, stroke_width=1.6))
            cticks.add(Text(lab, font=FONT, font_size=22, color=DIM).move_to([C[0] + R + 0.45, q[1], 0]))
        pts = VGroup(*[Text(s, font=FONT, font_size=22, color=WHITE).move_to(on_circle(ang) + d)
                       for s, ang, d in [("(1, 0)", 0, RIGHT * 0.3 + DOWN * 0.25), ("(0, 1)", np.pi / 2, UP * 0.28 + RIGHT * 0.5),
                                         ("(−1, 0)", np.pi, RIGHT * 0.4 + UP * 0.25), ("(0, −1)", 3 * np.pi / 2, LEFT * 0.6 + DOWN * 0.22)]])
        self.play(FadeIn(ticks), FadeIn(cticks), FadeIn(pts), run_time=0.8)
        pulses = [TimedPulse(th, [2 * TAU + j * np.pi / 2], point=on_circle(j * np.pi / 2), color=spectral(j / 4),
                             r_max=0.6, r_core=0.2, dur=0.7, lead=0.3) for j in range(1, 5)]
        self.add(*pulses)
        self.play(th.animate.set_value(3 * TAU), run_time=LOOP, rate_func=linear)
        self.remove(*pulses)

        # ---------- phần 4: Pythagoras ----------
        self.beat("pythagoras")
        self.swap("Cạnh huyền bằng 1, nên cos² + sin² = 1")
        tri = always_redraw(lambda: Polygon(C, [on_circle(a())[0], C[1], 0], on_circle(a()), stroke_width=0,
                                            fill_color=ROSE, fill_opacity=0.18))
        BX0, BX1, BY = 0.0, 3.9, -2.2
        frame = Rectangle(width=BX1 - BX0, height=0.42, stroke_color=WHITE, stroke_width=1.5).move_to([(BX0 + BX1) / 2, BY, 0])
        one = Text("tổng = 1", font=FONT, font_size=24, color=WHITE).next_to(frame, DOWN, buff=0.2)

        def bars():
            c2 = np.cos(a()) ** 2
            xm = BX0 + (BX1 - BX0) * c2
            g = VGroup()
            if c2 > 1e-3:
                g.add(Rectangle(width=xm - BX0, height=0.42, stroke_width=0, fill_color=COS_C, fill_opacity=0.85).move_to([(BX0 + xm) / 2, BY, 0]))
            if c2 < 1 - 1e-3:
                g.add(Rectangle(width=BX1 - xm, height=0.42, stroke_width=0, fill_color=SIN_C, fill_opacity=0.85).move_to([(xm + BX1) / 2, BY, 0]))
            lab = VGroup(Text(f"{np.cos(a()) ** 2:.2f}", font=FONT, font_size=26, color=COS_C),
                         Text("+", font=FONT, font_size=26), Text(f"{np.sin(a()) ** 2:.2f}", font=FONT, font_size=26, color=SIN_C),
                         Text("= 1.00", font=FONT, font_size=26)).arrange(RIGHT, buff=0.15).move_to([(BX0 + BX1) / 2, BY + 0.6, 0])
            hdr = VGroup(Text("cos²θ", font=FONT, font_size=24, color=COS_C), Text("sin²θ", font=FONT, font_size=24, color=SIN_C)).arrange(RIGHT, buff=1.4)
            hdr.move_to([(BX0 + BX1) / 2, BY + 1.15, 0])
            return VGroup(g, lab, hdr)
        bar = always_redraw(bars)
        self.add(tri)
        self.play(FadeIn(frame), FadeIn(one), FadeIn(bar), run_time=0.6)
        self.play(th.animate.set_value(3.5 * TAU), run_time=LOOP / 2, rate_func=linear)
        self.swap("Thanh màu đổi tỉ lệ, nhưng tổng chiều dài không đổi")
        self.play(th.animate.set_value(4 * TAU), run_time=LOOP / 2, rate_func=linear)
        self.play(FadeOut(VGroup(frame, one)), FadeOut(bar), FadeOut(tri), run_time=0.6)
        self.remove(bar, tri)

        # ---------- phần 5: cos là sin dời đi ----------
        self.beat("shift")
        self.swap("Xoay đồ thị cos về cùng trục với sin…", color=COS_C)
        piv = np.array([C[0], Y0, 0])
        part = curve(cos_pt, 0, 1.5 * np.pi).set_stroke(COS_C, 3.6)
        self.add(part)
        self.play(Rotate(part, PI / 2, about_point=piv), run_time=2.5)
        self.play(part.animate.shift([X0 - C[0], C[1] - Y0, 0]), run_time=2.5)
        self.wait(1.5)
        self.swap("…rồi dời sang phải π/2: trùng khít với sin!", color=SIN_C)
        self.play(part.animate.shift(RIGHT * K * np.pi / 2), run_time=3.0)
        self.play(flash(sin_pt(np.pi), color=SIN_C, r_max=1.0), run_time=0.9)
        self.wait(2.0)
        self.play(FadeOut(part), run_time=0.6)

        # ---------- phần 6: chạy nhanh gấp đôi ----------
        self.beat("double")
        self.swap("Chạy nhanh gấp đôi: sin 2θ lặp lại sau π", color=ROSE)
        tw = ValueTracker(0.0)
        b = lambda: tw.get_value()
        pen2 = glow_dot(on_circle(0), color=ROSE, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(on_circle(2 * b())))
        trail2 = comet_trail(lambda s: on_circle(2 * s), tw, color=ROSE, length=0.6, n=16, width=(4.5, 0.3))
        tr2 = always_redraw(lambda: curve(lambda p: sin_pt(p, lambda q: np.sin(2 * q)), 0, b(), n=480).set_stroke(ROSE, 3.0))
        dot2 = glow_dot(sin_pt(0), color=ROSE, radius=0.04, halo=0.18).add_updater(lambda m: m.move_to(sin_pt(b(), lambda q: np.sin(2 * q))))
        self.play(VGroup(sin_full, cos_full).animate.set_stroke(opacity=0.3), dim.animate.set_value(0.25),
                  VGroup(cos_pen, sin_pen, pen).animate.set_opacity(0.3), trail.animate.set_stroke(opacity=0), run_time=0.8)
        self.add(trail2, tr2, pen2, dot2)
        self.play(tw.animate.set_value(TAU), run_time=LOOP, rate_func=linear)
        self.wait(1.0)

        # ---------- tan θ: đoạn trên tiếp tuyến ----------
        self.beat("tan")
        TAN_C = spectral(0.85)
        for m in (pen2, dot2):
            m.clear_updaters()
        tr2.clear_updaters()
        self.play(FadeOut(VGroup(trail2, pen2, dot2, tr2)), VGroup(sin_full, cos_full).animate.set_stroke(opacity=1.0), dim.animate.set_value(1.0), run_time=0.8)
        self.swap("tan θ = sin θ / cos θ: kéo dài bán kính tới\nđường tiếp tuyến x = 1, độ cao chỗ cắt là tan θ", color=TAN_C)
        base = 4 * TAU
        th.set_value(base)
        tv = lambda: float(np.clip(np.tan(a()), -1.5, 1.5))
        tline = DashedLine([C[0] + R, C[1] - 1.55 * R, 0], [C[0] + R, C[1] + 1.55 * R, 0], dash_length=0.08, stroke_width=1.4, color=TAN_C).set_opacity(0.6)
        tseg = always_redraw(lambda: Line([C[0] + R, C[1], 0], [C[0] + R, C[1] + R * tv(), 0], color=TAN_C, stroke_width=5))
        tray = always_redraw(lambda: Line(C, C + R * np.array([1, tv(), 0]), color=TAN_C, stroke_width=1.6).set_opacity(0.6))
        bright = always_redraw(lambda: glow_dot(on_circle(a()), color=WHITE, radius=0.05, halo=0.2))
        tro = always_redraw(lambda: Text(f"tan θ = {np.tan(a()):.2f}", font=FONT, font_size=28, color=TAN_C).move_to([2.0, -1.5, 0]))
        self.play(Create(tline), run_time=0.6)
        self.add(tray, tseg, bright, tro)
        self.play(th.animate.set_value(base + np.arctan(1.5)), run_time=4.0, rate_func=linear)
        self.play(th.animate.set_value(base + np.pi / 4), run_time=2.0)
        self.play(flash([C[0] + R, C[1] + R, 0], color=TAN_C, r_max=0.6), run_time=0.7)
        self.swap("45°: tan = 1. Gần 90° thì cos → 0,\ntan θ lớn vô hạn (tiếp tuyến không cắt nữa)", color=TAN_C)
        self.wait(3.5)
        for m in (tseg, tray, tro):
            m.clear_updaters()
        self.play(FadeOut(VGroup(tline, tseg, tray, tro)), run_time=0.6)

        # ---------- góc đặc biệt ----------
        self.beat("special")
        self.swap("Góc đặc biệt 30°, 45°, 60°:\ntoạ độ điểm cho ngay cos và sin", color=GOLD)
        rows = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in [
            ("30° = π/6:  (√3/2, 1/2)", spectral(0.3)), ("45° = π/4:  (√2/2, √2/2)", spectral(0.55)), ("60° = π/3:  (1/2, √3/2)", spectral(0.8))]])
        rows.arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([1.9, -2.3, 0])
        marks = VGroup()
        for ang, r_ in zip((np.pi / 6, np.pi / 4, np.pi / 3), rows):
            self.play(th.animate.set_value(base + ang), run_time=1.5)
            mk = Dot(on_circle(ang), radius=0.06, color=r_.get_color())
            marks.add(mk)
            self.play(flash(on_circle(ang), color=r_.get_color(), r_max=0.5), FadeIn(mk), FadeIn(r_), run_time=0.7)
            self.wait(1.0)
        self.swap("Từ tam giác đều và hình vuông: sin 30° = 1/2,\nsin 45° = √2/2 ≈ 0.71, sin 60° = √3/2 ≈ 0.87", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(VGroup(rows, marks)), run_time=0.6)

        # ---------- biên độ và pha ----------
        self.beat("amplitude")
        self.swap("Kéo giãn sóng: y = A sin θ. A = 1.5 cao hơn,\nA = 0.5 thấp hơn, chu kỳ vẫn là 2π", color=SIN_C)
        amp15 = curve(lambda p: sin_pt(p, lambda q: 1.5 * np.sin(q)), 0, TAU).set_stroke(spectral(0.75), 3.0)
        amp05 = curve(lambda p: sin_pt(p, lambda q: 0.5 * np.sin(q)), 0, TAU).set_stroke(spectral(0.45), 3.0)
        self.play(Create(amp15), run_time=2.0)
        self.play(Create(amp05), run_time=2.0)
        self.wait(2.0)
        self.swap("Còn sin(θ − π/4): cả sóng dời sang phải π/4.\nĐó là đổi pha", color=ROSE)
        ph_ = curve(lambda p: sin_pt(p, lambda q: np.sin(q - np.pi / 4)), 0, TAU).set_stroke(ROSE, 3.0)
        self.play(FadeOut(VGroup(amp15, amp05)), Create(ph_), run_time=2.0)
        self.wait(3.5)
        self.play(FadeOut(ph_), run_time=0.6)

        # ---------- góc âm: đối xứng ----------
        self.beat("symmetry")
        self.swap("Góc âm −θ: điểm đối xứng qua trục hoành.\nsin(−θ) = −sin θ,  cos(−θ) = cos θ", color=COS_C)
        mir = always_redraw(lambda: glow_dot(on_circle(-a()), color=ROSE, radius=0.05, halo=0.2))
        mline = always_redraw(lambda: DashedLine(on_circle(a()), on_circle(-a()), dash_length=0.07, stroke_width=1.6, color=ROSE).set_opacity(0.7))
        mlab = Text("−θ", font=FONT, font_size=24, color=ROSE)
        mlab.add_updater(lambda m: m.move_to(on_circle(-a()) + 0.35 * np.array([np.cos(-a()), np.sin(-a()), 0])))
        self.add(mline, mir, mlab)
        self.play(th.animate.set_value(base + 0.3), run_time=1.5)
        self.play(th.animate.set_value(base + 2.6), run_time=5.0, rate_func=linear)
        self.wait(2.5)
        for m in (mir, mline, bright):
            m.clear_updaters()
        mlab.clear_updaters()
        self.play(FadeOut(VGroup(mir, mline, mlab, bright)), run_time=0.6)

        # ---------- phần 7: tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        self.play(FadeOut(VGroup(nums, cos_full, cos_axis, cos_box, cticks, cos_pen)), dim.animate.set_value(0.0), run_time=0.8)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("điểm trên đường tròn = (cos θ, sin θ)", WHITE),
            ("cos²θ + sin²θ = 1", WHITE),
            ("sin(θ + 2π) = sin θ,  cos(θ + 2π) = cos θ", WHITE),
            ("cos θ = sin(θ + π/2)", COS_C),
            ("sin 2θ có chu kỳ π;  tan θ = sin θ / cos θ", ROSE),
            ("sin(−θ) = −sin θ,  cos(−θ) = cos θ", COS_C)]]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -1.9, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=4.0)
        self.wait(5.0)
        self.beat("puzzle")
        self.swap("Đố bạn: θ nào trong [0, 2π) cho sin θ = cos θ?", color=GOLD)
        self.play(sin_full.animate.set_stroke(opacity=1.0), run_time=0.8)
        self.play(FadeIn(cos_full.copy().set_stroke(opacity=1.0).rotate(PI / 2, about_point=np.array([C[0], Y0, 0])).shift([X0 - C[0], C[1] - Y0, 0])), run_time=1.2)
        self.wait(6.0)
        self.beat("end")
