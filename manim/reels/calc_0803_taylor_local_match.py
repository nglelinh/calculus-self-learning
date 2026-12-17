"""Reel calc-0803-taylor-local-match:
Đa thức Taylor & Maclaurin: Vì sao ta có thể xấp xỉ hàm cong bằng đa thức?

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
from vo_scripts_calc_0803_taylor_local_match import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0803_tay")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def taylor_sin(x: float, deg: int) -> float:
    s = 0.0
    for k in range((deg - 1) // 2 + 1):
        p = 2 * k + 1
        s += ((-1) ** k) * (x ** p) / math.factorial(p)
    return s


# Math check: sin(0.5) using P_5
assert abs(taylor_sin(0.5, 5) - math.sin(0.5)) < 3e-5


class TaylorLocalMatch(Scene):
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

    def end_seg(self, pad: float = 3.5):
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
        h_title = Text("Đa thức Taylor\n& Maclaurin", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Cách máy tính tính sin(0,5) chỉ bằng +, −, ×, ÷", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.2, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("sin(x)  ≈  x − x³/3! + x⁵/5! − …", font=FONT, font_size=29, color=CYAN).move_to([0, -0.15, 0])
        q2 = Text("sin(0,5) ≈ 0,47943", font=FONT, font_size=30, color=EMERALD).move_to([0, -1.00, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.2)
        self.play(Write(q2), run_time=1.2)
        self.end_seg(pad=3.4)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # Plot mapping: x ∈ [-5.2, 5.2], y ∈ [-2.4, 2.4]
        def pt(x: float, y: float):
            sx = (x / 5.2) * 3.35
            sy = CY_ST + (y / 2.4) * 2.55
            return np.array([sx, sy, 0.0])

        def build_clamped(func, col, width=3.4, n_pts=240):
            xs = np.linspace(-5.1, 5.1, n_pts)
            segs = []
            cur = []
            for x in xs:
                y = func(float(x))
                if abs(y) <= 2.35:
                    cur.append(pt(float(x), y))
                else:
                    if len(cur) >= 2:
                        segs.append(VMobject(stroke_color=col, stroke_width=width).set_points_as_corners(cur))
                    cur = []
            if len(cur) >= 2:
                segs.append(VMobject(stroke_color=col, stroke_width=width).set_points_as_corners(cur))
            return VGroup(*segs)

        ax_x = Line(pt(-5.1, 0), pt(5.1, 0), stroke_color="#64748b", stroke_width=2.0)
        ax_y = Line(pt(0, -2.3), pt(0, 2.3), stroke_color="#64748b", stroke_width=2.0)
        sin_curve = build_clamped(math.sin, CYAN, width=4.4)

        # ── ACT 1: ORDER 0 & 1 ────────────────────────────────────────────
        self.start_seg("s02_order0_1")
        hdr = self.make_header("Bắt chước sin x quanh x = 0", "Bắt đầu từ cùng giá trị và cùng tiếp tuyến")
        card = self.make_card("P₀(x) = 0   →   P₁(x) = x", "Cùng đi qua gốc (0, 0) và có cùng độ dốc 1", AMBER)
        p1_curve = build_clamped(lambda x: x, AMBER, width=3.4)
        self.play(FadeIn(hdr), FadeIn(stage), Create(ax_x), Create(ax_y), Create(sin_curve), FadeIn(card), run_time=1.3)
        self.play(Create(p1_curve), run_time=1.5)
        self.end_seg(pad=3.4)

        self.start_seg("s03_higher_derivs")
        card2 = self.make_card("Khớp đạo hàm bậc n rồi chia cho n!", "Hệ số thứ k là f⁽ᵏ⁾(0) / k!", VIOLET)
        self.play(ReplacementTransform(card, card2), run_time=0.6)
        card = card2
        self.end_seg(pad=3.4)

        self.start_seg("s04_sine_series")
        card3 = self.make_card("sin x = x − x³/3! + x⁵/5! − x⁷/7! + …", "Các số hạng bậc chẵn bằng 0, bậc lẻ đan dấu!", EMERALD)
        self.play(ReplacementTransform(card, card3), run_time=0.6)
        card = card3
        self.end_seg(pad=3.4)

        # ── ACT 2: HUG SINE (P1 → P3 → P5 → P7 → P9) ─────────────────────
        self.start_seg("s05_hug_sine")
        hdr2 = self.make_header("Đa thức Maclaurin ôm sát sin x", "Càng tăng bậc, vùng khớp càng vươn xa")
        self.play(ReplacementTransform(hdr, hdr2), run_time=0.5)
        hdr = hdr2
        cur_p = p1_curve
        colors = {3: AMBER, 5: VIOLET, 7: ROSE, 9: EMERALD}
        for deg in (3, 5, 7, 9):
            nxt = build_clamped(lambda x, d=deg: taylor_sin(x, d), colors[deg], width=3.8)
            c_new = self.make_card(f"Đa thức bậc P_{deg}(x)", f"Khớp đúng {deg} đạo hàm đầu tiên tại x = 0", colors[deg])
            self.play(ReplacementTransform(cur_p, nxt), ReplacementTransform(card, c_new), run_time=1.9)
            cur_p, card = nxt, c_new
            self.wait(0.8)
        self.end_seg(pad=3.4)

        self.play(FadeOut(VGroup(ax_x, ax_y, sin_curve, cur_p)), run_time=0.45)

        # ── ACT 3: NUMERIC sin(0.5) ───────────────────────────────────────
        self.start_seg("s06_numeric_sin")
        hdr3 = self.make_header("Tính tay sin(0,5) chỉ 3 số hạng", "Khớp tới 5 chữ số thập phân!")
        card4 = self.make_card("P₅(0,5) ≈ 0,47943", "Sai số nhỏ hơn 0,00003!", EMERALD)
        num_txt = Text("P₅(0,5) = 0,5 − 0,5³/6 + 0,5⁵/120\n\n= 0,5 − 0,02083 + 0,00026\n\n= 0,47943  (sin 0,5 = 0,47943!)", font=FONT, font_size=26, color=EMERALD, line_spacing=1.35)
        fitw(num_txt, 6.8)
        num_txt.move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card4), FadeIn(num_txt), run_time=1.4)
        hdr, card = hdr3, card4
        self.end_seg(pad=3.4)

        # ── ACT 4: cos x & e^x ────────────────────────────────────────────
        self.start_seg("s07_cos_and_exp")
        ce_txt = Text("cos x = 1 − x²/2! + x⁴/4! − x⁶/6! + …\n\n\neˣ = 1 + x + x²/2! + x³/3! + x⁴/4! + …", font=FONT, font_size=27, color=CYAN, line_spacing=1.35)
        fitw(ce_txt, 6.8)
        ce_txt.move_to([0, CY_ST, 0])
        card5 = self.make_card("cos x: bậc chẵn | eˣ: mọi bậc", "Đạo hàm chuỗi sin x cho ngay chuỗi cos x!", CYAN)
        self.play(ReplacementTransform(num_txt, ce_txt), ReplacementTransform(card, card5), run_time=1.3)
        card = card5
        self.end_seg(pad=3.4)

        # ── ACT 5: CONVERGENCE WARNING ────────────────────────────────────
        self.start_seg("s08_radius_warning")
        w_txt = Text("1 / (1 − x) = 1 + x + x² + x³ + …\n\nCHỈ hội tụ khi  |x| < 1!\n\nNgoài khoảng đó ⇒ phân kỳ", font=FONT, font_size=28, color=ROSE, line_spacing=1.35)
        fitw(w_txt, 6.8)
        w_txt.move_to([0, CY_ST, 0])
        card6 = self.make_card("Cảnh báo bán kính hội tụ!", "Không phải chuỗi nào cũng hội tụ trên mọi x ∈ ℝ", ROSE)
        self.play(ReplacementTransform(ce_txt, w_txt), ReplacementTransform(card, card6), run_time=1.3)
        card = card6
        self.end_seg(pad=3.4)

        self.start_seg("s09_factorial_wins")
        f_txt = Text("sin x, cos x, eˣ hội tụ trên toàn bộ ℝ!\n\nVì khi n đủ lớn:\n\nn!  ≫  |x|ⁿ   ⇒   |x|ⁿ / n! → 0", font=FONT, font_size=28, color=EMERALD, line_spacing=1.35)
        fitw(f_txt, 6.8)
        f_txt.move_to([0, CY_ST, 0])
        card7 = self.make_card("Giai thừa n! luôn thắng lũy thừa xⁿ", "Với mọi số thực x dù lớn đến 10 hay 100!", EMERALD)
        self.play(ReplacementTransform(w_txt, f_txt), ReplacementTransform(card, card7), run_time=1.3)
        card = card7
        self.end_seg(pad=3.4)

        self.play(FadeOut(VGroup(stage, f_txt, card)), run_time=0.5)

        # ── ACT 6: GENERAL TAYLOR FORMULA ─────────────────────────────────
        self.start_seg("s10_taylor_formula")
        hdr4 = self.make_header("Công thức Taylor quanh tâm a", "Trường hợp a = 0 gọi là Maclaurin")
        self.play(ReplacementTransform(hdr, hdr4), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.1, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("f(x)  ≈  ∑ [ f⁽ᵏ⁾(a) / k! ] · (x − a)ᵏ", font=FONT, font_size=29, color=EMERALD)
        fitw(st1, 7.0)
        st1.move_to([0, 1.85, 0])
        st2 = Text("Khớp dần giá trị, độ dốc, độ cong tại điểm a", font=FONT, font_size=23, color="#e2e8f0").move_to([0, 0.75, 0])
        self.play(FadeIn(sbox), Write(st1), FadeIn(st2), run_time=1.5)
        self.end_seg(pad=3.4)

        self.start_seg("s11_summary")
        f_box = RoundedRectangle(corner_radius=0.20, width=7.4, height=1.35, fill_color="#112233", fill_opacity=0.94, stroke_color=AMBER, stroke_width=2.4).move_to([0, -2.55, 0])
        f_lbl = Text("Biến hàm cong phức tạp → đa thức dễ tính!", font=FONT, font_size=25, color=AMBER)
        fitw(f_lbl, 6.9)
        f_lbl.move_to(f_box.get_center())
        self.play(FadeIn(f_box), Write(f_lbl), run_time=1.1)
        self.end_seg(pad=3.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
