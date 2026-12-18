"""Reel calc-0201-non-differentiable-zoom (Bài 02_01):
Phóng to vô hạn: Khi nào hàm liên tục nhưng không khả vi?

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from manim import *

from common import FONT, GOLD, DIM, BLUE, GREEN, RED, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0201_non_differentiable_zoom import SEGMENTS

# ── 9:16 @ 24fps ──────────────────────────────────────────────────────────
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0201_nd")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

# ── Plot window geometry (keeps y < -5.0 completely clear) ────────────────
HW, HH, PY = 3.55, 3.05, 1.35   # x ∈ [-3.55, 3.55], y ∈ [-1.70, 4.40]
CARD_BG = "#101628"
GRID_MAJ = "#364673"
GRID_MIN = "#222d4d"
CYAN = "#38bdf8"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"
AMBER = "#f5c542"

# ── Mathematical verification ─────────────────────────────────────────────
# 1. y = x^2 at x=1: f(1)=1, f'(1)=2
assert abs((1.001**2 - 1.0) / 0.001 - 2.0) < 0.002
# 2. y = |x| at x=0: left slope -1, right slope +1
assert (abs(-0.01) - 0) / (-0.01) == -1.0
assert (abs(0.01) - 0) / 0.01 == 1.0
# 3. y = |x|^(2/3): slope at x=1e-6 is 100
assert abs((1e-6)**(2 / 3) / 1e-6 - 100.0) < 1e-6
# 4. y = x^(1/3): slope at x=1e-6 is 10000
assert abs((1e-6)**(1 / 3) / 1e-6 - 10000.0) < 1e-3
# 5. y = x sin(1/x): secant slope from 0 is sin(1/x) ∈ [-1, 1]
assert abs(math.sin(1.0 / (2.0 / math.pi)) - 1.0) < 1e-9


def nice_step(span: float, target: float = 5.0) -> float:
    raw = span / target
    if raw <= 0:
        return 1.0
    p = 10.0 ** math.floor(math.log10(raw))
    m = raw / p
    if m < 1.5:
        return 1.0 * p
    if m < 3.5:
        return 2.0 * p
    if m < 7.5:
        return 5.0 * p
    return 10.0 * p


def safe_clear(group: VGroup):
    """Avoid Manim 0.22 Cairo ghosting when rebuilding VGroup children."""
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class NonDifferentiableZoom(Scene):
    def _load_timeline(self):
        if TIMELINE_PATH.exists():
            self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
        else:
            self._durs = {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 10.0))
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 0.85):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    # ── Coordinate mapping inside plot box ────────────────────────────────
    def to_pt(self, x: float, y: float, cx: float, cy: float, half_x: float, half_y: float):
        sx = ((x - cx) / half_x) * HW
        sy = PY + ((y - cy) / half_y) * HH
        return np.array([sx, sy, 0.0])

    def build_grid(self, cx: float, cy: float, half_x: float, half_y: float) -> VGroup:
        g = VGroup()
        step_x = nice_step(2 * half_x, 5.0)
        step_y = nice_step(2 * half_y, 5.0)
        xmin, xmax = cx - half_x, cx + half_x
        ymin, ymax = cy - half_y, cy + half_y

        # Minor grid (divide by 5)
        for is_x, step, lo, hi in ((True, step_x / 5, xmin, xmax), (False, step_y / 5, ymin, ymax)):
            k0 = math.ceil(lo / step)
            k1 = math.floor(hi / step)
            for k in range(k0, k1 + 1):
                val = k * step
                if is_x:
                    p1 = self.to_pt(val, ymin, cx, cy, half_x, half_y)
                    p2 = self.to_pt(val, ymax, cx, cy, half_x, half_y)
                else:
                    p1 = self.to_pt(xmin, val, cx, cy, half_x, half_y)
                    p2 = self.to_pt(xmax, val, cx, cy, half_x, half_y)
                g.add(Line(p1, p2, stroke_color=GRID_MIN, stroke_width=0.8, stroke_opacity=0.65))

        # Major grid
        for is_x, step, lo, hi in ((True, step_x, xmin, xmax), (False, step_y, ymin, ymax)):
            k0 = math.ceil(lo / step)
            k1 = math.floor(hi / step)
            for k in range(k0, k1 + 1):
                val = k * step
                if is_x:
                    p1 = self.to_pt(val, ymin, cx, cy, half_x, half_y)
                    p2 = self.to_pt(val, ymax, cx, cy, half_x, half_y)
                else:
                    p1 = self.to_pt(xmin, val, cx, cy, half_x, half_y)
                    p2 = self.to_pt(xmax, val, cx, cy, half_x, half_y)
                g.add(Line(p1, p2, stroke_color=GRID_MAJ, stroke_width=1.4, stroke_opacity=0.85))

        # Axes if inside view
        if xmin <= 0 <= xmax:
            g.add(Line(
                self.to_pt(0, ymin, cx, cy, half_x, half_y),
                self.to_pt(0, ymax, cx, cy, half_x, half_y),
                stroke_color="#7c8db5", stroke_width=2.2,
            ))
        if ymin <= 0 <= ymax:
            g.add(Line(
                self.to_pt(xmin, 0, cx, cy, half_x, half_y),
                self.to_pt(xmax, 0, cx, cy, half_x, half_y),
                stroke_color="#7c8db5", stroke_width=2.2,
            ))
        return g

    def build_curve(self, func, cx, cy, half_x, half_y, color=CYAN, width=4.2, n_pts=420) -> VGroup:
        xs = np.linspace(cx - half_x, cx + half_x, n_pts)
        ymin, ymax = cy - half_y, cy + half_y
        seg_pts = []
        g = VGroup()
        for x in xs:
            y = func(x)
            if y is None or not math.isfinite(y) or y < ymin - 0.15 * half_y or y > ymax + 0.15 * half_y:
                if len(seg_pts) >= 2:
                    vm = VMobject(stroke_color=color, stroke_width=width)
                    vm.set_points_as_corners(seg_pts)
                    g.add(vm)
                seg_pts = []
            else:
                yc = max(ymin, min(ymax, y))
                seg_pts.append(self.to_pt(x, yc, cx, cy, half_x, half_y))
        if len(seg_pts) >= 2:
            vm = VMobject(stroke_color=color, stroke_width=width)
            vm.set_points_as_corners(seg_pts)
            g.add(vm)
        return g

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=40, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_info_card(self, line1: str, line2: str, accent=CYAN):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.6, height=1.75,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=accent, stroke_width=2.2,
        ).move_to([0, -3.25, 0])
        t1 = Text(line1, font=FONT, font_size=30, color=accent)
        fitw(t1, 7.1)
        t1.move_to([0, -2.88, 0])
        t2 = Text(line2, font=FONT, font_size=24, color="#e2e8f0")
        fitw(t2, 7.1)
        t2.move_to([0, -3.60, 0])
        return VGroup(box, t1, t2)

    def construct(self):
        self._load_timeline()
        add_bg(self)

        # Subtle top-right watermark
        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Liên tục nhưng\nkhông khả vi?", font=TITLE_FONT, font_size=56, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.8, 0])
        h_sub = Text("Phóng to vô hạn tại một điểm", font=FONT, font_size=28, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        # Mini animated preview: smooth vs sharp corner
        preview_box = RoundedRectangle(
            corner_radius=0.25, width=7.4, height=4.0,
            fill_color=CARD_BG, fill_opacity=0.88, stroke_color="#3b4d7a", stroke_width=2.0,
        ).move_to([0, -0.75, 0])

        xs_p = np.linspace(-1.3, 1.3, 100)
        smooth_pts = [np.array([-1.8 + x * 1.1, -1.5 + 0.55 * x * x, 0]) for x in xs_p]
        sharp_pts = [np.array([1.8 + x * 1.1, -1.5 + 0.85 * abs(x), 0]) for x in xs_p]
        c_smooth = VMobject(stroke_color=EMERALD, stroke_width=4.5).set_points_as_corners(smooth_pts)
        c_sharp = VMobject(stroke_color=ROSE, stroke_width=4.5).set_points_as_corners(sharp_pts)
        lbl_s = Text("Khả vi (phẳng dần)", font=FONT, font_size=23, color=EMERALD).move_to([-1.8, -2.25, 0])
        lbl_k = Text("Gãy góc (vẫn nhọn)", font=FONT, font_size=23, color=ROSE).move_to([1.8, -2.25, 0])
        mag_ring = Circle(radius=0.72, stroke_color=AMBER, stroke_width=3.2).move_to([1.8, -1.35, 0])
        mag_handle = Line(mag_ring.get_corner(DR) + np.array([-0.15, 0.15, 0]),
                          mag_ring.get_corner(DR) + np.array([0.45, -0.45, 0]),
                          stroke_color=AMBER, stroke_width=5.0)
        mag = VGroup(mag_ring, mag_handle)

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(preview_box), Create(c_smooth), Create(c_sharp), FadeIn(lbl_s), FadeIn(lbl_k), run_time=1.4)
        self.play(FadeIn(mag, scale=0.8), run_time=0.6)
        self.play(mag.animate.move_to([-1.8, -1.35, 0]), run_time=1.8, rate_func=smooth)
        self.play(mag.animate.move_to([1.8, -1.35, 0]), run_time=1.8, rate_func=smooth)
        self.end_seg(pad=2.35)

        intro_all = VGroup(h_title, h_sub, preview_box, c_smooth, c_sharp, lbl_s, lbl_k, mag)
        self.play(FadeOut(intro_all), run_time=0.6)

        # ── SHARED PLOT STAGE ─────────────────────────────────────────────
        plot_bg = RoundedRectangle(
            corner_radius=0.22, width=2 * HW + 0.12, height=2 * HH + 0.12,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, PY, 0])

        zoom_badge_bg = RoundedRectangle(
            corner_radius=0.14, width=1.85, height=0.58,
            fill_color="#172038", fill_opacity=0.95, stroke_color=AMBER, stroke_width=1.8,
        ).move_to([HW - 1.05, PY + HH - 0.42, 0])
        zoom_badge_bg.set_z_index(20)

        self.play(FadeIn(plot_bg), FadeIn(zoom_badge_bg), run_time=0.5)

        # Helper to run a live zoom demo
        def run_zoom_scene(
            title_str: str,
            sub_str: str,
            func,
            cx: float,
            cy: float,
            base_hx: float,
            base_hy: float,
            curve_color: str,
            extra_fn,
            card1_lines: tuple[str, str, str],
            seg_intro: str,
            seg_zoom: str,
            card2_lines: tuple[str, str, str] | None = None,
            seg_verdict: str | None = None,
            max_zoom: float = 100.0,
            prev_header=None,
            prev_card=None,
        ):
            hdr = self.make_header(title_str, sub_str)
            card = self.make_info_card(*card1_lines)

            log_z = ValueTracker(0.0)
            world = VGroup()
            badge_grp = VGroup()
            badge_grp.set_z_index(25)

            def update_world(mob):
                safe_clear(mob)
                z = math.exp(log_z.get_value())
                hx = base_hx / z
                hy = base_hy / z
                mob.add(self.build_grid(cx, cy, hx, hy))
                mob.add(self.build_curve(func, cx, cy, hx, hy, color=curve_color, width=4.4))
                if extra_fn is not None:
                    ext = extra_fn(cx, cy, hx, hy, z)
                    if ext is not None:
                        mob.add(ext)
                dot = Dot(self.to_pt(cx, cy, cx, cy, hx, hy), radius=0.09, color=AMBER)
                halo = Circle(radius=0.18, stroke_color=AMBER, stroke_width=2.0, stroke_opacity=0.65).move_to(dot.get_center())
                mob.add(halo, dot)

            def update_badge(mob):
                safe_clear(mob)
                z = math.exp(log_z.get_value())
                txt = f"×{z:.0f}" if z >= 9.5 else f"×{z:.1f}"
                t = Text(txt, font=FONT, font_size=26, color=AMBER).move_to(zoom_badge_bg.get_center())
                t.set_z_index(30)
                mob.add(t)

            world.add_updater(update_world)
            badge_grp.add_updater(update_badge)
            update_world(world)
            update_badge(badge_grp)

            # Intro beat
            self.start_seg(seg_intro)
            anims = [FadeIn(world), FadeIn(badge_grp)]
            if prev_header is not None:
                anims.append(ReplacementTransform(prev_header, hdr))
            else:
                anims.append(FadeIn(hdr))
            if prev_card is not None:
                anims.append(ReplacementTransform(prev_card, card))
            else:
                anims.append(FadeIn(card))
            self.play(*anims, run_time=0.8)

            if seg_zoom is None:
                # Zoom happens inside seg_intro itself
                self.play(log_z.animate.set_value(math.log(5.0)), run_time=2.5, rate_func=smooth)
                self.wait(0.8)
                self.play(log_z.animate.set_value(math.log(20.0)), run_time=2.6, rate_func=smooth)
                self.wait(0.8)
                self.play(log_z.animate.set_value(math.log(max_zoom)), run_time=3.0, rate_func=smooth)
                self.end_seg(pad=2.35)
            else:
                # Slight gentle breath during intro
                self.play(log_z.animate.set_value(math.log(1.6)), run_time=2.5, rate_func=smooth)
                self.end_seg(pad=2.25)

                # Zoom beat
                self.start_seg(seg_zoom)
                self.play(log_z.animate.set_value(math.log(5.0)), run_time=2.4, rate_func=smooth)
                self.wait(0.6)
                self.play(log_z.animate.set_value(math.log(20.0)), run_time=2.6, rate_func=smooth)
                self.wait(0.6)
                self.play(log_z.animate.set_value(math.log(max_zoom)), run_time=3.0, rate_func=smooth)
                self.end_seg(pad=2.30)

            if seg_verdict is not None and card2_lines is not None:
                self.start_seg(seg_verdict)
                card2 = self.make_info_card(*card2_lines)
                self.play(ReplacementTransform(card, card2), run_time=0.6)
                card = card2
                # Slight subtle zoom oscillation to keep motion alive
                self.play(log_z.animate.set_value(math.log(max_zoom * 0.72)), run_time=2.2, rate_func=smooth)
                self.play(log_z.animate.set_value(math.log(max_zoom)), run_time=2.2, rate_func=smooth)
                self.end_seg(pad=2.35)

            world.clear_updaters()
            badge_grp.clear_updaters()
            self.play(FadeOut(world), FadeOut(badge_grp), run_time=0.45)
            return hdr, card

        # ── CASE 1: Smooth y = x^2 at (1, 1) ─────────────────────────────
        def extra_parabola(cx, cy, hx, hy, z):
            # Tangent line y = 2x - 1
            return self.build_curve(lambda x: 2 * x - 1, cx, cy, hx, hy, color=AMBER, width=2.6, n_pts=40)

        hdr, card = run_zoom_scene(
            "Hàm khả vi: y = x²",
            "Phóng to tại điểm (1, 1)",
            lambda x: x * x,
            1.0, 1.0, 2.2, 1.9,
            EMERALD,
            extra_parabola,
            ("Tiếp tuyến y = 2x − 1", "Phóng to càng mạnh, đường cong càng duỗi thẳng", EMERALD),
            seg_intro="s02_smooth_parabola",
            seg_zoom=None,
            card2_lines=("Tính tuyến tính cục bộ", "Khả vi = phóng to ra 1 đường thẳng nghiêng", EMERALD),
            seg_verdict="s03_local_linearity",
            max_zoom=100.0,
        )

        # ── CASE 2: Corner y = |x| at (0, 0) ─────────────────────────────
        def extra_corner(cx, cy, hx, hy, z):
            g = VGroup()
            pL = self.to_pt(-hx * 0.42, hx * 0.42, cx, cy, hx, hy)
            pR = self.to_pt(hx * 0.42, hx * 0.42, cx, cy, hx, hy)
            tL = Text("dốc −1", font=FONT, font_size=22, color=ROSE).move_to(pL + np.array([-0.55, 0.35, 0]))
            tR = Text("dốc +1", font=FONT, font_size=22, color=CYAN).move_to(pR + np.array([0.55, 0.35, 0]))
            g.add(tL, tR)
            return g

        hdr, card = run_zoom_scene(
            "1. Điểm gãy góc: y = |x|",
            "Liên tục tại x = 0, nhưng không duỗi thẳng",
            lambda x: abs(x),
            0.0, 0.0, 2.2, 1.9,
            ROSE,
            extra_corner,
            ("y = |x| tại x = 0", "Nhánh trái dốc −1  ≠  Nhánh phải dốc +1", ROSE),
            seg_intro="s04_corner_intro",
            seg_zoom="s05_corner_zoom",
            card2_lines=("f'₋(0) = −1  ≠  f'₊(0) = +1", "Hai giới hạn một phía không khớp → Không khả vi", ROSE),
            seg_verdict="s06_corner_verdict",
            max_zoom=100.0,
            prev_header=hdr,
            prev_card=card,
        )

        # ── CASE 3: Cusp y = |x|^(2/3) at (0, 0) ────────────────────────
        def extra_cusp(cx, cy, hx, hy, z):
            g = VGroup()
            p_top = self.to_pt(0, hy * 0.85, cx, cy, hx, hy)
            p_bot = self.to_pt(0, -hy * 0.5, cx, cy, hx, hy)
            g.add(DashedLine(p_bot, p_top, stroke_color=AMBER, stroke_width=2.4, dash_length=0.14))
            return g

        hdr, card = run_zoom_scene(
            "2. Điểm nhọn: y = |x|^(2/3)",
            "Hai nhánh ép sát vào trục tung",
            lambda x: abs(x) ** (2.0 / 3.0),
            0.0, 0.0, 2.2, 1.9,
            VIOLET,
            extra_cusp,
            ("Điểm nhọn (cusp) tại x = 0", "Trái dốc → −∞  |  Phải dốc → +∞", VIOLET),
            seg_intro="s07_cusp_intro",
            seg_zoom="s08_cusp_zoom",
            max_zoom=100.0,
            prev_header=hdr,
            prev_card=card,
        )

        # ── CASE 4: Vertical tangent y = x^(1/3) at (0, 0) ───────────────
        def extra_vert(cx, cy, hx, hy, z):
            p_top = self.to_pt(0, hy * 0.92, cx, cy, hx, hy)
            p_bot = self.to_pt(0, -hy * 0.92, cx, cy, hx, hy)
            return DashedLine(p_bot, p_top, stroke_color=AMBER, stroke_width=2.6, dash_length=0.14)

        hdr, card = run_zoom_scene(
            "3. Tiếp tuyến đứng: y = x^(1/3)",
            "Trơn mượt nhưng đi qua theo phương thẳng đứng",
            lambda x: math.copysign(abs(x) ** (1.0 / 3.0), x),
            0.0, 0.0, 2.2, 1.9,
            CYAN,
            extra_vert,
            ("f(x) / x = 1 / x^(2/3) → +∞", "Độ dốc vô hạn → Không tồn tại đạo hàm hữu hạn", CYAN),
            seg_intro="s09_vertical_tangent",
            seg_zoom="s10_vertical_zoom",
            max_zoom=100.0,
            prev_header=hdr,
            prev_card=card,
        )

        # ── CASE 5: Infinite oscillation y = x sin(1/x) ──────────────────
        hdr_osc = self.make_header("4. Dao động vô hạn: x·sin(1/x)", "Liên tục tại 0 nhờ kẹp giữa y = ±x")
        card_osc = self.make_info_card("f(x) = x·sin(1/x), f(0) = 0", "Bị kẹp giữa −|x| ≤ f(x) ≤ |x| → Liên tục", AMBER)

        log_z_osc = ValueTracker(0.0)
        sec_x = ValueTracker(0.55)
        world_osc = VGroup()
        badge_osc = VGroup().set_z_index(25)

        def osc_func(x: float):
            if abs(x) < 1e-9:
                return 0.0
            return x * math.sin(1.0 / x)

        def update_osc(mob):
            safe_clear(mob)
            z = math.exp(log_z_osc.get_value())
            hx = 0.85 / z
            hy = 0.73 / z
            mob.add(self.build_grid(0.0, 0.0, hx, hy))
            # Envelopes y = x and y = -x
            mob.add(self.build_curve(lambda x: x, 0, 0, hx, hy, color="#64748b", width=1.8, n_pts=30))
            mob.add(self.build_curve(lambda x: -x, 0, 0, hx, hy, color="#64748b", width=1.8, n_pts=30))
            mob.add(self.build_curve(osc_func, 0, 0, hx, hy, color=CYAN, width=3.4, n_pts=900))
            # Live secant line from (0,0) to (xp, osc(xp))
            xp = sec_x.get_value()
            yp = osc_func(xp)
            slope = math.sin(1.0 / xp) if abs(xp) > 1e-9 else 0.0
            mob.add(self.build_curve(lambda x: slope * x, 0, 0, hx, hy, color=ROSE, width=2.8, n_pts=20))
            p0 = self.to_pt(0, 0, 0, 0, hx, hy)
            pp = self.to_pt(xp, yp, 0, 0, hx, hy)
            mob.add(Dot(p0, radius=0.08, color=AMBER), Dot(pp, radius=0.09, color=ROSE))

        def update_badge_osc(mob):
            safe_clear(mob)
            z = math.exp(log_z_osc.get_value())
            xp = sec_x.get_value()
            sl = math.sin(1.0 / xp) if abs(xp) > 1e-9 else 0.0
            t = Text(f"×{z:.0f} | k={sl:+.2f}", font=FONT, font_size=20, color=AMBER)
            fitw(t, 1.72)
            t.move_to(zoom_badge_bg.get_center())
            t.set_z_index(30)
            mob.add(t)

        world_osc.add_updater(update_osc)
        badge_osc.add_updater(update_badge_osc)
        update_osc(world_osc)
        update_badge_osc(badge_osc)

        self.start_seg("s11_oscillation")
        self.play(
            ReplacementTransform(hdr, hdr_osc),
            ReplacementTransform(card, card_osc),
            FadeIn(world_osc), FadeIn(badge_osc),
            run_time=0.8,
        )
        self.play(sec_x.animate.set_value(0.28), run_time=3.0, rate_func=linear)
        self.end_seg(pad=2.25)

        self.start_seg("s12_oscillation_zoom")
        card_osc2 = self.make_info_card("Độ dốc cát tuyến = sin(1/x)", "Quét mãi giữa −1 và +1 → Không hội tụ", ROSE)
        self.play(ReplacementTransform(card_osc, card_osc2), run_time=0.5)
        self.play(
            log_z_osc.animate.set_value(math.log(6.0)),
            sec_x.animate.set_value(0.065),
            run_time=5.5, rate_func=linear,
        )
        self.play(
            log_z_osc.animate.set_value(math.log(18.0)),
            sec_x.animate.set_value(0.022),
            run_time=5.5, rate_func=linear,
        )
        self.end_seg(pad=2.35)

        world_osc.clear_updaters()
        badge_osc.clear_updaters()

        # ── CLOSING SUMMARY (2x2 Grid) ────────────────────────────────────
        self.start_seg("s13_summary")
        self.play(FadeOut(world_osc), FadeOut(badge_osc), FadeOut(plot_bg), FadeOut(zoom_badge_bg), FadeOut(card_osc2), run_time=0.6)

        sum_hdr = self.make_header("Khả vi ⇒ Liên tục (ngược lại sai)", "4 trường hợp liên tục nhưng không khả vi")
        self.play(ReplacementTransform(hdr_osc, sum_hdr), run_time=0.55)

        items = [
            ("1. Điểm gãy góc", "y = |x|", "f'₋ ≠ f'₊", ROSE, [-1.95, 2.75, 0]),
            ("2. Điểm nhọn", "y = |x|^(2/3)", "dốc → −∞, +∞", VIOLET, [1.95, 2.75, 0]),
            ("3. Tiếp tuyến đứng", "y = x^(1/3)", "dốc → +∞", CYAN, [-1.95, -0.35, 0]),
            ("4. Dao động vô hạn", "x·sin(1/x)", "sin(1/x) không hội tụ", AMBER, [1.95, -0.35, 0]),
        ]
        cards = VGroup()
        for t_top, eq, desc, col, pos in items:
            cbox = RoundedRectangle(
                corner_radius=0.22, width=3.55, height=2.55,
                fill_color=CARD_BG, fill_opacity=0.94, stroke_color=col, stroke_width=2.4,
            ).move_to(pos)
            tt = Text(t_top, font=FONT, font_size=24, color=col)
            fitw(tt, 3.2)
            tt.move_to(pos + np.array([0, 0.72, 0]))
            te = Text(eq, font=FONT, font_size=28, color=WHITE)
            fitw(te, 3.2)
            te.move_to(pos + np.array([0, 0.0, 0]))
            td = Text(desc, font=FONT, font_size=20, color="#cbd5e1")
            fitw(td, 3.2)
            td.move_to(pos + np.array([0, -0.72, 0]))
            cards.add(VGroup(cbox, tt, te, td))

        rule_box = RoundedRectangle(
            corner_radius=0.20, width=7.45, height=1.35,
            fill_color="#112233", fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.4,
        ).move_to([0, -3.25, 0])
        rule_txt = Text("Khả vi = phóng to ra 1 đường thẳng nghiêng duy nhất", font=FONT, font_size=25, color=EMERALD)
        fitw(rule_txt, 7.0)
        rule_txt.move_to(rule_box.get_center())

        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.2) for c in cards], lag_ratio=0.22), run_time=1.8)
        self.play(FadeIn(rule_box), Write(rule_txt), run_time=1.0)
        self.end_seg(pad=2.5)

        # Ensure total >= 184s
        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
