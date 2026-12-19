"""Reel calc-0103-limit-laws-squeeze-asymptotes:
Quy tắc tính giới hạn, 7 dạng vô định, nguyên lý kẹp (x² sin(1/x), sin x/x), giới hạn vô cực & tiệm cận.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0103_limit_laws_squeeze_asymptotes import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0103_llsa")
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


class LimitLawsSqueezeAsymptotes(Scene):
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
        hero = Text("Quy tắc giới hạn,\nNguyên lý kẹp & Tiệm cận", font=TITLE_FONT, font_size=40, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Khắc chế mọi dạng vô định & hàm dao động mạnh!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• 7 dạng vô định & kỹ thuật khử nhân tử/liên hợp", 24, WHITE),
            ("• Nguyên lý kẹp, (sin x)/x & 3 loại tiệm cận", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_basic_laws")
        hdr = self.make_header("Quy tắc tính giới hạn", "Điều kiện: cả hai giới hạn đều HỮU HẠN!")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Nếu lim f = L ∈ ℝ  và  lim g = M ∈ ℝ:", 25, WHITE),
            ("• Tổng/Hiệu:  lim (f ± g) = L ± M", 25, CYAN),
            ("• Tích:       lim (f · g) = L · M", 25, EMERALD),
            ("• Thương:     lim (f / g) = L / M   (M ≠ 0!)", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Cảnh giác: KHÔNG tách khi 1 trong 2 không tồn tại!", "Quy tắc tích không áp dụng được cho x² · sin(1/x).", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_indeterminate", "7 dạng vô định kinh điển", "Tuyệt đối không đoán mò kết quả!", [
                ("• Tỷ số:   0 / 0   và   ∞ / ∞", 27, ROSE),
                ("• Tích/Hiệu:   0 · ∞   và   ∞ − ∞", 27, AMBER),
                ("• Lũy thừa:   1^∞,   0⁰   và   ∞⁰", 27, CYAN),
                ("⇒ Phải biến đổi đại số hoặc dùng L'Hôpital!", 24, EMERALD),
            ], "0/0 có thể bằng 0, 5, −1/2 hoặc +∞!", "Gọi là 'vô định' vì kết quả phụ thuộc tốc độ tiến của tử & mẫu.", ROSE),
            ("s04_factor_rationalize", "2 chiêu khử 0/0 nhanh nhất", "Biến đổi trước khi thay số x = a", [
                ("1) Phân tích nhân tử (đa thức):", 25, CYAN),
                ("   (x² − 9)/(x − 3) = x + 3  →  6", 24, WHITE),
                ("2) Nhân lượng liên hợp (căn thức):", 25, EMERALD),
                ("   (√(x+1) − 1)/x = 1/(√(x+1) + 1)  →  1/2", 22, AMBER),
            ], "Khử đúng thừa số (x − a) gây chia 0!", "Luôn hợp lệ vì khi lấy giới hạn ta xét x ≠ a.", EMERALD),
            ("s05_squeeze_thm", "Nguyên lý kẹp (Squeeze)", "Khóa hàm khó giữa hai hàm dễ!", [
                ("Giả sử gần điểm a (x ≠ a) luôn có:", 25, WHITE),
                ("    g(x)  ≤  f(x)  ≤  h(x)", 30, CYAN),
                ("Và hai biên hội tụ về cùng một số L:", 24, EMERALD),
                ("    lim g = lim h = L   ⇒   lim f = L !", 26, AMBER),
            ], "Rất mạnh khi f(x) chứa sin, cos hoặc dao động!", "Không cần biết f(x) dao động điên cuồng ra sao ở giữa.", CYAN),
            ("s06_squeeze_example", "Ví dụ: x² sin(1/x) → 0", "Xong gọn trong đúng 2 dòng", [
                ("Vì  −1 ≤ sin(1/x) ≤ 1  với mọi x ≠ 0:", 24, WHITE),
                ("Nhân x² ≥ 0 vào cả 3 vế:", 24, CYAN),
                ("   −x²  ≤  x² sin(1/x)  ≤  +x²", 27, EMERALD),
                ("Khi x → 0: cả −x² và +x² → 0 ⇒ lim = 0 ✓", 24, AMBER),
            ], "Tuyệt đối không được tách lim x² · lim sin(1/x)!", "Vì lim sin(1/x) không tồn tại nên quy tắc tích không áp dụng!", EMERALD),
            ("s07_classic_sinc", "Giới hạn vàng lượng giác", "Nền móng tính đạo hàm (sin x)' = cos x", [
                ("Với x tính bằng RADIAN:", 25, WHITE),
                ("    cos x  ≤  (sin x) / x  ≤  1", 28, CYAN),
                ("Cho x → 0:  cos x → 1  và  1 → 1", 24, EMERALD),
                ("⇒   lim_{x→0} (sin x) / x  =  1 !", 30, AMBER),
            ], "Hệ quả đi kèm: lim (1 − cos x)/x² = 1/2!", "Dùng cực nhiều trong vật lý dao động nhỏ & Taylor.", AMBER),
            ("s08_limits_inf", "Giới hạn khi x → ±∞", "Chia cả tử và mẫu cho bậc cao nhất", [
                ("Với phân thức P(x) / Q(x) khi x → ±∞:", 24, WHITE),
                ("• bậc P < bậc Q   ⇒   giới hạn = 0", 25, CYAN),
                ("• bậc P = bậc Q   ⇒   tỷ số hệ số đầu (aₙ/bₘ)", 24, EMERALD),
                ("• bậc P > bậc Q   ⇒   ±∞ (không hữu hạn)", 24, ROSE),
            ], "Chỉ số hạng bậc lớn nhất quyết định tại vô cực!", "Ví dụ: √(x²) = |x| — nhớ đổi thành −x khi x → −∞!", CYAN),
            ("s09_asymptotes", "3 loại tiệm cận đồ thị", "Đọc thẳng từ giới hạn", [
                ("• Tiệm cận đứng x = a:  lim_{x→a±} f = ±∞.", 24, ROSE),
                ("• Tiệm cận ngang y = L: lim_{x→±∞} f = L.", 24, CYAN),
                ("• Tiệm cận xiên y = mx + b:", 24, EMERALD),
                ("  khi bậc tử = bậc mẫu + 1 (chia đa thức!).", 23, AMBER),
            ], "Đồ thị có thể cắt tiệm cận ngang/xiên!", "Phân thức tối giản không xác định tại tiệm cận đứng.", AMBER),
            ("s10_summary", "Tổng kết quy tắc giới hạn", "4 vũ khí hoàn chỉnh", [
                ("• Tách tổng/tích/thương khi hữu hạn (mẫu ≠ 0).", 23, CYAN),
                ("• Khử 0/0 bằng phân tích nhân tử / liên hợp.", 23, EMERALD),
                ("• Nguyên lý kẹp ⇒ x² sin(1/x) → 0, sin x/x → 1.", 23, AMBER),
                ("• Giới hạn ∞ ⇒ đọc ngay tiệm cận đứng/ngang/xiên.", 22, ROSE),
            ], "Chúc mừng bạn làm chủ nền tảng giới hạn!", "Toàn bộ đạo hàm, tích phân và chuỗi đều đứng trên đây.", EMERALD),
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
