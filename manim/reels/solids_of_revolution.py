"""Reel solids-of-revolution (chương 6, bài 06_01): quay miền dưới y = √x (0 ≤ x ≤ 4) quanh trục hoành.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching solids_of_revolution.py SolidsOfRevolution
Đĩa: Σ π xᵢ Δx = 8π(1 − 1/n) → 8π; vỏ trụ: Σ 2π yⱼ (4 − yⱼ²) Δy → 8π. 3D giả lập bằng elip
(góc nhìn = tham số TILT, đổi được để "xoay camera"). Lời dẫn: vo_scripts_solids_of_revolution.py.
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, spectral_n, flash
from reel_bg import add_bg, TITLE_FONT

X0S, SXS, HCY, RS = -3.6, 1.5, 2.2, 0.85
EXACT = 8 * np.pi
CURVE_C = spectral(0.05)
DISK_C = spectral(0.2)
SHELL_C = spectral(0.85)
GX0, GW, GMAX = -3.5, 7.0, 30.0


def g(x):
    return np.sqrt(np.maximum(x, 0))


def disk_sum(n):
    xs = np.linspace(0, 4, n + 1)[:-1]
    return float(np.sum(np.pi * xs) * 4 / n)


def shell_sum(n):
    ys = (np.arange(n) + 0.5) * 2 / n
    return float(np.sum(2 * np.pi * ys * (4 - ys ** 2)) * 2 / n)


# kiểm tra số liệu
for n in (4, 8, 16, 64, 256):
    assert abs(disk_sum(n) - EXACT * (1 - 1 / n)) < 1e-9
assert abs(shell_sum(4) - 8.25 * np.pi) < 1e-9 and abs(shell_sum(256) - EXACT) < 1e-3
assert abs(2 * np.pi * 2 / 5 * 4 ** 2.5 - 128 * np.pi / 5) < 1e-9          # câu đố: quanh trục tung


def mid_disks(fr, a, b, n):
    xm = a + (np.arange(n) + 0.5) * (b - a) / n
    return float(np.sum(np.pi * fr(xm) ** 2) * (b - a) / n)


def sph(x):
    return np.sqrt(np.maximum(4 - (x - 2) ** 2, 0))


def cone(x):
    return x / 2


assert abs(mid_disks(sph, 0, 4, 4096) - 32 * np.pi / 3) < 1e-4 and abs(32 * np.pi / 3 - 33.51) < 1e-2
assert abs(mid_disks(cone, 0, 4, 4096) - 16 * np.pi / 3) < 1e-4 and abs(16 * np.pi / 3 - np.pi * 4 * 4 / 3) < 1e-12
assert abs(EXACT - 16 * np.pi / 3 - 8 * np.pi / 3) < 1e-12 and np.all(cone(np.linspace(0, 4, 50)) <= g(np.linspace(0, 4, 50)) + 1e-12)
AREA_R = 16 / 3
YBAR = 0.5 * 8 / AREA_R                     # ȳ = (1/A) ∫ ½ f² dx = 0.75
XBAR = (2 / 5 * 4 ** 2.5) / AREA_R          # x̄ = 2.4
assert abs(YBAR - 0.75) < 1e-12 and abs(XBAR - 2.4) < 1e-12 and abs(2 * np.pi * YBAR * AREA_R - EXACT) < 1e-12   # Pappus
TOR_R, TOR_A, TOR_X = 1.2, 0.5, 2.0                 # xuyến: tâm vòng cách trục 1.2, bán kính ống 0.5
_tx = np.linspace(-TOR_A, TOR_A, 200001)
assert abs(np.trapezoid(4 * np.pi * TOR_R * np.sqrt(TOR_A ** 2 - _tx ** 2), _tx) - 0.6 * np.pi ** 2) < 1e-6   # vòng đệm
assert abs(np.pi * TOR_A ** 2 * 2 * np.pi * TOR_R - 0.6 * np.pi ** 2) < 1e-12 and abs(0.6 * np.pi ** 2 - 5.922) < 1e-3   # Pappus


def sx(x):
    return X0S + SXS * x


def proj(x, r, phi, tilt):
    return np.array([sx(x) + r * RS * np.sin(phi) * tilt, HCY + r * RS * np.cos(phi), 0.0])


class SolidsOfRevolution(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Vật thể tròn xoay: đĩa và vỏ trụ", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.capt = para("Miền dưới y = √x, từ 0 tới 4…", size=27, y=5.45, w=8.2)
        tilt = ValueTracker(0.32)
        T = lambda: tilt.get_value()

        axis = DashedLine([sx(-0.3), HCY, 0], [sx(4.35), HCY, 0], dash_length=0.08, stroke_width=1.2, color=DIM).set_opacity(0.6)
        xt = VGroup(*[Text(str(k), font=FONT, font_size=20, color=DIM).move_to([sx(k), HCY - 0.25, 0]) for k in (0, 2, 4)])
        drawn = ValueTracker(0.0)
        prof = always_redraw(lambda: VMobject().set_points_smoothly([[sx(x), HCY + RS * g(x), 0] for x in np.linspace(0, max(drawn.get_value(), 1e-3), 80)]).set_stroke(CURVE_C, 3.2))
        region = Polygon(*([[sx(x), HCY + RS * g(x), 0] for x in np.linspace(0, 4, 60)] + [[sx(4), HCY, 0]]),
                         stroke_width=0, fill_color=GOLD, fill_opacity=0.3)

        # ---------- mở đầu: quay biên dạng ----------
        self.add(axis, xt)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(axis), FadeIn(xt), run_time=1.0)
        self.beat("hook")
        pen = glow_dot(color=CURVE_C, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to([sx(drawn.get_value()), HCY + RS * g(drawn.get_value()), 0]))
        self.add(prof, pen)
        self.play(drawn.animate.set_value(4.0), run_time=3.5, rate_func=linear)
        self.remove(pen)
        self.play(FadeIn(region), run_time=1.0)
        self.swap("…quay quanh trục hoành một vòng", color=CURVE_C)
        phi = ValueTracker(0.0)

        def spin_m():
            gr = VGroup()
            for k in range(7):
                p = phi.get_value() - 0.22 * k
                if p < 0:
                    break
                pts = [proj(x, g(x), p, T()) for x in np.linspace(0, 4, 50)]
                gr.add(VMobject().set_points_smoothly(pts).set_stroke(spectral(0.05 + 0.12 * k), 3 - 0.35 * k, 1 - 0.14 * k))
            return gr
        spin = always_redraw(spin_m)
        tip = glow_dot(color=WHITE, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(proj(4, 2, phi.get_value(), T())))
        self.add(spin, tip)
        self.play(phi.animate.set_value(2 * np.pi), region.animate.set_fill(opacity=0.0), run_time=6.0, rate_func=linear)
        self.remove(spin, tip, region)

        def shell_outline():
            gr = VGroup()
            for sgn in (1, -1):
                gr.add(VMobject().set_points_smoothly([[sx(x), HCY + sgn * RS * g(x), 0] for x in np.linspace(0, 4, 60)]).set_stroke(CURVE_C, 2.6))
            for x in (0.5, 1, 1.75, 2.5, 3.25):
                r = g(x)
                gr.add(Ellipse(width=2 * r * RS * T() + 1e-3, height=2 * r * RS, color=CURVE_C, stroke_width=1.2).move_to([sx(x), HCY, 0]).set_stroke(opacity=0.35))
            gr.add(Ellipse(width=2 * 2 * RS * T() + 1e-3, height=4 * RS, color=CURVE_C, stroke_width=2.4).move_to([sx(4), HCY, 0]))
            return gr
        solid = always_redraw(shell_outline)
        self.remove(prof)
        self.add(solid)
        self.play(flash([sx(4), HCY, 0], color=CURVE_C, r_max=1.0), run_time=0.9)
        self.swap("Được một vật thể như cái loa.\nThể tích bằng bao nhiêu?", color=GOLD)
        self.wait(3.0)

        # thước đo thể tích
        vals = {"disk": None, "shell": None}

        def gauge():
            gr = VGroup(Line([GX0, -1.0, 0], [GX0 + GW, -1.0, 0], color=DIM, stroke_width=1.4))
            for v in (0, 10, 20, 30):
                gr.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to([GX0 + GW * v / GMAX, -1.25, 0]))
            ex = GX0 + GW * EXACT / GMAX
            gr.add(DashedLine([ex, -0.6, 0], [ex, -3.4, 0], dash_length=0.08, stroke_width=1.6, color=GOLD))
            gr.add(Text("8π ≈ 25.13", font=FONT, font_size=22, color=GOLD).move_to([ex - 0.2, -0.4, 0]))
            for key, y, c, name in (("disk", -1.9, DISK_C, "đĩa"), ("shell", -2.9, SHELL_C, "vỏ trụ")):
                v = vals[key]
                if v is None:
                    continue
                n, val = v
                w = max(GW * val / GMAX, 0.01)
                gr.add(Rectangle(width=w, height=0.4, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([GX0 + w / 2, y, 0]))
                gr.add(Text(f"{name}, n = {n}: {val:.2f}", font=FONT, font_size=24, color=c).move_to([GX0, y - 0.45, 0], aligned_edge=LEFT))
            return gr
        gz = always_redraw(gauge)

        # đĩa: k (số đĩa đã hiện, thực), n
        dk = ValueTracker(0.0)
        dn = {"n": 4}

        def disks():
            n = dn["n"]
            xs = np.linspace(0, 4, n + 1)
            gr = VGroup()
            k = dk.get_value()
            if n <= 16:
                for i in range(n):
                    a = min(max(k - i, 0), 1)
                    if a <= 0:
                        continue
                    r = g(xs[i])
                    if r < 1e-6:
                        continue
                    c = spectral_n(i, n) if n <= 8 else DISK_C
                    h = 2 * r * RS * a
                    gr.add(Rectangle(width=(xs[i + 1] - xs[i]) * SXS, height=h, stroke_color=c, stroke_width=1.5,
                                     fill_color=c, fill_opacity=0.35).move_to([sx((xs[i] + xs[i + 1]) / 2), HCY, 0]))
                    gr.add(Ellipse(width=2 * r * RS * T() * a + 1e-3, height=h, stroke_color=c, stroke_width=1.5,
                                   fill_color=c, fill_opacity=0.55).move_to([sx(xs[i + 1]), HCY, 0]))
            else:
                pts = [[sx(0), HCY, 0]]
                for i in range(n):
                    r = g(xs[i])
                    pts += [[sx(xs[i]), HCY + RS * r, 0], [sx(xs[i + 1]), HCY + RS * r, 0]]
                pts += [[sx(4), HCY, 0]]
                bot = [[p[0], 2 * HCY - p[1], 0] for p in pts[::-1]]
                gr.add(Polygon(*(pts + bot), stroke_color=DISK_C, stroke_width=1.2, fill_color=DISK_C, fill_opacity=0.4))
                r = g(xs[-2])
                gr.add(Ellipse(width=2 * r * RS * T(), height=2 * r * RS, stroke_color=DISK_C, stroke_width=1.5, fill_color=DISK_C, fill_opacity=0.5).move_to([sx(4), HCY, 0]))
            return gr
        dz = always_redraw(disks)

        # ---------- đĩa ----------
        self.beat("disks")
        self.swap("Cắt thành đĩa mỏng. Đĩa thứ i có bán kính √xᵢ,\nthể tích π·xᵢ·Δx", color=DISK_C)
        self.add(dz, gz)
        self.play(solid.animate.set_opacity(0.4), run_time=0.5)
        self.play(dk.animate.set_value(4.0), run_time=5.0, rate_func=linear)
        vals["disk"] = (4, disk_sum(4))
        self.play(flash([GX0 + GW * disk_sum(4) / GMAX, -1.9, 0], color=DISK_C, r_max=0.5), run_time=0.7)
        self.swap("4 đĩa: 18.85, còn thiếu vì lấy bán kính\nở mép trái", color=DISK_C)
        self.wait(4.5)
        self.swap("Thêm đĩa, mỏng hơn: tổng tiến về 8π", color=DISK_C)
        for n in (8, 16, 64, 256):
            dn["n"] = n
            dk.set_value(0.0)
            self.play(dk.animate.set_value(float(n)), run_time=3.0 if n <= 16 else 1.5, rate_func=linear)
            vals["disk"] = (n, disk_sum(n))
            self.wait(2.0)

        # ---------- xoay camera ----------
        self.beat("camera")
        self.swap("Xoay góc nhìn: các đĩa như những\nđồng xu xếp dọc trục", color=DISK_C)
        dn["n"] = 16
        dk.set_value(16.0)
        self.play(tilt.animate.set_value(0.85), run_time=3.0)
        self.play(tilt.animate.set_value(0.08), run_time=3.5)
        self.play(tilt.animate.set_value(0.32), run_time=2.5)
        self.wait(2.5)

        # ---------- vỏ trụ ----------
        sk = ValueTracker(0.0)
        sn = {"n": 4}

        def shells():
            n = sn["n"]
            gr = VGroup()
            k = sk.get_value()
            for j in range(n):
                a = min(max(k - j, 0), 1)
                if a <= 0:
                    continue
                y0, y1 = j * 2 / n, (j + 1) * 2 / n
                ym = (y0 + y1) / 2
                c = spectral_n(j, n) if n <= 8 else SHELL_C
                xl = ym ** 2
                xr = xl + (4 - xl) * a
                for sgn in (1, -1):
                    gr.add(Rectangle(width=(xr - xl) * SXS, height=(y1 - y0) * RS, stroke_color=c, stroke_width=1.2,
                                     fill_color=c, fill_opacity=0.45).move_to([sx((xl + xr) / 2), HCY + sgn * ym * RS, 0]))
                gr.add(Ellipse(width=2 * ym * RS * T() + 1e-3, height=2 * ym * RS, stroke_color=c, stroke_width=1.6).move_to([sx(xl), HCY, 0]))
                gr.add(Ellipse(width=2 * ym * RS * T() + 1e-3, height=2 * ym * RS, stroke_color=c, stroke_width=1.6).move_to([sx(xr), HCY, 0]))
            return gr
        shz = always_redraw(shells)

        self.beat("shells")
        self.swap("Cách khác: cuộn vật thể thành các vỏ trụ\nlồng nhau quanh trục", color=SHELL_C)
        dz.clear_updaters()
        self.play(FadeOut(dz), run_time=0.8)
        self.add(shz)
        self.play(sk.animate.set_value(4.0), run_time=6.0, rate_func=linear)
        vals["shell"] = (4, shell_sum(4))
        self.play(flash([GX0 + GW * shell_sum(4) / GMAX, -2.9, 0], color=SHELL_C, r_max=0.5), run_time=0.7)
        self.swap("Vỏ bán kính y, dài 4 − y², dày Δy:\nthể tích 2π·y·(4 − y²)·Δy", color=SHELL_C)
        self.wait(5.0)
        for n in (8, 16):
            sn["n"] = n
            sk.set_value(0.0)
            self.play(sk.animate.set_value(float(n)), run_time=4.0, rate_func=linear)
            vals["shell"] = (n, shell_sum(n))
            self.wait(2.5)
        for n in (64, 256):
            vals["shell"] = (n, shell_sum(n))
            self.wait(2.0)

        self.beat("same")
        self.swap("Hai cách cắt, cùng một đáp số:\n8π ≈ 25.13", color=GOLD)
        self.play(flash([GX0 + GW * EXACT / GMAX, -2.4, 0], color=GOLD, r_max=1.0), run_time=1.0)
        self.play(tilt.animate.set_value(0.7), run_time=3.0)
        self.play(tilt.animate.set_value(0.32), run_time=3.0)
        self.wait(3.5)

        # ---------- khung chung: đĩa với bán kính bất kỳ ----------
        def stack(fr, n, col, inner=None):
            xs = np.linspace(0, 4, n + 1)
            gr = VGroup()
            for i in range(n):
                xm = (xs[i] + xs[i + 1]) / 2
                r = float(fr(xm))
                ri = float(inner(xm)) if inner else 0.0
                w = (xs[i + 1] - xs[i]) * SXS
                if inner is None:
                    gr.add(Rectangle(width=w, height=2 * r * RS, stroke_color=col, stroke_width=1.2, fill_color=col, fill_opacity=0.35)
                           .move_to([sx(xm), HCY, 0]))
                else:
                    for sgn in (1, -1):
                        gr.add(Rectangle(width=w, height=(r - ri) * RS + 1e-3, stroke_color=col, stroke_width=1.2, fill_color=col, fill_opacity=0.4)
                               .move_to([sx(xm), HCY + sgn * (r + ri) / 2 * RS, 0]))
                    gr.add(Ellipse(width=2 * ri * RS * T() + 1e-3, height=2 * ri * RS + 1e-3, stroke_color=WHITE, stroke_width=1.0)
                           .move_to([sx(xs[i + 1]), HCY, 0]).set_stroke(opacity=0.5))
                gr.add(Ellipse(width=2 * r * RS * T() + 1e-3, height=2 * r * RS + 1e-3, stroke_color=col, stroke_width=1.4,
                               fill_color=col, fill_opacity=0.25 if inner else 0.5).move_to([sx(xs[i + 1]), HCY, 0]))
            return gr

        def ro_text(lines_):
            g_ = VGroup(*[Text(s_, font=FONT, font_size=26, color=c_) for s_, c_ in lines_]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            return fitw(g_, 8.0).move_to([0, -2.2, 0])

        # ---------- hình cầu ----------
        self.beat("sphere")
        shz.clear_updaters()
        gz.clear_updaters()
        solid.clear_updaters()
        self.play(FadeOut(VGroup(shz, gz)), solid.animate.set_opacity(0.15), run_time=0.8)
        SPH_C = spectral(0.6)
        self.swap("Cùng cách đó cho hình cầu bán kính 2: quay nửa\nđường tròn, đĩa tại x có bán kính √(4 − (x − 2)²)", color=SPH_C)
        sp_out = VGroup(VMobject().set_points_smoothly([[sx(x), HCY + RS * sph(x), 0] for x in np.linspace(0, 4, 80)]).set_stroke(SPH_C, 3),
                        VMobject().set_points_smoothly([[sx(x), HCY - RS * sph(x), 0] for x in np.linspace(0, 4, 80)]).set_stroke(SPH_C, 3))
        self.play(Create(sp_out), run_time=1.2)
        st_ = stack(sph, 8, SPH_C)
        rt_ = ro_text([(f"8 đĩa: {mid_disks(sph, 0, 4, 8):.3f}", WHITE), ("V = ∫₀⁴ π(4 − (x − 2)²) dx = 32π/3 ≈ 33.510", SPH_C)])
        self.play(LaggedStart(*[FadeIn(m) for m in st_], lag_ratio=0.05), FadeIn(rt_), run_time=2.0)
        self.wait(1.5)
        for n in (16, 64):
            nst, nrt = stack(sph, n, SPH_C), ro_text([(f"{n} đĩa: {mid_disks(sph, 0, 4, n):.3f}", WHITE),
                                                      ("V = ∫₀⁴ π(4 − (x − 2)²) dx = 32π/3 ≈ 33.510", SPH_C)])
            self.play(FadeOut(st_), FadeIn(nst), FadeTransform(rt_, nrt), run_time=1.2)
            st_, rt_ = nst, nrt
            self.wait(1.2)
        self.swap("Đúng công thức quen thuộc 4/3 πR³ với R = 2.\nCông thức thể tích cầu đến từ tích phân", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(VGroup(sp_out, st_, rt_)), run_time=0.6)

        # ---------- hình nón ----------
        self.beat("cone")
        CONE_C = spectral(0.4)
        self.swap("Quay đường thẳng y = x/2 thì được hình nón:\nbán kính 2, cao 4", color=CONE_C)
        co_out = VGroup(Line([sx(0), HCY, 0], [sx(4), HCY + 2 * RS, 0], color=CONE_C, stroke_width=3),
                        Line([sx(0), HCY, 0], [sx(4), HCY - 2 * RS, 0], color=CONE_C, stroke_width=3))
        self.play(Create(co_out), run_time=1.0)
        st_ = stack(cone, 16, CONE_C)
        rt_ = ro_text([("V = ∫₀⁴ π (x/2)² dx = 16π/3 ≈ 16.755", CONE_C), ("= 1/3 · π · 2² · 4: đúng 1/3 πr²h", GOLD)])
        self.play(LaggedStart(*[FadeIn(m) for m in st_], lag_ratio=0.03), run_time=2.0)
        self.play(FadeIn(rt_), run_time=0.6)
        self.swap("Vì sao hình nón bằng 1/3 hình trụ? Vì ∫ x² dx\nđem lại thừa số 1/3", color=CONE_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(st_, rt_)), run_time=0.6)

        # ---------- vòng đệm: miền giữa hai đường ----------
        self.beat("washer")
        W_C = spectral(0.95)
        self.swap("Quay miền nằm giữa y = √x và y = x/2:\nmỗi lát là một vòng đệm, đĩa lớn khoét đĩa nhỏ", color=W_C)
        self.play(solid.animate.set_opacity(0.6), run_time=0.5)
        st_ = stack(g, 12, W_C, inner=cone)
        self.play(LaggedStart(*[FadeIn(m) for m in st_], lag_ratio=0.03), run_time=2.0)
        rt_ = ro_text([("V = ∫₀⁴ π(x − x²/4) dx = 8π − 16π/3 = 8π/3 ≈ 8.378", W_C), ("= thể tích cái loa − thể tích hình nón", GOLD)])
        self.play(FadeIn(rt_), run_time=0.6)
        self.wait(2.0)
        self.play(tilt.animate.set_value(0.75), run_time=2.0)
        self.play(tilt.animate.set_value(0.32), run_time=2.0)
        self.wait(2.5)
        self.play(FadeOut(VGroup(st_, rt_, co_out)), run_time=0.6)

        # ---------- định lý Pappus ----------
        self.beat("pappus")
        PA_C = GOLD
        self.swap("Cách thứ ba (Pappus): thể tích = diện tích miền\n× quãng đường trọng tâm đi được", color=PA_C)
        reg = Polygon(*([[sx(x), HCY + RS * g(x), 0] for x in np.linspace(0, 4, 60)] + [[sx(4), HCY, 0]]),
                      stroke_width=0, fill_color=GOLD, fill_opacity=0.3)
        self.play(FadeIn(reg), run_time=0.8)
        ph2 = ValueTracker(0.0)
        cdot = always_redraw(lambda: glow_dot(proj(XBAR, YBAR, ph2.get_value(), T()), color=WHITE, radius=0.05, halo=0.22))
        cpath = always_redraw(lambda: ParametricFunction(lambda s_: proj(XBAR, YBAR, s_, T()), t_range=[0, max(ph2.get_value(), 1e-3)],
                                                         color=WHITE, stroke_width=2))
        self.add(cpath, cdot)
        self.play(ph2.animate.set_value(2 * np.pi), run_time=4.0, rate_func=linear)
        cdot.clear_updaters()
        cpath.clear_updaters()
        rt_ = ro_text([("diện tích A = ∫₀⁴ √x dx = 16/3;  trọng tâm cao 0.75", WHITE),
                       ("V = A · 2π · 0.75 = 16/3 · 1.5π = 8π", GOLD)])
        self.play(FadeIn(rt_), run_time=0.6)
        self.wait(5.0)
        self.play(FadeOut(VGroup(reg, cdot, cpath, rt_)), solid.animate.set_opacity(1.0), run_time=0.6)

        # ---------- Pappus cho hình xuyến (bánh donut) ----------
        self.beat("torus")
        TO_C = spectral(0.45)
        self.swap("Pappus làm bài khó thành dễ: quay hình tròn bán kính 0.5,\ntâm cách trục 1.2, ta được hình xuyến", color=TO_C)
        self.play(FadeOut(solid), run_time=0.6)

        def tube(phi):
            return Polygon(*[proj(TOR_X + TOR_A * np.cos(s_), TOR_R + TOR_A * np.sin(s_), phi, T()) for s_ in np.linspace(0, 2 * np.pi, 40)[:-1]],
                           stroke_color=TO_C, stroke_width=2.2, fill_color=TO_C, fill_opacity=0.25)
        disc0 = tube(0.0)
        self.play(FadeIn(disc0), run_time=0.6)
        ph3 = ValueTracker(0.0)
        tcen = always_redraw(lambda: glow_dot(proj(TOR_X, TOR_R, ph3.get_value(), T()), color=WHITE, radius=0.05, halo=0.22))
        tpath = always_redraw(lambda: ParametricFunction(lambda s_: proj(TOR_X, TOR_R, s_, T()), t_range=[0, max(ph3.get_value(), 1e-3)],
                                                         color=WHITE, stroke_width=2))
        ghosts = VGroup(*[tube(k * np.pi / 8).set_fill(opacity=0.0).set_stroke(opacity=0.35) for k in range(1, 16)])
        self.add(tpath, tcen)
        self.play(ph3.animate.set_value(2 * np.pi), LaggedStart(*[FadeIn(g_) for g_ in ghosts], lag_ratio=0.3), run_time=4.0, rate_func=linear)
        tcen.clear_updaters()
        tpath.clear_updaters()
        tt_ = ro_text([("diện tích hình tròn = π · 0.5² = π/4;  tâm đi 2π · 1.2", WHITE),
                       ("V = π/4 · 2.4π = 0.6π² ≈ 5.92", GOLD)])
        self.play(FadeIn(tt_), run_time=0.6)
        self.swap("Tổng quát: V = 2π² R a². Bằng vòng đệm phải tính\n∫ 4πR √(a² − x²) dx; Pappus chỉ cần một phép nhân", color=TO_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(disc0, ghosts, tcen, tpath, tt_)), FadeIn(solid), run_time=0.8)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("đĩa:  V = ∫ π f(x)² dx = ∫₀⁴ π x dx = 8π", DISK_C),
            ("vỏ trụ:  V = ∫ 2π y (4 − y²) dy, y từ 0 tới 2 = 8π", SHELL_C),
            ("tổng đĩa (mép trái) = 8π(1 − 1/n) → 8π", WHITE),
            ("cầu 32π/3,  nón 1/3 πr²h,  vòng đệm: lớn − nhỏ", GOLD),
            ("Pappus: V = A · 2π · (độ cao trọng tâm);  xuyến 2π²Ra²", spectral(0.45))]]).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -2.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: quay cùng miền đó quanh trục tung\nthì thể tích là bao nhiêu?", color=GOLD)
        self.wait(9.0)
        self.beat("end")
