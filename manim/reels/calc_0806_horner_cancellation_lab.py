"""Reel calc-0806-horner-cancellation-lab:
Sai số máy IEEE 754, triệt tiêu thảm họa, đường cong chữ U (h tối ưu), sơ đồ Horner và thu gọn miền.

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
from vo_scripts_calc_0806_horner_cancellation_lab import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0806_hcl")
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


class HornerCancellationLab(Scene):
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
        hero = Text("Xấp xỉ số học,\nHorner & IEEE 754", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tại sao 1 − cos(10⁻⁸) trên máy tính lại bằng 0?", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Triệt tiêu thảm họa & đường cong chữ U sai số", 24, WHITE),
            ("• Sơ đồ Horner O(n) & thu gọn miền tính exp/sin", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_machine_epsilon
        self.start_seg("s02_machine_epsilon")
        hdr = self.make_header("Epsilon máy (IEEE 754)", "Giới hạn độ chính xác của số dấu phẩy động")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Chuẩn float64 dùng 52 bit cho phần trị (mantissa):", 24, WHITE),
            ("• Độ chính xác: khoảng 15–17 chữ số thập phân", 24, CYAN),
            ("• Định nghĩa: số ε nhỏ nhất sao cho  1 + ε ≠ 1", 24, AMBER),
            ("  ε_máy = 2⁻⁵² ≈ 2.22 × 10⁻¹⁶", 28, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Không phải mọi số thực đều biểu diễn đúng!", "Ngay cả 0.1 + 0.2 trong máy tính cũng là 0.30000000000000004.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_cancellation
        self.start_seg("s03_cancellation")
        hdr2 = self.make_header("Triệt tiêu thảm họa", "Sai số 100% chỉ từ một phép trừ")
        body2 = left_block([
            ("Khi x = 10⁻⁸:", 26, WHITE),
            ("• cos(x) ≈ 1 − x²/2 = 1 − 0.5 × 10⁻¹⁶", 25, CYAN),
            ("• Vì 0.5 × 10⁻¹⁶ < ε_máy ⇒ máy làm tròn cos(x) = 1.0!", 23, ROSE),
            ("⇒  1 − cos(x) = 0.0   (sai số tương đối 100%!)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Trừ hai số gần bằng nhau rất nguy hiểm!", "Các chữ số đúng bị xóa, chỉ còn lại nhiễu làm tròn ở đuôi.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_trig_fix
        self.start_seg("s04_trig_fix")
        hdr2 = self.make_header("Mẹo khử triệt tiêu", "Đổi đại số trước khi bấm máy")
        body2 = left_block([
            ("Áp dụng công thức hạ bậc lượng giác:", 25, WHITE),
            ("1 − cos(x)  =  2 · sin²(x / 2)", 30, EMERALD),
            ("• Với x = 10⁻⁸:  2 · sin²(5×10⁻⁹) ≈ 5.0 × 10⁻¹⁷", 23, CYAN),
            ("• Không còn phép trừ ⇒ giữ đủ 16 chữ số đúng! ✓", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tương tự cho √(x²+1) − x:", "Nhân liên hợp thành 1 / (√(x²+1) + x) để tránh mất chữ số.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_u_curve
        self.start_seg("s05_u_curve")
        hdr2 = self.make_header("Đường cong chữ U của sai số", "Chặt cụt vs Làm tròn khi tính đạo hàm")
        body2 = left_block([
            ("Sai phân tiến:  (f(x+h) − f(x)) / h", 27, CYAN),
            ("• Sai số chặt cụt (Taylor):  ≈ M · h / 2", 24, AMBER),
            ("• Sai số làm tròn:           ≈ 2ε · |f| / h", 24, ROSE),
            ("• Tổng sai số E(h) = c₁·h + c₂·ε/h  (hình chữ U!)", 24, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bước h quá nhỏ CŨNG làm sai!", "Chọn h = 10⁻¹⁵ không giúp chính xác hơn mà làm nhiễu bùng nổ.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_optimal_h
        self.start_seg("s06_optimal_h")
        hdr2 = self.make_header("Chọn bước h tối ưu", "Cân bằng bằng bất đẳng thức Cauchy")
        body2 = left_block([
            ("• Sai phân tiến:  c₁h = c₂ε/h", 25, CYAN),
            ("  ⇒ h* ≈ √ε ≈ 1.5 × 10⁻⁸  (sai số ~10⁻⁸)", 25, AMBER),
            ("• Sai phân trung tâm:  (f(x+h) − f(x−h)) / (2h)", 24, CYAN),
            ("  ⇒ h* ≈ ∛ε ≈ 6 × 10⁻⁶    (sai số ~10⁻¹¹ ✓)", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Giảm bậc sai số thắng tuyệt đối!", "Sai phân trung tâm cho thêm 3 chữ số chính xác mà chỉ tốn 2 lần gọi f.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_horner_scheme
        self.start_seg("s07_horner_scheme")
        hdr2 = self.make_header("Sơ đồ Horner O(n)", "Cách chuẩn mực để tính đa thức Taylor")
        body2 = left_block([
            ("Thay vì tính từng lũy thừa x², x³, …, xⁿ:", 24, WHITE),
            ("p(x) = a₀ + x · (a₁ + x · (a₂ + … + x·aₙ))", 25, EMERALD),
            ("• Cách ngây thơ:  O(n²) phép nhân", 25, ROSE),
            ("• Sơ đồ Horner:   đúng n phép nhân + n phép cộng!", 24, CYAN),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tận dụng lệnh FMA trên CPU/GPU!", "Fused Multiply-Add thực hiện a·x + b trong đúng 1 chu kỳ máy.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_range_reduction
        self.start_seg("s08_range_reduction")
        hdr2 = self.make_header("Thu gọn miền (Range Reduction)", "Bí mật tính eˣ và sin x ở mọi x lớn")
        body2 = left_block([
            ("Đa thức Taylor chỉ hội tụ nhanh khi |r| rất nhỏ:", 24, WHITE),
            ("1. Tách  x = k · ln(2) + r   (|r| ≤ ln(2)/2 ≈ 0.35)", 23, CYAN),
            ("2. Tính  eʳ  bằng đa thức bậc thấp (Horner)", 24, AMBER),
            ("3. Nhân  2ᵏ  chỉ bằng cộng k vào số mũ IEEE 754!", 23, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Chính xác 16 chữ số chỉ với ~12 phép toán!", "Tương tự, sin(x) luôn được thu gọn về [−π/4, π/4].", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_ai_fp16
        self.start_seg("s09_ai_fp16")
        hdr2 = self.make_header("Ứng dụng trong AI hiện đại", "Vì sao FP16 dễ sinh lỗi NaN?")
        body2 = left_block([
            ("So sánh epsilon máy giữa các chuẩn GPU:", 24, WHITE),
            ("• FP64:  ε ≈ 2.2 × 10⁻¹⁶   (rất an toàn)", 25, EMERALD),
            ("• FP32:  ε ≈ 1.2 × 10⁻⁷    (khá ổn)", 25, CYAN),
            ("• FP16:  ε ≈ 9.8 × 10⁻⁴    (tràn số > 65504!)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Luôn trừ max(z) trước khi tính softmax!", "e^{z_i − max(z)} đảm bảo mọi lũy thừa ≤ 1, không bao giờ tràn.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("4 thói quen tính toán an toàn", "Biến lý thuyết giải tích thành code chuẩn")
        body2 = left_block([
            ("1. Tránh trừ hai số gần nhau (khử triệt tiêu).", 25, ROSE),
            ("2. Chọn bước h*: √ε (tiến) hoặc ∛ε (trung tâm).", 25, AMBER),
            ("3. Đánh giá đa thức bằng sơ đồ Horner O(n).", 25, CYAN),
            ("4. Thu gọn miền trước khi xấp xỉ Taylor.", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hiểu máy tính để code đúng & nhanh!", "Từ IEEE 754 đến AI FP16 đều dựa trên cùng một nguyên lý sai số.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
