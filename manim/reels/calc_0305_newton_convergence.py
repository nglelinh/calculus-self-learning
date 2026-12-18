"""Reel calc-0305-newton-convergence:
Phương pháp Newton-Raphson — công thức tiếp tuyến, tốc độ hội tụ bậc 2 và 3 bẫy thất bại.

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
from vo_scripts_calc_0305_newton_convergence import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0305_nwt")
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


class NewtonConvergence(Scene):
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
        hero = Text("Phương pháp\nNewton", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Nhân đôi chữ số đúng sau mỗi bước lặp!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("xₙ₊₁  =  xₙ  −  f(xₙ) / f′(xₙ)", font=FONT, font_size=30, color=EMERALD)
        h2 = Text("Siêu nhanh — nhưng có 3 bẫy cần tránh!", font=FONT, font_size=25, color=ROSE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_tangent_idea (live tangent graphic!)
        self.start_seg("s02_tangent_idea")
        hdr2 = self.make_header("Ý tưởng trượt tiếp tuyến", "Thay đường cong bằng tiếp tuyến")
        ax2 = Axes(x_range=[0.4, 2.6, 0.5], y_range=[-1.5, 4.2, 1], x_length=5.8, y_length=3.1, tips=False, axis_config={"color": GREY_B}).move_to([0, 1.9, 0])
        c2 = ax2.plot(lambda x: x ** 2 - 2, x_range=[0.5, 2.45], color=CYAN, stroke_width=4.0)
        # tangent at x0 = 2.2: y = 4.4(x - 2.2) + 2.84 -> x1 = 2.2 - 2.84/4.4 = 1.5545
        p_cur = ax2.c2p(2.2, 2.84)
        p_nxt = ax2.c2p(1.5545, 0.0)
        tline = Line(p_cur, p_nxt, color=AMBER, stroke_width=3.5)
        d_cur = Dot(p_cur, color=ROSE, radius=0.09)
        d_nxt = Dot(p_nxt, color=EMERALD, radius=0.10)
        cap2 = Text("Từ xₙ → trượt theo tiếp tuyến xuống trục Ox → xₙ₊₁!", font=FONT, font_size=22, color=AMBER)
        fitw(cap2, 6.9)
        cap2.move_to([0, -0.35, 0])
        b2 = VGroup(ax2, c2, tline, d_cur, d_nxt, cap2)
        p2 = self.make_pill("Càng gần nghiệm càng thẳng!", "Tiếp tuyến áp sát đường cong nên lao thẳng tới nghiệm.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_formula
        self.start_seg("s03_formula")
        hdr3 = self.make_header("Công thức Newton-Raphson", "Suy trực tiếp từ phương trình tiếp tuyến")
        b3 = left_block([
            ("Tiếp tuyến:  y − f(xₙ) = f′(xₙ) · (x − xₙ)", 24, WHITE),
            ("Cho y = 0 để tìm giao trục hoành:", 24, GREY_B),
            ("xₙ₊₁  =  xₙ  −  f(xₙ) / f′(xₙ)", 30, EMERALD),
            ("Điều kiện:  f′(xₙ) ≠ 0", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Chỉ cần biết f và f′!", "Mỗi vòng lặp chỉ tốn đúng 1 phép chia gọn nhẹ.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_sqrt2_setup
        self.start_seg("s04_sqrt2_setup")
        hdr4 = self.make_header("Ví dụ: Tính nhanh √2", "Đưa về nghiệm của f(x) = x² − 2 = 0")
        b4 = left_block([
            ("• f(x) = x² − 2   •   f′(x) = 2x", 26, CYAN),
            ("xₙ₊₁ = xₙ − (xₙ² − 2) / (2xₙ)", 26, WHITE),
            ("⇒ xₙ₊₁ = ½ · ( xₙ + 2 / xₙ )", 30, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p4 = self.make_pill("Chính là thuật toán Babylon cổ đại!", "Trung bình cộng giữa xₙ và 2/xₙ.", CYAN)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_sqrt2_steps
        self.start_seg("s05_sqrt2_steps")
        hdr5 = self.make_header("3 bước chạm tới √2", "Bắt đầu từ phỏng đoán thô x₀ = 1")
        b5 = left_block([
            ("x₀ = 1.000000", 25, GREY_B),
            ("x₁ = 1.500000    (sai ~0.086)", 25, WHITE),
            ("x₂ = 1.416667    (sai ~0.0024)", 25, CYAN),
            ("x₃ = 1.414216    (sai ~0.000002!)", 26, EMERALD),
            ("Thật: √2 = 1.41421356...", 24, AMBER),
        ], max_w=6.8, buff=0.34).move_to(card)
        p5 = self.make_pill("Đúng 5 chữ số chỉ sau 3 bước!", "Bước 4 là đạt ngay độ chính xác 11 chữ số!", EMERALD)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_quadratic_speed
        self.start_seg("s06_quadratic_speed")
        hdr6 = self.make_header("Hội tụ bậc 2 (Quadratic)", "Tốc độ bỏ xa thuật toán chia đôi")
        b6 = left_block([
            ("Sai số bước sau:  |eₙ₊₁|  ≈  C · |eₙ|²", 27, EMERALD),
            ("• 10⁻¹  →  10⁻²  →  10⁻⁴  →  10⁻⁸!", 27, CYAN),
            ("So sánh để giảm sai số 10⁻⁶:", 24, GREY_B),
            ("Chia đôi: ~20 bước  •  Newton: ~4 bước!", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Mỗi bước nhân đôi chữ số đúng!", "Đó là lý do Newton thống trị tính toán khoa học.", AMBER)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_fail_zero_deriv
        self.start_seg("s07_fail_zero_deriv")
        hdr7 = self.make_header("Bẫy 1: Đạo hàm f′(xₙ) = 0", "Tiếp tuyến nằm ngang song song Ox")
        b7 = left_block([
            ("Nếu rơi trúng đỉnh/đáy (f′(xₙ) = 0):", 25, WHITE),
            ("xₙ₊₁ = xₙ − f(xₙ) / 0   ⇒   LỖI CHIA 0! ✗", 26, ROSE),
            ("Nếu f′(xₙ) quá gần 0:", 25, AMBER),
            ("Bước nhảy văng cực xa khỏi vùng nghiệm!", 24, CYAN),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Tránh xa điểm cực trị!", "Cũng chậm lại còn bậc 1 nếu gặp nghiệm bội f′(c) = 0.", ROSE)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_fail_cycle_far
        self.start_seg("s08_fail_cycle_far")
        hdr8 = self.make_header("Bẫy 2 & 3: Dao động & Phân kỳ", "Khi chọn điểm khởi đầu x₀ quá xa")
        b8 = left_block([
            ("• Dao động vòng lặp (Cycle):", 26, AMBER),
            ("  x₀ → x₁ → x₀ → x₁ ... mãi không dừng!", 24, WHITE),
            ("• Phân kỳ ra vô cực:", 26, ROSE),
            ("  Ví dụ f(x) = ∛x: mỗi bước văng xa gấp đôi!", 24, CYAN),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Newton chỉ đảm bảo hội tụ CỤC BỘ!", "Điểm x₀ phải đủ gần nghiệm cần tìm.", ROSE)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_practical_combo
        self.start_seg("s09_practical_combo")
        hdr9 = self.make_header("Combo thực chiến mạnh nhất", "An toàn của Chia đôi + Tốc độ của Newton")
        b9 = left_block([
            ("1. Dùng Chia đôi (IVT) vài bước đầu:", 26, CYAN),
            ("   Nhốt chắc nghiệm trong khoảng hẹp [a, b]", 24, WHITE),
            ("2. Bật Newton từ điểm giữa khoảng:", 26, EMERALD),
            ("   Chốt độ chính xác 10⁻¹² trong chớp mắt!", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Cách các thư viện số hoạt động!", "Kết hợp điểm mạnh của cả hai thuật toán.", EMERALD)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Phương pháp Newton", "Siêu tốc • Có kỷ luật chọn x₀")
        b10 = left_block([
            ("• Công thức: xₙ₊₁ = xₙ − f(xₙ) / f′(xₙ)", 26, CYAN),
            ("• Hội tụ bậc 2: nhân đôi chữ số đúng mỗi bước", 25, EMERALD),
            ("• Tránh f′(xₙ) ≈ 0 và nên thu hẹp vùng trước!", 25, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
