"""Reel calc-1301-fubini-volume-slices:
Định lý Fubini: Cắt lát ổ bánh mì theo hai hướng đều cho cùng một thể tích.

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
from vo_scripts_calc_1301_fubini_volume_slices import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1301_fub")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: ∫_0^2 ∫_0^2 x^2 y dy dx = ∫_0^2 2x^2 dx = 16/3
assert abs(2.0 * (8.0 / 3.0) - 16.0 / 3.0) < 1e-12
assert abs((8.0 / 3.0) * 2.0 - 16.0 / 3.0) < 1e-12


def p3(x: float, y: float, z: float, az: float = 0.58, el: float = 0.44, sc: float = 1.25, cy: float = 0.35):
    ca, sa = math.cos(az), math.sin(az)
    ce, se = math.cos(el), math.sin(el)
    xr = ca * (x - 1.0) - sa * (y - 1.0)
    yr = sa * (x - 1.0) + ca * (y - 1.0)
    return np.array([xr * sc, cy + (yr * se + z * ce) * sc, 0.0])


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class FubiniVolumeSlices(Scene):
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

    def end_seg(self, pad: float = 7.2):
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

    def build_base_and_top(self) -> VGroup:
        g = VGroup()
        # Base square [0, 2] x [0, 2]
        base = Polygon(p3(0, 0, 0), p3(2, 0, 0), p3(2, 2, 0), p3(0, 2, 0), fill_color="#1e293b", fill_opacity=0.5, stroke_color="#64748b", stroke_width=2.2)
        g.add(base)
        # Surface mesh z = 0.28 * x^2 * y (scaled vertically for neat framing)
        for y in np.linspace(0, 2, 6):
            pts = [p3(float(x), float(y), 0.28 * x * x * y) for x in np.linspace(0, 2, 20)]
            g.add(VMobject(stroke_color="#475569", stroke_width=1.6, stroke_opacity=0.7).set_points_as_corners(pts))
        for x in np.linspace(0, 2, 6):
            pts = [p3(float(x), float(y), 0.28 * x * x * y) for y in np.linspace(0, 2, 20)]
            g.add(VMobject(stroke_color="#475569", stroke_width=1.6, stroke_opacity=0.7).set_points_as_corners(pts))
        return g

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Định lý Fubini\n& Cắt lát thể tích", font=TITLE_FONT, font_size=52, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Cắt theo hướng dọc hay ngang đều ra cùng thể tích", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        preview = self.build_base_and_top().shift(DOWN * 1.15)
        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(Create(preview), run_time=2.0)
        self.end_seg(pad=7.0)

        self.play(FadeOut(VGroup(h_title, h_sub, preview)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])
        surf = self.build_base_and_top()

        # ── ACT 1: VOLUME SETUP ───────────────────────────────────────────
        self.start_seg("s02_volume_setup")
        hdr = self.make_header("z = x² · y  trên  [0, 2] × [0, 2]", "Tính thể tích bằng hai hướng cắt lát")
        card = self.make_card("V = ∬_R x² · y dA", "Đáy hình chữ nhật R = [0, 2] × [0, 2]", CYAN)
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(surf), FadeIn(card), run_time=1.4)
        self.end_seg(pad=7.0)

        # ── ACT 2: SLICE Y FIRST (fix x) ──────────────────────────────────
        x_tr = ValueTracker(0.4)
        sl_x_grp = VGroup()

        def upd_sl_x(mob):
            safe_clear(mob)
            xv = x_tr.get_value()
            pts = [p3(xv, 0, 0)] + [p3(xv, float(y), 0.28 * xv * xv * y) for y in np.linspace(0, 2, 16)] + [p3(xv, 2, 0)]
            mob.add(Polygon(*pts, fill_color=CYAN, fill_opacity=0.62, stroke_color=CYAN, stroke_width=2.8))

        sl_x_grp.add_updater(upd_sl_x)
        upd_sl_x(sl_x_grp)

        self.start_seg("s03_slice_y_first")
        hdr2 = self.make_header("Cách 1: Tích theo y trước", "Giữ cố định x, cắt lát song song trục y")
        card2 = self.make_card("A(x) = ∫₀² x²y dy = 2x²", "Diện tích lát cắt màu xanh tại vị trí x", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card2), FadeIn(sl_x_grp), run_time=1.0)
        hdr, card = hdr2, card2
        self.play(x_tr.animate.set_value(1.92), run_time=4.5, rate_func=smooth)
        self.end_seg(pad=7.0)

        self.start_seg("s04_int_x_second")
        card3 = self.make_card("V = ∫₀² 2x² dx = 2 · (8/3) = 16/3", "Gom mọi lát cắt từ x = 0 đến x = 2 → 5,333!", EMERALD)
        self.play(ReplacementTransform(card, card3), x_tr.animate.set_value(0.25), run_time=2.5, rate_func=smooth)
        card = card3
        self.end_seg(pad=7.0)

        sl_x_grp.clear_updaters()
        self.play(FadeOut(sl_x_grp), run_time=0.4)

        # ── ACT 3: SLICE X FIRST (fix y) ──────────────────────────────────
        y_tr = ValueTracker(0.35)
        sl_y_grp = VGroup()

        def upd_sl_y(mob):
            safe_clear(mob)
            yv = y_tr.get_value()
            pts = [p3(0, yv, 0)] + [p3(float(x), yv, 0.28 * x * x * yv) for x in np.linspace(0, 2, 16)] + [p3(2, yv, 0)]
            mob.add(Polygon(*pts, fill_color=AMBER, fill_opacity=0.62, stroke_color=AMBER, stroke_width=2.8))

        sl_y_grp.add_updater(upd_sl_y)
        upd_sl_y(sl_y_grp)

        self.start_seg("s05_slice_x_first")
        hdr3 = self.make_header("Cách 2: Tích theo x trước", "Xoay ngang dao — giữ cố định y")
        card4 = self.make_card("B(y) = ∫₀² x²y dx = (8/3) y", "Diện tích lát cắt màu vàng tại vị trí y", AMBER)
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card4), FadeIn(sl_y_grp), run_time=1.0)
        hdr, card = hdr3, card4
        self.play(y_tr.animate.set_value(1.92), run_time=4.5, rate_func=smooth)
        self.end_seg(pad=7.0)

        self.start_seg("s06_int_y_second")
        card5 = self.make_card("V = ∫₀² (8/3)y dy = 16/3 ≈ 5,333", "Khớp hoàn toàn 100% với Cách 1!", EMERALD)
        self.play(ReplacementTransform(card, card5), y_tr.animate.set_value(0.25), run_time=2.5, rate_func=smooth)
        card = card5
        self.end_seg(pad=7.0)

        sl_y_grp.clear_updaters()
        self.play(FadeOut(VGroup(surf, sl_y_grp)), run_time=0.45)

        # ── ACT 4: FUBINI FORMULA & TRICKS ────────────────────────────────
        self.start_seg("s07_fubini_theorem")
        hdr4 = self.make_header("Định lý Fubini", "Tự do đổi thứ tự tích phân trên hình chữ nhật")
        f_txt = Text("∫ₐᵇ (∫꜀ᵈ f(x, y) dy) dx\n\n=  ∫꜀ᵈ (∫ₐᵇ f(x, y) dx) dy", font=FONT, font_size=30, color=EMERALD, line_spacing=1.35)
        fitw(f_txt, 6.8)
        f_txt.move_to([0, CY_ST, 0])
        card6 = self.make_card("f liên tục trên R = [a, b] × [c, d]", "Hai hướng cắt cho đúng một kết quả duy nhất", EMERALD)
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card6), Write(f_txt), run_time=1.4)
        hdr, card = hdr4, card6
        self.end_seg(pad=7.0)

        self.start_seg("s08_separable_trick")
        sp_txt = Text("Nếu f(x, y) = g(x) · h(y):\n\n∬_R g(x) h(y) dA\n= (∫ₐᵇ g(x) dx) · (∫꜀ᵈ h(y) dy)", font=FONT, font_size=28, color=CYAN, line_spacing=1.35)
        fitw(sp_txt, 6.8)
        sp_txt.move_to([0, CY_ST, 0])
        card7 = self.make_card("Mẹo tách biến siêu nhanh!", "Tích thành tích hai tích phân một biến độc lập", CYAN)
        self.play(ReplacementTransform(f_txt, sp_txt), ReplacementTransform(card, card7), run_time=1.3)
        card = card7
        self.end_seg(pad=7.0)

        self.start_seg("s09_why_order_matters")
        ord_txt = Text("Chọn thứ tự thông minh:\n\nBiến tích phân khó\nthành nguyên hàm gọn nhẹ!", font=FONT, font_size=30, color=AMBER, line_spacing=1.35).move_to([0, CY_ST, 0])
        card8 = self.make_card("dy dx hay dx dy?", "Luôn chọn hướng nào tạo ra nguyên hàm dễ hơn!", AMBER)
        self.play(ReplacementTransform(sp_txt, ord_txt), ReplacementTransform(card, card8), run_time=1.3)
        card = card8
        self.end_seg(pad=7.0)

        self.play(FadeOut(VGroup(stage, ord_txt, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s10_summary")
        sum_hdr = self.make_header("Tổng kết Định lý Fubini", "Thể tích bất biến theo hướng cắt lát")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("Tích phân kép = 2 tích phân một biến\n\n∫∫ f dy dx  =  ∫∫ f dx dy", font=FONT, font_size=28, color=EMERALD, line_spacing=1.35)
        fitw(st1, 6.9)
        st1.move_to([0, 1.35, 0])
        self.play(FadeIn(sbox), Write(st1), run_time=1.5)
        self.end_seg(pad=7.4)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
