"""Reel calc-0502-ibp-area-split:
Tích phân từng phần: Bí mật chia đôi hình chữ nhật và cách chọn u thông minh.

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
from vo_scripts_calc_0502_ibp_area_split import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0502_ibp")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


class IbpAreaSplit(Scene):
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

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Tích phân\ntừng phần", font=TITLE_FONT, font_size=56, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Bí mật chia đôi hình chữ nhật trên mặt phẳng (u, v)", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.2, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("∫ x · cos x dx     |     ∫ ln x dx", font=FONT, font_size=30, color=CYAN).move_to([0, -0.15, 0])
        q2 = Text("∫ u dv  =  u · v  −  ∫ v du", font=FONT, font_size=32, color=EMERALD).move_to([0, -1.00, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.2)
        self.play(Write(q2), run_time=1.2)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: FROM PRODUCT RULE ──────────────────────────────────────
        self.start_seg("s02_from_product")
        hdr = self.make_header("Từ quy tắc tích viết ngược", "Lấy tích phân hai vế d(u·v) = u dv + v du")
        card = self.make_card("∫ u dv = u · v − ∫ v du", "Chuyển một tích phân khó sang một tích phân dễ hơn", CYAN)
        eqs = VGroup(
            Text("d(u · v)  =  u dv  +  v du", font=FONT, font_size=32, color=CYAN).move_to([0, 2.75, 0]),
            Text("∫ d(u · v)  =  ∫ u dv  +  ∫ v du", font=FONT, font_size=30, color=WHITE).move_to([0, 1.55, 0]),
            Text("⇒   ∫ u dv  =  u·v  −  ∫ v du", font=FONT, font_size=32, color=EMERALD).move_to([0, 0.30, 0]),
        )
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(card), LaggedStart(*[FadeIn(e, shift=RIGHT * 0.2) for e in eqs], lag_ratio=0.55), run_time=2.8)
        self.end_seg(pad=4.4)

        self.play(FadeOut(eqs), run_time=0.4)

        # ── ACT 2: (u, v) PLANE RECTANGLE SPLIT ───────────────────────────
        OX, OY = -2.65, -0.85
        U1, V1 = 1.45, 1.15
        U2, V2 = 5.15, 4.15

        def uv_pt(u: float, v: float):
            return np.array([OX + u, OY + v, 0.0])

        ax_u = Line(uv_pt(0, 0), uv_pt(5.55, 0), stroke_color="#94a3b8", stroke_width=2.4)
        ax_v = Line(uv_pt(0, 0), uv_pt(0, 4.55), stroke_color="#94a3b8", stroke_width=2.4)
        lu = Text("u", font=FONT, font_size=24, color="#cbd5e1").move_to(uv_pt(5.45, -0.32))
        lv = Text("v", font=FONT, font_size=24, color="#cbd5e1").move_to(uv_pt(-0.32, 4.45))

        def curve_v(u: float) -> float:
            t = (u - U1) / (U2 - U1)
            return V1 + (V2 - V1) * (t**0.72)

        us = np.linspace(U1, U2, 80)
        uv_curve = VMobject(stroke_color=WHITE, stroke_width=4.0).set_points_as_corners([uv_pt(float(u), curve_v(float(u))) for u in us])

        # Regions
        left_pts = [uv_pt(0, V1)] + [uv_pt(float(u), curve_v(float(u))) for u in us] + [uv_pt(0, V2)]
        reg_left = Polygon(*left_pts, fill_color=CYAN, fill_opacity=0.42, stroke_color=CYAN, stroke_width=1.8)

        bot_pts = [uv_pt(U1, 0)] + [uv_pt(float(u), curve_v(float(u))) for u in us] + [uv_pt(U2, 0)]
        reg_bot = Polygon(*bot_pts, fill_color=AMBER, fill_opacity=0.42, stroke_color=AMBER, stroke_width=1.8)

        small_rect = Rectangle(width=U1, height=V1, fill_color="#1e293b", fill_opacity=0.9, stroke_color="#64748b", stroke_width=2.0).move_to(uv_pt(U1 / 2, V1 / 2))
        lbl_sm = Text("u₁v₁", font=FONT, font_size=22, color="#94a3b8").move_to(small_rect.get_center())
        lbl_big = Text("u₂v₂", font=FONT, font_size=22, color=WHITE).move_to(uv_pt(U2 + 0.35, V2 + 0.25))

        self.start_seg("s03_rect_picture")
        hdr2 = self.make_header("Hình học trên mặt phẳng (u, v)", "Đường cong chia hình chữ L thành 2 mảnh")
        card2 = self.make_card("Mảnh xanh + Mảnh vàng = u₂v₂ − u₁v₁", "Hai vùng diện tích bổ khuyết cho nhau", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card2), Create(ax_u), Create(ax_v), FadeIn(lu), FadeIn(lv), FadeIn(small_rect), FadeIn(lbl_sm), Create(uv_curve), FadeIn(lbl_big), run_time=1.5)
        hdr, card = hdr2, card2
        self.end_seg(pad=4.4)

        self.start_seg("s04_two_integrals")
        l_udv = Text("∫ u dv", font=FONT, font_size=28, color=WHITE).move_to(uv_pt(1.55, 2.75))
        l_vdu = Text("∫ v du", font=FONT, font_size=28, color=WHITE).move_to(uv_pt(3.55, 1.35))
        card3 = self.make_card("Xanh: ∫ u dv (dải ngang) | Vàng: ∫ v du (dải dọc)", "Cộng lại lấp kín phần hiệu hai hình chữ nhật", CYAN)
        self.play(ReplacementTransform(card, card3), FadeIn(reg_left), FadeIn(l_udv), run_time=1.3)
        card = card3
        self.play(FadeIn(reg_bot), FadeIn(l_vdu), run_time=1.3)
        self.end_seg(pad=4.4)

        self.start_seg("s05_area_subtraction")
        card4 = self.make_card("∫ u dv  =  (u₂v₂ − u₁v₁)  −  ∫ v du", "Lấy hiệu 2 hình chữ nhật trừ đi phần dễ tính!", EMERALD)
        big_frame = Rectangle(width=U2, height=V2, stroke_color=EMERALD, stroke_width=4.0).move_to(uv_pt(U2 / 2, V2 / 2))
        self.play(ReplacementTransform(card, card4), Create(big_frame), run_time=1.4)
        card = card4
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(ax_u, ax_v, lu, lv, small_rect, lbl_sm, lbl_big, uv_curve, reg_left, reg_bot, l_udv, l_vdu, big_frame)), run_time=0.5)

        # ── ACT 3: EXAMPLE ∫ x cos x dx ──────────────────────────────────
        self.start_seg("s06_example_xcosx")
        hdr3 = self.make_header("Ví dụ 1: ∫ x · cos x dx", "Chọn u hợp lý để bậc của x hạ xuống")
        card5 = self.make_card("u = x  ⇒  du = dx", "dv = cos x dx  ⇒  v = sin x", CYAN)
        ex1 = VGroup(
            Text("u = x", font=FONT, font_size=32, color=CYAN).move_to([-1.85, 2.35, 0]),
            Text("du = dx", font=FONT, font_size=32, color=EMERALD).move_to([1.85, 2.35, 0]),
            Text("dv = cos x dx", font=FONT, font_size=30, color=AMBER).move_to([-1.85, 1.05, 0]),
            Text("v = sin x", font=FONT, font_size=30, color=VIOLET).move_to([1.85, 1.05, 0]),
        )
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card5), FadeIn(ex1), run_time=1.3)
        hdr, card = hdr3, card5
        self.end_seg(pad=4.4)

        self.start_seg("s07_finish_xcosx")
        res1 = Text("= x·sin x − ∫ sin x dx\n= x·sin x + cos x + C", font=FONT, font_size=31, color=EMERALD, line_spacing=1.35).move_to([0, 1.55, 0])
        card6 = self.make_card("Tích phân mới nhẹ hơn hẳn!", "∫ x·cos x dx = x·sin x + cos x + C", EMERALD)
        self.play(ReplacementTransform(ex1, res1), ReplacementTransform(card, card6), run_time=1.3)
        card = card6
        self.end_seg(pad=4.4)

        self.start_seg("s08_wrong_choice")
        bad = Text("✗ Chọn ngược: u = cos x, dv = x dx\n⇒ v = x²/2  (bậc tăng vọt!)", font=FONT, font_size=28, color=ROSE, line_spacing=1.35).move_to([0, 1.55, 0])
        card7 = self.make_card("Chọn sai làm bài toán phình to!", "Tránh để đa thức ở trong dv", ROSE)
        self.play(ReplacementTransform(res1, bad), ReplacementTransform(card, card7), run_time=1.2)
        card = card7
        self.end_seg(pad=4.4)

        # ── ACT 4: ∫ ln x dx TRICK ────────────────────────────────────────
        self.start_seg("s09_lnx_trick")
        hdr4 = self.make_header("Ví dụ 2: Mẹo với ∫ ln x dx", "Coi dv = 1 · dx")
        lnx = Text("u = ln x  ⇒  du = dx / x\ndv = 1·dx  ⇒  v = x\n\n∫ ln x dx = x·ln x − ∫ 1 dx\n= x·ln x − x + C", font=FONT, font_size=27, color=CYAN, line_spacing=1.32).move_to([0, 1.45, 0])
        card8 = self.make_card("∫ ln x dx = x·ln x − x + C", "Nhân v · du = x · (1/x) = 1 rất gọn!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(bad, lnx), ReplacementTransform(card, card8), run_time=1.4)
        hdr, card = hdr4, card8
        self.end_seg(pad=4.4)

        self.play(FadeOut(lnx), run_time=0.4)

        # ── ACT 5: LIATE PRIORITY ─────────────────────────────────────────
        self.start_seg("s10_liate_rule")
        hdr5 = self.make_header("Thứ tự ưu tiên chọn u (LIATE)", "Hàm đứng trước ưu tiên đặt làm u")
        card9 = self.make_card("Từ trên xuống: đạo hàm làm nhẹ bài toán", "Nhớ nhanh thứ tự 5 họ hàm quen thuộc", AMBER)
        liate = [
            ("L — Logarit", "ln x, log x", CYAN),
            ("I — Lượng giác ngược", "arcsin x, arctan x", VIOLET),
            ("A — Đa thức / Đại số", "x, x², x³", EMERALD),
            ("T — Lượng giác", "sin x, cos x", AMBER),
            ("E — Hàm mũ", "eˣ, 2ˣ", ROSE),
        ]
        rows = VGroup()
        for idx, (lbl, ex, col) in enumerate(liate):
            y = 3.25 - idx * 0.90
            r = RoundedRectangle(corner_radius=0.14, width=6.6, height=0.72, fill_color="#111b30", fill_opacity=0.9, stroke_color=col, stroke_width=2.0).move_to([0, y, 0])
            t1 = Text(lbl, font=FONT, font_size=23, color=col).move_to([-1.55, y, 0])
            t2 = Text(ex, font=FONT, font_size=21, color="#cbd5e1").move_to([1.95, y, 0])
            rows.add(VGroup(r, t1, t2))
        self.play(ReplacementTransform(hdr, hdr5), ReplacementTransform(card, card9), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.22), run_time=2.2)
        hdr, card = hdr5, card9
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(stage, rows, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Tích phân từng phần", "Quy tắc tích viết ngược trên mặt phẳng (u, v)")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=2.9, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("∫ u dv  =  u · v  −  ∫ v du", font=FONT, font_size=36, color=EMERALD).move_to([0, 1.85, 0])
        st2 = Text("Chọn u theo LIATE để ∫ v du đơn giản hơn", font=FONT, font_size=24, color="#e2e8f0").move_to([0, 0.75, 0])
        self.play(FadeIn(sbox), Write(st1), FadeIn(st2), run_time=1.5)
        self.end_seg(pad=4.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
