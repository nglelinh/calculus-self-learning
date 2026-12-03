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

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.play(FadeOut(sp), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("x = r cos θ,   y = r sin θ,   r² = x² + y²", WHITE),
            ("dA = r dr dθ  (ô phình theo r)", spectral(0.25)),
            ("r = cos kθ: k cánh nếu k lẻ, 2k cánh nếu k chẵn", ROSE_C),
            ("cầu: dV = ρ² sin φ dρ dθ dφ", spectral(0.6))]]).arrange(DOWN, buff=0.42, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(11.0)
        self.beat("puzzle")
        self.swap("Đố bạn: một cánh của r = cos 3θ\ncó diện tích bao nhiêu?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
