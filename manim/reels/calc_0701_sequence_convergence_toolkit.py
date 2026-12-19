"""Reel calc-0701-sequence-convergence-toolkit:
Bộ 4 công cụ xét hội tụ dãy số: dải ε–N, thang tăng trưởng, định lý kẹp, đơn điệu bị chặn & bẫy dãy truy hồi.

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0701_sequence_convergence_toolkit import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0701_seq")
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


class SequenceConvergenceToolkit(Scene):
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
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float | None = None):
        p = self._auto_pad if pad is None else pad
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + p) - elapsed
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
        hero = Text("Dãy số &\n4 công cụ xét hội tụ", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Bị chặn chưa đủ hội tụ: (−1)ⁿ vẫn nhảy loạn!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Thang tăng trưởng & Định lý kẹp", 24, WHITE),
            ("• Đơn điệu bị chặn & bẫy dãy truy hồi", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_epsilon_intuition
        self.start_seg("s02_epsilon_intuition")
        hdr = self.make_header("Hình ảnh dải băng ε–N", "Hiểu định nghĩa giới hạn trong 10 giây")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("lim (n → ∞) a_n = L  có nghĩa là:", 25, WHITE),
            ("• Với mọi dải băng  (L − ε,  L + ε)  hẹp tùy ý,", 24, CYAN),
            ("• Tồn tại mốc N sao cho với mọi n > N:", 24, AMBER),
            ("  | a_n − L |  <  ε   (nằm gọn trong dải!)", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Chỉ được phép trượt hữu hạn điểm đầu!", "Từ mốc N trở đi, vô số phần tử còn lại đều tụ quanh L.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_limit_laws
        self.start_seg("s03_limit_laws")
        hdr2 = self.make_header("Quy tắc giới hạn & Hàm liên tục", "Khi các dãy thành phần đã hội tụ")
        body2 = left_block([
            ("Nếu  a_n → L  và  b_n → M:", 25, WHITE),
            ("• a_n ± b_n → L ± M,   a_n · b_n → L · M", 25, CYAN),
            ("• a_n / b_n → L / M   (khi M ≠ 0)", 25, AMBER),
            ("• Hàm liên tục tại L:", 25, EMERALD),
            ("  lim f(a_n)  =  f(lim a_n)  =  f(L)  ✓", 26, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Điều kiện bắt buộc!", "Không được áp dụng quy tắc tổng/tích khi dãy chưa hội tụ (vd: ∞ − ∞).", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_dominant_terms
        self.start_seg("s04_dominant_terms")
        hdr2 = self.make_header("Thang tốc độ tăng trưởng", "Nhận diện ngay số hạng thống trị khi n → ∞")
        body2 = left_block([
            ("Từ CHẬM nhất đến NHANH nhất:", 25, AMBER),
            ("ln(n)  ≪  n^α  ≪  aⁿ  ≪  n!  ≪  nⁿ", 30, EMERALD),
            ("  (với mọi α > 0,  a > 1)", 22, GREY_A),
            ("• Tử tăng chậm hơn mẫu  ⇒  giới hạn = 0!", 24, CYAN),
            ("• Tử tăng nhanh hơn mẫu ⇒  phân kỳ ra ±∞!", 24, ROSE),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill2 = self.make_pill("Ví dụ 1 giây: n¹⁰⁰ / 2ⁿ!", "Dù n¹⁰⁰ lớn khủng khiếp ban đầu, hàm mũ 2ⁿ vẫn thắng ⇒ lim = 0!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_squeeze_theorem
        self.start_seg("s05_squeeze_theorem")
        hdr2 = self.make_header("Định lý kẹp (Sandwich)", "Trị gọn các dãy dao động sin(n), cos(n)")
        body2 = left_block([
            ("Nếu với mọi n đủ lớn ta có:", 25, WHITE),
            ("b_n   ≤   a_n   ≤   c_n", 32, CYAN),
            ("Và hai dãy biên cùng tiến về L:", 25, WHITE),
            ("lim b_n  =  lim c_n  =  L   ⇒   lim a_n = L  ✓", 26, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không cần tính trực tiếp a_n!", "Chỉ cần tìm 2 dãy kẹp trên và dưới dễ tính hơn.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_squeeze_example
        self.start_seg("s06_squeeze_example")
        hdr2 = self.make_header("Ví dụ áp dụng định lý kẹp", "Xử lý sin(n) / n và dãy |a_n| → 0")
        body2 = left_block([
            ("Vì  −1 ≤ sin(n) ≤ 1  với mọi n ≥ 1:", 25, WHITE),
            ("−1 / n   ≤   sin(n) / n   ≤   1 / n", 29, CYAN),
            ("• lim (−1/n) = 0   và   lim (1/n) = 0", 25, AMBER),
            ("⇒  lim [ sin(n) / n ]  =  0   ✓", 30, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hệ quả tuyệt đẹp!", "lim |a_n| = 0  ⇔  lim a_n = 0 (tiện cho dãy đan dấu (−1)ⁿ/n!).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_monotone_bdd
        self.start_seg("s07_monotone_bdd")
        hdr2 = self.make_header("Định lý Đơn điệu bị chặn", "Vũ khí tối thượng cho dãy truy hồi")
        body2 = left_block([
            ("• Tăng (a_n ≤ a_{n+1})  +  Bị chặn trên  ⇒  HỘI TỤ!", 24, EMERALD),
            ("• Giảm (a_n ≥ a_{n+1})  +  Bị chặn dưới ⇒  HỘI TỤ!", 24, CYAN),
            ("• Đặc biệt: biết chắc giới hạn tồn tại", 24, AMBER),
            ("  ngay cả khi chưa biết giá trị cụ thể là số mấy!", 23, GREY_A),
        ], max_w=7.0, buff=0.36).move_to(card)
        pill2 = self.make_pill("Tính đầy đủ của tập số thực ℝ!", "Dãy bị chặn mà không đơn điệu (như (−1)ⁿ) vẫn có thể phân kỳ.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_recursive_example
        self.start_seg("s08_recursive_example")
        hdr2 = self.make_header("Ví dụ dãy truy hồi", "a₁ = √2,   a_{n+1} = √(2 + a_n)")
        body2 = left_block([
            ("1. Bị chặn trên bởi 2 (quy nạp: √(2 + 2) = 2)", 24, CYAN),
            ("2. Dãy tăng: a_{n+1} > a_n vì a_n < 2", 24, AMBER),
            ("⇒ Tồn tại giới hạn L ≥ 0!", 25, EMERALD),
            ("3. Cho n → ∞ vào hệ thức:  L = √(2 + L)", 25, WHITE),
            ("   ⇔ L² − L − 2 = 0  ⇒  L = 2  (loại L = −1)  ✓", 24, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Đúng thứ tự 3 bước!", "Chặn → Đơn điệu → Giải phương trình điểm bất động L = f(L).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_traps
        self.start_seg("s09_traps")
        hdr2 = self.make_header("Cái bẫy logic hay gặp", "Giải L = f(L) trước khi biết dãy hội tụ!")
        body2 = left_block([
            ("Xét dãy truy hồi:  a₁ = 2,   a_{n+1} = 1 − a_n", 24, ROSE),
            ("• Các số hạng:  2, −1, 2, −1, 2, −1, … (PHÂN KỲ!)", 24, WHITE),
            ("• Nhưng nếu giải ẩu  L = 1 − L:", 25, AMBER),
            ("  Sẽ ra 'giới hạn giả'  L = ½  ✗  (SAI HOÀN TOÀN!)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Luôn chứng minh tồn tại L trước!", "Điểm bất động chỉ là ỨNG VIÊN — không tự chứng minh được sự hội tụ.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt 4 công cụ dãy số", "Gặp dạng nào rút đúng vũ khí đó")
        body2 = left_block([
            ("1. Dải băng ε–N: định nghĩa chuẩn của lim = L", 24, WHITE),
            ("2. Thang tăng trưởng: ln n ≪ n^α ≪ aⁿ ≪ n! ≪ nⁿ", 24, CYAN),
            ("3. Định lý kẹp: chặn các dãy chứa sin, cos, (−1)ⁿ", 24, AMBER),
            ("4. Đơn điệu bị chặn: chứng minh trước rồi giải L", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nền móng của toàn bộ chuỗi số!", "Mọi chuỗi số đều quy về sự hội tụ của dãy tổng riêng S_N.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
