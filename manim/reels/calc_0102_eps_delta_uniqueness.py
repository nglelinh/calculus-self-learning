"""Reel calc-0102-eps-delta-uniqueness:
Định nghĩa ε–δ: trò chơi thách thức, lân cận thủng, hàm bậc nhất, hàm bậc hai min(1, ε/5) & tính duy nhất.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0102_eps_delta_uniqueness import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0102_edu")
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


class EpsDeltaUniqueness(Scene):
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
        hero = Text("Định nghĩa ε–δ &\nTính duy nhất giới hạn", font=TITLE_FONT, font_size=42, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Trò chơi thách thức biến trực giác thành định lý thép!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Luật chơi ∀ε > 0, ∃δ > 0 & mẹo chọn δ", 24, WHITE),
            ("• Chặn hệ số phụ min(1, ε/M) & tính duy nhất", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_game_rules")
        hdr = self.make_header("Luật chơi ε–δ", "Đối thủ ra ε trước, bạn đáp δ sau!")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("lim_{x→a} f(x) = L   nghĩa là:", 25, WHITE),
            ("  ∀ε > 0,  ∃δ > 0  sao cho:", 26, CYAN),
            ("  0 < |x − a| < δ   ⇒   |f(x) − L| < ε", 25, EMERALD),
            ("• ε: sai số dọc cho phép • δ: biên ngang an toàn.", 23, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("δ luôn được phép phụ thuộc vào ε (và a)!", "Chừng nào bạn thắng với mọi ε > 0 ⇒ giới hạn đúng.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_punctured", "Lân cận thủng 0 < |x − a| < δ", "Vì sao bắt buộc có '0 <' ở bên trái?", [
                ("• |x − a| < δ  ⇒  x ∈ (a − δ, a + δ).", 25, WHITE),
                ("• 0 < |x − a|  ⇒  x ≠ a  (loại đúng tâm a!).", 25, ROSE),
                ("• Do đó không cần kiểm tra |f(a) − L| < ε.", 24, EMERALD),
                ("• Hàm có lỗ thủng vẫn đạt chuẩn ε–δ hoàn hảo!", 23, CYAN),
            ], "Khớp 100% trực giác 'chỉ xét x gần a'!", "Kể cả khi f(a) không xác định hoặc bị nhảy chỗ khác.", ROSE),
            ("s04_linear_case", "Hàm bậc nhất: y = mx + b", "Dễ nhất vì độ dốc luôn không đổi", [
                ("Cần:  |(mx + b) − (ma + b)| < ε", 25, WHITE),
                ("• Rút gọn:  |m| · |x − a| < ε", 26, CYAN),
                ("• Chia hai vế:  |x − a| < ε / |m|", 26, EMERALD),
                ("⇒ Chọn ngay:   δ  =  ε / |m|   (với m ≠ 0)!", 26, AMBER),
            ], "Độ dốc |m| càng lớn ⇒ δ phải càng nhỏ!", "Nếu m = 0 (hàm hằng), chọn bất kỳ δ > 0 đều thắng.", EMERALD),
            ("s05_quadratic_cap", "Hàm bậc hai: bẫy hệ số phụ", "Chứng minh lim_{x→2} x² = 4", [
                ("Cần làm nhỏ:   |x² − 4| = |x + 2| · |x − 2|", 24, WHITE),
                ("• Hệ số phụ |x + 2| vẫn thay đổi theo x!", 24, ROSE),
                ("• Mẹo vàng: giả sử trước  δ ≤ 1", 26, CYAN),
                ("  |x − 2| < 1 ⇒ 1 < x < 3 ⇒ |x + 2| < 5 !", 23, EMERALD),
            ], "Bước 'đóng khung δ ≤ 1' giải quyết mọi đa thức!", "Có thể chọn δ ≤ 1 hoặc δ ≤ 0.5 tùy thuận tiện.", AMBER),
            ("s06_min_formula", "Chốt công thức min(1, ε/5)", "Thỏa mãn đồng thời cả hai điều kiện", [
                ("Sau khi đã có  |x + 2| < 5:", 25, WHITE),
                ("  |x² − 4| < 5 · |x − 2| < 5 · δ", 26, CYAN),
                ("• Muốn 5δ ≤ ε  ⇒  cần  δ ≤ ε / 5.", 25, EMERALD),
                ("⇒ Chọn:   δ = min( 1,  ε / 5 )  ✓", 28, AMBER),
            ], "Thử lại: mọi ε > 0 đều cho |x² − 4| < ε!", "Vì δ ≤ 1 bảo đảm |x+2| < 5 VÀ δ ≤ ε/5 bảo đảm 5δ ≤ ε.", CYAN),
            ("s07_draft_vs_proof", "Nháp ngược — Viết xuôi", "Cấu trúc bài chứng minh chuẩn mực", [
                ("1) NHÁP (đi ngược):", 24, AMBER),
                ("   Từ |f(x) − L| < ε suy ngược ra δ = g(ε).", 23, WHITE),
                ("2) CHỨNG MINH (đi xuôi):", 24, EMERALD),
                ("   '∀ε > 0, chọn δ = g(ε). Nếu 0<|x−a|<δ thì…'", 22, CYAN),
            ], "Tuyệt đối không viết mũi tên hai chiều ẩu!", "Người chấm luôn tìm câu 'Chọn δ = …' ngay đầu bài.", EMERALD),
            ("s08_uniqueness", "Tính duy nhất của giới hạn", "Một hàm không thể tiến tới 2 đích khác nhau!", [
                ("Giả sử phản chứng:  lim f = L₁  và  lim f = L₂", 23, WHITE),
                ("• Nếu L₁ ≠ L₂, chọn  ε = |L₁ − L₂| / 2 > 0.", 24, CYAN),
                ("• Với x đủ gần a: |f − L₁| < ε và |f − L₂| < ε.", 22, EMERALD),
                ("• Tam giác: |L₁ − L₂| < ε + ε = |L₁ − L₂| (Vô lý!)", 22, ROSE),
            ], "Hai dải ε tách rời nhau nên f(x) không thể ở cả hai!", "Một trong những chứng minh phản chứng đẹp nhất giải tích.", ROSE),
            ("s09_disprove", "Bác bỏ giới hạn (DNE)", "Phủ định mệnh đề ∀ε ∃δ", [
                ("Mệnh đề phủ định:", 25, WHITE),
                ("  ∃ε₀ > 0, ∀δ > 0, ∃x :", 25, ROSE),
                ("  0 < |x − a| < δ   VÀ   |f(x) − L| ≥ ε₀", 23, AMBER),
                ("• Ví dụ sin(1/x) tại 0: chọn ε₀ = 1/2 là xong!", 23, CYAN),
            ], "Chỉ cần 1 ε₀ cố định đánh bại mọi δ!", "Không cần phải chứng minh đúng cho mọi ε nữa.", CYAN),
            ("s10_summary", "Tổng kết ε–δ", "4 bí quyết làm chủ", [
                ("• ∀ε > 0, ∃δ > 0 : 0 < |x−a| < δ ⇒ |f−L| < ε.", 22, CYAN),
                ("• Bậc nhất: δ = ε / |m|.", 25, EMERALD),
                ("• Phi tuyến: chặn δ ≤ 1 ⇒ δ = min(1, ε/M).", 24, AMBER),
                ("• Phản chứng + tam giác ⇒ giới hạn duy nhất.", 24, ROSE),
            ], "Hiểu ε–δ = hiểu trái tim giải tích hiện đại!", "Áp dụng y hệt cho dãy số, liên tục và đa biến.", EMERALD),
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
