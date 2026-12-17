"""Reel calc-1504-stokes-surface-curl:
Định lý Stokes: Vì sao mọi màng xà phòng trên cùng một vòng dây đều cho cùng thông lượng?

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
from vo_scripts_calc_1504_stokes_surface_curl import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1504_stk")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def proj(x: float, y: float, z: float, az: float = 0.55, el: float = 0.42, sc: float = 1.45, cy: float = 1.15):
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = ca * x - sa * y
    yr = sa * x + ca * y
    sx = xr * sc
    sy = cy + (yr * se + z * ce) * sc
    return np.array([sx, sy, 0.0])


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class StokesSurfaceCurl(Scene):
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

    def end_seg(self, pad: float = 4.6):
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

    def build_dome(self, h_scale: float, az: float, col=CYAN, show_rim=True) -> VGroup:
        g = VGroup()
        # Latitude rings
        for r in (0.35, 0.70, 1.05, 1.40, 1.72):
            pts = [proj(r * math.cos(t), r * math.sin(t), h_scale * math.sqrt(max(0.0, 1.72**2 - r**2)) * 0.75, az=az)
                   for t in np.linspace(0, 2 * math.pi, 64)]
            op = 0.85 if abs(r - 1.72) < 0.05 else 0.42
            g.add(VMobject(stroke_color=col, stroke_width=2.0, stroke_opacity=op).set_points_as_corners(pts))
        # Longitude arcs
        for th in np.linspace(0, 2 * math.pi, 10, endpoint=False):
            pts = [proj(r * math.cos(th), r * math.sin(th), h_scale * math.sqrt(max(0.0, 1.72**2 - r**2)) * 0.75, az=az)
                   for r in np.linspace(0.0, 1.72, 24)]
            g.add(VMobject(stroke_color=VIOLET, stroke_width=1.8, stroke_opacity=0.45).set_points_as_corners(pts))
        if show_rim:
            rim = [proj(1.72 * math.cos(t), 1.72 * math.sin(t), 0.0, az=az) for t in np.linspace(0, 2 * math.pi, 72)]
            g.add(VMobject(stroke_color=EMERALD, stroke_width=4.6).set_points_as_corners(rim))
        return g

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Định lý Stokes\n& Màng xà phòng", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Độ xoáy qua mặt cong = Lưu thông quanh biên", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        preview = self.build_dome(1.0, az=0.55)
        preview.shift(DOWN * 1.45)
        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(Create(preview), run_time=2.0)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(h_title, h_sub, preview)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: GREEN TO 3D ────────────────────────────────────────────
        h_tr = ValueTracker(0.0)
        az_tr = ValueTracker(0.45)
        dome_grp = VGroup()

        def update_dome(mob):
            safe_clear(mob)
            mob.add(self.build_dome(h_tr.get_value(), az_tr.get_value()))

        dome_grp.add_updater(update_dome)
        update_dome(dome_grp)

        self.start_seg("s02_green_to_3d")
        hdr = self.make_header("Từ Green (2D) lên Stokes (3D)", "Mặt cong S căng trên đường biên kín C")
        card = self.make_card("Mặt S phồng lên bất kỳ trên vòng dây C", "Giữ nguyên đường biên xanh lá C ở đáy!", CYAN)
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(dome_grp), FadeIn(card), run_time=1.2)
        self.play(h_tr.animate.set_value(1.15), az_tr.animate.set_value(0.95), run_time=3.2, rate_func=smooth)
        self.end_seg(pad=4.4)

        # ── ACT 2: PATCH MESH & CANCELING EDGES ───────────────────────────
        self.start_seg("s03_patch_mesh")
        hdr2 = self.make_header("Chia mặt S thành vô số mảnh nhỏ", "Mỗi mảnh gần phẳng có 1 vòng lưu thông")
        card2 = self.make_card("Cạnh chung của 2 mảnh kề nhau ngược chiều", "Mọi mũi tên bên trong tự hủy sạch sẽ!", VIOLET)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card2), az_tr.animate.set_value(1.45), run_time=2.8, rate_func=smooth)
        hdr, card = hdr2, card2
        self.end_seg(pad=4.4)

        self.start_seg("s04_cancel_edges")
        card3 = self.make_card("Chỉ còn lại đường biên ngoài cùng C!", "Tổng lưu thông mọi mảnh = ∮_C F · dr", EMERALD)
        self.play(ReplacementTransform(card, card3), h_tr.animate.set_value(0.85), az_tr.animate.set_value(1.95), run_time=3.0, rate_func=smooth)
        card = card3
        self.end_seg(pad=4.4)

        self.start_seg("s05_curl_meaning")
        card4 = self.make_card("Mỗi mảnh: (curl F · n) dS", "Chiếu độ xoáy curl lên pháp tuyến n của mặt", AMBER)
        n_arr = Arrow(proj(0, 0, 1.05, az=1.95), proj(0, 0, 2.05, az=1.95), buff=0, stroke_color=AMBER, stroke_width=5.0, tip_length=0.22)
        n_lbl = Text("n", font=FONT, font_size=26, color=AMBER).move_to(n_arr.get_end() + RIGHT * 0.25)
        self.play(ReplacementTransform(card, card4), Create(n_arr), FadeIn(n_lbl), run_time=1.3)
        card = card4
        self.end_seg(pad=4.4)

        self.start_seg("s06_right_hand")
        card5 = self.make_card("Quy tắc bàn tay phải", "Ngón cái: n  |  Bốn ngón uốn: chiều dương biên C", CYAN)
        self.play(ReplacementTransform(card, card5), Indicate(n_arr, color=WHITE, scale_factor=1.15), run_time=1.4)
        card = card5
        self.end_seg(pad=4.4)

        dome_grp.clear_updaters()
        self.play(FadeOut(VGroup(dome_grp, n_arr, n_lbl)), run_time=0.45)

        # ── ACT 3: STOKES FORMULA ─────────────────────────────────────────
        self.start_seg("s07_stokes_formula")
        hdr3 = self.make_header("Công thức Định lý Stokes", "Đúng với MỌI mặt S có cùng biên C")
        card6 = self.make_card("Biên C (1D)  =  Mặt cong S (2D)", "Mở rộng trực tiếp của định lý Green trong 3D", EMERALD)
        fbox = RoundedRectangle(corner_radius=0.22, width=6.9, height=2.5, fill_color="#111e33", fill_opacity=0.95, stroke_color=EMERALD, stroke_width=2.8).move_to([0, CY_ST, 0])
        feq = Text("∮_C F · dr  =  ∬_S (curl F) · n dS", font=FONT, font_size=30, color=WHITE)
        fitw(feq, 6.4)
        feq.move_to(fbox.get_center())
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card6), FadeIn(fbox), Write(feq), run_time=1.5)
        hdr, card = hdr3, card6
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(fbox, feq)), run_time=0.45)

        # ── ACT 4: SOAP FILM INVARIANCE (DOME -> FLAT DISK) ──────────────
        h_tr2 = ValueTracker(1.25)
        dome2 = VGroup()

        def update_dome2(mob):
            safe_clear(mob)
            mob.add(self.build_dome(h_tr2.get_value(), az=0.65, col=CYAN))

        dome2.add_updater(update_dome2)
        update_dome2(dome2)

        self.start_seg("s08_soap_invariance")
        hdr4 = self.make_header("Đổi mặt phồng thành đĩa phẳng!", "Hai mặt cùng chung biên C → cùng thông lượng")
        card7 = self.make_card("∬_vòm curl F · dS  =  ∬_đĩa curl F · dS", "Thay mặt cong phức tạp bằng mặt phẳng đơn giản nhất!", AMBER)
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card7), FadeIn(dome2), run_time=0.9)
        hdr, card = hdr4, card7
        self.play(h_tr2.animate.set_value(0.0), run_time=3.2, rate_func=smooth)
        self.play(h_tr2.animate.set_value(-0.9), run_time=2.2, rate_func=smooth)
        self.play(h_tr2.animate.set_value(0.0), run_time=2.2, rate_func=smooth)
        self.end_seg(pad=4.4)

        dome2.clear_updaters()
        self.play(FadeOut(dome2), run_time=0.45)

        # ── ACT 5: CONCRETE EXAMPLE ───────────────────────────────────────
        self.start_seg("s09_concrete_example")
        hdr5 = self.make_header("Ví dụ: F = (−y, x, 0)", "Biên là đường tròn bán kính R")
        card8 = self.make_card("Thông lượng = 2 · (πR²) = 2πR²", "Bán cầu, nón hay đĩa phẳng đều ra đúng 2πR²!", EMERALD)
        ex_txt = Text("F = (−y, x, 0)\n\ncurl F = (0, 0, 2)\n\n∬_đĩa 2 dA = 2 · πR² = 2πR²", font=FONT, font_size=29, color=CYAN, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr5), ReplacementTransform(card, card8), FadeIn(ex_txt), run_time=1.4)
        hdr, card = hdr5, card8
        self.end_seg(pad=4.4)

        self.start_seg("s10_maxwell_link")
        mx_txt = Text("Định luật Faraday:\n∇ × E = −∂B/∂t\n\nĐịnh luật Ampère:\n∇ × B = μ₀J + μ₀ε₀∂E/∂t", font=FONT, font_size=28, color=VIOLET, line_spacing=1.35).move_to([0, CY_ST, 0])
        card9 = self.make_card("Trái tim của phương trình Maxwell", "Nối dạng tích phân vòng dây và dạng vi phân cục bộ", VIOLET)
        self.play(ReplacementTransform(ex_txt, mx_txt), ReplacementTransform(card, card9), run_time=1.3)
        card = card9
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(stage, mx_txt, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Định lý Stokes", "Luôn chọn mặt đơn giản nhất cùng biên C")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("∮_C F · dr  =  ∬_S (curl F) · n dS", font=FONT, font_size=30, color=EMERALD)
        fitw(st1, 7.0)
        st1.move_to([0, 1.90, 0])
        st2 = Text("Mọi màng xà phòng trên C đều cho cùng kết quả", font=FONT, font_size=23, color="#e2e8f0").move_to([0, 0.85, 0])
        self.play(FadeIn(sbox), Write(st1), FadeIn(st2), run_time=1.5)
        self.end_seg(pad=4.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
