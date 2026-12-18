"""Reel calc-1003-partial-tangent-plane:
Đạo hàm riêng và Mặt phẳng tiếp xúc: Nhìn độ dốc trên sườn núi theo từng hướng.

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
from vo_scripts_calc_1003_partial_tangent_plane import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1003_par")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: z = x^2 + y^2 at (1, 2)
assert 1**2 + 2**2 == 5
assert 2 * 1 == 2
assert 2 * 2 == 4
assert abs((5 + 2 * 0.1 + 4 * (-0.1)) - 4.8) < 1e-12
assert abs((1.1**2 + 1.9**2) - 4.82) < 1e-12


def p3(x: float, y: float, z: float, az: float = 0.65, el: float = 0.42, sc: float = 0.92, cy: float = 0.45):
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = ca * x - sa * y
    yr = sa * x + ca * y
    return np.array([xr * sc, cy + (yr * se + z * ce) * sc, 0.0])


class PartialTangentPlane(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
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

    def end_seg(self, pad: float = 5.0):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=40, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_card(self, line1: str, line2: str, accent=CYAN, y=-3.35):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.6, height=1.75,
            fill_color=CARD_BG, fill_opacity=0.92, stroke_color=accent, stroke_width=2.2,
        ).move_to([0, y, 0])
        t1 = Text(line1, font=FONT, font_size=30, color=accent)
        fitw(t1, 7.1)
        t1.move_to([0, y + 0.36, 0])
        t2 = Text(line2, font=FONT, font_size=23, color="#e2e8f0")
        fitw(t2, 7.1)
        t2.move_to([0, y - 0.36, 0])
        return VGroup(box, t1, t2)

    def build_paraboloid_mesh(self) -> VGroup:
        g = VGroup()
        vals = np.linspace(-1.7, 1.7, 9)
        for y in vals:
            pts = [p3(float(x), float(y), 0.35 * (x * x + y * y)) for x in np.linspace(-1.7, 1.7, 25)]
            g.add(VMobject(stroke_color="#334155", stroke_width=1.6, stroke_opacity=0.75).set_points_as_corners(pts))
        for x in vals:
            pts = [p3(float(x), float(y), 0.35 * (x * x + y * y)) for y in np.linspace(-1.7, 1.7, 25)]
            g.add(VMobject(stroke_color="#334155", stroke_width=1.6, stroke_opacity=0.75).set_points_as_corners(pts))
        return g

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Đạo hàm riêng &\nMặt phẳng tiếp xúc", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Hai lát cắt vuông góc dựng nên cả mặt phẳng", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        preview = self.build_paraboloid_mesh().shift(DOWN * 1.15)
        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(Create(preview), run_time=2.0)
        self.end_seg(pad=4.8)

        self.play(FadeOut(VGroup(h_title, h_sub, preview)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])
        mesh = self.build_paraboloid_mesh()

        # Highlight point (x0=0.8, y0=0.8) on visual surface z = 0.35(x^2+y^2)
        X0, Y0 = 0.75, 0.75
        Z0 = 0.35 * (X0 * X0 + Y0 * Y0)
        pt0 = p3(X0, Y0, Z0)
        dot0 = Dot(pt0, radius=0.11, color=AMBER)

        slice_x_pts = [p3(float(x), Y0, 0.35 * (x * x + Y0 * Y0)) for x in np.linspace(-1.7, 1.7, 40)]
        slice_x = VMobject(stroke_color=CYAN, stroke_width=4.6).set_points_as_corners(slice_x_pts)

        slice_y_pts = [p3(X0, float(y), 0.35 * (X0 * X0 + y * y)) for y in np.linspace(-1.7, 1.7, 40)]
        slice_y = VMobject(stroke_color=ROSE, stroke_width=4.6).set_points_as_corners(slice_y_pts)

        # ── ACT 1: SLICE X & SLICE Y ──────────────────────────────────────
        self.start_seg("s02_slice_x")
        hdr = self.make_header("Lát cắt y = y₀ (theo hướng x)", "Giữ y cố định, đo độ dốc ∂f/∂x")
        card = self.make_card("Đạo hàm riêng fₓ = ∂f/∂x", "Độ dốc giao tuyến xanh dương khi đi theo trục x", CYAN)
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(mesh), FadeIn(dot0), Create(slice_x), FadeIn(card), run_time=1.4)
        self.end_seg(pad=4.8)

        self.start_seg("s03_slice_y")
        hdr2 = self.make_header("Lát cắt x = x₀ (theo hướng y)", "Giữ x cố định, đo độ dốc ∂f/∂y")
        card2 = self.make_card("Đạo hàm riêng fᵧ = ∂f/∂y", "Độ dốc giao tuyến đỏ khi đi theo trục y", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card2), Create(slice_y), run_time=1.4)
        hdr, card = hdr2, card2
        self.end_seg(pad=4.8)

        # Two tangent lines + tangent plane patch
        slope_x = 0.7 * X0
        slope_y = 0.7 * Y0
        tan_x = Line(p3(X0 - 0.9, Y0, Z0 - 0.9 * slope_x), p3(X0 + 0.9, Y0, Z0 + 0.9 * slope_x), stroke_color=CYAN, stroke_width=4.8)
        tan_y = Line(p3(X0, Y0 - 0.9, Z0 - 0.9 * slope_y), p3(X0, Y0 + 0.9, Z0 + 0.9 * slope_y), stroke_color=ROSE, stroke_width=4.8)
        tp_corners = [
            p3(X0 - 0.8, Y0 - 0.8, Z0 - 0.8 * slope_x - 0.8 * slope_y),
            p3(X0 + 0.8, Y0 - 0.8, Z0 + 0.8 * slope_x - 0.8 * slope_y),
            p3(X0 + 0.8, Y0 + 0.8, Z0 + 0.8 * slope_x + 0.8 * slope_y),
            p3(X0 - 0.8, Y0 + 0.8, Z0 - 0.8 * slope_x + 0.8 * slope_y),
        ]
        tp_poly = Polygon(*tp_corners, fill_color=EMERALD, fill_opacity=0.35, stroke_color=EMERALD, stroke_width=2.6)

        self.start_seg("s04_compute_rule")
        card3 = self.make_card("Tính fₓ: coi y là hằng số", "Tính fᵧ: coi x là hằng số", AMBER)
        self.play(ReplacementTransform(card, card3), run_time=0.6)
        card = card3
        self.end_seg(pad=4.8)

        self.start_seg("s05_paraboloid_ex")
        card4 = self.make_card("z = x² + y² tại (1, 2)", "z = 5   |   fₓ = 2x = 2   |   fᵧ = 2y = 4", CYAN)
        self.play(ReplacementTransform(card, card4), Create(tan_x), Create(tan_y), run_time=1.3)
        card = card4
        self.end_seg(pad=4.8)

        self.start_seg("s06_two_tangents")
        card5 = self.make_card("Hai tiếp tuyến xác định 1 mặt phẳng!", "Đặt tấm kính phẳng áp sát mặt cong tại điểm đang đứng", EMERALD)
        self.play(ReplacementTransform(card, card5), FadeIn(tp_poly), run_time=1.4)
        card = card5
        self.end_seg(pad=4.8)

        self.play(FadeOut(VGroup(mesh, dot0, slice_x, slice_y, tan_x, tan_y, tp_poly)), run_time=0.5)

        # ── ACT 2: EQUATION & LINEAR APPROXIMATION ────────────────────────
        self.start_seg("s07_tangent_plane")
        hdr3 = self.make_header("Phương trình mặt phẳng tiếp xúc", "Xấp xỉ tuyến tính của hàm hai biến")
        eq1 = Text("z = z₀ + fₓ(x₀, y₀)·(x − x₀) + fᵧ(x₀, y₀)·(y − y₀)", font=FONT, font_size=26, color=EMERALD)
        fitw(eq1, 6.8)
        eq1.move_to([0, CY_ST, 0])
        card6 = self.make_card("z = z₀ + fₓ·Δx + fᵧ·Δy", "Mỗi hướng cộng góp độ tăng tuyến tính tương ứng", EMERALD)
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card6), Write(eq1), run_time=1.4)
        hdr, card = hdr3, card6
        self.end_seg(pad=4.8)

        self.start_seg("s08_plug_example")
        eq2 = Text("z = 5 + 2(x − 1) + 4(y − 2)", font=FONT, font_size=31, color=CYAN).move_to([0, CY_ST, 0])
        card7 = self.make_card("Thay số tại (1, 2, 5)", "Gần (1, 2), mặt phẳng bám cực sát paraboloid!", CYAN)
        self.play(ReplacementTransform(eq1, eq2), ReplacementTransform(card, card7), run_time=1.2)
        card = card7
        self.end_seg(pad=4.8)

        self.start_seg("s09_linear_approx")
        eq3 = Text("Tại (1,1 ; 1,9):\n\nz ≈ 5 + 2(0,1) + 4(−0,1) = 4,80\n\nGiá trị thật: 1,1² + 1,9² = 4,82", font=FONT, font_size=28, color=AMBER, line_spacing=1.35).move_to([0, CY_ST, 0])
        card8 = self.make_card("Sai số chỉ 0,02!", "Độ chính xác tuyệt vời trong lân cận điểm tiếp xúc", AMBER)
        self.play(ReplacementTransform(eq2, eq3), ReplacementTransform(card, card8), run_time=1.3)
        card = card8
        self.end_seg(pad=4.8)

        self.start_seg("s10_diff_warning")
        eq4 = Text("⚠ Lưu ý khả vi:\n\nChỉ tồn tại fₓ, fᵧ chưa chắc khả vi!\nCần fₓ, fᵧ liên tục quanh (x₀, y₀).", font=FONT, font_size=28, color=ROSE, line_spacing=1.35).move_to([0, CY_ST, 0])
        card9 = self.make_card("Điều kiện đủ để mặt cong trơn mượt", "Hai đạo hàm riêng liên tục ⇒ mặt phẳng tiếp xúc khớp!", ROSE)
        self.play(ReplacementTransform(eq3, eq4), ReplacementTransform(card, card9), run_time=1.3)
        card = card9
        self.end_seg(pad=4.8)

        self.play(FadeOut(VGroup(stage, eq4, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Đạo hàm riêng", "Nền tảng của toàn bộ giải tích nhiều biến")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("fₓ, fᵧ = độ dốc 2 lát cắt vuông góc\n\nz ≈ z₀ + fₓ·(x − x₀) + fᵧ·(y − y₀)", font=FONT, font_size=26, color=EMERALD, line_spacing=1.35)
        fitw(st1, 6.9)
        st1.move_to([0, 1.35, 0])
        self.play(FadeIn(sbox), Write(st1), run_time=1.4)
        self.end_seg(pad=5.0)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
