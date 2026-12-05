"""Reel polar-grid-warp (chương 9, bài 09_04): lưới Descartes cuộn thành lưới cực, ô diện tích r·dr·dθ,
hoa hồng r = cos kθ vẽ bằng bút phát sáng, rồi lưới cầu (giả 3D bằng elip).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching polar_grid_warp.py PolarGridWarp
Hình chữ nhật (θ, r) ∈ [0, 2π] × [0, R] được uốn liên tục thành hình tròn: đường r = hằng thành đường tròn,
đường θ = hằng thành tia. Lời dẫn và mốc giây: vo_scripts_polar_grid_warp.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

CX, CY, RS = 0.0, 0.9, 3.3        # tâm và bán kính hình tròn (r ∈ [0, 1])
RX0, RW, RY0, RH = -3.6, 7.2, -1.9, 5.6   # hình chữ nhật (θ, r)
NR, NT = 6, 16
ROSE_C = spectral(0.9)


def petals(k):
    return k if k % 2 else 2 * k


assert [petals(k) for k in (2, 3, 4, 5, 6)] == [4, 3, 8, 5, 12]
# ô cực: diện tích đúng = (r2² − r1²)/2 · dθ ≈ r · dr · dθ
for r1 in (0.1, 0.5, 0.9):
    dr, dt = 1 / NR, 2 * np.pi / NT
    exact = ((r1 + dr) ** 2 - r1 ** 2) / 2 * dt
    assert abs(exact - (r1 + dr / 2) * dr * dt) < 1e-12
# diện tích một cánh hoa r = cos 3θ: π/12
th = np.linspace(-np.pi / 6, np.pi / 6, 200001)
assert abs(np.trapezoid(np.cos(3 * th) ** 2 / 2, th) - np.pi / 12) < 1e-9
_t2 = np.linspace(0, 2 * np.pi, 200001)
assert abs(np.trapezoid((1 + np.cos(_t2)) ** 2 / 2, _t2) - 3 * np.pi / 2) < 1e-9      # cardioid: 3π/2
assert abs(sum(2 * np.pi * (i + 0.5) / 6 * (1 / 6) for i in range(6)) - np.pi) < 1e-12  # 6 vành, R = 1: tổng đúng π
_tc = np.linspace(-np.pi / 2, np.pi / 2, 101)
_rc = 2 * np.cos(_tc)
assert np.allclose((_rc * np.cos(_tc)) ** 2 + (_rc * np.sin(_tc)) ** 2, 2 * _rc * np.cos(_tc))  # r = 2cos θ ⇔ x² + y² = 2x
_gx = np.linspace(-8, 8, 20001)
assert abs(np.trapezoid(np.exp(-_gx ** 2), _gx) - np.sqrt(np.pi)) < 1e-9 and abs(np.sqrt(np.pi) - 1.7725) < 1e-4
_gr = np.linspace(0, 8, 20001)
assert abs(2 * np.pi * np.trapezoid(np.exp(-_gr ** 2) * _gr, _gr) - np.pi) < 1e-6           # ∫∫ e^(−r²) r dr dθ = π


def warp(t, r, s):
    """t ∈ [0, 1] (θ/2π), r ∈ [0, 1]; s = 0 hình chữ nhật, s = 1 hình tròn."""
    a = np.array([RX0 + t * RW, RY0 + r * RH, 0.0])
    th = 2 * np.pi * t
    b = np.array([CX + RS * r * np.cos(th), CY + RS * r * np.sin(th), 0.0])
    return (1 - s) * a + s * b


class PolarGridWarp(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Lưới cực: cuộn tờ giấy kẻ ô", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một tờ giấy kẻ ô: chiều ngang là góc θ,\nchiều dọc là bán kính r", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        s = ValueTracker(0.0)
        hl = {"cells": []}          # [(i_r, i_t, màu)]

        def grid():
            sv = s.get_value()
            gr = VGroup()
            for i in range(NR + 1):
                r = i / NR
                pts = [warp(t, r, sv) for t in np.linspace(0, 1, 97)]
                gr.add(VMobject().set_points_as_corners(pts).set_stroke(spectral(0.15 + 0.5 * r), 2.0, opacity=0.85))
            for j in range(NT + 1):
                t = j / NT
                pts = [warp(t, r, sv) for r in np.linspace(0, 1, 25)]
                gr.add(VMobject().set_points_as_corners(pts).set_stroke(spectral(0.55 + 0.4 * t), 1.5, opacity=0.7))
            for ir, it, c in hl["cells"]:
                r0, r1 = ir / NR, (ir + 1) / NR
                t0, t1 = it / NT, (it + 1) / NT
                pts = ([warp(t, r0, sv) for t in np.linspace(t0, t1, 12)] +
                       [warp(t, r1, sv) for t in np.linspace(t1, t0, 12)])
                gr.add(Polygon(*pts, stroke_color=c, stroke_width=2.5, fill_color=c, fill_opacity=0.55))
            return gr

        g = always_redraw(grid)
        draw = ValueTracker(0.0)
        self.play(draw.animate.set_value(1.0), FadeIn(g), run_time=2.5)
        labs = VGroup(Text("θ: 0 → 2π", font=FONT, font_size=24, color=spectral(0.75)).move_to([0, RY0 - 0.45, 0]),
                      Text("r", font=FONT, font_size=26, color=spectral(0.4)).move_to([RX0 - 0.3, RY0 + RH / 2, 0]))
        self.play(FadeIn(labs), run_time=0.6)
        self.wait(2.5)

        # ---------- cuộn ----------
        self.beat("warp")
        self.swap("Cuộn mép dưới (r = 0) lại thành một điểm,\nnối hai mép trái phải với nhau…", color=spectral(0.55))
        self.play(FadeOut(labs), run_time=0.4)
        self.play(s.animate.set_value(1.0), run_time=5.0)
        self.swap("…được lưới cực: r = hằng là đường tròn,\nθ = hằng là tia từ tâm", color=spectral(0.55))
        self.wait(2.0)
        self.play(s.animate.set_value(0.0), run_time=2.5)
        self.play(s.animate.set_value(1.0), run_time=2.5)

        # điểm chạy
        pr, pt = ValueTracker(0.75), ValueTracker(0.08)
        dot = glow_dot(color=GOLD, radius=0.055, halo=0.24).add_updater(lambda m: m.move_to(warp(pt.get_value(), pr.get_value(), 1.0)))

        def readout():
            r, t = pr.get_value(), 2 * np.pi * pt.get_value()
            return VGroup(
                Text(f"r = {r:.2f}    θ = {np.degrees(t):.0f}°", font=FONT, font_size=28, color=GOLD),
                Text(f"x = r cos θ = {r * np.cos(t):+.2f}    y = r sin θ = {r * np.sin(t):+.2f}", font=FONT, font_size=24, color=WHITE),
            ).arrange(DOWN, buff=0.22).move_to([0, -3.85, 0])

        rd = always_redraw(readout)
        self.swap("Một điểm: đi bao xa (r), theo hướng nào (θ)", color=GOLD)
        self.add(dot, rd)
        self.play(pt.animate.set_value(0.38), run_time=3.0)
        self.play(pr.animate.set_value(0.35), run_time=2.0)
        self.play(pt.animate.set_value(0.83), pr.animate.set_value(0.9), run_time=3.0)
        self.wait(1.5)

        # ---------- ô diện tích ----------
        self.beat("cells")
        rd.clear_updaters()
        dot.clear_updaters()
        self.play(FadeOut(rd), FadeOut(dot), run_time=0.5)
        self.swap("Trên tờ giấy, các ô bằng nhau. Sau khi cuộn,\nô gần tâm bé tí, ô ngoài rìa to ra", color=spectral(0.25))
        hl["cells"] = [(0, 2, spectral(0.1)), (2, 2, spectral(0.45)), (5, 2, spectral(0.85))]
        self.wait(1.0)
        self.play(s.animate.set_value(0.0), run_time=3.0)
        self.wait(1.5)
        self.play(s.animate.set_value(1.0), run_time=3.0)
        areas = VGroup(*[Text(f"ô ở r ≈ {(ir + 0.5) / NR:.2f}: diện tích × {(ir + 0.5) / NR:.2f}", font=FONT, font_size=24, color=c)
                         for ir, it, c in hl["cells"]]).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([0, -3.9, 0])
        self.play(LaggedStart(*[FadeIn(a) for a in areas], lag_ratio=0.4), run_time=1.6)
        self.swap("Ô cực có diện tích ≈ r · dr · dθ:\ncàng xa tâm, ô càng phình theo r", color=GOLD)
        self.wait(4.5)

        # ---------- hoa hồng ----------
        self.beat("rose")
        self.play(FadeOut(areas), run_time=0.5)
        hl["cells"] = []
        g.update()
        g.clear_updaters()
        g.set_stroke(opacity=0.25)
        rose_lab = Text("", font=FONT, font_size=26)
        for k in (2, 3, 4, 5):
            self.swap(f"Bút vẽ r = cos {k}θ khi θ chạy một vòng:\n{petals(k)} cánh hoa", color=ROSE_C if k % 2 else spectral(0.2))
            u = ValueTracker(0.0)
            c = spectral_n((2, 3, 4, 5).index(k), 4)

            def P(t, k=k):
                th = 2 * np.pi * t
                r = np.cos(k * th)
                return np.array([CX + RS * r * np.cos(th), CY + RS * r * np.sin(th), 0.0])

            path = always_redraw(lambda k=k, u=u, c=c, P=P: VMobject().set_points_as_corners(
                [P(t) for t in np.linspace(0, max(u.get_value(), 1e-4), 400)]).set_stroke(c, 3.6))
            pen = glow_dot(color=c, radius=0.05, halo=0.22).add_updater(lambda m, u=u, P=P: m.move_to(P(u.get_value())))
            tr = comet_trail(P, u, color=c, length=0.06)
            self.add(path, tr, pen)
            self.play(u.animate.set_value(1.0), run_time=5.0, rate_func=linear)
            path.clear_updaters()
            pen.clear_updaters()
            self.remove(tr)
            self.play(flash(P(0.0), color=c, r_max=0.5), run_time=0.6)
            self.wait(1.5)
            self.play(FadeOut(path), FadeOut(pen), run_time=0.5)
        self.swap("k lẻ: k cánh (bút đi qua mỗi cánh hai lần).\nk chẵn: 2k cánh", color=ROSE_C)
        self.wait(3.0)

        # ---------- lưới cầu ----------
        self.beat("sphere")
        self.play(FadeOut(g), run_time=0.6)
        self.swap("Lên 3D: thêm góc φ đo từ trục đứng.\nĐó là toạ độ cầu (ρ, θ, φ)", color=spectral(0.6))
        rot = ValueTracker(0.0)
        tilt = 0.32

        def sphere():
            gr = VGroup(Circle(radius=RS, color=spectral(0.6), stroke_width=2.4).move_to([CX, CY, 0]))
            for phi in np.linspace(np.pi / 8, 7 * np.pi / 8, 7):          # vĩ tuyến
                rr = RS * np.sin(phi)
                y = CY + RS * np.cos(phi)
                gr.add(Ellipse(width=2 * rr, height=2 * rr * tilt + 1e-3, stroke_width=1.6,
                               color=spectral(0.2 + 0.6 * phi / np.pi)).move_to([CX, y, 0]).set_stroke(opacity=0.8))
            for j in range(8):                                             # kinh tuyến
                a = rot.get_value() + j * np.pi / 8
                gr.add(Ellipse(width=2 * RS * abs(np.cos(a)) + 1e-3, height=2 * RS, stroke_width=1.4,
                               color=spectral(0.55 + 0.05 * j)).move_to([CX, CY, 0]).set_stroke(opacity=0.6))
            return gr

        sp = always_redraw(sphere)
        self.add(sp)
        self.play(rot.animate.set_value(np.pi / 2), run_time=6.0, rate_func=linear)
        self.swap("Kinh tuyến: θ = hằng. Vĩ tuyến: φ = hằng.\nThể tích ô ≈ ρ² sin φ · dρ dθ dφ", color=spectral(0.6))
        self.play(rot.animate.set_value(np.pi), run_time=6.0, rate_func=linear)
        sp.clear_updaters()
        self.wait(2.0)

        # ---------- diện tích hình tròn: bóc vành ----------
        self.beat("disk")
        self.play(FadeOut(sp), run_time=0.6)
        self.swap("Diện tích hình tròn bằng dA = r dr dθ: bóc từng vành\nmỏng, vành bán kính r dài 2πr, dày dr", color=spectral(0.35))
        CC2, RR2, NN = np.array([0.0, 2.3, 0.0]), 1.1, 6
        anns = VGroup()
        for i in range(NN):
            col_i = spectral(0.1 + 0.8 * i / NN)
            if i == 0:
                anns.add(Circle(radius=RR2 / NN, stroke_width=0, fill_color=col_i, fill_opacity=0.8).move_to(CC2))
            else:
                anns.add(Annulus(inner_radius=RR2 * i / NN, outer_radius=RR2 * (i + 1) / NN, stroke_width=0,
                                 fill_color=col_i, fill_opacity=0.8).move_to(CC2))
        self.play(LaggedStart(*[FadeIn(a, scale=0.8) for a in anns], lag_ratio=0.2), run_time=2.0)
        self.wait(1.0)
        base_y, dr_ = -2.6, RR2 / NN
        strips = VGroup(*[Rectangle(width=2 * PI * RR2 * (i + 0.5) / NN, height=dr_, stroke_width=0,
                                    fill_color=spectral(0.1 + 0.8 * i / NN), fill_opacity=0.8)
                          .move_to([0, base_y + (NN - 1 - i + 0.5) * dr_, 0]) for i in range(NN)])
        self.play(*[ReplacementTransform(anns[i].copy(), strips[i]) for i in range(NN)], run_time=3.5)
        tri = DashedVMobject(Polygon([-PI * RR2, base_y, 0], [PI * RR2, base_y, 0], [0, base_y + RR2, 0], stroke_color=GOLD, stroke_width=2.5),
                             num_dashes=50)
        self.play(Create(tri), run_time=1.0)
        dl = VGroup(Text("vành duỗi thẳng xếp thành tam giác: đáy 2πR, cao R", font=FONT, font_size=24, color=WHITE),
                    Text("diện tích = ½ · 2πR · R = ∫₀^R 2πr dr = πR²", font=FONT, font_size=27, color=GOLD)).arrange(DOWN, buff=0.2)
        fitw(dl, 8.0).move_to([0, -3.9, 0])
        self.play(FadeIn(dl), run_time=0.8)
        self.wait(5.0)
        self.play(FadeOut(VGroup(anns, strips, tri, dl)), run_time=0.6)

        # ---------- cardioid ----------
        self.beat("cardioid")
        CARD_C = spectral(0.95)
        self.swap("Đường tim r = 1 + cos θ. Diện tích miền cực:\n½ ∫ r² dθ (mỗi lát quạt mỏng là ½ r² dθ)", color=CARD_C)
        CS, CO = 1.6, np.array([-1.3, 1.2, 0.0])

        def PC(t):
            th_ = 2 * PI * t
            r = 1 + np.cos(th_)
            return CO + CS * r * np.array([np.cos(th_), np.sin(th_), 0])
        u2 = ValueTracker(0.0)
        cpath = always_redraw(lambda: VMobject().set_points_as_corners([PC(v) for v in np.linspace(0, max(u2.get_value(), 1e-4), 300)])
                              .set_stroke(CARD_C, 3.6))
        cpen = glow_dot(color=CARD_C, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(PC(u2.get_value())))
        wedge = always_redraw(lambda: Polygon(CO, PC(u2.get_value()), PC(min(u2.get_value() + 0.012, 1)), stroke_width=0,
                                              fill_color=GOLD, fill_opacity=0.6))
        self.add(cpath, wedge, cpen)
        self.play(u2.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        cpath.clear_updaters()
        cpen.clear_updaters()
        self.remove(wedge, cpen)
        cfill = Polygon(*[PC(v) for v in np.linspace(0, 1, 200)], stroke_width=0, fill_color=CARD_C, fill_opacity=0.3)
        cl = Text("½ ∫₀^2π (1 + cos θ)² dθ = 3π/2 ≈ 4.712", font=FONT, font_size=27, color=GOLD)
        fitw(cl, 8.0).move_to([0, -2.6, 0])
        self.play(FadeIn(cfill), FadeIn(cl), run_time=0.8)
        self.wait(4.5)
        self.play(FadeOut(VGroup(cpath, cfill, cl)), run_time=0.6)

        # ---------- hai đường xoắn ốc ----------
        self.beat("spirals")
        A_C, L_C = spectral(0.3), spectral(0.7)
        self.swap("Xoắn ốc Archimedes r = aθ:\ncác vòng cách đều nhau, như rãnh đĩa than", color=A_C)

        def spiral_mob(fr, col_s):
            pts = [np.array([CX + RS * fr(v) * np.cos(v), CY + RS * fr(v) * np.sin(v), 0]) for v in np.linspace(0, 4 * PI, 500)]
            return VMobject().set_points_smoothly(pts).set_stroke(col_s, 3.4)
        arch = spiral_mob(lambda v: v / (4 * PI), A_C)
        self.play(Create(arch), run_time=3.5, rate_func=linear)
        self.wait(2.0)
        self.swap("Xoắn ốc lô-ga-rít r = e^(0.24θ): mỗi vòng to gấp\ne^(0.24·2π) ≈ 4.5 lần, như vỏ ốc anh vũ", color=L_C)
        logs = spiral_mob(lambda v: 0.05 * np.exp(0.24 * v), L_C)
        self.play(arch.animate.set_stroke(opacity=0.3), Create(logs), run_time=3.5, rate_func=linear)
        self.wait(3.5)
        self.play(FadeOut(VGroup(arch, logs)), run_time=0.6)

        # ---------- đổi phương trình sang toạ độ cực ----------
        self.beat("convert")
        V_C = spectral(0.5)
        self.swap("Đổi phương trình: x² + y² = 2x thành r² = 2r cos θ,\ntức r = 2 cos θ: đường tròn đi qua gốc", color=V_C)
        KS = 1.5

        def PK(v):
            r = 2 * np.cos(v)
            return np.array([CX - 1.5 + KS * r * np.cos(v), CY + KS * r * np.sin(v), 0])
        orig = Dot([CX - 1.5, CY, 0], radius=0.06, color=WHITE)
        u3 = ValueTracker(-PI / 2)
        kpath = always_redraw(lambda: VMobject().set_points_as_corners([PK(v) for v in np.linspace(-PI / 2, max(u3.get_value(), -PI / 2 + 1e-3), 200)])
                              .set_stroke(V_C, 3.6))
        kray = always_redraw(lambda: Line([CX - 1.5, CY, 0], PK(u3.get_value()), color=DIM, stroke_width=1.6))
        self.add(orig, kpath, kray)
        self.play(u3.animate.set_value(PI / 2), run_time=4.0, rate_func=linear)
        kpath.clear_updaters()
        kray.clear_updaters()
        self.wait(1.5)
        self.swap("Đường thẳng y = 1 thì thành r = 1 / sin θ.\nMỗi kiểu toạ độ hợp với một kiểu hình", color=V_C)
        hline = Line([CX - 3.6, CY + KS, 0], [CX + 3.6, CY + KS, 0], color=spectral(0.85), stroke_width=3)
        self.play(Create(hline), FadeOut(kray), run_time=1.5)
        self.wait(3.5)
        self.play(FadeOut(VGroup(orig, kpath, hline)), run_time=0.6)

        # ---------- tích phân Gauss: ∫ e^(−x²) dx = √π ----------
        self.beat("gauss")
        G_C = spectral(0.15)
        self.swap("Mẹo nổi tiếng nhất của toạ độ cực: ∫ e^(−x²) dx\ntrên cả trục số không có nguyên hàm sơ cấp", color=G_C)
        rings = VGroup(*[Annulus(inner_radius=RS * 0.9 * k / 14, outer_radius=RS * 0.9 * (k + 1) / 14, stroke_width=0,
                                 fill_color=G_C, fill_opacity=0.85 * np.exp(-(2.2 * (k + 0.5) / 14) ** 2)).move_to([CX, CY, 0]) for k in range(14)])
        bell = VMobject().set_points_smoothly([np.array([CX + 3.6 * v / 2.2, -2.2 + 1.3 * np.exp(-v * v), 0]) for v in np.linspace(-2.2, 2.2, 120)]).set_stroke(G_C, 3)
        bax = Line([CX - 3.7, -2.2, 0], [CX + 3.7, -2.2, 0], color=DIM, stroke_width=1.3)
        self.play(FadeIn(bax), Create(bell), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(r_, scale=0.9) for r_ in rings], lag_ratio=0.08), run_time=2.0)
        gl = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in [
            ("I² = ∫∫ e^(−x² − y²) dx dy  (cả mặt phẳng)", WHITE),
            ("= ∫₀^2π ∫₀^∞ e^(−r²) · r dr dθ", spectral(0.25)),
            ("= 2π · ½ = π   ⇒   I = √π ≈ 1.7725", GOLD)]]).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
        fitw(gl, 8.0).move_to([0, -3.7, 0])
        for l in gl:
            self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.6)
            self.wait(1.4)
        self.swap("Thừa số r trong dA = r dr dθ chính là chìa khoá:\nr e^(−r²) có nguyên hàm −½ e^(−r²)", color=G_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(rings, bell, bax, gl)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("x = r cos θ,   y = r sin θ,   r² = x² + y²", WHITE),
            ("dA = r dr dθ  (ô phình theo r)", spectral(0.25)),
            ("r = cos kθ: k cánh nếu k lẻ, 2k cánh nếu k chẵn", ROSE_C),
            ("diện tích miền cực: ½ ∫ r² dθ;  đường tim: 3π/2", spectral(0.95)),
            ("cầu: dV = ρ² sin φ dρ dθ dφ", spectral(0.6)),
            ("∫ e^(−x²) dx = √π  nhờ toạ độ cực", spectral(0.15))]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(11.0)
        self.beat("puzzle")
        self.swap("Đố bạn: một cánh của r = cos 3θ\ncó diện tích bao nhiêu?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
