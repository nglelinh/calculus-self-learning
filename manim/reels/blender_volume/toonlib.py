# Toon / cel-shaded helpers for headless Blender reels (Blender 4.5, EEVEE).
# Look: flat matte colours, hard sun shadows, black inverted-hull outlines,
# bouncy 3D labels, moving camera. Import from a scene script run with
#   blender -b -P scene.py -- [args]
import bpy, bmesh, math
from mathutils import Vector, Euler

FONT_BOLD = "/usr/share/fonts/truetype/lato/Lato-Black.ttf"
FONT_MATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAL = dict(
    bg=(0.80, 0.90, 0.97), table=(0.95, 0.78, 0.55), table_dark=(0.72, 0.50, 0.32),
    water=(0.25, 0.62, 0.98), glass=(0.85, 0.95, 1.0), orange=(1.0, 0.55, 0.12),
    red=(0.95, 0.18, 0.18), blue=(0.15, 0.45, 1.0), green=(0.25, 0.80, 0.35),
    yellow=(1.0, 0.85, 0.15), purple=(0.62, 0.38, 0.95), white=(1, 1, 1),
    ink=(0.03, 0.03, 0.05), pink=(1.0, 0.45, 0.65), teal=(0.15, 0.75, 0.72),
)

def srgb(c):
    # palette values are written as sRGB-ish; convert to linear for the shader
    def f(x):
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return tuple(f(x) for x in c[:3])

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def setup_render(w=1080, h=1920, fps=30, samples=8, bg=PAL["bg"], outline_px=0):
    sc = bpy.context.scene
    try:
        sc.render.engine = "BLENDER_EEVEE_NEXT"
    except TypeError:
        sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = w, h
    sc.render.resolution_percentage = 100
    sc.render.fps = fps
    sc.eevee.taa_render_samples = samples
    try:
        sc.eevee.use_shadows = True
        sc.eevee.shadow_ray_count = 1
        sc.eevee.shadow_step_count = 4
    except Exception:
        pass
    sc.view_settings.view_transform = "Standard"   # keep flat colours flat
    sc.view_settings.look = "None"
    world = bpy.data.worlds.new("W"); sc.world = world
    world.use_nodes = True
    bgn = world.node_tree.nodes["Background"]
    bgn.inputs[0].default_value = (*srgb(bg), 1)
    bgn.inputs[1].default_value = 1.0
    if outline_px:
        sc.render.use_freestyle = True
        sc.render.line_thickness_mode = "ABSOLUTE"
        sc.render.line_thickness = outline_px
    return sc

def set_output_video(path, crf="HIGH"):
    sc = bpy.context.scene
    sc.render.filepath = path
    im = sc.render.image_settings
    im.file_format = "FFMPEG"
    sc.render.ffmpeg.format = "MPEG4"
    sc.render.ffmpeg.codec = "H264"
    sc.render.ffmpeg.constant_rate_factor = crf
    sc.render.ffmpeg.ffmpeg_preset = "GOOD"
    sc.render.ffmpeg.audio_codec = "NONE"

def set_output_png(path):
    sc = bpy.context.scene
    sc.render.filepath = path
    sc.render.image_settings.file_format = "PNG"

# ---------- materials ----------
_OUTLINE = None
def outline_mat():
    global _OUTLINE
    if _OUTLINE is None:
        m = bpy.data.materials.new("Outline"); m.use_nodes = True
        nt = m.node_tree; nt.nodes.clear()
        o = nt.nodes.new("ShaderNodeOutputMaterial")
        e = nt.nodes.new("ShaderNodeEmission")
        e.inputs[0].default_value = (*srgb(PAL["ink"]), 1)
        nt.links.new(e.outputs[0], o.inputs[0])
        m.use_backface_culling = True
        try:
            m.use_backface_culling_shadow = True
        except Exception:
            pass
        _OUTLINE = m
    return _OUTLINE

def toon_mat(name, color, alpha=1.0, shade=(0.62, 0.66, 0.82), mid=0.30, emit=1.0):
    """Two-band cel shading: lit side = colour, shadow side = colour * shade tint.
    alpha < 1 makes it see-through (x-ray look); the alpha input is keyframable via
    mat.node_tree.nodes['Alpha'].inputs[0]."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    out = N.new("ShaderNodeOutputMaterial")
    dif = N.new("ShaderNodeBsdfDiffuse"); dif.inputs[0].default_value = (1, 1, 1, 1)
    s2r = N.new("ShaderNodeShaderToRGB")
    ramp = N.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
    cr.interpolation = "CONSTANT"
    cr.elements[0].position = 0.0; cr.elements[0].color = (*shade, 1)
    cr.elements[1].position = mid; cr.elements[1].color = (1, 1, 1, 1)
    hi = cr.elements.new(0.92); hi.color = (1.12, 1.12, 1.12, 1)
    col = N.new("ShaderNodeRGB"); col.name = "Base"; col.outputs[0].default_value = (*srgb(color), 1)
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"
    mix.inputs[0].default_value = 1.0
    em = N.new("ShaderNodeEmission"); em.inputs[1].default_value = emit
    L.new(dif.outputs[0], s2r.inputs[0]); L.new(s2r.outputs[0], ramp.inputs[0])
    L.new(col.outputs[0], mix.inputs[6]); L.new(ramp.outputs[0], mix.inputs[7])
    L.new(mix.outputs[2], em.inputs[0])
    tr = N.new("ShaderNodeBsdfTransparent")
    ms = N.new("ShaderNodeMixShader")
    a = N.new("ShaderNodeValue"); a.name = "Alpha"; a.outputs[0].default_value = alpha
    L.new(a.outputs[0], ms.inputs[0]); L.new(tr.outputs[0], ms.inputs[1]); L.new(em.outputs[0], ms.inputs[2])
    L.new(ms.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = "BLENDED" if alpha < 1 else "DITHERED"
    except Exception:
        m.blend_method = "BLEND" if alpha < 1 else "OPAQUE"
    return m

def flat_mat(name, color, alpha=1.0):
    """Unlit flat colour (labels, arrows, captions)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear(); N, L = nt.nodes, nt.links
    out = N.new("ShaderNodeOutputMaterial")
    em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (*srgb(color), 1)
    tr = N.new("ShaderNodeBsdfTransparent"); ms = N.new("ShaderNodeMixShader")
    a = N.new("ShaderNodeValue"); a.name = "Alpha"; a.outputs[0].default_value = alpha
    L.new(a.outputs[0], ms.inputs[0]); L.new(tr.outputs[0], ms.inputs[1]); L.new(em.outputs[0], ms.inputs[2])
    L.new(ms.outputs[0], out.inputs[0])
    try:
        m.surface_render_method = "BLENDED" if alpha < 1 else "DITHERED"
    except Exception:
        pass
    return m

def key_alpha(mat, frame, value):
    n = mat.node_tree.nodes["Alpha"].outputs[0]
    n.default_value = value
    n.keyframe_insert("default_value", frame=frame)
    if value < 1:
        try:
            mat.surface_render_method = "BLENDED"
        except Exception:
            pass

# ---------- objects ----------
def link(obj, coll=None):
    (coll or bpy.context.scene.collection).objects.link(obj)
    return obj

def mesh_obj(name, verts, faces, mat=None, smooth=True, recalc=True, coll=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
    if recalc:
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
    me.update()
    ob = bpy.data.objects.new(name, me); link(ob, coll)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if mat:
        me.materials.append(mat)
    return ob

def lathe(name, prof, seg=72, mat=None, closed=False, cap_ends=True, coll=None):
    """Revolve profile [(r, z), ...] around the Z axis.
    closed=True joins the last profile point back to the first (ring-like solids)."""
    V, F = [], []
    n = len(prof)
    for (r, z) in prof:
        for j in range(seg):
            a = 2 * math.pi * j / seg
            V.append((r * math.cos(a), r * math.sin(a), z))
    rows = n if closed else n - 1
    for i in range(rows):
        i2 = (i + 1) % n
        for j in range(seg):
            j2 = (j + 1) % seg
            F.append((i * seg + j, i * seg + j2, i2 * seg + j2, i2 * seg + j))
    if not closed and cap_ends:
        if prof[0][0] > 1e-6:
            F.append(tuple(range(seg))[::-1])
        if prof[-1][0] > 1e-6:
            F.append(tuple((n - 1) * seg + j for j in range(seg)))
    return mesh_obj(name, V, F, mat, coll=coll)

def cylinder(name, r, z0, z1, mat=None, seg=72, coll=None):
    return lathe(name, [(r, z0), (r, z1)], seg, mat, coll=coll)

def washer(name, r_in, r_out, z0, z1, mat=None, seg=72, coll=None):
    return lathe(name, [(r_in, z0), (r_out, z0), (r_out, z1), (r_in, z1)], seg, mat, closed=True, coll=coll)

def box(name, size, loc=(0, 0, 0), mat=None, coll=None):
    sx, sy, sz = [s / 2 for s in size]
    V = [(-sx, -sy, -sz), (sx, -sy, -sz), (sx, sy, -sz), (-sx, sy, -sz),
         (-sx, -sy, sz), (sx, -sy, sz), (sx, sy, sz), (-sx, sy, sz)]
    F = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    ob = mesh_obj(name, V, F, mat, smooth=False, coll=coll)
    ob.location = loc
    return ob

def add_outline(ob, thick=0.025):
    """Inverted-hull outline: a slightly larger flipped shell, front faces culled."""
    ob.data.materials.append(outline_mat())
    mod = ob.modifiers.new("Outline", "SOLIDIFY")
    mod.thickness = thick
    mod.offset = 1.0
    mod.use_flip_normals = True
    mod.use_rim = False
    mod.material_offset = len(ob.data.materials) - 1
    mod.use_even_offset = True
    return ob

def table(z=0.0, w=9.0, d=6.0, coll=None):
    top = box("TableTop", (w, d, 0.35), (0, 0, z - 0.175), toon_mat("Table", PAL["table"]), coll=coll)
    add_outline(top, 0.03)
    legs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            lg = box("Leg", (0.35, 0.35, 4.0), (sx * (w / 2 - 0.5), sy * (d / 2 - 0.5), z - 2.35),
                     toon_mat("Leg", PAL["table_dark"]), coll=coll)
            add_outline(lg, 0.03); legs.append(lg)
    return top

def floor(z=-4.35, size=60, color=(0.70, 0.82, 0.92)):
    f = box("Floor", (size, size, 0.1), (0, 0, z - 0.05), toon_mat("Floor", color, shade=(0.75, 0.78, 0.9)))
    return f

def sun(direction=(-0.45, -0.35, -0.82), energy=4.0, angle_deg=1.0):
    ld = bpy.data.lights.new("Sun", "SUN"); ld.energy = energy
    ld.angle = math.radians(angle_deg)
    try:
        ld.use_shadow = True
    except Exception:
        pass
    ob = bpy.data.objects.new("Sun", ld); link(ob)
    ob.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler()
    return ob

# ---------- text ----------
_FONTS = {}
def font(path):
    if path not in _FONTS:
        _FONTS[path] = bpy.data.fonts.load(path)
    return _FONTS[path]

def label(name, body, size=0.6, color=PAL["white"], loc=(0, 0, 0), font_path=FONT_BOLD,
          extrude=0.06, outline=True, face_cam=None, coll=None, align="CENTER"):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body; cu.font = font(font_path); cu.size = size
    cu.align_x = align; cu.align_y = "CENTER"
    cu.extrude = extrude
    cu.bevel_depth = 0.0
    ob = bpy.data.objects.new(name, cu); link(ob, coll)
    ob.location = loc
    cu.materials.append(flat_mat(name + "M", color))
    if outline:
        # dark rim = 8 shifted copies of the glyphs behind the text (Blender's font offset
        # fills counters and accents, so it is not used)
        cu2 = cu.copy(); cu2.offset = 0.0; cu2.extrude = 0.0
        cu2.materials.clear(); cu2.materials.append(flat_mat(name + "Rim", PAL["ink"]))
        sh = size * 0.055
        for k in range(8):
            ang = 2 * math.pi * k / 8
            rim = bpy.data.objects.new(name + f"Rim{k}", cu2); link(rim, coll)
            rim.parent = ob
            rim.location = (sh * math.cos(ang), sh * math.sin(ang) - size * 0.02, -0.04)
    if face_cam is not None:
        c = ob.constraints.new("COPY_ROTATION"); c.target = face_cam
    return ob

# ---------- arrows ----------
def arrow(name, p0, p1, color=PAL["blue"], r=0.06, head=0.22, coll=None, double=False):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0; L = d.length
    seg = 24
    hl = min(head * 1.6, L * 0.45)
    prof = [(0, 0), (r, 0), (r, L - hl), (head, L - hl), (0, L)]
    if double:
        prof = [(0, 0), (head, hl), (r, hl), (r, L - hl), (head, L - hl), (0, L)]
    ob = lathe(name, prof, seg, toon_mat(name + "M", color), cap_ends=False, coll=coll)
    for p in ob.data.polygons:
        p.use_smooth = False
    add_outline(ob, 0.02)
    ob.location = p0
    ob.rotation_mode = "QUATERNION"
    ob.rotation_quaternion = d.normalized().to_track_quat("Z", "Y")
    return ob

# ---------- animation helpers ----------
def key_scale(ob, frame, s):
    ob.scale = (s, s, s) if isinstance(s, (int, float)) else s
    ob.keyframe_insert("scale", frame=frame)

def pop_in(ob, f, dur=10, final=1.0):
    """Scale 0 -> overshoot -> settle (bouncy drop-in)."""
    if isinstance(final, (int, float)):
        final = (final, final, final)
    fx = Vector(final)
    for df, k in ((-1, 0.0), (0, 0.0), (dur * 0.55, 1.22), (dur * 0.8, 0.92), (dur, 1.0)):
        key_scale(ob, f + df, tuple(fx * k))

def pop_out(ob, f, dur=8, final=1.0):
    if isinstance(final, (int, float)):
        final = (final, final, final)
    fx = Vector(final)
    for df, k in ((0, 1.0), (dur * 0.35, 1.12), (dur, 0.0)):
        key_scale(ob, f + df, tuple(fx * k))

def drop_in(ob, f, height=2.0, dur=12):
    z = ob.location.z
    for df, dz in ((-1, height), (0, height), (dur * 0.6, -0.15), (dur * 0.8, 0.06), (dur, 0.0)):
        ob.location.z = z + dz; ob.keyframe_insert("location", index=2, frame=f + df)
    ob.location.z = z

def show_between(ob, f_on, f_off=None):
    """Hide in render/viewport outside [f_on, f_off)."""
    def k(frame, hidden):
        ob.hide_render = hidden; ob.hide_viewport = hidden
        ob.keyframe_insert("hide_render", frame=frame)
        ob.keyframe_insert("hide_viewport", frame=frame)
        for ch in ob.children:
            ch.hide_render = hidden; ch.keyframe_insert("hide_render", frame=frame)
    k(0, True)
    k(f_on, False)
    if f_off is not None:
        k(f_off, True)

def key_loc(ob, frame, loc):
    ob.location = loc; ob.keyframe_insert("location", frame=frame)

def key_rot(ob, frame, rot):
    ob.rotation_euler = rot; ob.keyframe_insert("rotation_euler", frame=frame)

def all_fcurves(action):
    fcs = []
    try:
        for layer in action.layers:
            for strip in layer.strips:
                for bag in strip.channelbags:
                    fcs.extend(bag.fcurves)
    except Exception:
        pass
    if not fcs:
        try:
            fcs = list(action.fcurves)
        except Exception:
            pass
    return fcs

def smooth_all():
    # Bezier with auto-clamped handles = smooth eases; constant for visibility; linear for shape keys
    for a in bpy.data.actions:
        for fc in all_fcurves(a):
            dp = fc.data_path
            for kp in fc.keyframe_points:
                if dp.startswith("hide"):
                    kp.interpolation = "CONSTANT"
                elif "key_blocks" in dp:
                    kp.interpolation = "LINEAR"
                else:
                    kp.interpolation = "BEZIER"
                    kp.handle_left_type = kp.handle_right_type = "AUTO_CLAMPED"
            fc.update()

# ---------- camera rig ----------
class CamRig:
    """Camera on a boom: pivot empty (target) -> yaw/pitch -> distance.
    Keyframe target, yaw, pitch, dist, lens; the camera never has to stop."""
    def __init__(self, lens=40):
        self.pivot = bpy.data.objects.new("CamPivot", None); link(self.pivot)
        self.pivot.rotation_mode = "XYZ"
        cd = bpy.data.cameras.new("Cam"); cd.lens = lens; cd.clip_end = 400
        self.cam = bpy.data.objects.new("Cam", cd); link(self.cam)
        self.cam.parent = self.pivot
        bpy.context.scene.camera = self.cam
    def key(self, frame, target=None, yaw=None, pitch=None, dist=None, lens=None):
        p, c = self.pivot, self.cam
        if target is not None:
            p.location = target; p.keyframe_insert("location", frame=frame)
        if yaw is not None or pitch is not None:
            e = p.rotation_euler
            if pitch is not None: e.x = math.radians(90 - pitch)
            if yaw is not None: e.z = math.radians(yaw)
            p.keyframe_insert("rotation_euler", frame=frame)
        if dist is not None:
            c.location = (0, 0, dist); c.keyframe_insert("location", frame=frame)
        if lens is not None:
            c.data.lens = lens; c.data.keyframe_insert("lens", frame=frame)


