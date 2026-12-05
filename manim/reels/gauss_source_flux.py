"""Reel gauss-source-flux (chương 15, bài 15_05): nguồn trong mặt kín, mặt đổi hình mà thông lượng không đổi; nguồn ngoài cho tổng 0.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching gauss_source_flux.py GaussSourceFlux
Trường của nguồn điểm q: F = q (r − s) / (4π|r − s|³). Thông lượng tính số bằng tích phân mặt trên lưới (θ, φ) mỗi khung hình.
Ví dụ 1 của bài: F = (x, y, z), div F = 3, thông lượng ra khỏi cầu bán kính R là 4πR³.
Chiếu trực giao tự viết; hạt và mặt dựng lại từ ValueTracker (không dùng TracedPath). Lời dẫn: vo_scripts_gauss_source_flux.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

S3 = 1.35
C3 = np.array([0.0, 0.9, 0.0])
SRC_C, OUT_C, IN_C = GOLD, spectral(0.15), spectral(0.85)

NT, NP = 40, 80
TH = (np.arange(NT) + 0.5) * PI / NT
PH = (np.arange(NP) + 0.5) * TAU / NP
TT, PP = np.meshgrid(TH, PH, indexing="ij")


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def surf_pts(R, a, TT=TT, PP=PP):
    r = R * (1 + a * np.sin(2 * TT) ** 2 * np.cos(3 * PP) + 0.6 * a * np.cos(TT) ** 3)
    return np.stack([r * np.sin(TT) * np.cos(PP), r * np.sin(TT) * np.sin(PP), r * np.cos(TT)], axis=-1)


def flux(R, a, sources):
    """∬ F·n dS với F là tổng các nguồn điểm (q, s)."""
    dt, dp = 1e-4, 1e-4
    X = surf_pts(R, a)
    Xt = (surf_pts(R, a, TT + dt, PP) - surf_pts(R, a, TT - dt, PP)) / (2 * dt)
    Xp = (surf_pts(R, a, TT, PP + dp) - surf_pts(R, a, TT, PP - dp)) / (2 * dp)
    N = np.cross(Xt, Xp)
    F = np.zeros_like(X)
    for q, s in sources:
        d = X - np.asarray(s)
        F += q * d / (4 * PI * np.linalg.norm(d, axis=-1, keepdims=True) ** 3)
    return float(np.sum(np.sum(F * N, axis=-1)) * (PI / NT) * (TAU / NP))


assert abs(flux(1.0, 0.0, [(1, (0, 0, 0))]) - 1) < 1e-3
assert abs(flux(1.0, 0.3, [(1, (0.1, 0.2, 0))]) - 1) < 1e-2
assert abs(flux(1.0, 0.0, [(1, (2.5, 0, 0))])) < 1e-2


def fib_dirs(n):
    k = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * k / n)
    th = PI * (1 + 5 ** 0.5) * k
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], axis=-1)


DIRS = fib_dirs(70)
PHASE = (np.arange(70) * 0.6180339887) % 1.0


def redraw_group(func):
    """Như always_redraw nhưng cho Group chứa PMobject (Group.become không nội suy màu được)."""
    g = Group(*func().submobjects)

    def upd(m):
        new = func()
        m.remove(*m.submobjects)
        m.add(*new.submobjects)

    g.add_updater(upd)
    return g


class GaussSourceFlux(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Định lý Gauss: nguồn và thông lượng", font=TITLE_FONT, font_size=38, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Một nguồn điểm phun chất lỏng đều mọi hướng.\nBao nó bằng một mặt kín: bao nhiêu chảy ra?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(0.3), ValueTracker(0.35)
        clock = ValueTracker(0.0)
        R, A = ValueTracker(1.2), ValueTracker(0.0)
        show_s = ValueTracker(0.0)
        srcs = [[1.0, np.array([0.0, 0.0, 0.0])]]
        sx = ValueTracker(0.0)            # dịch nguồn chính theo x
        q2 = ValueTracker(0.0)            # nguồn thứ hai (0: tắt)
        RMAX = 3.0

        def pr(p):
            a, e = az.get_value(), el.get_value()
            x, y, z = p
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e) + z * np.cos(e), 0.0])

        q1 = ValueTracker(1.0)

        def sources():
            out = []
            if abs(q1.get_value()) > 1e-3:
                out.append((q1.get_value(), np.array([sx.get_value(), 0.0, 0.0])))
            if abs(q2.get_value()) > 1e-3:
                out.append((q2.get_value(), np.array([-0.45, 0.25, 0.1])))
            return out

        def r_surf(d):
            # bán kính mặt theo hướng d (từ gốc)
            th = np.arccos(np.clip(d[2], -1, 1))
            ph = np.arctan2(d[1], d[0])
            a = A.get_value()
            return R.get_value() * (1 + a * np.sin(2 * th) ** 2 * np.cos(3 * ph) + 0.6 * a * np.cos(th) ** 3)

        def particles():
            # PMobject (đám điểm) nhanh hơn nhiều so với tạo hàng chục Dot mỗi khung hình
            t = clock.get_value()
            P_, C_ = [], []
            for q, s in sources():
                n_use = min(70, int(round(45 * abs(q))))
                for i in np.linspace(0, 69, n_use).astype(int):   # rải đều mọi hướng (DIRS xếp theo độ cao z)
                    u = (t * 0.35 + PHASE[i]) % 1.0
                    p = s + DIRS[i] * (0.1 + (u if q > 0 else 1 - u) * RMAX)
                    if show_s.get_value() > 0.5:
                        nr = np.linalg.norm(p)
                        inside = nr < r_surf(p / max(nr, 1e-9))
                        col = IN_C if inside else OUT_C
                    else:
                        col = OUT_C
                    op = 0.9 * (1 - u) + 0.1 if q > 0 else 0.9 * u + 0.1
                    P_.append(pr(p))
                    C_.append([*(np.array(color_to_rgb(col)) * op), 1.0])   # tối dần thay vì alpha (alpha của đám điểm Cairo bị nhạt)
            g = Group()
            if P_:
                cloud = PMobject(stroke_width=7)
                cloud.add_points(np.array(P_), rgbas=np.array(C_))
                g.add(cloud)
            for q, s in sources():
                g.add(glow_dot(color=SRC_C if q > 0 else spectral(0.95), radius=0.07 * (0.8 + 0.3 * abs(q)), halo=0.3).move_to(pr(s)))
            return g

        def wire():
            if show_s.get_value() <= 0:
                return VGroup()
            g = VGroup()
            th_l = np.linspace(0.01, PI - 0.01, 50)
            ph_l = np.linspace(0, TAU, 80)
            for ph in np.linspace(0, TAU, 10, endpoint=False):
                P = surf_pts(R.get_value(), A.get_value(), th_l, np.full_like(th_l, ph))
                g.add(VMobject().set_points_as_corners([pr(p) for p in P]).set_stroke(spectral(0.55), 1.4, opacity=0.6 * show_s.get_value()))
            for th in np.linspace(PI / 7, PI - PI / 7, 6):
                P = surf_pts(R.get_value(), A.get_value(), np.full_like(ph_l, th), ph_l)
                g.add(VMobject().set_points_as_corners([pr(p) for p in P]).set_stroke(spectral(0.55), 1.4, opacity=0.6 * show_s.get_value()))
            return g

        def flux_lab():
            if show_s.get_value() <= 0.5:
                return VGroup()
            fl = round(flux(R.get_value(), A.get_value(), sources()), 2)
            fl = 0.0 if fl == 0 else fl
            return para(f"thông lượng ra = {vn(fl)}", size=34, color=GOLD, y=-3.4, w=8.0)

        parts = redraw_group(particles)
        wr = always_redraw(wire)
        fll = always_redraw(flux_lab)
        self.add(wr, parts, fll)
        self.play(clock.animate.set_value(6.0), az.animate.set_value(0.8), run_time=6.0, rate_func=linear)

        def run(dt, **kw):
            self.play(clock.animate.increment_value(dt), run_time=dt, rate_func=linear, **kw)

        # ---------- mặt cầu ----------
        self.beat("sphere")
        self.swap("Bao nguồn (cường độ q = 1) bằng mặt cầu.\nHạt bên trong màu đỏ, ra ngoài thì đổi màu xanh", color=WHITE)
        self.play(show_s.animate.set_value(1.0), clock.animate.increment_value(1.5), run_time=1.5, rate_func=linear)
        run(5.0)
        self.swap("Thông lượng = lượng chảy ra qua mặt mỗi giây.\nTính bằng tích phân mặt: đúng bằng q = 1", color=GOLD)
        run(5.0)

        # ---------- cầu lớn dần ----------
        self.beat("radius")
        self.swap("Phóng to mặt cầu: trường yếu đi theo 1/R²,\nnhưng diện tích tăng theo R². Tích không đổi", color=WHITE)
        rr = always_redraw(lambda: para(
            f"R = {vn(R.get_value())}   |F| = 1/(4πR²) = {vn(1 / (4 * PI * R.get_value() ** 2), 3)}   diện tích = {vn(4 * PI * R.get_value() ** 2, 1)}",
            size=24, color=WHITE, y=-4.3, w=8.2))
        self.add(rr)
        self.play(R.animate.set_value(2.2), clock.animate.increment_value(5.0), run_time=5.0, rate_func=linear)
        run(2.0)
        self.play(R.animate.set_value(0.7), clock.animate.increment_value(5.0), run_time=5.0, rate_func=linear)
        self.play(R.animate.set_value(1.2), clock.animate.increment_value(2.0), run_time=2.0, rate_func=linear)
        rr.clear_updaters()
        self.play(FadeOut(rr), run_time=0.4)

        # ---------- méo mặt ----------
        self.beat("deform")
        self.swap("Bóp méo mặt thành hình bất kỳ.\nMọi hạt vẫn phải đi qua mặt đúng một lần", color=WHITE)
        self.play(A.animate.set_value(0.35), az.animate.increment_value(0.8), clock.animate.increment_value(5.0), run_time=5.0, rate_func=linear)
        run(3.0)
        self.play(A.animate.set_value(-0.3), az.animate.increment_value(0.8), clock.animate.increment_value(5.0), run_time=5.0, rate_func=linear)
        self.swap("Hình dạng mặt không quan trọng:\nthông lượng vẫn bằng 1", color=GOLD)
        run(3.0)

        # ---------- nguồn ngoài ----------
        self.beat("outside")
        self.play(A.animate.set_value(0.0), clock.animate.increment_value(1.5), run_time=1.5, rate_func=linear)
        self.swap("Kéo nguồn ra ngoài mặt cầu...", color=WHITE)
        self.play(sx.animate.set_value(2.0), clock.animate.increment_value(6.0), run_time=6.0, rate_func=linear)
        self.swap("Hạt nào đi vào cũng đi ra ở phía bên kia:\nvào −, ra +, tổng thông lượng bằng 0", color=IN_C)
        run(6.0)
        self.play(sx.animate.set_value(0.0), clock.animate.increment_value(4.0), run_time=4.0, rate_func=linear)

        # ---------- hai nguồn ----------
        self.beat("two")
        self.swap("Thêm nguồn thứ hai cường độ 2 bên trong.\nThông lượng = tổng điện tích bên trong = 3", color=GOLD)
        self.play(q2.animate.set_value(2.0), clock.animate.increment_value(3.0), run_time=3.0, rate_func=linear)
        run(5.0)
        self.swap("Đẩy nguồn 1 ra ngoài: chỉ còn nguồn 2 bên trong,\nthông lượng = 2", color=WHITE)
        self.play(sx.animate.set_value(2.1), clock.animate.increment_value(5.0), run_time=5.0, rate_func=linear)
        run(3.0)
        self.play(q2.animate.set_value(0.0), sx.animate.set_value(0.0), clock.animate.increment_value(3.0), run_time=3.0, rate_func=linear)
        self.swap("Định luật Gauss: thông lượng điện qua mặt kín\nchỉ phụ thuộc điện tích nằm bên trong", color=GOLD)
        run(3.0)

        # ---------- giếng và lưỡng cực ----------
        self.beat("sink")
        self.swap("Đổi nguồn thành giếng (q = −1): chất lỏng\nchảy vào từ mọi phía, thông lượng = −1", color=spectral(0.95))
        self.play(q1.animate.set_value(-1.0), clock.animate.increment_value(3.0), run_time=3.0, rate_func=linear)
        run(5.0)
        self.swap("Nguồn +1 cạnh giếng −1 (lưỡng cực): trường khác 0\nnhưng tổng bên trong = 0 ⇒ thông lượng = 0", color=WHITE)
        self.play(q2.animate.set_value(1.0), clock.animate.increment_value(3.0), run_time=3.0, rate_func=linear)
        run(5.0)
        self.swap("Kéo giếng ra ngoài: chỉ còn nguồn +1 bên trong,\nthông lượng = 1", color=GOLD)
        self.play(sx.animate.set_value(2.1), clock.animate.increment_value(4.0), run_time=4.0, rate_func=linear)
        run(2.5)
        self.play(q2.animate.set_value(0.0), q1.animate.set_value(1.0), sx.animate.set_value(0.0), clock.animate.increment_value(2.0), run_time=2.0, rate_func=linear)
        for m in (parts, wr, fll):
            m.clear_updaters()
        self.play(FadeOut(Group(parts, wr, fll)), run_time=0.6)

        # ---------- trọng trường ----------
        self.beat("gravity")
        self.swap("Trọng trường cũng vậy: mặt cầu Gauss bán kính r\nquanh hành tinh đặc, bán kính R, khối lượng M", color=WHITE)
        PC, RP = np.array([0.0, 2.5, 0.0]), 0.55
        planet = Circle(radius=RP, stroke_color=spectral(0.3), stroke_width=3, fill_color=spectral(0.3), fill_opacity=0.35).move_to(PC)
        rT = ValueTracker(0.3)
        gs_ = always_redraw(lambda: DashedVMobject(Circle(radius=RP * rT.get_value(), color=GOLD, stroke_width=3).move_to(PC), num_dashes=30))
        GO, KXg, KYg = np.array([-2.0, -3.3, 0.0]), 1.15, 2.2

        def gfun(r):
            return r if r <= 1 else 1 / (r * r)

        gax = VGroup(Arrow(GO, GO + RIGHT * 4.0, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                     Arrow(GO, GO + UP * 2.6, buff=0, color=DIM, stroke_width=2, tip_length=0.15),
                     Text("r", font=FONT, font_size=24, color=DIM).move_to(GO + RIGHT * 4.15),
                     Text("g", font=FONT, font_size=24, color=DIM).move_to(GO + UP * 2.8),
                     Text("R", font=FONT, font_size=22, color=DIM).move_to(GO + RIGHT * KXg + DOWN * 0.25))

        def gcurve():
            rs = np.linspace(0.0, rT.get_value(), 80)
            pts = [GO + np.array([KXg * r, KYg * gfun(r), 0]) for r in rs]
            return VGroup(VMobject().set_points_as_corners(pts).set_stroke(GOLD, 4),
                          glow_dot(color=GOLD, radius=0.05, halo=0.2).move_to(pts[-1]))

        gc = always_redraw(gcurve)
        gl_ = always_redraw(lambda: para(
            ("bên trong: M(r) = M r³/R³  ⇒  g = GM r / R³" if rT.get_value() <= 1 else "bên ngoài: toàn bộ M  ⇒  g = GM / r²"),
            size=27, color=GOLD, y=-4.2, w=8.0))
        law = para("g · 4πr² = 4πG · (khối lượng bên trong mặt)", size=28, color=WHITE, y=-5.0, w=8.0)
        self.play(FadeIn(planet), FadeIn(gax), FadeIn(law), run_time=0.8)
        self.add(gs_, gc, gl_)
        self.play(rT.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.wait(1.5)
        self.play(rT.animate.set_value(3.3), run_time=6.0, rate_func=linear)
        self.swap("g tăng tuyến tính đến mặt hành tinh,\nrồi giảm theo 1/r²: đúng như luật Newton", color=GOLD)
        self.wait(4.0)
        for m in (gs_, gc, gl_):
            m.clear_updaters()
        self.play(FadeOut(VGroup(planet, gax, law, gs_, gc, gl_)), run_time=0.6)

        # ---------- định lý divergence ----------
        self.beat("divergence")
        self.swap("Tổng quát: thông lượng ra = tổng các nguồn nhỏ\nbên trong = ∭ div F dV", color=WHITE)
        Rv = ValueTracker(0.6)

        def field_ball():
            g = VGroup()
            r0 = Rv.get_value()
            for d in DIRS[::2]:
                p = d * r0
                g.add(Arrow(pr(p), pr(p * 1.35), buff=0, color=OUT_C, stroke_width=3, tip_length=0.12))
            th_l = np.linspace(0.01, PI - 0.01, 40)
            for ph in np.linspace(0, TAU, 8, endpoint=False):
                P = surf_pts(r0, 0.0, th_l, np.full_like(th_l, ph))
                g.add(VMobject().set_points_as_corners([pr(p) for p in P]).set_stroke(spectral(0.55), 1.3, opacity=0.6))
            return g

        fb = always_redraw(field_ball)
        tx = always_redraw(lambda: VGroup(
            Text("F = (x, y, z),  div F = 3 ở mọi nơi", font=FONT, font_size=26, color=WHITE),
            Text(f"R = {vn(Rv.get_value())}:  thông lượng = 3 · (4/3)πR³ = 4πR³ = {vn(4 * PI * Rv.get_value() ** 3)}", font=FONT, font_size=25, color=GOLD),
        ).arrange(DOWN, buff=0.25).move_to([0, -3.9, 0]).scale_to_fit_width(8.0))
        self.add(fb, tx)
        self.play(Rv.animate.set_value(1.6), az.animate.increment_value(1.0), run_time=7.0, rate_func=linear)
        self.swap("Trên mặt cầu, F = R·n nên F·n = R:\nR × diện tích 4πR² = 4πR³. Khớp!", color=GOLD)
        self.play(Rv.animate.set_value(1.1), az.animate.increment_value(0.6), run_time=4.0)
        self.wait(2.0)
        for m in (fb, tx):
            m.clear_updaters()
        self.play(FadeOut(VGroup(fb, tx)), run_time=0.6)

        # ---------- ứng dụng ----------
        self.beat("apps")
        self.swap("Ứng dụng: phương trình liên tục", color=spectral(0.6))
        ap = VGroup(
            Text("lượng chất trong một vùng giảm", font=FONT, font_size=28, color=WHITE),
            Text("= thông lượng chảy ra qua biên", font=FONT, font_size=28, color=WHITE),
            Text("Gauss ⇒ ∂ρ/∂t + div(ρv) = 0 tại mọi điểm", font=FONT, font_size=30, color=GOLD),
        ).arrange(DOWN, buff=0.5).move_to([0, 1.0, 0])
        for m in ap:
            fitw(m, 8.2)
            self.play(FadeIn(m, shift=UP * 0.15), run_time=0.7)
            self.wait(2.0)
        self.wait(2.0)
        self.play(FadeOut(ap), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("thông lượng ra khỏi mặt kín = ∬ F·n dS", WHITE),
            ("= ∭ div F dV  (định lý Gauss)", GOLD),
            ("nguồn điểm bên trong: thông lượng = q, mọi hình dạng", OUT_C),
            ("nguồn bên ngoài: vào bao nhiêu ra bấy nhiêu, tổng 0", IN_C),
            ("định luật Gauss: chỉ tính điện tích bên trong", WHITE),
            ("giếng: thông lượng âm; lưỡng cực: thông lượng 0", spectral(0.95)),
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
        self.swap("Đố bạn: nguồn q = 1 đặt đúng tâm một hình lập phương.\nThông lượng qua MỘT mặt của hình lập phương là bao nhiêu?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
