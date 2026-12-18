"""Reel calc-1404-potential-function:
Trường bảo toàn — phép thử ∂Q/∂x = ∂P/∂y, dựng hàm thế φ(x, y) và bẫy lỗ hổng gốc tọa độ.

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
from vo_scripts_calc_1404_potential_function import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1404_pot")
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


class PotentialFunction(Scene):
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

    def end_seg(self, pad: float = 9.3):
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
        hero = Text("Trường bảo toàn\n& Hàm thế", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Biến tích phân đường dài thành 1 phép trừ!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("∫_C F · dr  =  φ(B) − φ(A)", font=FONT, font_size=32, color=EMERALD)
        h2 = Text("Không phụ thuộc vào đường cong nối A → B!", font=FONT, font_size=25, color=WHITE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_def_cons
        self.start_seg("s02_def_cons")
        hdr2 = self.make_header("Định nghĩa trường bảo toàn", "Khi F là gradient của hàm thế φ")
        b2 = left_block([
            ("F(x, y)  =  ( P(x, y),  Q(x, y) )", 26, CYAN),
            ("F bảo toàn  ⇔  ∃ φ sao cho F = ∇φ", 27, AMBER),
            ("• P = ∂φ / ∂x", 27, WHITE),
            ("• Q = ∂φ / ∂y", 27, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(card)
        p2 = self.make_pill("Giống thế năng vật lý!", "Trọng trường chỉ phụ thuộc độ cao đầu và cuối.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_curl_test
        self.start_seg("s03_curl_test")
        hdr3 = self.make_header("Phép thử đạo hàm chéo", "Kiểm tra nhanh trong 2D")
        b3 = left_block([
            ("Nếu miền D đơn liên (không có lỗ):", 25, CYAN),
            ("∂Q / ∂x  =  ∂P / ∂y", 34, EMERALD),
            ("• Bằng nhau ⇒ có thể dựng hàm thế φ!", 25, WHITE),
            ("• Khác nhau ⇒ KHÔNG bảo toàn, dừng ngay!", 25, ROSE),
        ], max_w=6.8, buff=0.42).move_to(card)
        p3 = self.make_pill("Nhớ kỹ điều kiện miền!", "Miền có lỗ thủng phải cẩn thận phản ví dụ.", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_example_setup
        self.start_seg("s04_example_setup")
        hdr4 = self.make_header("Ví dụ thực chiến", "Kiểm tra điều kiện bảo toàn")
        b4 = left_block([
            ("P(x, y) = 2xy + 1", 27, CYAN),
            ("Q(x, y) = x² + 3y²", 27, AMBER),
            ("∂P / ∂y = 2x", 27, WHITE),
            ("∂Q / ∂x = 2x   ⇒   BẰNG NHAU ✓", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Xác định trên toàn ℝ²!", "ℝ² đơn liên ⇒ chắc chắn có hàm thế φ(x, y).", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_build_step1
        self.start_seg("s05_build_step1")
        hdr5 = self.make_header("Bước 1: Tích phân P theo x", "Đừng quên hằng số h(y)!")
        b5 = left_block([
            ("∂φ / ∂x  =  2xy + 1", 26, CYAN),
            ("⇒ φ(x, y) = ∫ (2xy + 1) dx", 26, WHITE),
            ("=  x²y  +  x  +  h(y)", 30, AMBER),
        ], max_w=6.8, buff=0.46).move_to(card)
        p5 = self.make_pill("Bẫy phổ biến!", "Theo biến x, mọi hàm chỉ chứa y đều là hằng số.", ROSE)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_build_step2
        self.start_seg("s06_build_step2")
        hdr6 = self.make_header("Bước 2: Đạo hàm theo y", "Ép khớp với Q(x, y)")
        b6 = left_block([
            ("∂φ / ∂y = x² + h′(y)", 27, CYAN),
            ("So với Q = x² + 3y²:", 26, WHITE),
            ("x² + h′(y) = x² + 3y²", 27, AMBER),
            ("⇒ h′(y) = 3y²   (hết sạch biến x!)", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Cách tự kiểm tra!", "Nếu h′(y) còn sót biến x thì bạn đã tính sai!", CYAN)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_build_step3
        self.start_seg("s07_build_step3")
        hdr7 = self.make_header("Bước 3: Chốt hàm thế φ", "Nguyên hàm h′(y) theo y")
        b7 = left_block([
            ("h(y) = ∫ 3y² dy  =  y³ + C", 27, CYAN),
            ("Ráp vào biểu thức bước 1:", 25, WHITE),
            ("φ(x, y) = x²y + x + y³ + C  ✓", 29, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p7 = self.make_pill("Lấy thử ∇φ để kiểm chứng!", "∂φ/∂x = 2xy + 1  •  ∂φ/∂y = x² + 3y² ✓", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_ftc_line
        self.start_seg("s08_ftc_line")
        hdr8 = self.make_header("Tính tích phân trong 3 giây", "Từ A(0, 0) đến B(1, 2)")
        b8 = left_block([
            ("∫_C F · dr = φ(1, 2) − φ(0, 0)", 27, CYAN),
            ("φ(1, 2) = 1²·2 + 1 + 2³ = 2 + 1 + 8 = 11", 25, WHITE),
            ("φ(0, 0) = 0", 25, GREY_B),
            ("⇒ Kết quả = 11  (mọi đường cong!)", 28, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Đường thẳng hay xoắn ốc?", "Đều ra đúng 11 — không cần tham số hóa!", AMBER)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_hole_trap
        self.start_seg("s09_hole_trap")
        hdr9 = self.make_header("Bẫy lỗ hổng tại gốc (0, 0)", "Miền không đơn liên ℝ² \\ {(0,0)}")
        b9 = left_block([
            ("F = ( −y / (x²+y²),  x / (x²+y²) )", 25, AMBER),
            ("• ∂Q/∂x = ∂P/∂y  khắp nơi khác (0, 0)", 25, CYAN),
            ("• Nhưng ∮ quanh gốc = 2π ≠ 0!", 27, ROSE),
            ("⇒ KHÔNG bảo toàn trên cả ℝ² \\ {(0,0)}!", 25, WHITE),
        ], max_w=6.8, buff=0.38).move_to(card)
        p9 = self.make_pill("Đường cong ôm lỗ hổng!", "Không có lỗ mới chắc chắn ∂Q/∂x = ∂P/∂y ⇒ bảo toàn.", ROSE)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Trường bảo toàn", "Gọn gàng • Đúng bản chất")
        b10 = left_block([
            ("1. Thử chéo ∂Q/∂x = ∂P/∂y (miền đơn liên)", 26, CYAN),
            ("2. Dựng φ: tích phân P theo x, nhớ + h(y)", 26, AMBER),
            ("3. Tích phân đường = φ(B) − φ(A)!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=9.80)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
