"""Reel calc-0505-improper-p-test-limit:
Tích phân suy rộng: Cắt cụt, lấy giới hạn và ranh giới vàng p = 1.

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0505_improper_p_test_limit import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0505_imp")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs((1.0 - 1.0 / 100.0) - 0.99) < 1e-12
assert abs((2.0 * math.sqrt(100.0) - 2.0) - 18.0) < 1e-12
assert abs(1.0 / (2.0 - 1.0) - 1.0) < 1e-12
assert abs(1.0 / (1.0 - 0.5) - 2.0) < 1e-12


class ImproperPTestLimit(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 11.0))
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 6.2):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=38, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_badge(self, line1: str, line2: str, color=CYAN):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.9, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=color, stroke_width=2.5,
        ).move_to([0, -3.55, 0])
        t1 = Text(line1, font=FONT, font_size=27, color=color)
        fitw(t1, 7.3)
        t2 = Text(line2, font=FONT, font_size=21, color=WHITE)
        fitw(t2, 7.3)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to(box.get_center())
        grp.set_z_index(30)
        return VGroup(box, grp)

    def construct(self):
        add_bg(self)
        self._load_timeline()

        wm = Text("Giải tích", font=FONT, font_size=20, color=WHITE).set_opacity(0.35)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        panel = RoundedRectangle(
            corner_radius=0.26, width=7.9, height=5.8,
            fill_color="#0b1020", fill_opacity=0.82,
            stroke_color="#2a3554", stroke_width=2.0,
        ).move_to([0, 1.45, 0])

        # ---- s01_hook ----
        self.start_seg("s01_hook")
        h_title = Text("Tích phân suy rộng\n& Ranh giới p = 1", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.25)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Diện tích kéo dài vô hạn — khi nào hữu hạn?", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 2.05, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("∫₁^∞ (1 / x²) dx = 1   (hội tụ!)", font=FONT, font_size=28, color=EMERALD)
        h_f2 = Text("∫₁^∞ (1 / √x) dx = +∞  (phân kỳ!)", font=FONT, font_size=28, color=ROSE)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_cutoff_idea ----
        self.start_seg("s02_cutoff_idea")
        header = self.make_header("Mẹo cắt cụt lấy giới hạn", "Không thay trực tiếp ∞ vào nguyên hàm")
        cut_txt = VGroup(
            Text("Bước 1: Cắt miền [1, ∞) thành [1, R]", font=FONT, font_size=27, color=WHITE),
            Text("Bước 2: Tính tích phân hữu hạn từ 1 đến R", font=FONT, font_size=27, color=CYAN),
            Text("Bước 3: Đẩy R → ∞ để xét giới hạn", font=FONT, font_size=27, color=AMBER),
            Text("∫₁^∞ f(x) dx  =  lim_{R→∞} ∫₁^R f(x) dx", font=FONT, font_size=29, color=EMERALD),
        ).arrange(DOWN, buff=0.42).move_to([0, 1.5, 0])
        for row in cut_txt:
            fitw(row, 7.1)
        badge = self.make_badge("Giới hạn hữu hạn ⇒ hội tụ", "Giới hạn bằng ±∞ hoặc không tồn tại ⇒ phân kỳ", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(cut_txt), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_one_over_x2 ----
        self.start_seg("s03_one_over_x2")
        hdr2 = self.make_header("Đuôi hạ nhanh: f(x) = 1/x²", "Càng ra xa diện tích thêm vào càng tắt lịm")
        ax = Axes(
            x_range=[0, 7.2, 1], y_range=[0, 1.2, 0.5],
            x_length=6.4, y_length=3.9,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0.05, 1.35, 0])
        c_x2 = ax.plot(lambda x: 1.0 / (x * x), x_range=[1.0, 7.0], color=EMERALD, stroke_width=4)
        a_x2 = ax.get_area(c_x2, x_range=[1.0, 7.0], color=EMERALD, opacity=0.35)
        r_line = DashedLine(ax.c2p(4.0, 0), ax.c2p(4.0, 1.05), color=AMBER, stroke_width=2.5)
        r_lbl = Text("R", font=FONT, font_size=24, color=AMBER).next_to(r_line, UP, buff=0.1)
        g_x2 = VGroup(ax, a_x2, c_x2, r_line, r_lbl)
        b2 = self.make_badge("∫₁^R (1/x²) dx = 1 − 1/R", "Khi R → ∞:  1 − 1/R → 1  (HỘI TỤ!)", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(cut_txt),
                  Create(ax), FadeIn(a_x2), Create(c_x2), Create(r_line), FadeIn(r_lbl),
                  ReplacementTransform(badge, b2), run_time=1.8)
        self.play(r_line.animate.shift(RIGHT * 2.2), r_lbl.animate.shift(RIGHT * 2.2), run_time=2.5)
        header, badge = hdr2, b2
        self.end_seg(pad=5.8)

        # ---- s04_one_over_sqrt ----
        self.start_seg("s04_one_over_sqrt")
        hdr3 = self.make_header("Đuôi hạ chậm: f(x) = 1/√x", "Vẫn tiến về 0 nhưng diện tích phình vô hạn!")
        c_sq = ax.plot(lambda x: 1.0 / math.sqrt(x), x_range=[1.0, 7.0], color=ROSE, stroke_width=4)
        a_sq = ax.get_area(c_sq, x_range=[1.0, 7.0], color=ROSE, opacity=0.30)
        b3 = self.make_badge("∫₁^R (1/√x) dx = 2√R − 2", "Khi R → ∞:  2√R − 2 → +∞  (PHÂN KỲ!)", ROSE)
        self.play(ReplacementTransform(header, hdr3), FadeOut(a_x2), FadeOut(c_x2), FadeOut(r_line), FadeOut(r_lbl),
                  FadeIn(a_sq), Create(c_sq), ReplacementTransform(badge, b3), run_time=1.6)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_harmonic_edge ----
        self.start_seg("s05_harmonic_edge")
        hdr4 = self.make_header("Ranh giới vàng: f(x) = 1/x", "Tăng cực chậm nhưng không bao giờ dừng")
        c_1x = ax.plot(lambda x: 1.0 / x, x_range=[1.0, 7.0], color=AMBER, stroke_width=4)
        a_1x = ax.get_area(c_1x, x_range=[1.0, 7.0], color=AMBER, opacity=0.32)
        b4 = self.make_badge("∫₁^R (1/x) dx = ln(R)", "ln(R) → +∞ khi R → ∞  (PHÂN KỲ!)", AMBER)
        self.play(ReplacementTransform(header, hdr4), FadeOut(a_sq), FadeOut(c_sq),
                  FadeIn(a_1x), Create(c_1x), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_p_test_inf ----
        self.start_seg("s06_p_test_inf")
        hdr5 = self.make_header("Luật p trên [1, ∞)", "Kiểm tra nhanh chỉ bằng nhìn số mũ p")
        p_txt = VGroup(
            Text("∫₁^∞ (1 / xᵖ) dx", font=FONT, font_size=34, color=WHITE),
            Text("•  p > 1  ⇒  HỘI TỤ  =  1 / (p − 1)", font=FONT, font_size=28, color=EMERALD),
            Text("•  p ≤ 1  ⇒  PHÂN KỲ  (+∞)", font=FONT, font_size=28, color=ROSE),
            Text("Ví dụ:  p = 2 → 1   |   p = 3 → 1/2", font=FONT, font_size=24, color=CYAN),
        ).arrange(DOWN, buff=0.42).move_to([0, 1.5, 0])
        for row in p_txt:
            fitw(row, 7.1)
        b5 = self.make_badge("Ở đầu vô cực: cần p > 1", "Đuôi phải hạ nhanh hơn 1/x mới gom đủ diện tích", EMERALD)
        self.play(ReplacementTransform(header, hdr5), FadeOut(ax), FadeOut(a_1x), FadeOut(c_1x),
                  FadeIn(p_txt), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_type2_intro ----
        self.start_seg("s07_type2_intro")
        hdr6 = self.make_header("Suy rộng loại 2 trên (0, 1]", "Miền hữu hạn nhưng có tiệm cận đứng tại x = 0")
        ax2 = Axes(
            x_range=[0, 1.15, 0.5], y_range=[0, 5.2, 2],
            x_length=6.4, y_length=3.9,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0.05, 1.35, 0])
        c_t2 = ax2.plot(lambda x: 1.0 / math.sqrt(x), x_range=[0.05, 1.0], color=VIOLET, stroke_width=4)
        a_t2 = ax2.get_area(c_t2, x_range=[0.05, 1.0], color=VIOLET, opacity=0.35)
        eps_line = DashedLine(ax2.c2p(0.18, 0), ax2.c2p(0.18, 4.9), color=AMBER, stroke_width=2.5)
        eps_lbl = Text("ε → 0⁺", font=FONT, font_size=22, color=AMBER).next_to(eps_line, RIGHT, buff=0.12)
        g_t2 = VGroup(ax2, a_t2, c_t2, eps_line, eps_lbl)
        b6 = self.make_badge("∫₀¹ f(x) dx = lim_{ε→0⁺} ∫_ε¹ f(x) dx", "Cắt bỏ khe hẹp [0, ε] rồi đẩy ε về 0⁺", VIOLET)
        self.play(ReplacementTransform(header, hdr6), FadeOut(p_txt),
                  Create(ax2), FadeIn(a_t2), Create(c_t2), Create(eps_line), FadeIn(eps_lbl),
                  ReplacementTransform(badge, b6), run_time=1.6)
        self.play(eps_line.animate.shift(LEFT * 0.65), eps_lbl.animate.shift(LEFT * 0.65), run_time=2.2)
        header, badge = hdr6, b6
        self.end_seg(pad=5.8)

        # ---- s08_type2_flip ----
        self.start_seg("s08_type2_flip")
        hdr7 = self.make_header("Vai trò đảo ngược trên (0, 1]!", "Gai nhọn gầy thì hội tụ, gai béo thì phân kỳ")
        flip_txt = VGroup(
            Text("∫₀¹ (1 / √x) dx  =  [2√x]₀¹  =  2", font=FONT, font_size=28, color=EMERALD),
            Text("⇒  p = 1/2 < 1 :  HỘI TỤ!", font=FONT, font_size=27, color=EMERALD),
            Text("∫₀¹ (1 / x²) dx  =  lim (1/ε − 1)  =  +∞", font=FONT, font_size=26, color=ROSE),
            Text("⇒  p = 2 > 1 :  PHÂN KỲ!", font=FONT, font_size=27, color=ROSE),
        ).arrange(DOWN, buff=0.38).move_to([0, 1.5, 0])
        for row in flip_txt:
            fitw(row, 7.1)
        b7 = self.make_badge("Đảo chiều hoàn toàn!", "1/√x hội tụ gần 0 nhưng phân kỳ ở ∞; 1/x² thì ngược lại!", CYAN)
        self.play(ReplacementTransform(header, hdr7), FadeOut(g_t2),
                  FadeIn(flip_txt), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_symmetry_table ----
        self.start_seg("s09_symmetry_table")
        hdr8 = self.make_header("Bảng đối xứng p = 1", "Chiếc la bàn dễ nhớ nhất")
        sym_txt = VGroup(
            Text("Miền [1, ∞)  (đuôi xa):     Hội tụ  ⇔  p > 1", font=FONT, font_size=27, color=EMERALD),
            Text("Miền (0, 1]  (gần gốc 0):   Hội tụ  ⇔  p < 1", font=FONT, font_size=27, color=CYAN),
            Text("Ranh giới p = 1  (1/x):     PHÂN KỲ cả hai phía!", font=FONT, font_size=27, color=ROSE),
        ).arrange(DOWN, buff=0.52).move_to([0, 1.5, 0])
        for row in sym_txt:
            fitw(row, 7.2)
        b8 = self.make_badge("p = 1 không bao giờ hội tụ", "ln(x) bung ra vô cực ở cả x → +∞ lẫn x → 0⁺!", AMBER)
        self.play(ReplacementTransform(header, hdr8), FadeOut(flip_txt),
                  FadeIn(sym_txt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(sym_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Tích phân suy rộng", "Cắt cụt → lấy giới hạn → soi ranh giới p = 1")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.4,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = VGroup(
            Text("•  [1, ∞):  ∫ 1/xᵖ dx hội tụ ⇔ p > 1", font=FONT, font_size=27, color=EMERALD),
            Text("•  (0, 1]:  ∫ 1/xᵖ dx hội tụ ⇔ p < 1", font=FONT, font_size=27, color=CYAN),
            Text("•  p = 1:   phân kỳ ở cả hai đầu!", font=FONT, font_size=27, color=ROSE),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.40).move_to(s_card.get_center())
        for row in s_lines:
            fitw(row, 6.9)
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
