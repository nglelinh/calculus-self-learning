"""Reel calc-0703-positive-series-strategy:
Chiến lược chọn tiêu chuẩn hội tụ chuỗi số dương trong 5 giây.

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
from vo_scripts_calc_0703_positive_series_strategy import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0703_pos")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs(sum(3.0 ** n / math.factorial(n) for n in range(20)) - math.exp(3.0)) < 1e-4


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class PositiveSeriesStrategy(Scene):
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

    def end_seg(self, pad: float = 6.5):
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
        grp = VGroup(m, s).arrange(DOWN, buff=0.14).move_to(box)
        return VGroup(box, grp)

    def construct(self):
        self._load_timeline()
        add_bg(self)
        wm = Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42)
        self.add(wm)

        # s01_hook
        self.start_seg("s01_hook")
        hero = Text("Chuỗi số dương:\nChọn tiêu chuẩn nào?", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Bản đồ 5 giây chọn đúng vũ khí!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.0, y=0.2, stroke=CYAN)
        h1 = Text("lim ≠ 0  •  Tỉ số  •  Căn  •  So sánh  •  Tích phân", font=FONT, font_size=24, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("Nhìn đúng dấu hiệu là ra đáp số nhanh nhất!", font=FONT, font_size=23, color=EMERALD)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_step0
        self.start_seg("s02_step0")
        hdr = self.make_header("Bước 0: Kiểm tra nhanh", "Điều kiện cần để chuỗi hội tụ")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("• Nếu  lim aₙ ≠ 0  ⇒  PHÂN KỲ ngay!", 28, ROSE),
            ("• Nếu  lim aₙ = 0  ⇒  chưa kết luận được", 26, AMBER),
            ("• Ví dụ: Σ 1/n có lim = 0 nhưng vẫn PHÂN KỲ", 24, GREY_B),
        ], max_w=6.8, buff=0.46).move_to(card)
        pill = self.make_pill("Luôn kiểm tra đầu tiên!", "Tránh mất công dùng tiêu chuẩn cao khi lim ≠ 0.", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_ratio_clue
        self.start_seg("s03_ratio_clue")
        hdr2 = self.make_header("Dấu hiệu 1: Thấy n!", "Gọi ngay Tiêu chuẩn Tỉ số")
        b2 = VGroup(
            Text("L = lim  | aₙ₊₁ / aₙ |", font=FONT, font_size=34, color=CYAN),
            Text("L < 1  ⇒  HỘI TỤ", font=FONT, font_size=28, color=EMERALD),
            Text("L > 1  ⇒  PHÂN KỲ", font=FONT, font_size=28, color=ROSE),
            Text("L = 1  ⇒  Chưa kết luận", font=FONT, font_size=26, color=AMBER),
        ).arrange(DOWN, buff=0.36).move_to(card)
        for m in b2:
            fitw(m, 6.9)
        p2 = self.make_pill("Vũ khí trị giai thừa", "n! và (n+1)! triệt tiêu nhau cực gọn!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_ratio_ex
        self.start_seg("s04_ratio_ex")
        hdr3 = self.make_header("Ví dụ Tỉ số", "Giai thừa luôn thắng lũy thừa!")
        b3 = VGroup(
            Text("Xét chuỗi:   Σ  3ⁿ / n!", font=FONT, font_size=32, color=WHITE),
            Text("aₙ₊₁ / aₙ  =  [3ⁿ⁺¹/(n+1)!] · [n!/3ⁿ]", font=FONT, font_size=25, color=CYAN),
            Text("=  3 / (n + 1)  →  0  <  1", font=FONT, font_size=29, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b3:
            fitw(m, 6.9)
        p3 = self.make_pill("Kết luận: HỘI TỤ!", "Thậm chí tổng chuỗi này bằng đúng e³ ≈ 20,09!", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_root_clue
        self.start_seg("s05_root_clue")
        hdr4 = self.make_header("Dấu hiệu 2: Đội mũ n", "Gọi ngay Tiêu chuẩn Căn")
        b4 = left_block([
            ("• Biểu thức dạng  (f(n))ⁿ  ⇒  lấy căn bậc n:", 25, WHITE),
            ("  L = lim  ⁿ√aₙ", 32, VIOLET),
            ("• L < 1: Hội tụ   •   L > 1: Phân kỳ", 26, EMERALD),
            ("• Ví dụ: Σ (n / (2n+1))ⁿ ⇒ L = 1/2 < 1 ✓", 24, CYAN),
        ], max_w=6.8, buff=0.42).move_to(card)
        p4 = self.make_pill("Bóc sạch mũ n trong 1 dòng!", "Nhanh và ít tính toán hơn Tỉ số rất nhiều.", VIOLET)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_compare_clue
        self.start_seg("s06_compare_clue")
        hdr5 = self.make_header("Dấu hiệu 3: Phân thức", "Nơi Tỉ số và Căn đều ra L = 1")
        b5 = left_block([
            ("• Giữ lại số hạng bậc cao nhất ở tử & mẫu", 26, CYAN),
            ("• Đưa về so sánh với chuỗi p:  Σ 1 / nᵖ", 26, AMBER),
            ("  p > 1  ⇒  HỘI TỤ", 27, EMERALD),
            ("  p ≤ 1  ⇒  PHÂN KỲ", 27, ROSE),
        ], max_w=6.8, buff=0.42).move_to(card)
        p5 = self.make_pill("Giới hạn so sánh cực nhanh", "Nếu lim aₙ / bₙ = c ∈ (0, ∞) thì cùng tính chất!", AMBER)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_compare_ex
        self.start_seg("s07_compare_ex")
        hdr6 = self.make_header("Ví dụ So sánh", "Chỉ giữ số hạng dẫn đầu")
        b6 = VGroup(
            Text("Σ  (√n + 1) / (n² + 5)", font=FONT, font_size=31, color=WHITE),
            Text("~  n^(1/2) / n²  =  1 / n^(3/2)", font=FONT, font_size=29, color=CYAN),
            Text("So với Σ 1/n^(3/2):  p = 3/2 > 1  ⇒  HỘI TỤ ✓", font=FONT, font_size=25, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b6:
            fitw(m, 6.9)
        p6 = self.make_pill("Nhẩm trong 3 giây!", "Chỉ cần đếm bậc cao nhất của tử và mẫu.", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_integral_clue
        self.start_seg("s08_integral_clue")
        hdr7 = self.make_header("Dấu hiệu 4: Có ln n", "Dùng Tiêu chuẩn Tích phân")
        b7 = VGroup(
            Text("Xét chuỗi:   Σ  1 / (n ln n)", font=FONT, font_size=31, color=WHITE),
            Text("∫₂^∞ dx / (x ln x)  =  [ ln(ln x) ]₂^∞", font=FONT, font_size=27, color=AMBER),
            Text("=  +∞   ⇒   PHÂN KỲ!", font=FONT, font_size=30, color=ROSE),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b7:
            fitw(m, 6.9)
        p7 = self.make_pill("Điều kiện hàm f(x)", "Liên tục, dương và giảm trên [k, ∞).", AMBER)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_danger_l1
        self.start_seg("s09_danger_l1")
        hdr8 = self.make_header("Cảnh báo vàng: L = 1", "Đừng đoán khi Tỉ số / Căn bó tay")
        b8 = VGroup(
            Text("Σ 1/n  →  L = 1  nhưng PHÂN KỲ", font=FONT, font_size=27, color=ROSE),
            Text("Σ 1/n² →  L = 1  nhưng HỘI TỤ", font=FONT, font_size=27, color=EMERALD),
            Text("⇒  Gặp L = 1: chuyển ngay sang So sánh / Tích phân!", font=FONT, font_size=23, color=AMBER),
        ).arrange(DOWN, buff=0.46).move_to(card)
        for m in b8:
            fitw(m, 6.9)
        p8 = self.make_pill("Không kết luận vội!", "L = 1 hoàn toàn không mang thông tin hội tụ.", ROSE)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Bản đồ 5 giây", "Chọn đúng tiêu chuẩn ngay từ đầu")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=4.2,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.45, 0])
        sum_txt = left_block([
            ("• lim aₙ ≠ 0  →  Phân kỳ ngay", 25, ROSE),
            ("• Thấy n!     →  Tiêu chuẩn Tỉ số", 25, CYAN),
            ("• Thấy (…)ⁿ   →  Tiêu chuẩn Căn", 25, VIOLET),
            ("• Phân thức   →  So sánh chuỗi 1/nᵖ", 25, EMERALD),
        ], max_w=6.9, buff=0.38).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
