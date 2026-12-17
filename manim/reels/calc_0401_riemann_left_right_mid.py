"""Reel calc-0401-riemann-left-right-mid:
Tổng Riemann: Vì sao chia càng mịn thì diện tích càng hội tụ chính xác?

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
from vo_scripts_calc_0401_riemann_left_right_mid import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0401_rie")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def rsum(n: int, mode: str = "left") -> float:
    dx = 2.0 / n
    s = 0.0
    for k in range(n):
        if mode == "left":
            x = k * dx
        elif mode == "right":
            x = (k + 1) * dx
        else:
            x = (k + 0.5) * dx
        s += (x * x) * dx
    return s


assert abs(rsum(4, "left") - 1.75) < 1e-12
assert abs(rsum(4, "right") - 3.75) < 1e-12
assert abs(rsum(4, "mid") - 2.625) < 1e-12
assert abs(rsum(100, "right") - rsum(100, "left") - 0.08) < 1e-12


class RiemannLeftRightMid(Scene):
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
        h_title = Text("Tổng Riemann\n& Tích phân xác định", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Cắt nhỏ thành hình chữ nhật để đo diện tích cong", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.2, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("∫₀² x² dx  =  lim ∑ f(xₖ*) · Δx", font=FONT, font_size=29, color=CYAN).move_to([0, -0.15, 0])
        q2 = Text("Đáp số đúng: 8/3 ≈ 2,667", font=FONT, font_size=30, color=EMERALD).move_to([0, -1.00, 0])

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

        PX0, PX1 = -2.95, 2.95
        PY0, PY1 = -0.75, 3.65

        def pt(x: float, y: float):
            sx = PX0 + (x / 2.0) * (PX1 - PX0)
            sy = PY0 + (y / 4.0) * (PY1 - PY0)
            return np.array([sx, sy, 0.0])

        ax_x = Line(pt(0, 0), pt(2.08, 0), stroke_color="#94a3b8", stroke_width=2.4)
        ax_y = Line(pt(0, 0), pt(0, 4.18), stroke_color="#94a3b8", stroke_width=2.4)
        xs_c = np.linspace(0.0, 2.0, 120)
        curve = VMobject(stroke_color=WHITE, stroke_width=4.2).set_points_as_corners([pt(float(x), float(x * x)) for x in xs_c])

        def make_bars(n: int, mode: str, col: str, op: float = 0.48) -> VGroup:
            g = VGroup()
            dx = 2.0 / n
            for k in range(n):
                xL = k * dx
                xR = (k + 1) * dx
                xm = xL if mode == "left" else (xR if mode == "right" else 0.5 * (xL + xR))
                h = xm * xm
                if h < 1e-6:
                    continue
                p0 = pt(xL, 0)
                p1 = pt(xR, h)
                r = Rectangle(
                    width=p1[0] - p0[0], height=p1[1] - p0[1],
                    fill_color=col, fill_opacity=op,
                    stroke_color=col, stroke_width=max(0.7, 2.2 - 0.08 * n),
                ).move_to([(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0])
                g.add(r)
            return g

        # ── ACT 1: PARTITION ──────────────────────────────────────────────
        self.start_seg("s02_partition")
        hdr = self.make_header("f(x) = x² trên [0, 2]", "Chia thành n khoảng đều nhau, Δx = 2/n")
        card = self.make_card("n = 4  ⇒  Δx = 0,5", "Dựng 4 hình chữ nhật chạm vào đồ thị", CYAN)
        b_left4 = make_bars(4, "left", CYAN, 0.52)
        self.play(FadeIn(hdr), FadeIn(stage), Create(ax_x), Create(ax_y), Create(curve), FadeIn(card), run_time=1.2)
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in b_left4], lag_ratio=0.18), run_time=2.0)
        self.end_seg(pad=4.4)

        # ── ACT 2: LEFT VS RIGHT ──────────────────────────────────────────
        self.start_seg("s03_left_vs_right")
        b_right4 = make_bars(4, "right", ROSE, 0.36)
        card2 = self.make_card("Tổng trái L₄ < Diện tích thật < Tổng phải R₄", "Hàm tăng: trái hụt dưới cong, phải nhô lên trên", ROSE)
        self.play(ReplacementTransform(card, card2), FadeIn(b_right4), run_time=1.4)
        card = card2
        self.end_seg(pad=4.4)

        self.start_seg("s04_n4_numbers")
        card3 = self.make_card("L₄ = 1,75   |   R₄ = 3,75", "Chênh lệch R₄ − L₄ = 2,00 (còn khá thô!)", AMBER)
        self.play(ReplacementTransform(card, card3), run_time=0.6)
        card = card3
        self.end_seg(pad=4.4)

        self.start_seg("s05_telescoping_gap")
        card4 = self.make_card("Rₙ − Lₙ = [f(2) − f(0)] · Δx = 8 / n", "Dồn mọi ô sai số sang cột phải = 4 · (2/n)", AMBER)
        self.play(ReplacementTransform(card, card4), run_time=0.6)
        card = card4
        self.end_seg(pad=4.4)

        # ── ACT 3: REFINE n = 8 → 16 → 32 ────────────────────────────────
        self.start_seg("s06_refine_n")
        cur_grp = VGroup(b_left4, b_right4)
        for n_val in (8, 16, 32):
            bl = make_bars(n_val, "left", CYAN, 0.50)
            br = make_bars(n_val, "right", ROSE, 0.28)
            nxt_grp = VGroup(bl, br)
            cn = self.make_card(f"n = {n_val}:  L = {rsum(n_val,'left'):.3f}  |  R = {rsum(n_val,'right'):.3f}", f"Khoảng kẹp R − L = {8.0/n_val:.3f} (giảm một nửa mỗi bước!)", EMERALD)
            self.play(ReplacementTransform(cur_grp, nxt_grp), ReplacementTransform(card, cn), run_time=1.8)
            cur_grp, card = nxt_grp, cn
            self.wait(0.8)
        self.end_seg(pad=4.4)

        # ── ACT 4: MIDPOINT ───────────────────────────────────────────────
        self.start_seg("s07_midpoint")
        b_mid4 = make_bars(4, "mid", EMERALD, 0.52)
        card_m = self.make_card("Tổng điểm giữa M₄ = 2,625", "Phần thừa và thiếu tự bù trừ → cực sát 2,667!", EMERALD)
        self.play(ReplacementTransform(cur_grp, b_mid4), ReplacementTransform(card, card_m), run_time=1.4)
        card = card_m
        self.end_seg(pad=4.4)

        # ── ACT 5: EXACT LIMIT ────────────────────────────────────────────
        self.start_seg("s08_exact_limit")
        area_ex = Polygon(pt(0, 0), *[pt(float(x), float(x * x)) for x in xs_c], pt(2, 0), fill_color=EMERALD, fill_opacity=0.45, stroke_width=0)
        card_ex = self.make_card("∫₀² x² dx = 8/3 ≈ 2,667", "Khi n → ∞, mọi tổng Lₙ, Mₙ, Rₙ đều hội tụ về 8/3!", EMERALD)
        self.play(FadeOut(b_mid4), FadeIn(area_ex), ReplacementTransform(card, card_ex), run_time=1.4)
        card = card_ex
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(ax_x, ax_y, curve, area_ex)), run_time=0.45)

        # ── ACT 6: SIGNED AREA & DEFINITION ──────────────────────────────
        self.start_seg("s09_signed_area")
        card_s = self.make_card("Diện tích CÓ DẤU", "Phần dưới trục hoành (f(x) < 0) mang dấu âm (−)", VIOLET)
        s_txt = Text("∫ f(x) dx  =  (+ phần trên Ox)  −  (phần dưới Ox)", font=FONT, font_size=26, color=VIOLET)
        fitw(s_txt, 6.8)
        s_txt.move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(card, card_s), FadeIn(s_txt), run_time=1.2)
        card = card_s
        self.end_seg(pad=4.4)

        self.start_seg("s10_def_integral")
        d_txt = Text("∫ₐᵇ f(x) dx  =  lim_{n→∞} ∑ f(xₖ*) · Δx", font=FONT, font_size=28, color=CYAN)
        fitw(d_txt, 6.8)
        d_txt.move_to([0, CY_ST, 0])
        card_d = self.make_card("Ký hiệu ∫ = chữ S kéo dài (Sum)", "Tổng vô hạn những dải chữ nhật siêu hẹp", CYAN)
        self.play(ReplacementTransform(s_txt, d_txt), ReplacementTransform(card, card_d), run_time=1.2)
        card = card_d
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(stage, d_txt, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Tổng Riemann", "Bản chất gốc rễ của tích phân xác định")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("1. Chia nhỏ đoạn [a, b] thành n phần\n2. Cộng diện tích n hình chữ nhật\n3. Đẩy n → ∞ để sai số về 0", font=FONT, font_size=26, color=WHITE, line_spacing=1.35).move_to([0, 1.35, 0])
        self.play(FadeIn(sbox), FadeIn(st1), run_time=1.4)
        self.end_seg(pad=4.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
