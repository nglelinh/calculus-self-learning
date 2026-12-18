"""Reel calc-0801-taylor-remainder:
Phần dư Lagrange của công thức Taylor và cách chặn sai số thực tế.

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
from vo_scripts_calc_0801_taylor_remainder import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0801_tay")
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


class TaylorRemainder(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 10.5))
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 8.75):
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
        hero = Text("Phần dư\nLagrange", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tờ giấy bảo hiểm sai số của công thức Taylor!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f(x) = Pₙ(x) + Rₙ(x)", font=FONT, font_size=32, color=CYAN)
        h2 = Text("Sai số tối đa là bao nhiêu? Chặn được ngay!", font=FONT, font_size=25, color=EMERALD)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_taylor_def
        self.start_seg("s02_taylor_def")
        hdr2 = self.make_header("Tách đôi hàm f(x)", "Đa thức dễ tính + Phần dư")
        b2 = left_block([
            ("f(x)  =  Pₙ(x)  +  Rₙ(x)", 30, CYAN),
            ("• Pₙ(x): tổng các số hạng đến bậc n", 25, WHITE),
            ("• Rₙ(x): toàn bộ phần sai số bỏ lại", 25, AMBER),
            ("Mục tiêu: chặn |Rₙ(x)| thật nhỏ!", 26, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(card)
        p2 = self.make_pill("Không còn đoán mò!", "Biết rõ độ lệch tối đa giữa xấp xỉ và giá trị thật.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_lagrange_form
        self.start_seg("s03_lagrange_form")
        hdr3 = self.make_header("Công thức phần dư Lagrange", "Giống hệt số hạng kế tiếp")
        b3 = left_block([
            ("Số hạng bậc n + 1 tại tâm 0:", 24, GREY_B),
            ("f⁽ⁿ⁺¹⁾(0) · xⁿ⁺¹ / (n + 1)!", 27, WHITE),
            ("Phần dư Lagrange (thay 0 bằng ξ):", 24, AMBER),
            ("Rₙ(x) = f⁽ⁿ⁺¹⁾(ξ) · xⁿ⁺¹ / (n + 1)!", 26, EMERALD),
            ("với ξ nằm giữa 0 và x", 24, CYAN),
        ], max_w=6.8, buff=0.34).move_to(card)
        p3 = self.make_pill("Điểm bí ẩn ξ", "Ta không cần tìm ξ — chỉ cần chặn trên |f⁽ⁿ⁺¹⁾(ξ)|!", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_bound_trick
        self.start_seg("s04_bound_trick")
        hdr4 = self.make_header("Chiến lược chặn sai số", "Tìm một trần M cho đạo hàm")
        b4 = left_block([
            ("Bước 1: Tìm M sao cho", 25, CYAN),
            ("   |f⁽ⁿ⁺¹⁾(t)| ≤ M  với mọi t ∈ [0, x]", 25, WHITE),
            ("Bước 2: Kết luận biên sai số", 25, AMBER),
            ("   |Rₙ(x)| ≤ M · |x|ⁿ⁺¹ / (n + 1)!", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Giai thừa thắng lũy thừa!", "Mẫu (n + 1)! lớn cực nhanh khi tăng bậc n.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_ex_sin (live comparison graph!)
        self.start_seg("s05_ex_sin")
        hdr5 = self.make_header("Ví dụ 1: sin(x) ≈ x", "Đạo hàm mọi cấp đều ≤ 1")
        ax5 = Axes(
            x_range=[-0.2, 2.2, 0.5], y_range=[-0.2, 2.2, 0.5],
            x_length=5.6, y_length=3.2,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 1.8},
        ).move_to([0, 1.85, 0])
        import math
        c_sin = ax5.plot(lambda x: math.sin(x), x_range=[0, 2.1], color=CYAN, stroke_width=4.0)
        c_lin = ax5.plot(lambda x: x, x_range=[0, 1.9], color=AMBER, stroke_width=3.2)
        cap5 = Text("sin(x) (xanh)  vs  P₁(x) = x (vàng)", font=FONT, font_size=23, color=WHITE)
        cap5.move_to([0, -0.35, 0])
        b5 = VGroup(ax5, c_sin, c_lin, cap5)
        p5 = self.make_pill("Gần x = 0 bám siêu sát!", "Mọi đạo hàm sin/cos có |f⁽ᵏ⁾| ≤ 1 ⇒ chọn M = 1.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_ex_sin_err
        self.start_seg("s06_ex_sin_err")
        hdr6 = self.make_header("Sai số tại x = 0.1", "Chính xác đến 4 chữ số!")
        b6 = left_block([
            ("sin(0.1) ≈ 0.1  (số hạng bậc 2 = 0)", 25, CYAN),
            ("Lấy M = 1, bậc chặn n + 1 = 3:", 25, WHITE),
            ("|R₂(0.1)| ≤ 1 · (0.1)³ / 3!", 27, AMBER),
            ("= 0.001 / 6 ≈ 1.67 × 10⁻⁴  ✓", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Xấp xỉ siêu sạch!", "Thật: 0.099833... • Chênh lệch chỉ ~0.000167!", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_ex_e
        self.start_seg("s07_ex_e")
        hdr7 = self.make_header("Ví dụ 2: Tính hằng số e", "f(x) = eˣ trên [0, 1]")
        b7 = left_block([
            ("Pₙ(1) = 1 + 1 + 1/2! + ... + 1/n!", 25, CYAN),
            ("Đạo hàm mọi cấp: f⁽ⁿ⁺¹⁾(ξ) = e^ξ", 25, WHITE),
            ("Vì ξ ∈ (0, 1) nên e^ξ < e < 3 ⇒ M = 3!", 25, AMBER),
            ("|Rₙ(1)| < 3 / (n + 1)!", 29, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Không cần biết chính xác e!", "Chặn thô e < 3 là đủ khống chế sai số.", AMBER)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_e_precision
        self.start_seg("s08_e_precision")
        hdr8 = self.make_header("Tốc độ thắng thế của (n + 1)!", "Chỉ cần cộng vài phân số")
        b8 = left_block([
            ("n = 4:  3 / 5! = 3 / 120 = 0.025", 25, WHITE),
            ("n = 5:  3 / 6! = 3 / 720 ≈ 0.00417", 25, CYAN),
            ("n = 6:  3 / 7! = 3 / 5040 ≈ 0.000595", 26, EMERALD),
            ("n = 9:  3 / 10! < 10⁻⁶  (đúng 6 chữ số!)", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Chọn bậc n dễ ợt!", "Cần sai số < 10⁻⁶? Chỉ cần tìm n để 3/(n+1)! < 10⁻⁶.", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_warning
        self.start_seg("s09_warning")
        hdr9 = self.make_header("Cảnh báo khoảng cách", "Càng xa tâm xấp xỉ càng dễ lệch")
        b9 = left_block([
            ("• x = 0.1  ⇒  x³ = 0.001  (rất nhỏ!)", 26, EMERALD),
            ("• x = 2.0  ⇒  x³ = 8.0    (lớn gấp 8000×!)", 26, ROSE),
            ("⇒ Xấp xỉ bậc thấp chỉ đáng tin", 25, WHITE),
            ("   trong lân cận gần tâm khai triển!", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Đừng dùng mù quáng!", "Muốn tính xa tâm: tăng bậc n hoặc dời tâm khai triển.", ROSE)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Phần dư Lagrange", "Tính gọn • Kiểm soát sai số chặt chẽ")
        b10 = left_block([
            ("• Pₙ(x) xấp xỉ nhanh hàm phức tạp", 26, CYAN),
            ("• |Rₙ(x)| ≤ M · |x|ⁿ⁺¹ / (n + 1)! chặn sai số", 26, EMERALD),
            ("• Xa tâm phải tăng bậc n hoặc đổi tâm", 26, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=9.25)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
