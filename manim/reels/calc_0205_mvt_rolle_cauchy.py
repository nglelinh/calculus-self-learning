"""Reel calc-0205-mvt-rolle-cauchy:
Định lý giá trị trung bình: Từ Rolle đến Lagrange và các hệ quả quan trọng.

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
from vo_scripts_calc_0205_mvt_rolle_cauchy import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0205_mvt")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: parabola f(x) = x^2 on [0, 2]
assert abs((2.0**2 - 0.0**2) / (2.0 - 0.0) - 2.0) < 1e-12
assert abs(2.0 * 1.0 - 2.0) < 1e-12


class MvtRolleCauchy(Scene):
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

    def end_seg(self, pad: float = 4.1):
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
        h_title = Text("Định lý\nGiá trị trung bình", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Tiếp tuyến song song với dây cung", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.25, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("120 km / 2 giờ  =  60 km/h", font=FONT, font_size=32, color=CYAN).move_to([0, -0.10, 0])
        q2 = Text("Chắc chắn có lúc v(c) = 60 km/h!", font=FONT, font_size=27, color=EMERALD).move_to([0, -0.95, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.2)
        self.play(Write(q2), run_time=1.2)
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        # ── SHARED STAGE ──────────────────────────────────────────────────
        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: ROLLE'S THEOREM ────────────────────────────────────────
        def f_rolle(x: float) -> float:
            return 0.75 + 1.85 * math.sin(math.pi * (x + 2.4) / 4.8)

        xs_r = np.linspace(-2.4, 2.4, 160)
        c_rolle = VMobject(stroke_color=CYAN, stroke_width=4.2).set_points_as_corners(
            [np.array([x, CY_ST - 1.15 + f_rolle(float(x)), 0]) for x in xs_r]
        )
        pA_r = Dot([-2.4, CY_ST - 1.15 + f_rolle(-2.4), 0], radius=0.10, color=WHITE)
        pB_r = Dot([2.4, CY_ST - 1.15 + f_rolle(2.4), 0], radius=0.10, color=WHITE)
        sec_r = DashedLine(pA_r.get_center(), pB_r.get_center(), stroke_color="#94a3b8", stroke_width=2.2)

        self.start_seg("s02_rolle_setup")
        hdr = self.make_header("Định lý Rolle: f(a) = f(b)", "Hai đầu mút cùng độ cao trên đường cong trơn")
        card = self.make_card("f(a) = f(b), liên tục & khả vi", "Đường cong đi lên rồi quay lại độ cao ban đầu", CYAN)
        self.play(FadeIn(hdr), FadeIn(stage), Create(c_rolle), FadeIn(pA_r), FadeIn(pB_r), Create(sec_r), FadeIn(card), run_time=1.3)
        self.end_seg(pad=4.0)

        self.start_seg("s03_rolle_peak")
        pC_r = Dot([0.0, CY_ST - 1.15 + f_rolle(0.0), 0], radius=0.12, color=AMBER)
        tan_r = Line([-1.65, pC_r.get_y(), 0], [1.65, pC_r.get_y(), 0], stroke_color=EMERALD, stroke_width=4.2)
        lbl_c = Text("c: f'(c) = 0", font=FONT, font_size=26, color=EMERALD).move_to([0.0, pC_r.get_y() + 0.45, 0])
        card2 = self.make_card("∃ c ∈ (a, b) sao cho f'(c) = 0", "Tại đỉnh cao nhất, tiếp tuyến nằm ngang!", EMERALD)
        self.play(ReplacementTransform(card, card2), FadeIn(pC_r, scale=0.7), Create(tan_r), FadeIn(lbl_c), run_time=1.3)
        card = card2
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(c_rolle, pA_r, pB_r, sec_r, pC_r, tan_r, lbl_c)), run_time=0.45)

        # ── ACT 2: TILTED MVT ─────────────────────────────────────────────
        def f_mvt(x: float) -> float:
            return 0.35 * x + 1.05 * math.sin(0.9 * (x + 2.4))

        def df_mvt(x: float) -> float:
            return 0.35 + 1.05 * 0.9 * math.cos(0.9 * (x + 2.4))

        a_m, b_m = -2.5, 2.5
        ya_m, yb_m = f_mvt(a_m), f_mvt(b_m)
        k_sec = (yb_m - ya_m) / (b_m - a_m)

        # Find exact c where df_mvt(c) == k_sec near peak (solve cos = ...)
        xs_m = np.linspace(a_m, b_m, 180)
        c_mvt_curve = VMobject(stroke_color=CYAN, stroke_width=4.2).set_points_as_corners(
            [np.array([float(x), CY_ST + f_mvt(float(x)), 0]) for x in xs_m]
        )
        ptA_m = np.array([a_m, CY_ST + ya_m, 0])
        ptB_m = np.array([b_m, CY_ST + yb_m, 0])
        sec_m = Line(ptA_m, ptB_m, stroke_color=AMBER, stroke_width=3.6)

        self.start_seg("s04_tilt_to_mvt")
        hdr2 = self.make_header("Định lý Giá trị trung bình", "Trường hợp nghiêng của định lý Rolle")
        card3 = self.make_card("k = [f(b) − f(a)] / (b − a)", "Độ dốc dây cung AB = tốc độ biến thiên trung bình", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card3), Create(c_mvt_curve), Create(sec_m), FadeIn(Dot(ptA_m, color=WHITE)), FadeIn(Dot(ptB_m, color=WHITE)), run_time=1.4)
        hdr, card = hdr2, card3
        self.end_seg(pad=4.0)

        # Slide parallel line up to tangent point c where df_mvt(c) = k_sec
        val_cos = (k_sec - 0.35) / (1.05 * 0.9)
        val_cos = max(-1.0, min(1.0, val_cos))
        c_opt = -2.4 + math.acos(val_cos) / 0.9
        yc_opt = f_mvt(c_opt)
        y_shift = (yc_opt - (ya_m + k_sec * (c_opt - a_m)))

        self.start_seg("s05_slide_tangent")
        sliding = sec_m.copy().set_stroke(color=EMERALD, width=4.4)
        pC_m = Dot([c_opt, CY_ST + yc_opt, 0], radius=0.12, color=EMERALD)
        lbl_cm = Text("f'(c) = k  (song song!)", font=FONT, font_size=24, color=EMERALD).move_to([c_opt + 0.55, CY_ST + yc_opt + 0.65, 0])
        card4 = self.make_card("f'(c) = [f(b) − f(a)] / (b − a)", "Trượt dây cung song song → vừa chạm tại c!", EMERALD)
        self.play(ReplacementTransform(card, card4), sliding.animate.shift(UP * y_shift), run_time=2.8, rate_func=smooth)
        card = card4
        self.play(FadeIn(pC_m), FadeIn(lbl_cm), run_time=0.9)
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(c_mvt_curve, sec_m, sliding, pC_m, lbl_cm)), run_time=0.45)

        # Remove lingering endpoint dots by fading stage contents cleanly
        for m in list(self.mobjects):
            if isinstance(m, Dot):
                self.remove(m)

        # ── ACT 3: PROOF IDEA VIA h(x) ────────────────────────────────────
        self.start_seg("s06_mvt_proof_idea")
        card5 = self.make_card("Chứng minh gọn bằng Rolle", "Đặt h(x) = f(x) − [f(a) + k(x − a)]", VIOLET)
        p_lines = VGroup(
            Text("h(a) = 0   và   h(b) = 0", font=FONT, font_size=30, color=CYAN).move_to([0, 2.75, 0]),
            Text("Áp dụng Rolle cho h(x):", font=FONT, font_size=26, color="#cbd5e1").move_to([0, 1.85, 0]),
            Text("∃c ∈ (a, b) :  h'(c) = 0", font=FONT, font_size=30, color=AMBER).move_to([0, 1.00, 0]),
            Text("⇒   f'(c)  =  k", font=FONT, font_size=34, color=EMERALD).move_to([0, 0.05, 0]),
        )
        self.play(ReplacementTransform(card, card5), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in p_lines], lag_ratio=0.45), run_time=2.8)
        card = card5
        self.end_seg(pad=4.0)

        self.play(FadeOut(p_lines), run_time=0.4)

        # ── ACT 4: PARABOLA CHECK f(x) = x^2 on [0, 2] ───────────────────
        self.start_seg("s07_parabola_check")
        hdr3 = self.make_header("Kiểm chứng: f(x) = x² trên [0, 2]", "Điểm c nằm ngay chính giữa đoạn")
        card6 = self.make_card("2c = (4 − 0)/(2 − 0) = 2  ⇒  c = 1", "Đạo hàm tại trung điểm c = 1 bằng đúng độ dốc dây cung!", EMERALD)
        p_check = VGroup(
            Text("Dây cung: (0, 0) → (2, 4)", font=FONT, font_size=28, color=AMBER).move_to([0, 2.85, 0]),
            Text("k = (4 − 0) / (2 − 0) = 2", font=FONT, font_size=30, color=CYAN).move_to([0, 1.95, 0]),
            Text("f'(c) = 2c = 2", font=FONT, font_size=30, color=WHITE).move_to([0, 1.05, 0]),
            Text("⇒  c = 1  (chính giữa [0, 2]!)", font=FONT, font_size=31, color=EMERALD).move_to([0, 0.05, 0]),
        )
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card6), LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in p_check], lag_ratio=0.4), run_time=2.6)
        hdr, card = hdr3, card6
        self.end_seg(pad=4.0)

        self.play(FadeOut(p_check), run_time=0.4)

        # ── ACT 5: COUNTEREXAMPLE |x| on [-1, 1] ──────────────────────────
        self.start_seg("s08_counterexample")
        hdr4 = self.make_header("Phản ví dụ: f(x) = |x| trên [−1, 1]", "Thiếu tính khả vi → Định lý hỏng!")
        card7 = self.make_card("f(−1) = f(1) = 1 nhưng không có f'(c) = 0", "Tại x = 0 có góc nhọn, đạo hàm không tồn tại", ROSE)
        v_left = Line([-2.0, CY_ST + 1.5, 0], [0, CY_ST - 0.5, 0], stroke_color=ROSE, stroke_width=4.6)
        v_right = Line([0, CY_ST - 0.5, 0], [2.0, CY_ST + 1.5, 0], stroke_color=ROSE, stroke_width=4.6)
        p_cusp = Dot([0, CY_ST - 0.5, 0], radius=0.13, color=AMBER)
        lbl_no = Text("Gãy góc! Không khả vi", font=FONT, font_size=24, color=AMBER).move_to([0, CY_ST - 1.05, 0])
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card7), Create(v_left), Create(v_right), FadeIn(p_cusp), FadeIn(lbl_no), run_time=1.4)
        hdr, card = hdr4, card7
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(v_left, v_right, p_cusp, lbl_no)), run_time=0.45)

        # ── ACT 6: CONSEQUENCES ───────────────────────────────────────────
        self.start_seg("s09_lipschitz_est")
        card8 = self.make_card("|sin b − sin a| ≤ |b − a|", "Vì |cos c| ≤ 1 với mọi c (bất đẳng thức Lipschitz)", CYAN)
        l_txt = Text("sin b − sin a = cos(c) · (b − a)\n\n|cos(c)| ≤ 1\n\n⇒  |sin b − sin a| ≤ |b − a|", font=FONT, font_size=29, color=CYAN, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(card, card8), FadeIn(l_txt), run_time=1.4)
        card = card8
        self.end_seg(pad=4.0)

        self.start_seg("s10_zero_deriv")
        card9 = self.make_card("f'(x) = 0 trên (a, b) ⇒ f(x) = C", "Mọi cặp điểm đều có f(b) − f(a) = 0·(b − a) = 0", EMERALD)
        z_txt = Text("f'(x) = 0  ∀x ∈ (a, b)\n\n⇒  f(b) − f(a) = 0\n\n⇒  f là hàm hằng số!", font=FONT, font_size=30, color=EMERALD, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(card, card9), ReplacementTransform(l_txt, z_txt), run_time=1.2)
        card = card9
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(stage, z_txt, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Định lý Giá trị trung bình", "Tốc độ tức thời = tốc độ trung bình")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("f liên tục trên [a, b], khả vi trên (a, b)", font=FONT, font_size=26, color=CYAN).move_to([0, 2.05, 0])
        st2 = Text("∃c ∈ (a, b) :  f'(c) = [f(b) − f(a)] / (b − a)", font=FONT, font_size=27, color=EMERALD)
        fitw(st2, 7.0)
        st2.move_to([0, 0.90, 0])
        self.play(FadeIn(sbox), FadeIn(st1), Write(st2), run_time=1.5)
        self.end_seg(pad=4.2)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
