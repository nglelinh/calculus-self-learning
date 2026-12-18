"""Reel calc-1302-swap-order-double:
Đổi thứ tự tích phân kép — giải cứu những tích phân không có nguyên hàm sơ cấp.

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
from vo_scripts_calc_1302_swap_order_double import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1302_swp")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification: ∫₀¹ y e^(y²) dy = (e - 1)/2
exact_val = (math.e - 1.0) / 2.0
n = 1000
num_val = sum((i + 0.5) / n * math.exp(((i + 0.5) / n) ** 2) for i in range(n)) / n
assert abs(num_val - exact_val) < 1e-4


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class SwapOrderDouble(Scene):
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

    def _make_triangle_plot(self, slice_mode: str = "vert"):
        ax = Axes(
            x_range=[-0.15, 1.25, 0.5], y_range=[-0.15, 1.25, 0.5],
            x_length=4.5, y_length=4.1,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 2.0},
        ).move_to([0, 1.45, 0])
        tri = Polygon(
            ax.c2p(0, 0), ax.c2p(0, 1), ax.c2p(1, 1),
            fill_color=CYAN, fill_opacity=0.28,
            stroke_color=CYAN, stroke_width=3.2,
        )
        diag_lbl = Text("y = x", font=FONT, font_size=22, color=AMBER).next_to(ax.c2p(0.62, 0.55), DR, buff=0.05)
        if slice_mode == "vert":
            sl = Line(ax.c2p(0.45, 0.45), ax.c2p(0.45, 1.0), color=ROSE, stroke_width=6.0)
            sl_lbl = Text("x cố định: y từ x → 1", font=FONT, font_size=22, color=ROSE)
        else:
            sl = Line(ax.c2p(0.0, 0.65), ax.c2p(0.65, 0.65), color=EMERALD, stroke_width=6.0)
            sl_lbl = Text("y cố định: x từ 0 → y", font=FONT, font_size=22, color=EMERALD)
        fitw(sl_lbl, 6.6)
        sl_lbl.next_to(ax, DOWN, buff=0.15)
        return VGroup(ax, tri, diag_lbl, sl, sl_lbl)

    def construct(self):
        self._load_timeline()
        add_bg(self)
        wm = Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42)
        self.add(wm)

        # s01_hook
        self.start_seg("s01_hook")
        hero = Text("Đổi thứ tự\ntích phân kép", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Xoay lát cắt 90° — giải cứu bài toán bế tắc!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.0, y=0.2, stroke=CYAN)
        h1 = Text("∫₀¹ ∫ₓ¹  e^(y²)  dy dx  =  ?", font=FONT, font_size=33, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("e^(y²) không có nguyên hàm sơ cấp!", font=FONT, font_size=23, color=ROSE)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_stuck
        self.start_seg("s02_stuck")
        hdr = self.make_header("Thứ tự cũ: dy dx", "Bị kẹt cứng ngay lớp trong cùng")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("• Cận ngoài:  0 ≤ x ≤ 1", 27, CYAN),
            ("• Cận trong:  x ≤ y ≤ 1", 27, AMBER),
            ("• Cần tính:   ∫ₓ¹ e^(y²) dy  →  BẾ TẮC!", 27, ROSE),
        ], max_w=6.8, buff=0.48).move_to(card)
        pill = self.make_pill("Không đổi cận kiểu tráo dòng!", "Phải vẽ lại chính xác miền D trên mặt phẳng Oxy.", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_draw_region
        self.start_seg("s03_draw_region")
        hdr2 = self.make_header("Bước 1: Vẽ miền D", "Tam giác phía trên đường y = x")
        g2 = self._make_triangle_plot("vert")
        p2 = self.make_pill("Lát cắt dọc (dy dx)", "Đi từ dưới lên: chạm y = x rồi chạm y = 1.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, g2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_read_new
        self.start_seg("s04_read_new")
        hdr3 = self.make_header("Bước 2: Xoay ngang (dx dy)", "Quét đúng tam giác từ trái sang phải")
        g3 = self._make_triangle_plot("horiz")
        p3 = self.make_pill("Cận mới: 0 ≤ y ≤ 1, 0 ≤ x ≤ y", "Giữ nguyên miền D, chỉ đổi hướng quét!", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(g2, g3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_inner_easy
        self.start_seg("s05_inner_easy")
        hdr4 = self.make_header("Phép màu lớp trong!", "e^(y²) chỉ là hằng số theo biến x")
        b4 = VGroup(
            Text("∫₀¹ ∫₀ʸ  e^(y²)  dx dy", font=FONT, font_size=32, color=WHITE),
            Text("Lớp trong:  ∫₀ʸ e^(y²) dx  =  e^(y²) · [x]₀ʸ", font=FONT, font_size=25, color=CYAN),
            Text("=   y · e^(y²)   (chữ y cứu tinh!)", font=FONT, font_size=28, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b4:
            fitw(m, 6.9)
        p4 = self.make_pill("Xuất hiện nhân tử y!", "Đủ điều kiện để đặt u = y² ngay lập tức.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(g3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_outer_solve
        self.start_seg("s06_outer_solve")
        hdr5 = self.make_header("Chốt đáp số gọn đẹp", "Đặt u = y² ⇒ du = 2y dy")
        b5 = VGroup(
            Text("∫₀¹ y · e^(y²) dy  =  ½ ∫₀¹ eᵘ du", font=FONT, font_size=29, color=CYAN),
            Text("=  ½ [ e¹ − e⁰ ]", font=FONT, font_size=31, color=AMBER),
            Text("=  (e − 1) / 2   ≈   0,859  ✓", font=FONT, font_size=31, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b5:
            fitw(m, 6.9)
        p5 = self.make_pill("Hoàn tất trong 2 dòng!", "Từ bài tưởng bó tay thành đáp số cực đẹp.", EMERALD)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_three_steps
        self.start_seg("s07_three_steps")
        hdr6 = self.make_header("Quy trình 3 bước chuẩn", "Áp dụng cho mọi tích phân kép")
        b6 = left_block([
            ("1. Đọc bất đẳng thức cận cũ", 27, CYAN),
            ("2. Vẽ miền D & ghi rõ phương trình biên", 27, AMBER),
            ("3. Quét lại theo hướng vuông góc (dx ↔ dy)", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p6 = self.make_pill("Không bao giờ đoán cận!", "Một hình phác thảo cứu cả bài toán.", CYAN)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_split_warn
        self.start_seg("s08_split_warn")
        hdr7 = self.make_header("Lưu ý khi biên gãy khúc", "Tách thành tổng 2 miền nhỏ")
        b7 = left_block([
            ("• Đôi khi xoay ngang gặp biên đổi công thức", 25, WHITE),
            ("• Tách sạch thành  D = D₁ ∪ D₂", 27, VIOLET),
            ("• Cộng hai tích phân kép lại với nhau!", 26, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p7 = self.make_pill("Tính được quan trọng hơn ít dấu ∫!", "Hai tích phân dễ luôn thắng một tích phân tắc.", VIOLET)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_classic_pair
        self.start_seg("s09_classic_pair")
        hdr8 = self.make_header("3 “khách quen” điển hình", "Hễ gặp là nghĩ ngay tới đổi thứ tự")
        b8 = VGroup(
            Text("•   sin(y) / y", font=FONT, font_size=30, color=CYAN),
            Text("•   cos(x²)", font=FONT, font_size=30, color=AMBER),
            Text("•   √(1 + x³)", font=FONT, font_size=30, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        p8 = self.make_pill("Mẹo nhận diện siêu tốc", "Không có nguyên hàm sơ cấp ⇒ xoay lát cắt 90°!", AMBER)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Tổng kết Đổi thứ tự", "Một nét vẽ mở khóa bài toán khó")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.5, 0])
        sum_txt = left_block([
            ("• Bế tắc ở tích phân trong? Vẽ miền D!", 25, CYAN),
            ("• Xoay lát cắt 90° (dy dx ↔ dx dy)", 25, AMBER),
            ("• Đọc lại đúng cận mới — giải trong 2 dòng!", 25, EMERALD),
        ], max_w=6.9, buff=0.42).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
