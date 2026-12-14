# Toon 3D reel: "Thể tích bằng tích phân" (Calculus, chương 6.1).
# Headless: blender -b -P volume_toon.py -- [--preview] then render frame ranges with
#   blender -b media/volume_toon.blend -s A -e B -a
# Timing comes from vo_timings.json (built by build_vo.py from the narration).
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bpy
from mathutils import Vector
from toonlib import *

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
FPS = 30
TM = json.load(open(os.path.join(HERE, "vo_timings.json")))
SC = {s["id"]: s for s in TM["scenes"]}
def F(t): return int(round(t * FPS)) + 1
def st(sid, i): return F(SC[sid]["sentences"][i]["t0"])
def s0(sid): return F(SC[sid]["start"])
def s1(sid): return F(SC[sid]["start"] + SC[sid]["len"])

reset()
sc = setup_render(720, 1280, FPS, samples=4)
sc.eevee.shadow_resolution_scale = 0.5
sc.frame_start, sc.frame_end = 1, F(TM["total"])
sun(); floor(); table(w=10, d=7)
rig = CamRig(lens=38)
CAM = rig.cam
MF = FONT_MATH

LABELS = []
def lab(name, body, size, color, loc, f_in, f_out=None, font_path=MF):
    # Text is drawn as a 2D overlay in compose.py (always on top, crisp), so no 3D text
    # object is created here; only the data needed for the overlay is recorded.
    LABELS.append(dict(name=name, body=body, size=size, color=list(color), loc=list(loc),
                       f_in=int(f_in), f_out=int(f_out) if f_out else None))
    return None

def group_show(obs, f_on, f_off):
    for o in obs: show_between(o, f_on, f_off)

M_WATER = toon_mat("Water", PAL["water"])
M_GLASS = toon_mat("Glass", PAL["glass"], alpha=0.30)
M_GLASS_SOLID = toon_mat("GlassSolid", PAL["glass"])

# ================= S1: the glass =================
GZ = 0.62
NPROF = 48
def para(h=4.0, pad=0.0, z0=0.0):
    return [(math.sqrt(h * i / NPROF) + pad, z0 + h * i / NPROF) for i in range(NPROF + 1)]
water = lathe("Water", [(0.0, 0.0)] + para(pad=0.0)[1:], 72, M_WATER); add_outline(water, 0.03)
water.location.z = GZ
glass = lathe("Glass", para(pad=0.08), 72, M_GLASS, cap_ends=False); add_outline(glass, 0.025)
glass.location.z = GZ
stem = cylinder("Stem", 0.16, 0.1, GZ + 0.02, M_GLASS_SOLID); add_outline(stem, 0.02)
base = cylinder("Base", 1.05, 0.0, 0.12, M_GLASS_SOLID); add_outline(base, 0.025)
GLASS_GRP = [glass, stem, base]
f_glass_off = s1("s4_one_disc") - 1
group_show(GLASS_GRP, 1, f_glass_off)
# water fills during the hook: truncated paraboloid = scaled paraboloid (r*sqrt(b), z*b)
f0 = 1
for k in range(9):
    b = max(0.02, (k / 8) ** 0.9)
    water.scale = (math.sqrt(b), math.sqrt(b), b); water.keyframe_insert("scale", frame=f0 + k * 8)
show_between(water, 1, st("s3_discs", 1))

S = "s1_hook"
lab("Vq", "V = ?", 1.1, PAL["yellow"], (0, 0, GZ + 4.9), st(S, 0) + 10, st(S, 2))
ar1 = arrow("ArWall", (3.2, -0.3, GZ + 2.6), (1.85, 0, GZ + 2.6), PAL["red"], r=0.07, head=0.25)
pop_in(ar1, st(S, 1)); pop_out(ar1, st(S, 2) + 30)
lab("LWall", "thành cong", 0.5, PAL["red"], (1.6, -0.8, GZ + 3.45), st(S, 1) + 6, st(S, 2) + 30)
lab("LTry", "thử → hỏng → sửa", 0.6, PAL["white"], (0, 0, GZ + 4.9), st(S, 2) + 4, s1(S) - 6)
rig.key(1, target=(0, 0, GZ + 2.0), yaw=-50, pitch=6, dist=10.5)
rig.key(st(S, 1), target=(0.6, 0, GZ + 2.2), yaw=-18, pitch=12, dist=10.5)
rig.key(st(S, 2), target=(0, 0, GZ + 2.4), yaw=8, pitch=16, dist=14.0)

# ================= S2: cylinder estimate =================
S = "s2_cylinder"
M_CYL = toon_mat("Cyl", PAL["orange"], alpha=0.38)
cyl = cylinder("Cyl", 2.14, GZ, GZ + 4.06, M_CYL); add_outline(cyl, 0.03)
show_between(cyl, st(S, 0), s1(S))
drop_in(cyl, st(S, 0) + 6, height=7.0, dur=16)
pop_out(cyl, s1(S) - 12)
lab("L16", "16π ≈ 50", 0.9, PAL["orange"], (0, 0, GZ + 5.2), st(S, 1) + 8, s1(S) - 10)
g1 = arrow("Gap1", (3.4, -0.6, GZ + 0.45), (1.25, 0, GZ + 0.45), PAL["red"])
g2 = arrow("Gap2", (-3.4, -0.6, GZ + 0.45), (-1.25, 0, GZ + 0.45), PAL["red"])
for k, g in enumerate((g1, g2)):
    pop_in(g, st(S, 2) + 6 + 5 * k); pop_out(g, s1(S) - 14)
lab("LGap", "trống!", 0.6, PAL["red"], (0, -2.3, GZ + 1.6), st(S, 2) + 14, st(S, 3) + 10)
lab("LDouble", "gấp đôi ✗", 0.9, PAL["red"], (0, 0, GZ + 4.45), st(S, 3) + 6, s1(S) - 8)
rig.key(st(S, 0), target=(0, 0, GZ + 2.3), yaw=28, pitch=14, dist=15.5)
rig.key(st(S, 1), target=(0, 0, GZ + 2.8), yaw=40, pitch=18, dist=15.0)
rig.key(st(S, 2), target=(0, 0, GZ + 0.9), yaw=8, pitch=6, dist=9.0)
rig.key(st(S, 3), target=(0, 0, GZ + 2.6), yaw=-10, pitch=15, dist=14.5)

# ================= S3: discs =================
S = "s3_discs"
M_D1 = toon_mat("D1", PAL["water"]); M_D2 = toon_mat("D2", (0.55, 0.80, 1.0))
def disc_set(n, f_on, f_off, explode_at=None, explode_back=None):
    d = 4.0 / n; obs = []
    th = 0.03 if n <= 8 else (0.018 if n <= 16 else 0.010)
    for i in range(1, n + 1):
        ob = cylinder(f"D{n}_{i}", math.sqrt(i * d), GZ + (i - 1) * d, GZ + i * d,
                      M_D1 if i % 2 else M_D2, seg=64)
        add_outline(ob, th); obs.append(ob)
        show_between(ob, f_on, f_off)
        if explode_at:
            key_loc(ob, explode_at, (0, 0, 0)); key_loc(ob, explode_at + 24, (0, 0, (i - 1) * 0.55))
            key_loc(ob, explode_back, (0, 0, (i - 1) * 0.55)); key_loc(ob, explode_back + 20, (0, 0, 0))
    return obs
f_d4, f_d8, f_d16, f_d64, f_back = st(S, 1), st(S, 3), st(S, 4), st(S, 5), st(S, 6)
disc_set(4, f_d4, f_d8, explode_at=f_d4 + 8, explode_back=st(S, 2) - 4)
disc_set(8, f_d8, f_d16)
disc_set(16, f_d16, f_d64)
disc_set(64, f_d64, f_back)
show_between(water, 1, f_d4)
w2 = water.copy(); w2.animation_data_clear(); sc.collection.objects.link(w2)
w2.scale = (1, 1, 1); show_between(w2, f_back, s1("s4_one_disc") - 1)
lab("Ln4", "4 lát: 10π", 0.85, PAL["white"], (0, 0, GZ + 4.9), st(S, 2) + 6, f_d8 - 2)
lab("Ln8", "8 lát: 9π", 0.85, PAL["white"], (0, 0, GZ + 4.9), f_d8 + 2, f_d16 - 2)
lab("Ln16", "16 lát: 8,5π", 0.85, PAL["white"], (0, 0, GZ + 4.9), f_d16 + 2, f_d64 - 2)
lab("Ln64", "64 lát: 8,125π", 0.85, PAL["white"], (0, 0, GZ + 4.9), f_d64 + 2, f_back - 2)
lab("Ln8pi", "→ 8π", 1.1, PAL["green"], (0, 0, GZ + 4.9), f_back + 4, s1(S) + 6)
ov = arrow("Over", (3.0, -0.8, GZ + 0.3), (1.15, 0, GZ + 0.55), PAL["red"], r=0.05, head=0.18)
pop_in(ov, st(S, 2) + 30); pop_out(ov, f_d8)
rig.key(st(S, 0), target=(0, 0, GZ + 2.2), yaw=-25, pitch=14, dist=13.0)
rig.key(f_d4 + 30, target=(0, 0, GZ + 3.4), yaw=-5, pitch=10, dist=17.0)
rig.key(st(S, 2) + 20, target=(0.9, 0, GZ + 1.0), yaw=12, pitch=8, dist=7.0)
rig.key(f_d8, target=(0, 0, GZ + 2.2), yaw=30, pitch=12, dist=13.0)
rig.key(f_d64, target=(0.6, 0, GZ + 2.4), yaw=55, pitch=10, dist=11.5)
rig.key(f_back, target=(0, 0, GZ + 2.4), yaw=80, pitch=16, dist=14.0)

# ================= S4: one disc close-up =================
S = "s4_one_disc"
xd = 2.5; rd = math.sqrt(xd); hd = 0.32
M_DISC = toon_mat("Disc", PAL["yellow"])
disc = cylinder("BigDisc", rd, -hd / 2, hd / 2, M_DISC); add_outline(disc, 0.03)
disc.location = (0, 0, GZ + xd)
show_between(disc, st(S, 0), st(S, 4) + 40)
pop_in(disc, st(S, 0))
DP = Vector((0, -2.2, GZ + 5.4))
key_loc(disc, st(S, 0) + 10, (0, 0, GZ + xd)); key_loc(disc, st(S, 0) + 50, tuple(DP))
key_loc(disc, st(S, 4), tuple(DP)); key_loc(disc, st(S, 4) + 30, (0, 0, GZ + xd))
pop_out(disc, st(S, 4) + 32)
key_alpha(M_WATER, st(S, 0), 1.0); key_alpha(M_WATER, st(S, 0) + 15, 0.25)
key_alpha(M_WATER, st(S, 4), 0.25); key_alpha(M_WATER, st(S, 4) + 20, 1.0)
top = DP + Vector((0, 0, hd / 2 + 0.02))
ar_r = arrow("ArR", tuple(top), tuple(top + Vector((rd, 0, 0))), PAL["orange"], r=0.05, head=0.16)
pop_in(ar_r, st(S, 1)); pop_out(ar_r, st(S, 4))
lab("Lr", "r = √x", 0.55, PAL["orange"], tuple(top + Vector((rd * 0.5, 0, 0.45))), st(S, 1) + 6, st(S, 4))
edge = DP + Vector((rd + 0.25, 0, 0))
ar_dx = arrow("ArDx", tuple(edge - Vector((0, 0, hd / 2))), tuple(edge + Vector((0, 0, hd / 2))), PAL["blue"],
              r=0.025, head=0.07, double=True)
pop_in(ar_dx, st(S, 2)); pop_out(ar_dx, st(S, 4))
lab("Ldx", "dx", 0.55, PAL["blue"], tuple(edge + Vector((0.45, 0, 0))), st(S, 2) + 6, st(S, 4))
lab("Lpr2", "πr²·dx", 0.8, PAL["yellow"], tuple(DP + Vector((0, 0, 1.0))), st(S, 3) + 6, st(S, 4) + 4)
lab("LInt", "V = ∫₀⁴ πx dx = 8π", 0.62, PAL["yellow"], (0, 0, GZ + 5.0), st(S, 4) + 36, s1(S) - 6)
rig.key(st(S, 0), target=(0, -1.0, GZ + 3.4), yaw=60, pitch=18, dist=13.0)
rig.key(st(S, 0) + 55, target=tuple(DP + Vector((0.5, 0, 0.1))), yaw=20, pitch=28, dist=7.0)
rig.key(st(S, 2), target=tuple(DP + Vector((1.0, 0, 0))), yaw=8, pitch=14, dist=5.0)
rig.key(st(S, 3), target=tuple(DP + Vector((0.4, 0, 0.3))), yaw=-12, pitch=24, dist=6.5)
rig.key(st(S, 4) + 30, target=(0, 0, GZ + 2.8), yaw=-30, pitch=14, dist=15.0)
for o in GLASS_GRP:
    pop_out(o, f_glass_off - 12)
pop_out(w2, f_glass_off - 12)

# ================= helper: region between y=x and y=x^2 =================
SR = 3.0
def region_pts(n=24):
    pts = [(0.0, 0.0), (SR, SR)]
    pts += [(SR * t, SR * t * t) for t in [1 - k / n for k in range(1, n)]]
    return pts
def plate(name, color, coll=None):
    pts = region_pts()
    V = [(u, 0, w) for (u, w) in pts]
    ob = mesh_obj(name, V, [tuple(range(len(V)))], toon_mat(name + "M", color), smooth=False, recalc=False)
    sol = ob.modifiers.new("Thick", "SOLIDIFY"); sol.thickness = 0.06; sol.offset = 0.0
    add_outline(ob, 0.025)
    return ob
def sweep(name, pts, axis, color, alpha=1.0):
    V = [(u, 0, w) for (u, w) in pts]
    E = [(i, (i + 1) % len(V)) for i in range(len(V))]
    me = bpy.data.meshes.new(name); me.from_pydata(V, E, []); me.update()
    ob = bpy.data.objects.new(name, me); link(ob)
    mat = toon_mat(name + "M", color, alpha=alpha); me.materials.append(mat)
    m = ob.modifiers.new("Screw", "SCREW"); m.axis = axis; m.steps = 64; m.render_steps = 64
    m.angle = 0.0; m.use_normal_calculate = True; m.use_smooth_shade = True; m.use_merge_vertices = True
    m.merge_threshold = 1e-4
    add_outline(ob, 0.025)
    return ob, mat
def key_screw(ob, f, ang):
    ob.modifiers["Screw"].angle = ang
    ob.keyframe_insert(data_path='modifiers["Screw"].angle', frame=f)

# ================= S5: washers around Ox =================
S = "s5_washers"
AZ = 3.5; AX0 = -1.5
ax5 = arrow("AxisX", (-3.6, 0, AZ), (3.9, 0, AZ), PAL["ink"], r=0.03, head=0.13)
show_between(ax5, s0(S), s1(S)); pop_in(ax5, st(S, 0) + 4); pop_out(ax5, s1(S) - 8)
lab("LOx", "Ox", 0.5, PAL["ink"], (4.2, 0, AZ + 0.35), st(S, 2), s1(S) - 8)
pl5 = plate("Plate5", PAL["pink"]); pl5.location = (AX0, 0, AZ)
# plate is in the XZ plane: x along the axis, z = distance from the axis
show_between(pl5, s0(S), s1(S)); pop_in(pl5, st(S, 0) + 6)
sw5, m_sw5 = sweep("Sweep5", region_pts(), "X", PAL["teal"]); sw5.location = (AX0, 0, AZ)
show_between(sw5, st(S, 2), s1(S))
fa, fb = st(S, 2) + 6, st(S, 2) + 6 + 110
key_screw(sw5, fa, 0.0); key_screw(sw5, fb, 2 * math.pi)
key_rot(pl5, fa, (0, 0, 0)); key_rot(pl5, fb, (2 * math.pi, 0, 0))
lab("Lyx", "y = x", 0.5, PAL["white"], (AX0 + 1.4, 0, AZ + 2.3), st(S, 1) + 4, st(S, 2) + 6)
lab("Lyx2", "y = x²", 0.5, PAL["white"], (AX0 + 2.6, 0, AZ + 0.6), st(S, 1) + 30, st(S, 2) + 6)
key_alpha(m_sw5, st(S, 3), 1.0); key_alpha(m_sw5, st(S, 3) + 15, 0.15)
key_alpha(m_sw5, st(S, 6), 0.15); key_alpha(m_sw5, st(S, 6) + 20, 1.0)
xw = 0.55; Ro, Ri, tw = SR * xw, SR * xw * xw, 0.22
M_WSH = toon_mat("Wsh", PAL["yellow"])
wsh = washer("Washer", Ri, Ro, -tw / 2, tw / 2, M_WSH); add_outline(wsh, 0.025)
wsh.rotation_euler = (0, math.pi / 2, 0)
W0 = Vector((AX0 + SR * xw, 0, AZ)); W1 = Vector((AX0 + 4.6, 0, AZ))
wsh.location = W0
show_between(wsh, st(S, 3) + 10, st(S, 6) + 34)
pop_in(wsh, st(S, 3) + 10)
key_loc(wsh, st(S, 3) + 30, tuple(W0)); key_loc(wsh, st(S, 3) + 70, tuple(W1))
key_loc(wsh, st(S, 6), tuple(W1)); key_loc(wsh, st(S, 6) + 26, tuple(W0)); pop_out(wsh, st(S, 6) + 28)
ar_R = arrow("ArRo", tuple(W1 + Vector((0.14, 0, 0))), tuple(W1 + Vector((0.14, 0, Ro))), PAL["orange"], r=0.045, head=0.15)
c45 = math.cos(math.radians(40)); s45 = math.sin(math.radians(40))
ar_r5 = arrow("ArRi", tuple(W1 + Vector((0.14, 0, 0))), tuple(W1 + Vector((0.14, -Ri * s45, -Ri * c45))), PAL["blue"], r=0.04, head=0.13)
for a_ in (ar_R, ar_r5):
    pop_in(a_, st(S, 4) + (0 if a_ is ar_R else 30)); pop_out(a_, st(S, 6))
lab("LRo", "R = x", 0.5, PAL["orange"], tuple(W1 + Vector((0.2, 0.9, Ro + 0.45))), st(S, 4) + 6, st(S, 6))
lab("LRi", "r = x²", 0.5, PAL["blue"], tuple(W1 + Vector((0.2, -1.2, -Ri - 0.5))), st(S, 4) + 36, st(S, 6))
lab("LWa", "π(R² − r²)·dx", 0.62, PAL["yellow"], tuple(W1 + Vector((0, 0, Ro + 1.4))), st(S, 5) + 4, st(S, 6) + 6)
lab("LV5", "V = 2π/15", 0.95, PAL["yellow"], (0, 0, AZ + 3.9), st(S, 6) + 30, s1(S) - 6)
for o in (pl5, sw5):
    pop_out(o, s1(S) - 12)
rig.key(st(S, 0), target=(0, 0, AZ), yaw=10, pitch=10, dist=14.0)
rig.key(st(S, 1) + 10, target=(0, 0, AZ + 1.2), yaw=0, pitch=6, dist=11.0)
rig.key(st(S, 2) + 60, target=(0, 0, AZ), yaw=-30, pitch=16, dist=17.0)
rig.key(st(S, 3) + 70, target=tuple(W1 + Vector((0, 0, 0.3))), yaw=62, pitch=14, dist=9.0)
rig.key(st(S, 5), target=tuple(W1 + Vector((0, 0, 0.6))), yaw=78, pitch=12, dist=8.5)
rig.key(st(S, 6) + 30, target=(0.3, 0, AZ + 0.4), yaw=40, pitch=14, dist=18.0)

# ================= S6: shells around Oy =================
S = "s6_shells"
ZB = 0.25
ay = arrow("AxisY", (0, 0, 0.02), (0, 0, 4.4), PAL["ink"], r=0.03, head=0.13)
show_between(ay, s0(S), s1(S)); pop_in(ay, st(S, 0)); pop_out(ay, s1(S) - 8)
lab("LOy", "Oy", 0.5, PAL["ink"], (0.4, 0, 4.7), st(S, 0) + 6, s1(S) - 8)
pl6 = plate("Plate6", PAL["pink"]); pl6.location = (0, 0, ZB)
show_between(pl6, s0(S), s1(S)); pop_in(pl6, st(S, 0) + 4)
sw6, m_sw6 = sweep("Sweep6", region_pts(), "Z", PAL["purple"]); sw6.location = (0, 0, ZB)
show_between(sw6, st(S, 0) + 20, st(S, 3) + 12)
fa, fb = st(S, 0) + 24, st(S, 0) + 24 + 100
key_screw(sw6, fa, 0.0); key_screw(sw6, fb, 2 * math.pi)
key_rot(pl6, fa, (0, 0, 0)); key_rot(pl6, fb, (0, 0, 2 * math.pi))
lab("Lxy", "x = √y ?", 0.7, PAL["red"], (0, 0, 5.4), st(S, 1) + 6, st(S, 2) + 4)
key_alpha(m_sw6, st(S, 2), 1.0); key_alpha(m_sw6, st(S, 2) + 15, 0.22)
xs = 0.40; dxs = 0.15
x_in, x_out = SR * xs, SR * xs + dxs
z_lo, z_hi = ZB + SR * xs * xs, ZB + SR * xs
strip_pts = [(x_in, z_lo - ZB), (x_out, z_lo - ZB), (x_out, z_hi - ZB), (x_in, z_hi - ZB)]
M_STRIP = toon_mat("Strip", PAL["orange"])
stp = box("Strip", (dxs, 0.09, z_hi - z_lo), ((x_in + x_out) / 2, 0, (z_lo + z_hi) / 2), M_STRIP); add_outline(stp, 0.02)
show_between(stp, st(S, 2), st(S, 4)); pop_in(stp, st(S, 2) + 4)
sws, _m = sweep("SweepStrip", strip_pts, "Z", PAL["orange"]); sws.location = (0, 0, ZB)
show_between(sws, st(S, 3), st(S, 4))
fa, fb = st(S, 3) + 4, st(S, 3) + 4 + 90
key_screw(sws, fa, 0.0); key_screw(sws, fb, 2 * math.pi)
piv = bpy.data.objects.new("StripPivot", None); link(piv); stp.parent = piv
key_rot(piv, fa, (0, 0, 0)); key_rot(piv, fb, (0, 0, 2 * math.pi))
# unrollable shell: stages t = 0..1, arc length preserved, point at angle 0 fixed at x = r
NC = 96; NST = 10
def shell_pos(s_arc, delta, z, t):
    r = x_in
    if t >= 0.999:
        return (r + delta, s_arc, z)
    k = (1 - t) / r; R = 1 / k
    cx = r - R
    a = s_arc * k
    return (cx + (R + delta) * math.cos(a), (R + delta) * math.sin(a), z)
def shell_verts(t):
    V = []
    for j in range(NC + 1):
        s_arc = -math.pi * x_in + 2 * math.pi * x_in * j / NC
        for (d, z) in ((0, z_lo), (dxs, z_lo), (dxs, z_hi), (0, z_hi)):
            V.append(shell_pos(s_arc, d, z, t))
    return V
SF = []
for j in range(NC):
    for q in range(4):
        a, b = j * 4 + q, j * 4 + (q + 1) % 4
        SF.append((a, b, b + 4, a + 4))
SF.append((3, 2, 1, 0)); SF.append(tuple(NC * 4 + q for q in range(4)))
shell = mesh_obj("Shell", shell_verts(0.0), SF, toon_mat("ShellM", PAL["orange"]), smooth=True, recalc=False)
bpy.context.view_layer.objects.active = shell
shell.shape_key_add(name="Basis")
for k in range(1, NST + 1):
    kb = shell.shape_key_add(name=f"t{k}")
    for i, v in enumerate(shell_verts(k / NST)):
        kb.data[i].co = v
add_outline(shell, 0.02)
show_between(shell, st(S, 4), st(S, 6))
fu0, fu1 = st(S, 4) + 6, st(S, 4) + 6 + 75
for k in range(1, NST + 1):
    kb = shell.data.shape_keys.key_blocks[f"t{k}"]
    fk = lambda kk: fu0 + (fu1 - fu0) * kk / NST
    for fr, v in ((fk(k - 1), 0.0), (fk(k), 1.0), (fk(k + 1) if k < NST else None, 0.0)):
        if fr is None: continue
        kb.value = v; kb.keyframe_insert("value", frame=fr)
    if k > 1:
        kb.value = 0.0; kb.keyframe_insert("value", frame=fk(0))
pop_out(shell, st(S, 6) - 8)
L2 = math.pi * x_in
ar_len = arrow("ArLen", (x_out + 0.05, -L2, z_hi + 0.3), (x_out + 0.05, L2, z_hi + 0.3), PAL["orange"], r=0.04, head=0.14, double=True)
ar_h = arrow("ArH", (x_out + 0.05, L2 + 0.35, z_lo), (x_out + 0.05, L2 + 0.35, z_hi), PAL["blue"], r=0.035, head=0.1, double=True)
for k, a_ in enumerate((ar_len, ar_h)):
    pop_in(a_, st(S, 5) + 6 + 25 * k); pop_out(a_, st(S, 6) - 6)
lab("Llen", "2πx", 0.6, PAL["orange"], (x_out, 0, z_hi + 0.85), st(S, 5) + 10, st(S, 6) - 6)
lab("Lh", "x − x²", 0.5, PAL["blue"], (x_out, L2 + 0.4, z_hi + 0.6), st(S, 5) + 35, st(S, 6) - 6)
lab("Ldxs", "dx", 0.5, PAL["white"], (x_out, -L2 - 0.5, z_lo - 0.1), st(S, 5) + 60, st(S, 6) - 6)
lab("LSh", "2πx·(x − x²)·dx", 0.55, PAL["yellow"], (x_out, 0, z_hi + 1.6), st(S, 5) + 80, st(S, 6) - 4)
# nested shells (onion layers)
NSH = 6; RAIN = [PAL["red"], PAL["orange"], PAL["yellow"], PAL["green"], PAL["blue"], PAL["purple"]]
for k in range(NSH):
    xa, xb = k / NSH, (k + 1) / NSH; xm = (xa + xb) / 2
    hlo, hhi = ZB + SR * xm * xm, ZB + SR * xm
    ob = washer(f"Nest{k}", SR * xa + 0.02, SR * xb - 0.02, hlo, hhi, toon_mat(f"NestM{k}", RAIN[k]))
    add_outline(ob, 0.02)
    show_between(ob, st(S, 6), s1(S))
    pop_in(ob, st(S, 6) + 4 + 5 * k)
    key_loc(ob, st(S, 6) + 40, (0, 0, 0)); key_loc(ob, st(S, 6) + 70, (0, 0, (NSH - k) * 0.45))
    key_loc(ob, st(S, 7) - 6, (0, 0, (NSH - k) * 0.45)); key_loc(ob, st(S, 7) + 16, (0, 0, 0))
    pop_out(ob, s1(S) - 12)
lab("LV6", "V = π/6", 1.0, PAL["yellow"], (0, 0, 5.2), st(S, 7) + 4, s1(S) - 6)
lab("LV6b", "vòng đệm theo y: π/6 ✓", 0.5, PAL["green"], (0, 0, 4.3), st(S, 8) + 4, s1(S) - 6)
pop_out(pl6, st(S, 2)); pop_out(sw6, st(S, 3))
rig.key(st(S, 0), target=(1.0, 0, 1.6), yaw=-10, pitch=12, dist=13.0)
rig.key(st(S, 0) + 100, target=(0.5, 0, 1.6), yaw=-50, pitch=22, dist=13.0)
rig.key(st(S, 2), target=(1.2, 0, 1.2), yaw=-25, pitch=14, dist=9.0)
rig.key(st(S, 3) + 60, target=(0.6, 0, 1.2), yaw=30, pitch=26, dist=10.0)
rig.key(st(S, 4) + 30, target=(x_out, 0, 1.4), yaw=80, pitch=14, dist=15.0)
rig.key(st(S, 5) + 40, target=(x_out, 0, 1.8), yaw=92, pitch=10, dist=16.0)
rig.key(st(S, 6) + 10, target=(0, 0, 1.8), yaw=120, pitch=14, dist=13.0)
rig.key(st(S, 7), target=(0, 0, 2.6), yaw=150, pitch=12, dist=14.0)

# ================= S7: Cavalieri and the pyramid =================
S = "s7_cavalieri"
M_COIN = toon_mat("Coin", PAL["yellow"]); M_COINR = toon_mat("CoinR", PAL["red"])
NCOIN = 16; ct = 0.17; cr_ = 0.85
for side, X in (("A", -1.9), ("B", 1.9)):
    for k in range(NCOIN):
        ob = cylinder(f"Coin{side}{k}", cr_, 0, ct, M_COINR if k == 9 else M_COIN, seg=48)
        add_outline(ob, 0.018)
        ob.location = (X, 0, k * ct)
        show_between(ob, s0(S), st(S, 3) + 12)
        drop_in(ob, st(S, 0) + 10 + 3 * k, height=4.0, dur=10)
        if side == "B":
            key_loc(ob, st(S, 1) + 30, (X, 0, k * ct))
            key_loc(ob, st(S, 1) + 75, (X + 0.75 * math.sin(math.pi * k / (NCOIN - 1)) - 0.15 * k / NCOIN, 0, k * ct))
        pop_out(ob, st(S, 3) + 4)
lab("LSame", "cùng diện tích", 0.5, PAL["red"], (0, -0.6, 9 * ct + 0.1), st(S, 2) + 4, st(S, 3))
lab("LCav", "Cavalieri", 0.9, PAL["yellow"], (0, 0, 4.0), st(S, 2) + 50, st(S, 3) + 2)
PH, PA = 4.2, 3.2
NSL = 10
for k in range(1, NSL + 1):
    xk = k * PH / NSL; side = PA * xk / PH
    z1 = PH - xk + PH / NSL; z0 = PH - xk
    ob = box(f"Slab{k}", (side, side, z1 - z0), (0, 0, (z0 + z1) / 2), toon_mat(f"SlabM{k}", PAL["red"] if k == 6 else PAL["orange"]))
    add_outline(ob, 0.02)
    show_between(ob, st(S, 3), s1(S))
    pop_in(ob, st(S, 3) + 8 + 4 * k)
    pop_out(ob, s1(S) - 12)
PV = [(-PA / 2, -PA / 2, 0), (PA / 2, -PA / 2, 0), (PA / 2, PA / 2, 0), (-PA / 2, PA / 2, 0), (0, 0, PH)]
pyr = mesh_obj("Pyr", PV, [(3, 2, 1, 0), (0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)],
               toon_mat("PyrM", PAL["glass"], alpha=0.3), smooth=False)
add_outline(pyr, 0.025)
show_between(pyr, st(S, 4), s1(S)); pop_in(pyr, st(S, 4)); pop_out(pyr, s1(S) - 12)
lab("LAx", "A(x)", 0.6, PAL["red"], (2.2, -0.6, PH - 0.6 * PH + 0.2), st(S, 4) + 8, s1(S) - 8)
lab("LVA", "V = ∫ A(x) dx", 0.7, PAL["yellow"], (0, 0, PH + 1.1), st(S, 4) + 40, st(S, 5) + 4)
lab("LVP", "V = a²h/3", 0.9, PAL["yellow"], (0, 0, PH + 1.1), st(S, 5) + 8, s1(S) - 6)
ar_hp = arrow("ArHp", (PA / 2 + 0.6, -PA / 2, 0.02), (PA / 2 + 0.6, -PA / 2, PH), PAL["blue"], r=0.035, head=0.12, double=True)
ar_ap = arrow("ArAp", (-PA / 2, -PA / 2 - 0.4, 0.05), (PA / 2, -PA / 2 - 0.4, 0.05), PAL["blue"], r=0.035, head=0.12, double=True)
for a_ in (ar_hp, ar_ap):
    pop_in(a_, st(S, 5) + 10); pop_out(a_, s1(S) - 10)
lab("Lhp", "h", 0.6, PAL["blue"], (PA / 2 + 1.0, -PA / 2, PH / 2), st(S, 5) + 14, s1(S) - 10)
lab("Lap", "a", 0.6, PAL["blue"], (0, -PA / 2 - 0.9, 0.3), st(S, 5) + 14, s1(S) - 10)
rig.key(st(S, 0), target=(0, 0, 1.4), yaw=-20, pitch=14, dist=12.0)
rig.key(st(S, 1) + 60, target=(0, 0, 1.4), yaw=10, pitch=10, dist=10.5)
rig.key(st(S, 2) + 30, target=(0, 0, 1.6), yaw=-15, pitch=8, dist=9.5)
rig.key(st(S, 3) + 30, target=(0, 0, 2.2), yaw=25, pitch=18, dist=14.0)
rig.key(st(S, 4) + 20, target=(0.6, 0, 2.2), yaw=45, pitch=14, dist=12.0)
rig.key(st(S, 5) + 20, target=(0, 0, 2.6), yaw=20, pitch=16, dist=15.0)

# ================= S8: summary + puzzle =================
S = "s8_summary"
IX = [-4.2, -1.4, 1.4, 4.2]
icons = []
ic = cylinder("IcDisc", 0.9, 0.0, 0.3, toon_mat("IcDiscM", PAL["water"])); icons.append(ic)
ic = washer("IcWsh", 0.45, 0.95, 0.0, 0.3, toon_mat("IcWshM", PAL["teal"])); icons.append(ic)
ic = washer("IcShell", 0.75, 0.9, 0.0, 1.2, toon_mat("IcShellM", PAL["orange"])); icons.append(ic)
ic = box("IcSlab", (1.5, 1.5, 0.3), (0, 0, 0.15), toon_mat("IcSlabM", PAL["pink"])); icons.append(ic)
for k, ob in enumerate(icons):
    add_outline(ob, 0.025)
    ob.location = (IX[k], 0, ob.location.z + 0.02)
    show_between(ob, s0(S), st(S, 5) + 20)
    pop_in(ob, st(S, 0) + 8 + 6 * k)
    key_rot(ob, s0(S), (0, 0, 0)); key_rot(ob, st(S, 5), (0, 0, math.radians(200)))
    pop_out(ob, st(S, 5) + 6)
FORM = ["πf²·dx", "π(R² − r²)·dx", "2πx·h·dx", "A(x)·dx"]
NAMES = ["đĩa", "vòng đệm", "vỏ trụ", "lát cắt"]
for k in range(4):
    lab(f"LN{k}", NAMES[k], 0.5, PAL["white"], (IX[k], 0, 2.0), st(S, 1 + k), st(S, 5), font_path=FONT_MATH)
    lab(f"LF{k}", FORM[k], 0.45, PAL["yellow"], (IX[k], 0, 2.8), st(S, 1 + k) + 8, st(S, 5))
lab("LIdea", "cắt mỏng → cộng lại", 0.8, PAL["white"], (0, 0, 4.4), st(S, 0) + 20, st(S, 1))
rig.key(st(S, 0), target=(0, 0, 1.6), yaw=-5, pitch=10, dist=24.0)
for k in range(4):
    rig.key(st(S, 1 + k) + 10, target=(IX[k], 0, 2.0), yaw=-10 + 6 * k, pitch=14, dist=8.5)
# puzzle: sphere sliced into discs
RS = 1.6; NSP = 12
M_SP1 = toon_mat("Sp1", PAL["orange"]); M_SP2 = toon_mat("Sp2", PAL["yellow"])
for k in range(NSP):
    za = -RS + 2 * RS * k / NSP; zb = za + 2 * RS / NSP
    zm = (za + zb) / 2; rr = math.sqrt(max(RS * RS - zm * zm, 0.01))
    ob = cylinder(f"SpD{k}", rr, za + RS + 0.05, zb + RS + 0.05, M_SP1 if k % 2 else M_SP2, seg=56)
    add_outline(ob, 0.02)
    show_between(ob, st(S, 5), s1(S) + 30)
    pop_in(ob, st(S, 5) + 8 + 3 * k)
    key_loc(ob, st(S, 5) + 60, (0, 0, 0)); key_loc(ob, st(S, 5) + 95, (0, 0, k * 0.22))
sph = None
lab("LSph", "V = 4/3·πR³ ?", 0.75, PAL["yellow"], (0, 0, 5.6), st(S, 5) + 30, None)
lab("LCmt", "bình luận nhé!", 0.6, PAL["white"], (0, 0, 6.5), st(S, 6) + 6, None)
rig.key(st(S, 5) + 10, target=(0, 0, 2.4), yaw=10, pitch=16, dist=13.0)
rig.key(sc.frame_end, target=(0, 0, 3.0), yaw=60, pitch=18, dist=14.0)

smooth_all()
from bpy_extras.object_utils import world_to_camera_view
for L in LABELS:
    mid = L["f_in"] + 15
    sc.frame_set(min(max(mid, 1), sc.frame_end))
    co = world_to_camera_view(sc, CAM, Vector(L["loc"]))
    L["sx"], L["sy"] = round(co.x, 4), round(1 - co.y, 4)
json.dump(LABELS, open(os.path.join(HERE, "labels.json"), "w"), ensure_ascii=False, indent=1)
print("LABELS", len(LABELS))
os.makedirs(os.path.join(HERE, "media"), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "media", "volume_toon.blend"))
print("FRAMES", sc.frame_end)

