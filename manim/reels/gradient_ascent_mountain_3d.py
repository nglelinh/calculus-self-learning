"""Reel 3D: leo núi theo gradient (bài 11_02, video gradient-ascent-mountain-3d.mp4, khoảng 3 phút 20 giây).

Phong cách "núi 3D có đổ bóng" (skill course-manim-voice, mục Shaded 3D surfaces): tự chiếu 3D,
lưới cực dày quanh đỉnh, sắp mặt từ xa đến gần, đường mức nằm trên mặt núi, camera xoay chậm,
mũi tên trong mặt phẳng tiếp xúc, vệt sao chổi vàng. Một ValueTracker t (giây) điều khiển mọi thứ.
Chỉ dùng Text/MarkupText (không LaTeX). Lời dẫn: vo_scripts_gradient_ascent_mountain_3d.py.
Dựng thử một khung: TT=95 manim -s gradient_ascent_mountain_3d.py GradientAscentMountain3D
"""
import os
import numpy as np
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0a1420"

SERIF = "Liberation Serif"
SANS = "Liberation Sans"
GOLD = "#f2c94c"; CORAL = "#ef8a7a"; LAV = "#b9a7f5"; LBLUE = "#8fd3f0"; CREAM = "#f3e6c4"
DARK = "#24180a"

# ---------------- địa hình: tổng các hàm Gauss ----------------
GS = [(2.6, 0.0, 0.35, 0.6), (1.25, -1.55, -0.55, 0.5), (0.4, 1.45, -0.85, 0.55),
      (0.45, 0.95, 1.35, 0.7), (0.3, 0.0, 0.0, 1.8)]


def h(x, y):
    z = 0.0
    for a, cx, cy, s in GS:
        z = z + a * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))
    return z


def grad(x, y):
    gx = 0.0; gy = 0.0
    for a, cx, cy, s in GS:
        e = a * np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / (2 * s * s))
        gx = gx - e * (x - cx) / (s * s); gy = gy - e * (y - cy) / (s * s)
    return np.array([gx, gy])


def flow(p, step=0.004, n=4000, tol=2e-3):
    """Đường leo theo gradient (bước đều theo phương ngang)."""
    p = np.array(p, float); out = [p.copy()]
    for _ in range(n):
        g = grad(*p); gn = np.linalg.norm(g)
        if gn < tol:
            break
        q = p + step * min(1.0, gn / 0.3) * g / gn
        if h(*q) <= h(*p) + 1e-9:
            break
        p = q; out.append(p.copy())
    return np.array(out)


PEAK = np.array([0.0193, 0.3576]); LOWPEAK = np.array([-1.4985, -0.5236])
SADDLE = np.array([-0.99047, -0.23301])
C0 = PEAK
R = 3.0


def rmax(th):
    return R * (1 + 0.06 * np.sin(3 * th + 0.4) + 0.04 * np.cos(5 * th - 1.0) + 0.025 * np.sin(8 * th))


# lưới cực đặt tâm ở đỉnh, dày gần đỉnh để bớt gợn
NR, NT = 84, 144
th = np.linspace(0, 2 * np.pi, NT + 1)[:-1]
rr = np.linspace(0, 1, NR + 1) ** 1.45
TH, RRr = np.meshgrid(th, rr)
X = C0[0] + RRr * rmax(TH) * np.cos(TH); Y = C0[1] + RRr * rmax(TH) * np.sin(TH)
Z = h(X, Y)
V = np.stack([X, Y, Z], -1)
ZMAX = float(h(*PEAK))

STOPS = [(0.0, "#0e3a46"), (0.18, "#17656e"), (0.38, "#2a9d97"), (0.58, "#6cc7b4"),
         (0.78, "#d9e3b8"), (0.9, "#f1dca0"), (1.0, "#f6d27a")]
STOPS = [(p, np.array(color_to_rgb(c))) for p, c in STOPS]


def ramp(v):
    v = np.clip(v, 0, 1)
    out = np.zeros(v.shape + (3,))
    for (p0, c0), (p1, c1) in zip(STOPS[:-1], STOPS[1:]):
        m = (v >= p0) & (v <= p1)
        w = ((v - p0) / (p1 - p0))[..., None]
        out[m] = (c0 * (1 - w) + c1 * w)[m]
    return out


P0 = np.array([0.85, -1.1])
H_P0 = float(h(*P0))
LEVELS = list(np.arange(0.25, ZMAX, 0.25)) + [H_P0]   # chỉ số cuối = đường mức qua P0
LV_P0 = len(LEVELS) - 1


def seg_in_quad(P):
    segs = []
    zs = P[:, 2]
    for li, L in enumerate(LEVELS):
        if zs.min() > L or zs.max() < L:
            continue
        pts = []
        for i in range(4):
            a, b = P[i], P[(i + 1) % 4]
            if (a[2] - L) * (b[2] - L) < 0:
                w = (L - a[2]) / (b[2] - a[2])
                pts.append(a + w * (b - a))
        if len(pts) >= 2:
            segs.append((pts[0], pts[1], li))
            if len(pts) == 4:
                segs.append((pts[2], pts[3], li))
    return segs


FH = []; FF = []; GXY = []; NFIX = []; COLS = []; CONTS = []; ISSURF = []
for i in range(NR):
    for j in range(NT):
        j2 = (j + 1) % NT
        P = np.array([V[i, j], V[i + 1, j], V[i + 1, j2], V[i, j2]])
        c = P.mean(0)
        FH.append(P[:, 2]); FF.append(np.zeros(4))
        FH[-1] = P  # (x, y, h)
        GXY.append(grad(c[0], c[1])); NFIX.append(np.zeros(3)); ISSURF.append(True)
        COLS.append(ramp(np.array(c[2] / ZMAX)))
        CONTS.append(seg_in_quad(P))

bx = V[-1]
rim_cols = ["#1a5560", "#134550", "#0f3742", "#0b2a33"]
RIM_EDGE = []
for k in range(4):
    s0 = 1 - 0.025 * k; s1 = 1 - 0.025 * (k + 1)
    zbot = -0.13 * (k + 1); ztop = -0.13 * k
    for j in range(NT):
        j2 = (j + 1) % NT
        a = C0 + (bx[j, :2] - C0) * s0; b = C0 + (bx[j2, :2] - C0) * s0
        # (x, y, hpart) với z = zs*hpart + fixed
        if k == 0:
            P = np.array([[*a, bx[j, 2]], [*a, 0], [*b, 0], [*b, bx[j2, 2]]])
            Fx = np.array([0, zbot, zbot, 0])
            Pm = P.copy(); Pm[1, 2] = 0; Pm[2, 2] = 0
        else:
            P = np.array([[*a, 0], [*a, 0], [*b, 0], [*b, 0]])
            Fx = np.array([ztop, zbot, zbot, ztop])
        d = b - a; n = np.array([d[1], -d[0], 0.0]); n /= np.linalg.norm(n)
        FH.append(P); FF.append(Fx); GXY.append(np.zeros(2)); NFIX.append(n); ISSURF.append(False)
        COLS.append(np.array(color_to_rgb(rim_cols[k]))); CONTS.append([])
        a2 = C0 + (a - C0) * s1 / s0; b2 = C0 + (b - C0) * s1 / s0
        Q = np.array([[*a, 0], [*a2, 0], [*b2, 0], [*b, 0]])
        FH.append(Q); FF.append(np.full(4, zbot)); GXY.append(np.zeros(2)); NFIX.append(np.array([0, 0, 1.0]))
        ISSURF.append(False); COLS.append(np.clip(np.array(color_to_rgb(rim_cols[k])) * 1.15, 0, 1)); CONTS.append([])

FH = np.array(FH); FF = np.array(FF); GXY = np.array(GXY); NFIX = np.array(NFIX)
COL = np.clip(np.array(COLS), 0, 1); ISSURF = np.array(ISSURF); NF = len(FH)
NSURF = NR * NT
LIGHT = np.array([-0.55, -0.45, 0.70]); LIGHT /= np.linalg.norm(LIGHT)
CONT = []
for c in CONTS:
    if len(c):
        CONT.append((np.array([[s[0], s[1]] for s in c]), np.array([s[2] for s in c])))
    else:
        CONT.append((np.zeros((0, 2, 3)), np.zeros(0, int)))
NB = np.zeros((NF, 5), dtype=int)
for f in range(NF):
    if f < NSURF:
        i, j = divmod(f, NT)
        NB[f] = [f, i * NT + (j + 1) % NT, i * NT + (j - 1) % NT, min(i + 1, NR - 1) * NT + j, max(i - 1, 0) * NT + j]
    else:
        NB[f] = f

SCALE = 1.3


class Cam:
    phi = 0.0; elev = 0.52; zs = 1.0; shift = np.array([0.0, -0.4, 0.0])


def project(P, cam, fixed=None):
    """P (...,3) với P[...,2] là phần h (nhân zs), fixed cộng thêm. Trả về (màn hình, độ sâu)."""
    x, y = P[..., 0], P[..., 1]
    z = cam.zs * P[..., 2] + (0 if fixed is None else fixed)
    phi, e = cam.phi, cam.elev
    xs = (x - C0[0]) * np.cos(phi) - (y - C0[1]) * np.sin(phi)
    d = (x - C0[0]) * np.sin(phi) + (y - C0[1]) * np.cos(phi)
    ys = z * np.cos(e) + d * np.sin(e)
    depth = d * np.cos(e) - z * np.sin(e)
    S = np.stack([xs * SCALE, ys * SCALE, np.zeros_like(xs)], -1) + cam.shift
    return S, depth


def view_dir(cam):
    f = np.array([np.sin(cam.phi) * np.cos(cam.elev), np.cos(cam.phi) * np.cos(cam.elev), -np.sin(cam.elev)])
    return -f


def corners_to_bez(C):
    A = C; B = np.roll(C, -1, axis=-2)
    seg = np.stack([A, A + (B - A) / 3, A + 2 * (B - A) / 3, B], -2)
    return seg.reshape(seg.shape[:-3] + (-1, 3))


def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


def win(t, a, b, f=0.4):
    """độ đục cửa sổ [a,b]: hiện dần sau a, tắt hẳn trước b (không chồng lên phần kế tiếp)."""
    return smooth((t - a) / f) * (1 - smooth((t - (b - f)) / f))


def num(v, d=2, sign=True):
    s = f"{v:+.{d}f}" if sign else f"{v:.{d}f}"
    if abs(v) < 0.5 * 10 ** (-d):
        s = f"{0:.{d}f}"
    return s.replace("-", "−").replace(".", ",")


# ---------------- các đường đi ----------------
G0 = grad(*P0); GN0 = float(np.linalg.norm(G0)); AG0 = float(np.arctan2(G0[1], G0[0]))
CLIMB = flow(P0)


def arc(path3):
    L = np.linalg.norm(np.diff(path3, axis=0), axis=1)
    return np.concatenate([[0], np.cumsum(L)])


def to3(path2):
    return np.array([[p[0], p[1], h(*p)] for p in path2])


class Path3:
    def __init__(self, p2):
        self.P = to3(p2); self.C = arc(self.P); self.L = self.C[-1]

    def at(self, s):
        s = float(np.clip(s, 0, self.L)); i = int(np.clip(np.searchsorted(self.C, s), 1, len(self.C) - 1))
        w = (s - self.C[i - 1]) / (self.C[i] - self.C[i - 1] + 1e-12)
        return self.P[i - 1] * (1 - w) + self.P[i] * w

    def xy_at(self, s):
        return self.at(s)[:2]


PCLIMB = Path3(CLIMB)
NSTEP = 6
STEP_S = [PCLIMB.L * k / NSTEP for k in range(NSTEP + 1)]
PLOW = Path3(flow([-1.95, -1.35]))
EPOS = np.array([-0.86590953, -0.50020064]); ENEG = np.array([0.50020064, -0.86590953])
PA = Path3(flow(SADDLE + 0.1 * EPOS + 0.45 * ENEG))     # -> đỉnh thấp
PB = Path3(flow(SADDLE - 0.1 * EPOS + 0.45 * ENEG))     # -> đỉnh cao
DSTART = np.array([1.55, 0.1])
ETAS = [(0.03, LBLUE, "η = 0,03 (nhỏ)"), (0.25, GOLD, "η = 0,25 (vừa)"), (0.6, CORAL, "η = 0,6 (lớn)")]
NHOP = 14


def descent(eta):
    p = DSTART.copy(); out = [p.copy()]
    for _ in range(NHOP):
        p = p + eta * grad(*p); out.append(p.copy())
    return np.array(out)


DESC = [descent(e) for e, _, _ in ETAS]

# ---------------- dòng thời gian (giây) ----------------
B = dict(hook=0, contours=14, sweep=40, perp=74, climb=100, summit=134, traps=146, descent=176, end=200)
T_END = 200.0
SW0, SW1 = 42.0, 62.0
KEYS = [("Xuống dốc", np.deg2rad(140), CORAL), ("Đi ngang", np.deg2rad(90), LBLUE),
        ("Lên dốc", np.deg2rad(50), LAV), ("Dốc nhất", 0.0, GOLD)]


def sweep_rel(t):
    u = min(max((t - SW0) / (SW1 - SW0), 0), 1)
    return np.pi - 2 * np.pi * u


def key_time(rel):
    return SW0 + (np.pi - rel) / (2 * np.pi) * (SW1 - SW0)


def climb_s(t):
    """quãng đường của chấm khi leo (beat climb + summit)."""
    if t < B["climb"]:
        return 0.0
    k_dur = (B["summit"] - B["climb"]) / NSTEP     # mỗi bước: 40% đo, 60% đi
    if t < B["summit"]:
        k = int((t - B["climb"]) // k_dur); f = (t - B["climb"]) / k_dur - k
        last = (k == NSTEP - 1)
        s0, s1 = STEP_S[k], STEP_S[k + 1]
        if last:
            return s0   # bước cuối để dành cho beat summit
        return s0 + (s1 - s0) * smooth((f - 0.4) / 0.6)
    s0 = STEP_S[NSTEP - 1]
    return s0 + (PCLIMB.L - s0) * smooth((t - B["summit"]) / 4.0)


def cam_state(t):
    cam = Cam()
    cam.phi = -0.32 + 0.30 * np.sin(2 * np.pi * t / 110.0)
    grow = smooth((t - 0.5) / 4.0)
    flip = smooth((t - B["descent"] - 0.5) / 5.0)
    cam.zs = (0.02 + 0.98 * grow) * (1 - flip) + (-0.62) * flip
    cam.elev = 0.52 + 0.36 * flip
    cam.shift = np.array([0.0, -0.4 + 1.1 * flip, 0.0])
    return cam


def contour_state(t):
    """(mức cao nhất đang hiện, đường mức tô vàng hoặc None, độ đục)"""
    if t < B["contours"]:
        return -1.0, None
    if t < B["contours"] + 10:
        lvl = (t - B["contours"] - 0.5) / 9.0 * ZMAX
        hl = int(np.floor(lvl / 0.25)) - 1
        return lvl, (hl if hl >= 0 else None)
    if t < B["contours"] + 18:
        return 99.0, 4      # đường mức h = 1,25
    return 99.0, None


def bg_image():
    W, H = 540, 960
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - W / 2) / W) ** 2 + ((yy - H * 0.45) / H) ** 2 * 0.6)
    c0 = np.array([22, 42, 62]); c1 = np.array([6, 11, 19])
    w = np.clip(r / 0.75, 0, 1)[..., None] ** 1.3
    return ImageMobject((c0 * (1 - w) + c1 * w).astype(np.uint8)).set(height=16)


def clear(m):
    for q in m.submobjects:
        for qq in q.get_family():
            qq.points = np.zeros((0, 3))
    m.remove(*m.submobjects)


class GradientAscentMountain3D(Scene):
    def construct(self):
        t = ValueTracker(0)
        self.add(bg_image())
        pool = []
        for _ in range(NF):
            fo = VMobject(); fo.set_fill(WHITE, 1); fo.set_stroke(WHITE, 0.8)
            ch = VMobject(); ch.set_fill(opacity=0); ch.set_stroke(CREAM, 1.7, opacity=0.45)
            hl = VMobject(); hl.set_fill(opacity=0); hl.set_stroke(GOLD, 4.0, opacity=0.95)
            fo.add(ch, hl); pool.append(fo)
        world = VGroup(*pool)

        def draw_world(_m):
            tt = t.get_value(); cam = cam_state(tt)
            view = view_dir(cam)
            S, dep = project(FH, cam, FF)
            depth = dep.mean(1)
            N = NFIX.copy()
            gx, gy = GXY[:, 0], GXY[:, 1]
            ns = np.stack([-cam.zs * gx, -cam.zs * gy, np.ones_like(gx)], -1)
            ns /= np.linalg.norm(ns, axis=1, keepdims=True)
            N[ISSURF] = ns[ISSURF]
            facing = N @ view
            cull = cam.zs > 0.3
            vis = (facing > -0.02) if cull else np.ones(NF, bool)
            back = facing < 0
            Nn = np.where(back[:, None], -N, N)
            diff = np.clip(Nn @ LIGHT, 0, 1)
            Hh = LIGHT + view; Hh /= np.linalg.norm(Hh)
            spec = np.clip(Nn @ Hh, 0, 1) ** 48
            shade = (0.30 + 0.80 * diff)[:, None] * COL + 0.30 * spec[:, None] * np.array([1, 0.95, 0.82])
            shade[back] *= 0.45
            shade = np.clip(shade, 0, 1)
            order = np.where(vis)[0]
            order = order[np.argsort(-depth[order])]
            BZ = corners_to_bez(S)
            lvl_max, hl_lvl = contour_state(tt)
            show_p0 = B["perp"] - 0.0 <= tt < B["perp"] + 18
            c_op = 0.45 * smooth((tt - B["contours"]) / 1.0) if tt < B["descent"] else 0.45 * (1 - smooth((tt - B["descent"]) / 1.5)) + 0.25 * smooth((tt - B["descent"] - 6) / 2)
            rank = np.full(NF, -1); rank[order] = np.arange(len(order))
            drawpos = rank[NB].max(1)
            slots = {}; hslots = {}
            for f in order:
                segs, lv = CONT[f]
                if not len(segs):
                    continue
                mnorm = (lv != LV_P0) & (np.array(LEVELS)[lv] <= lvl_max)
                if mnorm.any():
                    slots.setdefault(drawpos[f], []).append(segs[mnorm])
                mh = np.zeros(len(lv), bool)
                if hl_lvl is not None:
                    mh |= (lv == hl_lvl)
                if show_p0:
                    mh |= (lv == LV_P0)
                if mh.any():
                    hslots.setdefault(drawpos[f], []).append(segs[mh])
            hl_col = LBLUE if show_p0 else GOLD
            hl_op = 0.95 * (win(tt, B["perp"], B["perp"] + 18, 0.6) if show_p0 else 1.0)

            def segpts(arrs):
                cs = np.concatenate(arrs)
                A, _ = project(cs[:, 0], cam); Bp, _ = project(cs[:, 1], cam)
                return np.stack([A, A + (Bp - A) / 3, A + 2 * (Bp - A) / 3, Bp], 1).reshape(-1, 3)

            hrgba = np.array([[*color_to_rgb(hl_col), hl_op]])
            for k, fo in enumerate(pool):
                ch, hlm = fo.submobjects
                if k < len(order):
                    i = order[k]
                    fo.points = BZ[i]
                    rgba = np.array([[*shade[i], 1.0]])
                    fo.fill_rgbas = rgba; fo.stroke_rgbas = rgba
                    if k in slots and c_op > 0.01:
                        ch.points = segpts(slots[k]); ch.stroke_rgbas = np.array([[*color_to_rgb(CREAM), c_op]])
                    else:
                        ch.points = np.zeros((0, 3))
                    if k in hslots:
                        hlm.points = segpts(hslots[k]); hlm.stroke_rgbas = hrgba
                    else:
                        hlm.points = np.zeros((0, 3))
                else:
                    fo.points = np.zeros((0, 3)); ch.points = np.zeros((0, 3)); hlm.points = np.zeros((0, 3))

        world.add_updater(draw_world)

        # ---------- các hàm vẽ phủ ----------
        def W3(xy, cam):
            return np.array([xy[0], xy[1], h(*xy)])

        def P2(p3, cam):
            S, _ = project(np.array(p3, float), cam); return S

        def tdir(alpha, base, cam):
            g = grad(*base); u = np.array([np.cos(alpha), np.sin(alpha)])
            D = g @ u
            w = np.array([u[0], u[1], cam.zs * D]); return w / np.linalg.norm(w), D

        def arrow(a, b, color, width=6, opacity=1.0, head=0.2):
            d = b - a; L = np.linalg.norm(d) + 1e-9; u = d / L; nrm = np.array([-u[1], u[0], 0])
            hl = min(head, 0.6 * L); hw = hl * 0.45
            g = VGroup()
            g.add(Line(a, b - u * hl * 0.8).set_stroke(color, width * 3, opacity * 0.18))
            g.add(Line(a, b - u * hl * 0.8).set_stroke(color, width, opacity))
            g.add(Polygon(b, b - u * hl + nrm * hw, b - u * hl - nrm * hw).set_fill(color, opacity).set_stroke(width=0))
            return g

        def arrow3(base_xy, w, length, color, cam, width=6, opacity=1.0):
            p = W3(base_xy, cam)
            return arrow(P2(p, cam), P2(p + w * length, cam), color, width, opacity)

        def glow_dot(pt, color=GOLD, core=0.07, halo=0.42, layers=8, peak=0.5, opacity=1.0):
            g = VGroup()
            for i in range(layers, 0, -1):
                r = core + (halo - core) * i / layers
                g.add(Circle(radius=r).move_to(pt).set_fill(color, opacity * peak * np.exp(-3.2 * (i / layers) ** 2) * 0.55).set_stroke(width=0))
            g.add(Circle(radius=core).move_to(pt).set_fill(WHITE, opacity).set_stroke(color, 2, opacity))
            return g

        def slope_color(c):
            if c < 0:
                return interpolate_color(ManimColor(LBLUE), ManimColor(CORAL), min(1, -c))
            col = interpolate_color(ManimColor(LBLUE), ManimColor(LAV), min(1, c))
            if c > 0.94:
                col = interpolate_color(col, ManimColor(GOLD), min(1, (c - 0.94) / 0.05))
            return col

        def ring(base_xy, L, cam, op):
            pts = []
            for a in np.linspace(0, 2 * np.pi, 73):
                w, _ = tdir(a, base_xy, cam); pts.append(P2(W3(base_xy, cam) + w * L, cam))
            r = VMobject().set_points_as_corners(pts)
            return DashedVMobject(r, num_dashes=36).set_stroke(CREAM, 1.6, op)

        def comet(path, s_head, cam, color=GOLD, tail=0.95, n=30, lit_from=0.0, op=1.0):
            out = []
            pts = [P2(path.at(s_head - tail * k / n), cam) for k in range(n + 1)]
            if s_head - tail > lit_from + 0.02:
                lit = [P2(path.at(s), cam) for s in np.linspace(lit_from, s_head - tail, 40)]
                out.append(VMobject().set_points_smoothly(lit).set_stroke(DARK, 8, 0.55 * op))
                out.append(VMobject().set_points_smoothly(lit).set_stroke(color, 3.5, 0.9 * op))
            for k in range(n):
                a = k / n
                if pts[k][0] == pts[k + 1][0] and pts[k][1] == pts[k + 1][1]:
                    continue
                out.append(Line(pts[k], pts[k + 1]).set_stroke(DARK, 20 * (1 - a) + 3, 0.55 * (1 - a) * op))
                out.append(Line(pts[k], pts[k + 1]).set_stroke(color, 14 * (1 - a) + 1.0, 0.97 * (1 - a) ** 1.2 * op))
                if k < n // 2:
                    out.append(Line(pts[k], pts[k + 1]).set_stroke(WHITE, 6 * (1 - 2 * a), 0.95 * op))
                    out.append(Line(pts[k], pts[k + 1]).set_stroke(color, 38 * (1 - a), 0.12 * (1 - a) * op))
            return out, pts[0]

        def tag(text, pt, op, color=CREAM, direction=UP, buff=0.25, size=20):
            lab = Text(text, font=SANS, font_size=size, color=WHITE)
            box = SurroundingRectangle(lab, buff=0.09, corner_radius=0.06).set_stroke(color, 1.4).set_fill("#0a1420", 0.75)
            g = VGroup(box, lab).next_to(pt, direction, buff=buff)
            g.set_opacity(op); box.set_fill(opacity=0.75 * op)
            return g

        def flash(pt, tt, t0, color=GOLD):
            out = []
            u = (tt - t0) / 1.2
            if 0 <= u <= 1:
                out.append(Circle(radius=0.15 + 1.1 * u).move_to(pt).set_stroke(color, 6 * (1 - u), 1 - u))
                out.append(Circle(radius=0.08 + 0.5 * u).move_to(pt).set_stroke(WHITE, 3 * (1 - u), 1 - u))
                out.append(Circle(radius=0.35 * (1 - u) + 0.05).move_to(pt).set_fill(WHITE, 0.6 * (1 - u)).set_stroke(width=0))
            return out

        ARR_L = 1.0
        overlay = VGroup()

        def draw_overlay(m):
            tt = t.get_value(); cam = cam_state(tt)
            clear(m)
            new = []
            # ---- hook: chấm xuất phát
            if tt < B["climb"]:
                op = smooth((tt - 4.5) / 0.6)
                if op > 0.01:
                    pulse = 1 + 0.12 * np.sin(2 * np.pi * tt * 1.2)
                    p = P2(W3(P0, cam), cam)
                    new.append(glow_dot(p, GOLD, halo=0.42 * pulse, opacity=op))
                    lo = win(tt, 5.0, 12.5, 0.5)
                    if lo > 0.01:
                        new.append(tag("Xuất phát", p, lo, direction=DOWN, buff=0.3))
            # ---- contours: nhãn dốc / thoải
            if B["contours"] + 18 <= tt < B["sweep"]:
                op = win(tt, B["contours"] + 18.3, B["sweep"], 0.5)
                pa = P2(W3(np.array([0.05, -0.35]), cam), cam)
                pb = P2(W3(np.array([1.9, 0.6]), cam), cam)
                new.append(Dot(pa, radius=0.05, color=GOLD).set_opacity(op)); new.append(Dot(pb, radius=0.05, color=LBLUE).set_opacity(op))
                new.append(tag("sát nhau: dốc", pa, op, color=GOLD, direction=LEFT, buff=0.15, size=19))
                new.append(tag("thưa: thoải", pb, op, color=LBLUE, direction=UP, buff=0.12, size=19))
            # ---- sweep
            if B["sweep"] <= tt < B["perp"] + 18:
                rop = 0.45 * win(tt, B["sweep"] + 0.5, B["perp"] + 18, 0.6)
                if rop > 0.01:
                    new.append(ring(P0, ARR_L, cam, rop))
            if B["sweep"] <= tt < B["perp"]:
                for name, rel, col in KEYS:
                    kt = key_time(rel)
                    if tt >= kt and col != GOLD:
                        op = smooth((tt - kt) / 0.25) * (1 - smooth((tt - (B["perp"] - 0.6)) / 0.6))
                        if op > 0.01:
                            w, _ = tdir(AG0 + rel, P0, cam)
                            new.append(arrow3(P0, w, ARR_L, col, cam, 5, op))
                if SW0 - 0.4 <= tt <= SW1 + 0.5:
                    op = smooth((tt - (SW0 - 0.4)) / 0.4) * (1 - smooth((tt - SW1) / 0.5))
                    rel = sweep_rel(tt); w, _ = tdir(AG0 + rel, P0, cam)
                    new.append(arrow3(P0, w, ARR_L, slope_color(np.cos(rel)), cam, 6, op))
            if key_time(0.0) <= tt < B["climb"]:
                op = smooth((tt - key_time(0.0)) / 0.25) * (1 - smooth((tt - (B["climb"] - 0.5)) / 0.5))
                w, _ = tdir(AG0, P0, cam)
                new.append(arrow3(P0, w, ARR_L, GOLD, cam, 7, op))
            # ---- perp: hướng đường mức + góc vuông + góc α
            if B["perp"] <= tt < B["perp"] + 18:
                op = win(tt, B["perp"], B["perp"] + 18, 0.5)
                base = W3(P0, cam)
                wg, _ = tdir(AG0, P0, cam)
                for sgn in (1, -1):
                    wl, _ = tdir(AG0 + sgn * np.pi / 2, P0, cam)
                    new.append(arrow3(P0, wl, 0.8, LBLUE, cam, 5, op))
                wl, _ = tdir(AG0 + np.pi / 2, P0, cam)
                q = 0.18
                sq = [P2(base + wg * q, cam), P2(base + wg * q + wl * q, cam), P2(base + wl * q, cam)]
                new.append(VMobject().set_points_as_corners(sq).set_stroke(WHITE, 2.5, op))
                if tt >= B["perp"] + 10:
                    aop = win(tt, B["perp"] + 10, B["perp"] + 18, 0.5)
                    al = alpha_at(tt)
                    wa, _ = tdir(AG0 + al, P0, cam)
                    new.append(arrow3(P0, wa, ARR_L, LAV, cam, 6, aop))
                    arcp = []
                    for a in np.linspace(0, al, 24):
                        w2, _ = tdir(AG0 + a, P0, cam); arcp.append(P2(base + w2 * 0.42, cam))
                    if len(arcp) > 1 and al > 0.02:
                        new.append(VMobject().set_points_smoothly(arcp).set_stroke(WHITE, 2.5, aop))
                        new.append(Text("α", font=SERIF, font_size=28, color=WHITE).move_to(
                            P2(base + tdir(AG0 + al / 2, P0, cam)[0] * 0.62, cam)).set_opacity(aop))
            # ---- trường gradient
            if B["perp"] + 18 <= tt < B["climb"]:
                for idx, (xy, t0) in enumerate(FIELD):
                    op = smooth((tt - t0) / 0.4) * (1 - smooth((tt - (B["climb"] - 0.5)) / 0.5))
                    if op > 0.01:
                        g = grad(*xy); gn = np.linalg.norm(g)
                        w, _ = tdir(np.arctan2(g[1], g[0]), xy, cam)
                        L = 0.25 + 0.35 * min(gn / 2.5, 1)
                        new.append(arrow3(xy, w, L, GOLD, cam, 4, op))
            # ---- climb + summit
            if B["climb"] <= tt < B["traps"]:
                s = climb_s(tt)
                fade = 1 - smooth((tt - (B["traps"] - 0.6)) / 0.6)
                # điểm đã qua
                for k in range(1, NSTEP):
                    if s >= STEP_S[k] - 1e-6:
                        new.append(Dot(P2(PCLIMB.at(STEP_S[k]), cam), radius=0.05, color=GOLD).set_opacity(fade))
                cpts, head = comet(PCLIMB, s, cam, op=fade)
                new.extend(cpts)
                xy = PCLIMB.xy_at(s); g = grad(*xy); gn = np.linalg.norm(g)
                # đo lại ở mỗi điểm dừng
                if tt < B["summit"]:
                    k_dur = (B["summit"] - B["climb"]) / NSTEP
                    k = int((tt - B["climb"]) // k_dur); f = (tt - B["climb"]) / k_dur - k
                    mop = smooth(f / 0.12) * (1 - smooth((f - 0.42) / 0.1)) if k < NSTEP - 1 else smooth(f / 0.12)
                    if mop > 0.01 and gn > 1e-3:
                        w, _ = tdir(np.arctan2(g[1], g[0]), xy, cam)
                        L = 0.35 + 0.45 * min(gn / 2.5, 1)
                        new.append(ring(xy, L, cam, 0.4 * mop))
                        new.append(arrow3(xy, w, L, GOLD, cam, 7, mop))
                else:
                    u = smooth((tt - B["summit"]) / 4.0)
                    if u < 0.98 and gn > 1e-3:
                        w, _ = tdir(np.arctan2(g[1], g[0]), xy, cam)
                        L = (0.35 + 0.45 * min(gn / 2.5, 1)) * (1 - u)
                        new.append(arrow3(xy, w, L, GOLD, cam, 7, fade))
                    new.extend(flash(head, tt, B["summit"] + 4.0))
                    lo = win(tt, B["summit"] + 4.3, B["traps"], 0.5)
                    if lo > 0.01:
                        new.append(tag("∇h = 0", head, lo, color=GOLD, direction=UP, buff=0.35, size=24))
                pulse = 1 + 0.12 * np.sin(2 * np.pi * tt * 1.2)
                new.append(glow_dot(head, GOLD, halo=0.42 * pulse, opacity=fade))
            # ---- traps
            if B["traps"] <= tt < B["descent"]:
                fade = 1 - smooth((tt - (B["descent"] - 0.6)) / 0.6)
                t1 = B["traps"]
                if tt < t1 + 12:
                    op = win(tt, t1, t1 + 12, 0.5)
                    s = PLOW.L * smooth((tt - t1 - 1.0) / 6.0)
                    cp, head = comet(PLOW, s, cam, color=LAV, op=op)
                    new.extend(cp)
                    new.append(glow_dot(head, LAV, opacity=op))
                    new.extend(flash(head, tt, t1 + 7.0, LAV))
                    lo = win(tt, t1 + 7.3, t1 + 12, 0.5)
                    if lo > 0.01:
                        new.append(tag("đỉnh thấp: ∇h = 0", head, lo, color=LAV, direction=UP, buff=0.35, size=21))
                    # đỉnh cao vẫn ở kia
                    pk = P2(W3(PEAK, cam), cam)
                    new.append(glow_dot(pk, GOLD, core=0.05, halo=0.3, opacity=0.8 * op))
                elif tt < t1 + 22:
                    op = win(tt, t1 + 12, t1 + 22, 0.5)
                    sp = W3(SADDLE, cam)
                    for d, col in ((EPOS, LAV), (-EPOS, LAV), (ENEG, CORAL), (-ENEG, CORAL)):
                        a = np.arctan2(d[1], d[0])
                        hd = h(*(SADDLE + 0.6 * d)) - h(*SADDLE)
                        w = np.array([d[0] * 0.6, d[1] * 0.6, cam.zs * hd]); w /= np.linalg.norm(w)
                        new.append(arrow(P2(sp, cam), P2(sp + w * 0.95, cam), col, 6, op))
                    new.append(glow_dot(P2(sp, cam), CREAM, core=0.06, halo=0.32, opacity=op))
                    lo = win(tt, t1 + 13, t1 + 22, 0.5)
                    new.append(tag("yên ngựa: ∇h = 0", P2(sp, cam), lo, color=CREAM, direction=DOWN, buff=0.45, size=21))
                else:
                    op = win(tt, t1 + 22, t1 + 30.4, 0.5) * fade
                    u = smooth((tt - t1 - 22.6) / 6.0)
                    for path, col in ((PA, LAV), (PB, GOLD)):
                        cp, head = comet(path, path.L * u, cam, color=col, op=op)
                        new.extend(cp); new.append(glow_dot(head, col, opacity=op))
                    new.append(glow_dot(P2(W3(SADDLE, cam), cam), CREAM, core=0.04, halo=0.2, opacity=0.6 * op))
            # ---- descent
            if tt >= B["descent"] + 6:
                t2 = B["descent"] + 8.0
                hop = 0.75
                for (eta, col, _), D in zip(ETAS, DESC):
                    k = int(np.clip((tt - t2) // hop, -1, NHOP - 1))
                    f = (tt - t2) / hop - k
                    pts = []
                    upto = max(k, -1)
                    for j in range(0, upto + 2):
                        pts.append(P2(W3(D[j], cam), cam))
                    if k >= 0:
                        a = W3(D[k], cam); b = W3(D[k + 1], cam)
                        u = smooth(min(f, 1.0) / 0.7)
                        mid = a + (b - a) * u
                        mid[2] += 0.25 * np.sin(np.pi * u) * np.linalg.norm(b[:2] - a[:2]) * 0.6
                        cur = P2(mid, cam)
                        for j in range(k + 1):
                            pa_, pb_ = P2(W3(D[j], cam), cam), P2(W3(D[j + 1], cam), cam)
                            if j == k:
                                pb_ = cur
                            new.append(Line(pa_, pb_).set_stroke(col, 2.2, 0.55))
                        for j in range(k + 1):
                            new.append(Dot(P2(W3(D[j], cam), cam), radius=0.035, color=col).set_opacity(0.8))
                    else:
                        cur = P2(W3(D[0], cam), cam)
                    sop = smooth((tt - (B["descent"] + 6)) / 0.6)
                    new.append(glow_dot(cur, col, core=0.06, halo=0.32, opacity=sop))
            m.add(*new)

        overlay.add_updater(draw_overlay)

        # ---------- chữ cố định ----------
        head_l = Text("∞  Học Toán", font=SERIF, font_size=22, color=WHITE, weight=BOLD).move_to([-2.9, 7.35, 0])
        head_r = Text("LEO DỐC THEO GRADIENT", font=SANS, font_size=16, color=GREY_B).move_to([2.6, 7.35, 0])
        rule = Line([-4.1, 7.05, 0], [4.1, 7.05, 0]).set_stroke(GREY_D, 1)
        rule2 = Line([-4.1, -4.1, 0], [4.1, -4.1, 0]).set_stroke(GREY_D, 1)
        TITLES = [(B["hook"], "Hướng nào lên nhanh nhất?"), (B["contours"], "Đường mức: cùng một độ cao"),
                  (B["sweep"], "Đo độ dốc theo mọi hướng"), (B["perp"], "Gradient vuông góc đường mức"),
                  (B["climb"], "Đi theo gradient, từng bước"), (B["summit"], "Tới đỉnh: ∇h = 0"),
                  (B["traps"], "Cái bẫy: đỉnh thấp, yên ngựa"), (B["descent"], "Lật ngược: xuống thung lũng")]
        titles = []
        for i, (t0, s) in enumerate(TITLES):
            t1 = TITLES[i + 1][0] if i + 1 < len(TITLES) else T_END + 5
            tx = Text(s, font=SERIF, font_size=44, weight=BOLD, color=WHITE)
            if tx.width > 8.2:
                tx.scale_to_fit_width(8.2)
            titles.append((t0, t1, tx.move_to([0, 6.35, 0])))
        CAPS = [(0.6, 7, "BẢN ĐỒ ĐỊA HÌNH", "Một ngọn núi: mỗi điểm (x, y) có độ cao h(x, y)."),
                (7, 14, "BẢN ĐỒ ĐỊA HÌNH", "Đứng ở chấm vàng. Đi hướng nào để lên cao nhanh nhất?"),
                (14, 24, "ĐƯỜNG MỨC", "Cắt núi ngang ở một độ cao, được một đường mức."),
                (24, 32, "ĐƯỜNG MỨC", "Hai đường liền nhau cách nhau 0,25 đơn vị độ cao."),
                (32, 40, "ĐƯỜNG MỨC", "Đường mức sát nhau: sườn dốc. Thưa: sườn thoải."),
                (40, 52, "ĐẠO HÀM THEO HƯỚNG", "Độ cao tăng thêm khi đi 1 đơn vị theo phương ngang"),
                (52, 64, "ĐẠO HÀM THEO HƯỚNG", "Xoay mũi tên một vòng: có hướng lên, có hướng xuống."),
                (64, 74, "ĐẠO HÀM THEO HƯỚNG", "Dọc đường mức: độ dốc 0. Mũi tên vàng: dốc nhất."),
                (74, 84, "GRADIENT ∇h", "Mũi tên vàng vuông góc với đường mức qua điểm đứng."),
                (84, 92, "GRADIENT ∇h", "Lệch khỏi gradient một góc α: độ dốc giảm theo cos α."),
                (92, 100, "GRADIENT ∇h", "Ở mọi điểm, gradient cắt vuông góc đường mức."),
                (100, 112, "LEO DỐC", "Đi một bước nhỏ theo mũi tên vàng."),
                (112, 124, "LEO DỐC", "Tới điểm mới thì đo lại: gradient đổi hướng, đổi độ dài."),
                (124, 134, "LEO DỐC", "Sườn dốc: |∇h| lớn. Gần đỉnh: |∇h| nhỏ dần."),
                (134, 146, "ĐỈNH", "Gradient co về 0: không còn hướng nào đi lên."),
                (146, 158, "CỰC ĐẠI ĐỊA PHƯƠNG", "Xuất phát chỗ khác: kẹt ở đỉnh thấp, ở đó ∇h cũng bằng 0."),
                (158, 168, "ĐIỂM YÊN NGỰA", "Giữa hai đỉnh: ∇h = 0 nhưng không phải đỉnh."),
                (168, 176, "HAI ĐƯỜNG ĐI", "Hai điểm xuất phát sát nhau, hai đích khác nhau."),
                (176, 184, "GRADIENT DESCENT", "Đổi dấu: núi thành thung lũng f = −h. Đi ngược gradient."),
                (184, 194, "GRADIENT DESCENT", "Mỗi bước: x ← x − η·∇f. Chọn bước η thế nào?"),
                (194, 200.5, "GRADIENT DESCENT", "η nhỏ: bò chậm. η vừa: tới đáy. η lớn: nhảy loạn.")]
        caps = []
        for a, b, sec, txt in CAPS:
            st = Text(sec, font=SANS, font_size=15, color=GREY_B)
            ct = Text(txt, font=SANS, font_size=20, color=WHITE)
            if ct.width > 8.2:
                ct.scale_to_fit_width(8.2)
            st.move_to([0, -4.35, 0]).align_to(rule2, LEFT)
            ct.move_to([0, -4.8, 0]).align_to(rule2, LEFT)
            caps.append((a, b, st, ct))
        # bảng 4 hướng (beat sweep)
        xs = [-3.2, -1.1, 1.0, 3.1]
        cells = []
        for (name, rel, col), x in zip(KEYS, xs):
            val = GN0 * np.cos(rel); w = 0.55
            c = np.cos(rel)
            if rel == 0:
                sw = Line([x - w / 2, -5.55, 0], [x + w / 2, -5.25, 0])
            elif abs(c) < 1e-6:
                sw = Line([x - w / 2, -5.45, 0], [x + w / 2, -5.45, 0])
            elif c > 0:
                sw = Line([x - w / 2, -5.55, 0], [x + w / 2, -5.35, 0])
            else:
                sw = Line([x - w / 2, -5.3, 0], [x + w / 2, -5.55, 0])
            sw.set_stroke(col, 3)
            nm = Text(name, font=SANS, font_size=18, color=col).move_to([x, -5.85, 0])
            vt = Text(num(val), font=SANS, font_size=26, color=GOLD if rel == 0 else WHITE, weight=BOLD).move_to([x, -6.3, 0])
            cells.append((rel, VGroup(sw, nm, vt)))
        card = VGroup()
        ctext = MarkupText(f'D<sub>u</sub>h = |∇h| · cos α', font=SERIF, font_size=34, color=GOLD)
        cbox = SurroundingRectangle(ctext, buff=0.2, corner_radius=0.12).set_stroke(GOLD, 1.6).set_fill("#0a1420", 0.6)
        card.add(cbox, ctext).move_to([0, -6.6, 0])
        dcard_t = MarkupText('x ← x − η · ∇f', font=SERIF, font_size=34, color=GOLD)
        dcard_b = SurroundingRectangle(dcard_t, buff=0.2, corner_radius=0.12).set_stroke(GOLD, 1.6).set_fill("#0a1420", 0.6)
        dcard = VGroup(dcard_b, dcard_t).move_to([0, 5.3, 0])

        live = VGroup()

        def live_upd(m):
            tt = t.get_value()
            clear(m)
            new = []
            if SW0 - 0.3 <= tt <= SW1 + 0.5:
                rel = sweep_rel(tt); D = GN0 * np.cos(rel)
                op = smooth((tt - (SW0 - 0.3)) / 0.3) * (1 - smooth((tt - SW1) / 0.5))
                tx = Text("Hướng đang xét:", font=SANS, font_size=20, color=GREY_B)
                tv = Text(num(D), font=SANS, font_size=24, weight=BOLD, color=slope_color(np.cos(rel)))
                new.append(VGroup(tx, tv).arrange(RIGHT, buff=0.15).move_to([0, -6.95, 0]).set_opacity(op))
            if B["perp"] <= tt < B["perp"] + 18:
                op = win(tt, B["perp"] + 10, B["perp"] + 18, 0.5)
                if op > 0.01:
                    al = alpha_at(tt)
                    s = f"α = {np.degrees(al):.0f}°    {num(GN0, 2, False)} × cos α = {num(GN0 * np.cos(al))}".replace(".", ",")
                    new.append(Text(s, font=SANS, font_size=24, color=WHITE).move_to([0, -5.6, 0]).set_opacity(op))
                op2 = win(tt, B["perp"] + 1, B["perp"] + 10, 0.5)
                if op2 > 0.01:
                    new.append(Text("Góc giữa mũi tên vàng và đường mức: 90°", font=SANS, font_size=22, color=LBLUE).move_to([0, -5.6, 0]).set_opacity(op2))
            if B["perp"] + 18 <= tt < B["climb"]:
                op = win(tt, B["perp"] + 18, B["climb"], 0.5)
                new.append(Text("Mũi tên dài ở chỗ đường mức sát nhau", font=SANS, font_size=22, color=GOLD).move_to([0, -5.6, 0]).set_opacity(op))
            if B["climb"] <= tt < B["traps"]:
                op = win(tt, B["climb"], B["traps"], 0.6)
                s = climb_s(tt)
                # đồ thị độ cao theo quãng đường
                x0, x1, y0, y1 = -4.0, 4.0, -7.05, -6.05
                frame = VGroup(Line([x0, y0, 0], [x1, y0, 0]).set_stroke(GREY_D, 1.2))
                new.append(frame.set_opacity(op))
                new.append(Text("ĐỘ CAO DỌC ĐƯỜNG LEO", font=SANS, font_size=14, color=GREY_B).move_to([0, y1 + 0.12, 0]).align_to(rule2, LEFT).set_opacity(op))
                ss = np.linspace(0, s, 60)
                if s > 0.02:
                    pts = [[x0 + (x1 - x0) * q / PCLIMB.L, y0 + (y1 - y0 - 0.25) * PCLIMB.at(q)[2] / ZMAX, 0] for q in ss]
                    new.append(VMobject().set_points_smoothly(pts).set_stroke(GOLD, 3, op))
                    area = Polygon(*([[x0, y0, 0]] + pts + [[pts[-1][0], y0, 0]])).set_fill(GOLD, 0.12 * op).set_stroke(width=0)
                    new.append(area)
                    new.append(Dot(pts[-1], radius=0.05, color=WHITE).set_opacity(op))
                xy = PCLIMB.xy_at(s); gn = np.linalg.norm(grad(*xy))
                if tt < B["summit"] + 4:
                    k_dur = (B["summit"] - B["climb"]) / NSTEP
                    k = min(int((tt - B["climb"]) // k_dur), NSTEP - 1) if tt < B["summit"] else NSTEP - 1
                    txt = f"Bước {k + 1}    |∇h| = {num(gn, 2, False)}    h = {num(PCLIMB.at(s)[2], 2, False)}"
                else:
                    txt = f"Đỉnh    ∇h = 0    h = {num(ZMAX, 2, False)}"
                new.append(Text(txt, font=SANS, font_size=24, color=WHITE).move_to([0, -5.35, 0]).set_opacity(op))
            if B["traps"] <= tt < B["descent"]:
                op = win(tt, B["traps"], B["descent"], 0.6)
                a = Text(f"Đỉnh thấp: h = {num(h(*LOWPEAK), 2, False)}", font=SANS, font_size=24, color=LAV)
                b = Text(f"Đỉnh cao: h = {num(ZMAX, 2, False)}", font=SANS, font_size=24, color=GOLD)
                c = Text(f"Yên ngựa: h = {num(h(*SADDLE), 2, False)}", font=SANS, font_size=24, color=CREAM)
                g = VGroup(a, b, c).arrange(DOWN, buff=0.22, aligned_edge=LEFT).move_to([-0.6, -6.0, 0]).align_to(rule2, LEFT)
                new.append(g.set_opacity(op))
            if tt >= B["descent"] + 6:
                op = smooth((tt - (B["descent"] + 6)) / 0.6)
                t2 = B["descent"] + 8.0; hop = 0.75
                rows = []
                for (eta, col, lab), D in zip(ETAS, DESC):
                    k = int(np.clip((tt - t2) // hop, -1, NHOP - 1))
                    p = D[k + 1] if (tt - t2) / hop - k >= 0.7 and k >= 0 else D[max(k, 0)]
                    rows.append(Text(f"{lab}:  f = {num(-h(*p), 2)}", font=SANS, font_size=23, color=col))
                g = VGroup(*rows).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0, -6.35, 0]).align_to(rule2, LEFT)
                new.append(g.set_opacity(op))
            m.add(*new)

        live.add_updater(live_upd)

        def text_upd(_m):
            tt = t.get_value()
            fin = smooth(tt / 0.6)
            for o in (head_l, head_r, rule, rule2):
                o.set_opacity(fin)
            for t0, t1, tx in titles:
                tx.set_opacity(max(win(tt, t0 + (0.0 if t0 > 0 else -1), t1, 0.4), 0.0))
            for a, b, st, ct in caps:
                o = win(tt, a, b, 0.4)
                st.set_opacity(o); ct.set_opacity(o)
            for rel, g in cells:
                kt = key_time(rel)
                g.set_opacity(smooth((tt - kt) / 0.3) * (1 - smooth((tt - (B["perp"] - 0.5)) / 0.5)))
            card.set_opacity(win(tt, B["perp"] + 11, B["climb"], 0.5))
            cbox.set_fill(opacity=0.6 * win(tt, B["perp"] + 11, B["climb"], 0.5))
            o = win(tt, B["descent"] + 8.5, B["descent"] + 18, 0.5)
            dcard.set_opacity(o); dcard_b.set_fill(opacity=0.6 * o)

        ctl = VMobject(); ctl.add_updater(text_upd)
        self.add(world, overlay, head_l, head_r, rule, rule2, *[x for _, _, x in titles],
                 *[m for c in caps for m in c[2:]], *[g for _, g in cells], card, dcard, live, ctl)
        if "TT" in os.environ:
            t.set_value(float(os.environ["TT"])); self.update_mobjects(0); self.wait(1 / 30)
            return
        bounds = [0, 7, 14, 24, 32, 40, 52, 64, 74, 84, 92, 100, 112, 124, 134, 146, 158, 168, 176, 184, 194, 200]
        names = {0: "hook", 14: "contours", 40: "sweep", 74: "perp", 100: "climb", 134: "summit", 146: "traps", 176: "descent"}
        for a, b in zip(bounds, bounds[1:]):
            if a in names:
                print(f"BEAT {names[a]} {a}")
            self.play(t.animate.set_value(b), run_time=b - a, rate_func=linear)


def alpha_at(tt):
    """góc α (rad) của mũi tên tím so với gradient trong beat perp."""
    u = tt - (B["perp"] + 10)
    return np.deg2rad(80) * smooth(u / 3.0) - np.deg2rad(30) * smooth((u - 4.0) / 2.5)


# trường gradient: các điểm phía trước núi, hiện dần
FIELD = []
_pts = [(-0.6, -1.0), (0.5, -0.6), (1.3, -0.2), (-1.2, -1.6), (0.2, -1.7), (1.4, -1.4), (-0.4, -0.3),
        (1.9, -0.6), (-0.9, -2.2), (0.8, -2.2), (-2.2, -0.9), (2.0, -1.9)]
for _i, _p in enumerate(_pts):
    FIELD.append((np.array(_p), B["perp"] + 18.3 + 0.35 * _i))
