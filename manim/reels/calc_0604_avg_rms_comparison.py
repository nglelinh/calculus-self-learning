"""Reel calc-0604-avg-rms-comparison:
So sánh f_avg vs f_RMS, điện áp AC 220 V (đỉnh 311 V), định lý GTTB tích phân và bất đẳng thức |f_avg| ≤ f_RMS.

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
from vo_scripts_calc_0604_avg_rms_comparison import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0604_rms")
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


class AvgRmsComparison(Scene):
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
        hero = Text("Trung bình f_avg\n& Hiệu dụng RMS", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Điện AC có trung bình = 0 nhưng vẫn là 220 V!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• San phẳng diện tích vs đo năng lượng bình phương", 24, WHITE),
            ("• Vì sao ổ cắm 220 V có đỉnh tới 311 V?", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_avg_meaning
        self.start_seg("s02_avg_meaning")
        hdr = self.make_header("Giá trị trung bình f_avg", "San phẳng đồ thị thành hình chữ nhật")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với hàm f khả tích trên đoạn [a, b]:", 25, WHITE),
            ("f_avg  =  [ 1 / (b − a) ] · ∫ₐᵇ f(x) dx", 28, CYAN),
            ("• Ý nghĩa hình học:", 24, AMBER),
            ("  Diện tích hình chữ nhật cao f_avg rộng (b − a)", 23, WHITE),
            ("  = Đúng diện tích có dấu dưới đường cong y = f(x)!", 23, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Mở rộng trung bình cộng!", "Thay tổng n số chia n bằng tích phân chia độ dài (b − a).", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_mvt_integral
        self.start_seg("s03_mvt_integral")
        hdr2 = self.make_header("Định lý GTTB tích phân", "Đường trung bình luôn cắt đồ thị liên tục")
        body2 = left_block([
            ("Nếu f liên tục trên đoạn đóng [a, b]:", 25, WHITE),
            ("Tồn tại ít nhất 1 điểm  c ∈ [a, b]  sao cho:", 24, AMBER),
            ("f(c)  =  f_avg  =  [ 1 / (b − a) ] · ∫ₐᵇ f(x) dx", 26, EMERALD),
            ("• Viết tương đương:  ∫ₐᵇ f(x) dx = f(c) · (b − a)", 24, CYAN),
        ], max_w=7.0, buff=0.36).move_to(card)
        pill2 = self.make_pill("Hệ quả của định lý giá trị trung gian!", "Phần lồi lên trên f_avg bù khít phần hụt xuống dưới f_avg.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_ac_avg_zero
        self.start_seg("s04_ac_avg_zero")
        hdr2 = self.make_header("Nghịch lý điện xoay chiều", "Trung bình 1 chu kỳ bằng đúng 0!")
        body2 = left_block([
            ("Điện áp xoay chiều hình sin:", 25, WHITE),
            ("u(t) = U₀ · sin(ωt),   chu kỳ T = 2π / ω", 26, CYAN),
            ("• Nửa chu kỳ đầu [0, T/2]:  u > 0  (+)", 24, EMERALD),
            ("• Nửa chu kỳ sau [T/2, T]:  u < 0  (−)", 24, ROSE),
            ("⇒  u_avg = (1/T) ∫₀ᵀ U₀ sin(ωt) dt = 0  !", 26, AMBER),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Trung bình = 0 nhưng vẫn giật!", "Vì bóng đèn không quan tâm dấu của dòng điện, nó chỉ cần năng lượng!", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_power_needs_square
        self.start_seg("s05_power_needs_square")
        hdr2 = self.make_header("Vì sao phải bình phương?", "Công suất tỏa nhiệt luôn không âm!")
        body2 = left_block([
            ("Theo định luật Joule trên điện trở R:", 25, WHITE),
            ("P(t)  =  u(t)² / R   ≥   0", 30, AMBER),
            ("• Dòng đi xuôi hay ngược đều sinh nhiệt dương!", 24, EMERALD),
            ("• Công suất trung bình thực sự:", 24, CYAN),
            ("  P_avg = (1/R) · [ (1/T) ∫₀ᵀ u(t)² dt ]", 26, CYAN),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Bình phương cứu cánh!", "Muốn cùng nhiệt lượng như điện DC, ta đặt U_DC² = (u²)_avg.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_rms_formula
        self.start_seg("s06_rms_formula")
        hdr2 = self.make_header("Công thức RMS", "Root Mean Square — đọc ngược từ phải sang trái!")
        body2 = left_block([
            ("f_RMS  =  √[  (1 / (b − a)) · ∫ₐᵇ [f(x)]² dx  ]", 26, EMERALD),
            ("3 bước đúng theo tên tiếng Anh:", 25, AMBER),
            ("1. Square: Bình phương hàm số f(x)²", 24, WHITE),
            ("2. Mean:   Lấy trung bình trên đoạn [a, b]", 24, CYAN),
            ("3. Root:   Khai căn trả về đúng đơn vị gốc!", 24, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Đơn vị của f_RMS = đơn vị của f!", "Còn bình phương f_RMS² tỷ lệ thuận trực tiếp với công suất/năng lượng.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_rms_sine
        self.start_seg("s07_rms_sine")
        hdr2 = self.make_header("RMS của sóng sin", "Nguồn gốc hệ số kinh điển 1 / √2")
        body2 = left_block([
            ("Dùng công thức hạ bậc lượng giác:", 24, WHITE),
            ("sin²(ωt) = [ 1 − cos(2ωt) ] / 2", 28, CYAN),
            ("• Trung bình của cos(2ωt) trên 1 chu kỳ = 0", 24, GREY_A),
            ("• ⇒ Trung bình của sin²(ωt)  =  ½", 26, AMBER),
            ("• ⇒ U_RMS = √(½ U₀²) = U₀ / √2 ≈ 0.707 U₀  ✓", 26, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Sóng vuông đối xứng ±U₀:", "Có bình phương luôn bằng U₀² nên U_RMS = U₀ (không chia √2!).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_220v_peak
        self.start_seg("s08_220v_peak")
        hdr2 = self.make_header("Giải mã con số 220 V", "Điện áp đỉnh thật sự trong ổ cắm nhà bạn")
        body2 = left_block([
            ("Con số ghi trên thiết bị là giá trị hiệu dụng:", 24, WHITE),
            ("U_RMS  =  220 V", 30, CYAN),
            ("Suy ra biên độ đỉnh cao nhất của sóng sin:", 24, AMBER),
            ("U₀  =  220 · √2  ≈  311.1 V  !", 32, ROSE),
            ("• Tụ điện/dây dẫn phải chịu được > 311 V đỉnh!", 23, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Nhiệt lượng tương đương DC 220 V!", "Đặt 220 V DC hay 220 V RMS AC vào bếp điện đều nóng như nhau.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_cauchy_schwarz
        self.start_seg("s09_cauchy_schwarz")
        hdr2 = self.make_header("So sánh f_avg và f_RMS", "Hệ quả đẹp của bất đẳng thức Cauchy–Schwarz")
        body2 = left_block([
            ("Với mọi hàm f liên tục trên [a, b]:", 25, WHITE),
            ("| f_avg |   ≤   f_RMS", 34, EMERALD),
            ("• Trong thống kê, hiệu bình phương chính là phương sai:", 23, CYAN),
            ("  Var(f)  =  f_RMS² − f_avg²  ≥  0", 27, AMBER),
            ("• Dấu '=' xảy ra ⇔ f(x) là hằng số trên [a, b]!", 23, GREY_A),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Luôn tự kiểm tra đáp án!", "Nếu tính ra f_RMS < |f_avg| thì chắc chắn có lỗi tính toán.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt Trung bình & RMS", "4 công thức đi xuyên vật lý và xác suất")
        body2 = left_block([
            ("• Trung bình:  f_avg = (1/(b−a)) ∫ₐᵇ f(x) dx", 25, CYAN),
            ("• Hiệu dụng:   f_RMS = √[(1/(b−a)) ∫ₐᵇ f(x)² dx]", 24, EMERALD),
            ("• Sóng sin:    U_RMS = U₀ / √2  (220 V ↔ đỉnh 311 V)", 23, AMBER),
            ("• Bất đẳng thức: |f_avg| ≤ f_RMS", 26, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đúng cả trong xác suất thống kê!", "f_avg là kỳ vọng E[X], còn f_RMS là √E[X²].", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
