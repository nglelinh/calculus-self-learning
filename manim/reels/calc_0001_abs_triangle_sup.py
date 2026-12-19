"""Reel calc-0001-abs-triangle-sup:
Giá trị tuyệt đối đo khoảng cách, bất đẳng thức tam giác, ngược, sup/inf và tiên đề đầy đủ của ℝ.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0001_abs_triangle_sup import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0001_ats")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class AbsTriangleSup(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        total_speech = sum(float(self._durs.get(sid, 10.0)) for sid, _, _ in SEGMENTS)
        self._auto_pad = max(6.5, (182.5 - total_speech) / max(1, len(SEGMENTS)))
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 10.0))
        self._cues.append({"id": seg_id, "start": t, "end": round(t + dur, 3), "vtt": self._vtt_map.get(seg_id, "")})
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float | None = None):
        p = self._auto_pad if pad is None else pad
        rem = (self._seg_dur + p) - (float(self.renderer.time) - self._seg_start)
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=40, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.25, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.next_to(t, DOWN, buff=0.22)
        return VGroup(t, s)

    def make_card(self, w: float = 7.7, h: float = 5.4, y: float = 1.4, stroke: str = "#334155"):
        return RoundedRectangle(
            corner_radius=0.24, width=w, height=h,
            fill_color=CARD_BG, fill_opacity=0.82,
            stroke_color=stroke, stroke_width=2.2,
        ).move_to([0, y, 0])

    def make_pill(self, main_str: str, sub_str: str, stroke: str = CYAN, y: float = -3.45):
        box = RoundedRectangle(
            corner_radius=0.20, width=7.7, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=stroke, stroke_width=2.4,
        ).move_to([0, y, 0])
        m = Text(main_str, font=FONT, font_size=27, color=stroke)
        fitw(m, 7.1)
        s = Text(sub_str, font=FONT, font_size=21, color=WHITE)
        fitw(s, 7.1)
        return VGroup(box, VGroup(m, s).arrange(DOWN, buff=0.14).move_to(box))

    def construct(self):
        self._load_timeline()
        add_bg(self)
        self.add(Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42))

        self.start_seg("s01_hook")
        hero = Text("Trị tuyệt đối,\nTam giác & sup/inf", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Thước đo khoảng cách chống đỡ toàn bộ giải tích!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Bất đẳng thức tam giác & mẹo chèn trung gian", 24, WHITE),
            ("• Cận trên đúng sup, inf & tiên đề đầy đủ ℝ", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_distance")
        hdr = self.make_header("|x − a| là khoảng cách", "Cách đọc hình học trên trục số thực")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• |x − a| = khoảng cách giữa x và a (luôn ≥ 0).", 24, WHITE),
            ("• |x − a| < δ   ⇔   −δ < x − a < δ", 26, CYAN),
            ("               ⇔   a − δ < x < a + δ", 26, EMERALD),
            ("• Ví dụ: |x − 3| < 0.5  ⇔  x ∈ (2.5, 3.5)", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Đọc |x − a| < δ thành 'x gần a hơn δ'!", "Cầu nối trực tiếp sang định nghĩa giới hạn ε–δ.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_triangle", "Bất đẳng thức tam giác", "Vũ khí số 1 trong mọi chứng minh giải tích", [
                ("Với mọi cặp số thực a, b ∈ ℝ:", 25, WHITE),
                ("   | a + b |  ≤  | a | + | b |", 32, EMERALD),
                ("• Dấu '=' xảy ra ⇔ a · b ≥ 0 (cùng dấu).", 24, CYAN),
                ("• Mở rộng: |a₁ + … + aₙ| ≤ |a₁| + … + |aₙ|.", 23, AMBER),
            ], "Đi thẳng luôn ngắn hơn đi vòng!", "Tổng quát hóa sang vectơ: |u + v| ≤ |u| + |v|.", EMERALD),
            ("s04_reverse_tri", "Bất đẳng thức ngược", "Dùng để chặn dưới cho mẫu số", [
                ("Với mọi cặp số thực a, b ∈ ℝ:", 25, WHITE),
                ("   || a | − | b ||  ≤  | a − b |", 31, CYAN),
                ("• Hệ quả hay dùng:  | a − b | ≥ | a | − | b |", 25, EMERALD),
                ("• Ví dụ: |x − 2| < 1 ⇒ |x| > 2 − 1 = 1 > 0!", 24, AMBER),
            ], "Tuyệt chiêu chống mẫu số bằng 0!", "Luôn dùng khi chứng minh giới hạn của phân thức 1/f(x).", CYAN),
            ("s05_add_sub_trick", "Mẹo chèn số trung gian", "Thêm bớt cùng một đại lượng y", [
                ("Cần ước lượng sai số  | x − z |:", 25, WHITE),
                ("  | x − z |  =  | (x − y) + (y − z) |", 26, CYAN),
                ("             ≤  | x − y | + | y − z |", 28, EMERALD),
                ("• Ví dụ ε/2 + ε/2 = ε khi cộng hai giới hạn!", 24, AMBER),
            ], "Bí quyết kinh điển của mọi bài ε–δ!", "Tách 1 sai số khó thành 2 sai số nhỏ quen thuộc.", EMERALD),
            ("s06_max_vs_sup", "max vs supremum (sup)", "Khoảng mở không có số lớn nhất!", [
                ("Xét khoảng mở  S = (0, 1):", 26, WHITE),
                ("• max S : KHÔNG TỒN TẠI! (luôn có (x+1)/2 ∈ S)", 23, ROSE),
                ("• sup S = 1   (cận trên nhỏ nhất của S)", 26, EMERALD),
                ("• inf S = 0   (cận dưới lớn nhất của S)", 26, CYAN),
            ], "max bắt buộc ∈ S • sup có thể ∉ S!", "Khi S có phần tử lớn nhất thì sup S = max S.", ROSE),
            ("s07_completeness", "Tiên đề đầy đủ của ℝ", "Vì sao ℝ liền mạch còn ℚ thì thủng lỗ?", [
                ("Phát biểu tiên đề:", 25, WHITE),
                ("Mọi tập S ≠ ∅ bị chặn trên trong ℝ", 25, CYAN),
                ("đều có cận trên đúng  sup S ∈ ℝ.", 26, EMERALD),
                ("• Trên ℚ: {q ∈ ℚ : q² < 2} không có sup = √2!", 23, ROSE),
            ], "sup chính là thứ lấp kín mọi số vô tỷ!", "Nếu không có tiên đề đầy đủ, định lý giá trị trung gian sụp đổ.", AMBER),
            ("s08_eps_sup", "Đặc trưng ε của supremum", "Dạng công thức để làm chứng minh", [
                ("Số s là sup S  khi và chỉ khi:", 25, WHITE),
                ("1) ∀x ∈ S :   x ≤ s   (là cận trên)", 25, CYAN),
                ("2) ∀ε > 0, ∃x ∈ S :   s − ε < x ≤ s", 25, EMERALD),
                ("   (không thể hạ s xuống thêm dù rất nhỏ!)", 23, AMBER),
            ], "Luôn tìm 1 phần tử chui vào khe (s − ε, s]!", "Áp dụng tương tự cho inf: ∃x ∈ S sao cho m ≤ x < m + ε.", EMERALD),
            ("s09_archimedean", "Tính chất Archimedes", "Hệ quả trực tiếp của tiên đề đầy đủ", [
                ("• Không tồn tại số thực nào là 'vô cùng lớn':", 24, WHITE),
                ("  ∀x ∈ ℝ, ∃n ∈ ℕ :   n > x", 27, CYAN),
                ("• Dạng phân số quen thuộc:", 24, EMERALD),
                ("  ∀ε > 0, ∃n ∈ ℕ :   0 < 1/n < ε", 28, AMBER),
            ], "Chìa khóa chứng minh lim (1/n) = 0!", "Chọn n > 1/ε là xong ngay bài toán giới hạn đầu tiên.", CYAN),
            ("s10_summary", "Tổng kết nền tảng số thực", "4 viên gạch đầu tiên của giải tích", [
                ("• |x − a| < δ  ⇔  a − δ < x < a + δ.", 25, CYAN),
                ("• |a + b| ≤ |a| + |b|  &  ||a| − |b|| ≤ |a − b|.", 24, EMERALD),
                ("• sup/inf & Tiên đề đầy đủ của ℝ.", 25, AMBER),
                ("• Archimedes: ∀ε > 0, ∃n : 1/n < ε.", 25, ROSE),
            ], "Vững nền số thực = nhẹ tênh phần giới hạn!", "Mọi định lý về sau đều bắt nguồn từ 4 tính chất này.", EMERALD),
        ]
        for sid, title, sub_s, lines, p_main, p_sub, p_col in slides:
            self.start_seg(sid)
            hdr2 = self.make_header(title, sub_s)
            body2 = left_block(lines, max_w=7.0, buff=0.38).move_to(card)
            pill2 = self.make_pill(p_main, p_sub, p_col)
            self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.45)
            hdr, body, pill = hdr2, body2, pill2
            self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
