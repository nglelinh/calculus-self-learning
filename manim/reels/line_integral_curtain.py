"""Reel line-integral-curtain (chương 14, bài 14_02): tích phân đường loại một ∫_C f ds là diện tích
bức rèm dựng trên đường cong C, cao tới mặt trần z = f(x, y). Riemann theo dải, phóng to (ds Pytago),
tham số t (ds = ‖r′(t)‖ dt), trải phẳng rèm theo s rồi theo t, đổi tham số (diện tích giữ nguyên),
kiểm tra đường tròn (16π), dây kim loại có mật độ (khối lượng, trọng tâm).

    export PATH=~/teaching/.venv-manim/bin:$PATH
    manim -qh --frame_rate 30 --disable_caching line_integral_curtain.py LineIntegralCurtain
Kỹ thuật học từ một reel tham khảo (rèm 3D, phóng to vi phân, trục t, trải phẳng, đập bẹp thành mật độ),
dựng lại hoàn toàn bằng hoạt cảnh riêng. 3D là phép chiếu trực giao tự viết (az, el, sc là ValueTracker).
Lời dẫn và mốc giây: vo_scripts_line_integral_curtain.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

TF = "Georgia" if sys.platform == "darwin" else TITLE_FONT
CY, BL, VI, MESH, ROSE = "#22d3ee", "#3b82f6", "#8b5cf6", "#a78bfa", "#fb7185"
ROWS = (CY, BL, VI)
NCOL = 64
FL0 = np.array([-3.6, -2.6, 0.0])


def cum(y, x):
    return np.concatenate([[0.0], np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(x))])


def lerp(a, b, s):
    return a + (b - a) * s


class Cv:
    """Đường cong phẳng r(t) = (x(t), y(t)), t ∈ [0, t1], với chiều cao f(t) trên đường cong."""

    def __init__(self, x, y, dx, dy, f, t1, mesh, width=7.2, kz=None):
        self.x, self.y, self.dx, self.dy, self.f, self.t1, self.mesh = x, y, dx, dy, f, t1, mesh
        self.tg = np.linspace(0, t1, 4001)
        self.s = cum(self.sp(self.tg), self.tg)
        self.L = float(self.s[-1])
        self.A = cum(self.f(self.tg) * self.sp(self.tg), self.tg)
        self.kx = width / self.L
        self.kz = self.kx if kz is None else kz

    def sp(self, t):
        return np.hypot(self.dx(t), self.dy(t))

    def s_at(self, t):
        return np.interp(t, self.tg, self.s)

    def area(self):
        return float(self.A[-1])


def F_S(x, y):
    return 1.25 + 0.45 * np.sin(1.4 * x + 0.3) + 0.3 * np.cos(1.8 * y)


def mesh_S():
    out = []
    for xv in np.linspace(-2, 2, 9):
        ys = np.linspace(-1.4, 1.4, 30)
        out.append(np.c_[np.full(30, xv), ys, F_S(xv, ys)])
    for yv in np.linspace(-1.4, 1.4, 7):
        xs = np.linspace(-2, 2, 30)
        out.append(np.c_[xs, np.full(30, yv), F_S(xs, yv)])
    return out


def mesh_P():
    out = []
    th = np.linspace(0, 2 * np.pi, 60)
    for r in (0.7, 1.3, 1.75, 2.0, 2.25):
        out.append(np.c_[r * np.cos(th), r * np.sin(th), r * r + 0 * th])
    for k in range(12):
        a = k * np.pi / 6
        rs = np.linspace(0, 2.25, 20)
        out.append(np.c_[rs * np.cos(a), rs * np.sin(a), rs * rs])
    return out


def mesh_W():
    out = []
    for xv in np.linspace(-1.3, 1.3, 7):
        ys = np.linspace(-0.2, 1.3, 10)
        out.append(np.c_[np.full(10, xv), ys, 1 + ys])
    for yv in np.linspace(-0.2, 1.3, 6):
        xs = np.linspace(-1.3, 1.3, 10)
        out.append(np.c_[xs, np.full(10, yv), 1 + yv + 0 * xs])
    return out


def floor_grid(a, b, n=9):
    out = []
    for xv in np.linspace(-a, a, n):
        out.append(np.array([[xv, -b, 0], [xv, b, 0]]))
    for yv in np.linspace(-b, b, n):
        out.append(np.array([[-a, yv, 0], [a, yv, 0]]))
    return out


SX = lambda t: -1.5 + 0.75 * t
SY = lambda t: 0.8 * np.sin(np.pi * t / 2)
SC = Cv(SX, SY, lambda t: 0.75 + 0 * t, lambda t: 0.4 * np.pi * np.cos(np.pi * t / 2),
        lambda t: F_S(SX(t), SY(t)), 4.0, mesh_S(), kz=1.2)
CC = Cv(lambda t: 2 * np.cos(t), lambda t: 2 * np.sin(t), lambda t: -2 * np.sin(t), lambda t: 2 * np.cos(t),
        lambda t: 4 + 0 * t, 2 * np.pi, mesh_P())
CW = Cv(np.cos, np.sin, lambda t: -np.sin(t), np.cos, lambda t: 1 + np.sin(t), np.pi, mesh_W())
AREA, LS = SC.area(), SC.L


def riemann(n):
    ts = np.linspace(0, SC.t1, n + 1)
    tm = (ts[:-1] + ts[1:]) / 2
    ch = np.hypot(np.diff(SC.x(ts)), np.diff(SC.y(ts)))
    return float(np.sum(SC.f(tm) * ch))


def g_phi(u, a):
    ph = u + a * 2 / np.pi * np.sin(np.pi * u / 2)
    return SC.f(ph) * SC.sp(ph) * (1 + a * np.cos(np.pi * u / 2))


def area_phi(a, n=1601):
    u = np.linspace(0, 4, n)
    return float(np.trapezoid(g_phi(u, a), u))


def ybar(b):
    return (2 + b * np.pi / 2) / (np.pi + 2 * b)


# kiểm tra số liệu
assert abs(riemann(64) - AREA) < 0.01 * AREA
assert abs(CC.area() - 16 * np.pi) < 1e-6 and abs(CC.L - 4 * np.pi) < 1e-6
for _a in (-0.6, 0.4, 0.6):
    assert abs(area_phi(_a) - AREA) < 2e-3
_th = np.linspace(0, np.pi, 100001)
assert abs(np.trapezoid(1 + np.sin(_th), _th) - (np.pi + 2)) < 1e-8
assert abs(np.trapezoid(np.sin(_th) * (1 + np.sin(_th)), _th) / (np.pi + 2) - ybar(1)) < 1e-8
assert abs(ybar(0) - 2 / np.pi) < 1e-12
_c = np.linspace(0, 2 * np.pi, 100001)
assert abs(np.trapezoid(1 + np.cos(_c), _c) - 2 * np.pi) < 1e-8      # câu đố: rèm trên đường tròn r=1, trần 1 + x
print(f"AREA={AREA:.4f} L={LS:.4f} R6={riemann(6):.4f} R12={riemann(12):.4f} R24={riemann(24):.4f} R48={riemann(48):.4f}")


def band(B, T, op):
    g = VGroup()
    nr = len(ROWS)
    for j in range(len(B) - 1):
        for r in range(nr):
            a0, a1 = r / nr, (r + 1) / nr
            p = [B[j] + (T[j] - B[j]) * a0, B[j + 1] + (T[j + 1] - B[j + 1]) * a0,
                 B[j + 1] + (T[j + 1] - B[j + 1]) * a1, B[j] + (T[j] - B[j]) * a1]
            m = VMobject().set_points_as_corners(p + [p[0]])
            m.set_stroke(width=0).set_fill(ROWS[r], opacity=op)
            g.add(m)
    return g


def pline(P, color, w, op):
    return VMobject().set_points_as_corners(P).set_stroke(color, w, opacity=op)


def redraw(func):
    """Như always_redraw nhưng thay hẳn danh sách con mỗi khung (không dùng become/align_data:
    cấu trúc con thay đổi giữa các khung làm align_data nhân bản dần mobject và chậm dần).
    Con cũ bị xoá điểm, vì Manim 0.22 (Cairo) vẽ danh sách family chụp ở đầu mỗi play()."""
    m = VGroup()

    def upd(mm):
        r = func()
        new = list(r.submobjects) if type(r) is VGroup else [r]
        old = list(mm.submobjects)
        for o in old:                    # Cairo giữ danh sách mobject "đang động" lấy từ đầu mỗi play():
            for q in o.get_family():     # xoá điểm của con cũ để chúng không còn bị vẽ thành bóng ma
                q.points = np.zeros((0, 3))
        mm.remove(*old)
        mm.add(*new)

    m.add_updater(upd)
    upd(m)
    return m


class LineIntegralCurtain(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        bg = add_bg(self)
        title = Text("Tích phân đường loại một", font=TF, font_size=44, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Trên sàn có một đường cong C.\nBức rèm dựng trên nó rộng bao nhiêu?", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el, sc = ValueTracker(-0.55), ValueTracker(0.42), ValueTracker(2.0)
        cx, cy = ValueTracker(0.0), ValueTracker(-0.3)
        U, M1, M2, HZ = ValueTracker(0.0), ValueTracker(0.0), ValueTracker(0.0), ValueTracker(1.0)
        GOP, MOP, COP, CVOP, DR = (ValueTracker(0.0), ValueTracker(0.0), ValueTracker(1.0),
                                   ValueTracker(1.0), ValueTracker(0.0))
        st = {"cv": SC, "edge": False, "floor": floor_grid(2.0, 1.4)}

        def prs(P):
            P = np.asarray(P, float)
            a, e, s = az.get_value(), el.get_value(), sc.get_value()
            X = P[:, 0] * np.cos(a) - P[:, 1] * np.sin(a)
            Y = P[:, 0] * np.sin(a) + P[:, 1] * np.cos(a)
            out = np.zeros((len(P), 3))
            out[:, 0] = cx.get_value() + s * X
            out[:, 1] = cy.get_value() + s * (Y * np.sin(e) + P[:, 2] * np.cos(e))
            return out

        def pr(x, y, z):
            return prs([[x, y, z]])[0]

        def corners(cv, ts):
            f = cv.f(ts) * HZ.get_value()
            z0 = 0 * ts
            B = prs(np.c_[cv.x(ts), cv.y(ts), z0])
            T = prs(np.c_[cv.x(ts), cv.y(ts), f])
            m1, m2 = M1.get_value(), M2.get_value()
            if m1 > 1e-4:
                Bs = np.c_[FL0[0] + cv.kx * cv.s_at(ts), np.full(len(ts), FL0[1]), z0]
                Ts = Bs + np.c_[z0, cv.kz * f, z0]
                B, T = lerp(B, Bs, m1), lerp(T, Ts, m1)
            if m2 > 1e-4:
                Bt = np.c_[FL0[0] + cv.kx * ts, np.full(len(ts), FL0[1]), z0]
                Tt = Bt + np.c_[z0, cv.kz * f * cv.sp(ts), z0]
                B, T = lerp(B, Bt, m2), lerp(T, Tt, m2)
            return B, T

        def world():
            cv = st["cv"]
            g = VGroup()
            gop, mop, cop, cvop = GOP.get_value(), MOP.get_value(), COP.get_value(), CVOP.get_value()
            if gop > 0.01:
                for P in st["floor"]:
                    g.add(pline(prs(P), DIM, 1, 0.28 * gop))
            if mop > 0.01:
                for P in cv.mesh:
                    g.add(pline(prs(P), MESH, 1.3, 0.42 * mop))
            u = U.get_value()
            if cop > 0.01 and u > 1e-3:
                n = max(2, int(NCOL * u / cv.t1) + 2)
                ts = np.linspace(0, u, n)
                B, T = corners(cv, ts)
                g.add(band(B, T, 0.5 * cop))
                g.add(pline(T, MESH, 2.6, 0.95 * cop))
                if st["edge"]:
                    g.add(Line(B[-1], T[-1]).set_stroke(WHITE, 3, opacity=0.9))
                    g.add(glow_dot(B[-1], color=CY, radius=0.05, halo=0.22))
                    g.add(glow_dot(T[-1], color=MESH, radius=0.05, halo=0.22))
            if cvop > 0.01:
                d = DR.get_value()
                if d > 1e-3:
                    ts = np.linspace(0, cv.t1 * d, max(2, int(220 * d) + 2))
                    P = prs(np.c_[cv.x(ts), cv.y(ts), 0 * ts])
                    g.add(pline(P, CY, 12, 0.13 * cvop))
                    g.add(pline(P, CY, 4, cvop))
            return g

        W = redraw(world)
        self.add(W)

        # ---------- hook: đường cong trên sàn, trần phía trên ----------
        self.play(GOP.animate.set_value(1.0), run_time=1.5)
        cpos = lambda s: pr(SC.x(SC.t1 * s), SC.y(SC.t1 * s), 0)
        pen = glow_dot(color=CY, radius=0.06, halo=0.26).add_updater(lambda m: m.move_to(cpos(DR.get_value())))
        trail = comet_trail(cpos, DR, color=WHITE, length=0.12)
        self.add(trail, pen)
        self.play(DR.animate.set_value(1.0), az.animate.increment_value(0.2), run_time=4.5, rate_func=linear)
        pen.clear_updaters()
        trail.clear_updaters()
        self.remove(pen, trail)
        self.swap("Phía trên là một mặt cong z = f(x, y),\nđóng vai trò như trần nhà", color=MESH)
        self.play(MOP.animate.set_value(1.0), az.animate.increment_value(0.25), run_time=3.0)
        self.wait(3.0)

        # ---------- bức rèm ----------
        self.beat("curtain")
        self.swap("Một điểm chạy dọc C, kéo theo một thanh\ndựng thẳng từ sàn lên tới trần", color=CY)
        st["edge"] = True
        rd = redraw(lambda: Text(f"diện tích rèm = {np.interp(U.get_value(), SC.tg, SC.A):.3f}",
                                        font=FONT, font_size=30, color=GOLD).move_to([0, -3.4, 0]))
        self.add(rd)
        self.play(U.animate.set_value(SC.t1), az.animate.increment_value(0.5), run_time=12.0, rate_func=linear)
        st["edge"] = False
        _, Tn = corners(SC, np.array([SC.t1]))
        self.play(flash(Tn[0], color=MESH, r_max=0.6), run_time=0.7)
        self.swap(f"Tích phân đường loại một ∫_C f ds chính là\ndiện tích bức rèm này ≈ {AREA:.3f}", color=GOLD)
        self.play(az.animate.increment_value(0.4), run_time=5.0)
        self.wait(3.0)

        # ---------- dải Riemann ----------
        self.beat("riemann")
        rd.clear_updaters()
        self.play(FadeOut(rd), run_time=0.4)
        self.swap("Đáy rèm là đường cong, tính diện tích\nthế nào? Cắt rèm thành các dải hẹp", color=WHITE)
        self.play(COP.animate.set_value(0.0), run_time=1.0)

        def strips(n):
            g = VGroup()
            ts = np.linspace(0, SC.t1, n + 1)
            for i in range(n):
                t0, t1 = ts[i], ts[i + 1]
                h = SC.f((t0 + t1) / 2)
                p = [pr(SC.x(t0), SC.y(t0), 0), pr(SC.x(t1), SC.y(t1), 0), pr(SC.x(t1), SC.y(t1), h), pr(SC.x(t0), SC.y(t0), h)]
                g.add(Polygon(*p, stroke_color=WHITE, stroke_width=1.0, stroke_opacity=0.5,
                              fill_color=spectral(0.05 + 0.55 * i / max(n - 1, 1)), fill_opacity=0.6))
            return g

        def slab(n):
            return Text(f"{n} dải:  tổng f · Δs = {riemann(n):.3f}", font=FONT, font_size=30, color=GOLD).move_to([0, -3.4, 0])

        cur, lab = strips(6), slab(6)
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in cur], lag_ratio=0.15), FadeIn(lab), run_time=2.0)
        self.wait(3.0)
        for n in (12, 24, 48):
            new, nl = strips(n), slab(n)
            self.play(ReplacementTransform(cur, new), ReplacementTransform(lab, nl), run_time=1.5)
            cur, lab = new, nl
            self.wait(2.5)
        self.swap(f"Dải càng hẹp, tổng càng gần {AREA:.3f}.\nMỗi dải: chiều cao f nhân bề rộng Δs", color=GOLD)
        self.wait(4.0)

        # ---------- phóng to: ds Pytago ----------
        self.beat("zoom")
        self.play(FadeOut(cur), FadeOut(lab), MOP.animate.set_value(0.0), GOP.animate.set_value(0.0),
                  el.animate.set_value(np.pi / 2), az.animate.set_value(0.0), sc.animate.set_value(2.2),
                  cy.animate.set_value(0.9), run_time=3.0)
        self.swap("Nhìn từ trên xuống. Phóng to một mẩu\nrất ngắn của đường cong", color=CY)
        t0 = 1.35
        P0 = np.array([SC.x(t0), SC.y(t0), 0.0])
        ZC = np.array([0.0, -0.6, 0.0])
        lk = ValueTracker(0.0)

        def zoomview():
            k = np.exp(lk.get_value())
            R = min(3.0, 0.3 * k)
            z = min(1.0, (k - 1) / 9.0)
            cen = lerp(pr(*P0), ZC, smooth(z))
            hw = R / (k * sc.get_value() * 0.7)
            ts = np.linspace(t0 - hw, t0 + hw, 160)
            pts = [cen + k * sc.get_value() * np.array([SC.x(t) - P0[0], SC.y(t) - P0[1], 0]) for t in ts]
            pts = [p for p in pts if np.linalg.norm(p - cen) <= R]
            g = VGroup(Circle(radius=R, stroke_width=0, fill_color="#05060c", fill_opacity=0.93).move_to(cen))
            if len(pts) > 1:
                g.add(pline(pts, CY, 12, 0.15), pline(pts, CY, 5, 1.0))
            g.add(Circle(radius=R, stroke_color=GOLD, stroke_width=2.5).move_to(cen))
            return g

        zoom = redraw(zoomview)
        self.add(zoom)
        self.play(lk.animate.set_value(np.log(10)), run_time=3.0)
        self.play(lk.animate.set_value(np.log(120)), run_time=4.0)
        self.swap("Đủ gần thì nó phẳng lì như một đoạn thẳng", color=CY)
        self.wait(2.5)
        d = np.array([SC.dx(t0), SC.dy(t0), 0.0])
        d /= np.linalg.norm(d)
        A_, B_ = ZC - 2.2 * d, ZC + 2.2 * d
        C_ = np.array([B_[0], A_[1], 0])
        ldx = Line(A_, C_).set_stroke(GOLD, 4)
        ldy = Line(C_, B_).set_stroke(GREEN, 4)
        lds = Line(A_, B_).set_stroke(ROSE, 6)
        tdx = Text("dx", font=FONT, font_size=32, color=GOLD).next_to(ldx, DOWN, buff=0.15)
        tdy = Text("dy", font=FONT, font_size=32, color=GREEN).next_to(ldy, RIGHT, buff=0.15)
        tds = Text("ds", font=FONT, font_size=34, color=ROSE).move_to(lerp(A_, B_, 0.5) + 0.45 * np.array([-d[1], d[0], 0]))
        self.play(Create(ldx), FadeIn(tdx), run_time=1.0)
        self.play(Create(ldy), FadeIn(tdy), run_time=1.0)
        self.play(Create(lds), FadeIn(tds), run_time=1.0)
        self.swap("Định lý Pytago: ds² = dx² + dy²,\nnên ds = √(dx² + dy²)", color=GOLD)
        self.wait(4.5)

        # ---------- tham số t ----------
        self.beat("param")
        zoom.clear_updaters()
        self.play(FadeOut(VGroup(zoom, ldx, ldy, lds, tdx, tdy, tds)), run_time=1.0)
        self.swap("Ta mượn một biến thời gian t,\nchạy đều từ 0 đến 4", color=GOLD)
        AY = -2.9
        axp = lambda t: np.array([-3.4 + 6.8 * t / SC.t1, AY, 0])
        axis = VGroup(Line(axp(0), axp(SC.t1)).set_stroke(GOLD, 3),
                      *[Line(axp(k / 2) + UP * 0.1, axp(k / 2) + DOWN * 0.1).set_stroke(GOLD, 2) for k in range(9)])
        alab = VGroup(Text("t = 0", font=FONT, font_size=26, color=GOLD).next_to(axp(0), DOWN, buff=0.2),
                      Text("t = 4", font=FONT, font_size=26, color=GOLD).next_to(axp(SC.t1), DOWN, buff=0.2))
        tv = ValueTracker(0.0)
        cp = lambda t: pr(SC.x(t), SC.y(t), 0)
        slider = glow_dot(color=GOLD, radius=0.07, halo=0.25).add_updater(lambda m: m.move_to(axp(tv.get_value())))
        dot = glow_dot(color=CY, radius=0.07, halo=0.28).add_updater(lambda m: m.move_to(cp(tv.get_value())))
        link = redraw(lambda: DashedLine(axp(tv.get_value()), cp(tv.get_value()), dash_length=0.1)
                             .set_stroke(GOLD, 1.6, opacity=0.6))
        vel = redraw(lambda: Arrow(cp(tv.get_value()), cp(tv.get_value()) + 0.7 * sc.get_value() * np.array(
            [SC.dx(tv.get_value()), SC.dy(tv.get_value()), 0]), buff=0, color=ROSE, stroke_width=5,
            max_tip_length_to_length_ratio=0.25))
        marks = redraw(lambda: VGroup(*[Dot(cp(k / 2), radius=0.055, color=WHITE)
                                               for k in range(9) if k / 2 <= tv.get_value() + 1e-6]))
        prd = redraw(lambda: Text(f"t = {tv.get_value():.2f}      ‖r′(t)‖ = {SC.sp(tv.get_value()):.2f}",
                                         font=FONT, font_size=28, color=WHITE).move_to([0, -4.0, 0]))
        tr2 = comet_trail(cp, tv, color=CY, length=0.5)
        self.play(Create(axis), FadeIn(alab), run_time=1.2)
        self.add(link, tr2, marks, vel, slider, dot, prd)
        self.play(tv.animate.set_value(SC.t1), run_time=10.0, rate_func=linear)
        self.swap("t bước đều, nhưng điểm chạy lúc nhanh lúc chậm.\nTốc độ là độ dài vectơ vận tốc ‖r′(t)‖", color=ROSE)
        self.play(tv.animate.set_value(0.0), run_time=1.5)
        self.play(tv.animate.set_value(SC.t1), run_time=8.0, rate_func=linear)
        self.swap("Trong thời gian dt, điểm đi được\nds = ‖r′(t)‖ dt", color=GOLD)
        self.wait(4.5)

        # ---------- trải phẳng ----------
        self.beat("unroll")
        for m in (slider, dot, link, vel, marks, prd, tr2):
            m.clear_updaters()
        self.play(FadeOut(VGroup(slider, dot, link, vel, marks, prd, tr2, axis, alab)), run_time=0.8)
        self.swap("Quay lại bức rèm. Giờ trải phẳng nó ra,\nnhư gỡ tấm vải khỏi khung", color=CY)
        self.play(COP.animate.set_value(1.0), MOP.animate.set_value(1.0), el.animate.set_value(0.42),
                  az.animate.set_value(-0.3), sc.animate.set_value(2.0), cy.animate.set_value(-0.3), run_time=3.0)
        self.wait(2.0)
        self.play(M1.animate.set_value(1.0), MOP.animate.set_value(0.0), CVOP.animate.set_value(0.0), run_time=5.0)
        base = Line(FL0 + LEFT * 0.1, FL0 + RIGHT * 7.3).set_stroke(GOLD, 2.5)
        bl = VGroup(Text("s = 0", font=FONT, font_size=26, color=GOLD).next_to(FL0, DOWN, buff=0.2),
                    Text(f"s = L ≈ {LS:.2f}", font=FONT, font_size=26, color=GOLD).next_to(FL0 + RIGHT * 7.2, DOWN, buff=0.2).shift(LEFT * 0.5))
        arl = Text(f"diện tích = {AREA:.3f}", font=FONT, font_size=30, color=GOLD).move_to([0, 2.2, 0])
        self.play(FadeIn(base), FadeIn(bl), FadeIn(arl), run_time=1.0)
        self.swap("Trải theo độ dài cung s: đáy dài L, chiều cao\nvẫn là f. Diện tích giữ nguyên", color=CY)
        self.wait(3.5)
        self.swap("Giờ đổi trục đáy sang t. Đoạn điểm chạy nhanh,\nrèm bị kéo cao lên để bù diện tích", color=ROSE)
        bl2 = VGroup(Text("t = 0", font=FONT, font_size=26, color=GOLD).next_to(FL0, DOWN, buff=0.2),
                     Text("t = 4", font=FONT, font_size=26, color=GOLD).next_to(FL0 + RIGHT * SC.kx * 4, DOWN, buff=0.2))
        self.play(M2.animate.set_value(1.0), ReplacementTransform(bl, bl2), run_time=5.0)
        glab = Text("y = f(r(t)) · ‖r′(t)‖", font=FONT, font_size=30, color=WHITE).move_to([0, 3.2, 0])
        self.play(FadeIn(glab), run_time=0.8)
        wv = ValueTracker(0.0)

        def rstrip():
            u0 = wv.get_value()
            us = np.linspace(u0, u0 + 0.12, 6)
            top = [FL0 + np.array([SC.kx * u, SC.kz * SC.f(u) * SC.sp(u), 0]) for u in us]
            bot = [FL0 + np.array([SC.kx * u, 0, 0]) for u in us[::-1]]
            return Polygon(*top, *bot, stroke_width=0, fill_color=RED, fill_opacity=0.85)

        rs = redraw(rstrip)
        dtl = redraw(lambda: Text("dt", font=FONT, font_size=26, color=RED).move_to(
            FL0 + np.array([SC.kx * (wv.get_value() + 0.06), -0.75, 0])))
        self.add(rs, dtl)
        self.swap(f"Diện tích vẫn là {AREA:.3f}:\n∫_C f ds = ∫₀⁴ f(r(t)) ‖r′(t)‖ dt", color=GOLD)
        self.play(wv.animate.set_value(3.88), run_time=7.0, rate_func=linear)
        rs.clear_updaters()
        dtl.clear_updaters()
        self.play(FadeOut(rs), FadeOut(dtl), run_time=0.5)

        # ---------- đổi tham số ----------
        self.beat("reparam")
        aa = ValueTracker(0.0)

        def gu():
            us = np.linspace(0, 4, NCOL + 1)
            B = np.c_[FL0[0] + SC.kx * us, np.full(len(us), FL0[1]), 0 * us]
            T = B + np.c_[0 * us, SC.kz * g_phi(us, aa.get_value()), 0 * us]
            return VGroup(band(B, T, 0.5), pline(T, MESH, 2.6, 0.95))

        G = redraw(gu)
        self.add(G)
        COP.set_value(0.0)
        bl3 = VGroup(Text("u = 0", font=FONT, font_size=26, color=GOLD).next_to(FL0, DOWN, buff=0.2),
                     Text("u = 4", font=FONT, font_size=26, color=GOLD).next_to(FL0 + RIGHT * SC.kx * 4, DOWN, buff=0.2))
        glab2 = Text("y = f(r(φ(u))) · ‖r′(φ(u))‖ · φ′(u)", font=FONT, font_size=28, color=WHITE).move_to([0, 3.2, 0])
        arl2 = redraw(lambda: Text(f"diện tích = {area_phi(aa.get_value()):.3f}", font=FONT, font_size=30,
                                          color=GOLD).move_to([0, 2.2, 0]))
        self.remove(arl)
        self.add(arl2)
        self.swap("Đổi sang tham số khác t = φ(u):\nđiểm chạy theo nhịp khác, hình dạng đổi…", color=VI)
        self.play(ReplacementTransform(bl2, bl3), ReplacementTransform(glab, glab2), run_time=1.0)
        self.play(aa.animate.set_value(0.6), run_time=4.0)
        self.wait(1.0)
        self.play(aa.animate.set_value(-0.6), run_time=5.0)
        self.wait(1.0)
        self.swap("…nhưng diện tích không đổi: tích phân loại một\nkhông phụ thuộc cách tham số hoá", color=GOLD)
        self.play(aa.animate.set_value(0.0), run_time=3.0)
        self.wait(3.0)

        # ---------- đường tròn ----------
        self.beat("circle")
        G.clear_updaters()
        arl2.clear_updaters()
        self.play(FadeOut(VGroup(G, arl2, bl3, glab2, base)), run_time=0.8)
        st["cv"], st["floor"] = CC, floor_grid(2.5, 2.5)
        U.set_value(0.0)
        M1.set_value(0.0)
        M2.set_value(0.0)
        COP.set_value(1.0)
        CVOP.set_value(1.0)
        el.set_value(0.4)
        az.set_value(-0.4)
        sc.set_value(0.8)
        cy.set_value(-0.9)
        self.swap("Kiểm tra: C là đường tròn bán kính 2,\ntrần là f = x² + y²", color=CY)
        self.play(GOP.animate.set_value(1.0), MOP.animate.set_value(1.0), run_time=2.0)
        self.wait(2.0)
        st["edge"] = True
        rdc = redraw(lambda: Text(f"diện tích rèm = {np.interp(U.get_value(), CC.tg, CC.A):.2f}",
                                         font=FONT, font_size=30, color=GOLD).move_to([0, -3.6, 0]))
        self.add(rdc)
        self.play(U.animate.set_value(CC.t1), az.animate.increment_value(0.6), run_time=7.0, rate_func=linear)
        st["edge"] = False
        self.swap("Trên C luôn có x² + y² = 4:\nrèm là một dải trụ cao 4", color=MESH)
        self.play(az.animate.increment_value(0.4), run_time=3.5)
        rdc.clear_updaters()
        self.play(FadeOut(rdc), M1.animate.set_value(1.0), MOP.animate.set_value(0.0), GOP.animate.set_value(0.0),
                  CVOP.animate.set_value(0.0), run_time=4.0)
        wl = Text("chu vi 4π ≈ 12.57", font=FONT, font_size=26, color=GOLD).next_to(FL0 + RIGHT * 3.6, DOWN, buff=0.2)
        hl = Text("4", font=FONT, font_size=28, color=GOLD).next_to(FL0 + UP * CC.kz * 2, LEFT, buff=0.15)
        self.play(FadeIn(wl), FadeIn(hl), run_time=0.8)
        self.swap(f"Trải ra: hình chữ nhật 4 × 4π\n= 16π ≈ {16 * np.pi:.2f}. Khớp công thức!", color=GOLD)
        self.wait(4.5)

        # ---------- dây kim loại ----------
        self.beat("wire")
        self.play(FadeOut(wl), FadeOut(hl), COP.animate.set_value(0.0), run_time=0.8)
        st["cv"], st["floor"] = CW, []
        U.set_value(0.0)
        M1.set_value(0.0)
        COP.set_value(1.0)
        CVOP.set_value(1.0)
        GOP.set_value(0.0)
        el.set_value(0.45)
        az.set_value(-0.3)
        sc.set_value(2.3)
        cy.set_value(-1.0)
        self.swap("Giờ C là nửa vòng tròn bán kính 1,\ntrần là mặt phẳng z = 1 + y", color=CY)
        self.play(MOP.animate.set_value(1.0), run_time=1.5)
        st["edge"] = True
        self.play(U.animate.set_value(CW.t1), az.animate.increment_value(0.3), run_time=5.0, rate_func=linear)
        st["edge"] = False
        bb = ValueTracker(1.0)
        WOP = ValueTracker(0.0)

        def wire():
            g = VGroup()
            op = WOP.get_value()
            if op < 0.01:
                return g
            th = np.linspace(0, np.pi, 81)
            P = prs(np.c_[np.cos(th), np.sin(th), 0 * th])
            for i in range(80):
                rho = 1 + bb.get_value() * np.sin((th[i] + th[i + 1]) / 2)
                c = interpolate_color(ManimColor(CY), ManimColor(ROSE), rho - 1)
                g.add(Line(P[i], P[i + 1]).set_stroke(c, 3 + 7 * (rho - 1), opacity=op))
            return g

        WR = redraw(wire)
        self.add(WR)
        self.swap("Ép chiều cao xuống chính sợi dây: f thành\nmật độ ρ = 1 + y, chỗ đặc chỗ loãng", color=ROSE)
        self.play(HZ.animate.set_value(0.0), MOP.animate.set_value(0.0), WOP.animate.set_value(1.0),
                  CVOP.animate.set_value(0.0), run_time=4.0)
        COP.set_value(0.0)
        self.play(el.animate.set_value(np.pi / 2), az.animate.set_value(0.0), cy.animate.set_value(-1.6),
                  sc.animate.set_value(2.6), run_time=3.0)
        th_ = ValueTracker(0.0)
        wp = lambda s: pr(np.cos(s), np.sin(s), 0)
        bead = glow_dot(color=ROSE, radius=0.08, halo=0.3).add_updater(lambda m: m.move_to(wp(th_.get_value())))
        btr = comet_trail(wp, th_, color=WHITE, length=0.4)
        mass = lambda t: t + 1 - np.cos(t)
        BX, BY0, BH = 3.55, -1.6, 3.2

        def mbar():
            f = mass(th_.get_value()) / (np.pi + 2)
            g = VGroup(Rectangle(width=0.36, height=BH, stroke_color=WHITE, stroke_width=1.5).move_to([BX, BY0 + BH / 2, 0]))
            if f > 1e-3:
                g.add(Rectangle(width=0.36, height=BH * f, stroke_width=0, fill_color=ROSE, fill_opacity=0.9)
                      .move_to([BX, BY0 + BH * f / 2, 0]))
            g.add(Text(f"m = {mass(th_.get_value()):.3f}", font=FONT, font_size=26, color=ROSE).move_to([BX - 0.5, BY0 + BH + 0.4, 0]))
            return g

        MB = redraw(mbar)
        self.add(btr, bead, MB)
        self.swap("Đi dọc dây, cộng dồn ρ ds:\ntích phân cho ra khối lượng", color=GOLD)
        self.play(th_.animate.set_value(np.pi), run_time=8.0, rate_func=linear)
        self.play(flash(wp(np.pi), color=ROSE, r_max=0.6), run_time=0.7)
        self.swap(f"m = ∫_C ρ ds = π + 2 ≈ {np.pi + 2:.3f}", color=GOLD)
        self.wait(3.5)
        for m in (bead, btr, MB):
            m.clear_updaters()
        self.play(FadeOut(VGroup(bead, btr, MB)), run_time=0.6)
        ctr = lambda yb: np.array([cx.get_value(), cy.get_value() + sc.get_value() * yb, 0])

        def cmark():
            yb = ybar(bb.get_value())
            p = ctr(yb)
            return VGroup(DashedLine(p + LEFT * 2.8, p + RIGHT * 2.8, dash_length=0.1).set_stroke(GOLD, 1.6, opacity=0.6),
                          glow_dot(p, color=GOLD, radius=0.08, halo=0.3),
                          Text(f"ȳ ≈ {yb:.3f}", font=FONT, font_size=28, color=GOLD).move_to(p + np.array([2.0, 0.35, 0])))

        CM = redraw(cmark)
        base_w = Line(ctr(0) + LEFT * 2.9, ctr(0) + RIGHT * 2.9).set_stroke(DIM, 1.5, opacity=0.6)
        self.play(FadeIn(CM), FadeIn(base_w), run_time=1.0)
        self.swap(f"Trọng tâm: ȳ = (1/m) ∫_C y ρ ds ≈ {ybar(1):.3f}.\nPhần trên đặc hơn nên trọng tâm nằm cao", color=WHITE)
        self.wait(4.5)
        self.swap(f"Dây đồng chất (ρ = 1): ȳ = 2/π ≈ {2 / np.pi:.3f}", color=CY)
        self.play(bb.animate.set_value(0.0), run_time=4.0)
        self.wait(2.0)
        th = np.linspace(0, np.pi, 60)
        disk = Polygon(*[pr(np.cos(t), np.sin(t), 0) for t in th], stroke_width=0, fill_color=VI, fill_opacity=0.25)
        pd = ctr(4 / (3 * np.pi))
        dd = VGroup(glow_dot(pd, color=VI, radius=0.07, halo=0.25),
                    Text(f"nửa đĩa: {4 / (3 * np.pi):.3f}", font=FONT, font_size=26, color=MESH).move_to(pd + np.array([-1.7, -0.32, 0])))
        self.play(FadeIn(disk), FadeIn(dd), run_time=1.5)
        self.swap("Nửa đĩa đặc: ȳ = 4/(3π) ≈ 0.424, thấp hơn.\nDây dồn hết khối lượng ra mép", color=MESH)
        self.wait(5.0)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        CM.clear_updaters()
        WR.clear_updaters()
        self.play(FadeOut(VGroup(CM, WR, disk, dd, base_w)), run_time=0.6)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(t, font=FONT, font_size=30, color=c) for t, c in [
            ("∫_C f ds = diện tích bức rèm cao f trên C", GOLD),
            ("mẩu nhỏ: ds = √(dx² + dy²) = ‖r′(t)‖ dt", CY),
            ("∫_C f ds = ∫ₐᵇ f(r(t)) ‖r′(t)‖ dt", WHITE),
            ("đổi tham số, đổi chiều đi: kết quả không đổi", MESH),
            ("f = ρ: khối lượng dây;  xρ, yρ: trọng tâm", ROSE)]]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.0)
        self.wait(13.0)
        self.beat("puzzle")
        self.swap("Đố bạn: f = 1 thì tích phân đo cái gì?\nRèm trên đường tròn bán kính 1, trần z = 1 + x?", color=GOLD)
        self.wait(11.0)
        self.beat("end")
