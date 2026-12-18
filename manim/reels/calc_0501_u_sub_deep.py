"""Reel calc-0501-u-sub-deep:
Phép đổi biến tích phân — đổi cận an toàn và bẫy thường gặp.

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
from vo_scripts_calc_0501_u_sub_deep import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0501_usub")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs((math.e - 1.0) - 1.718281828) < 1e-6
assert abs(math.log(5.0) - math.log(2.0) - math.log(2.5)) < 1e-9


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class USubDeep(Scene):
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
        hero = Text("Phép đổi biến\ntích phân", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đổi cận an toàn & các bẫy mất điểm oan", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.0, y=0.2, stroke=CYAN)
        h1 = Text("∫₀¹ 2x · e^(x²) dx  =  ?", font=FONT, font_size=34, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("Đổi đủ 3 mảnh ghép — không bao giờ sai!", font=FONT, font_size=23, color=EMERALD)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_three_pieces
        self.start_seg("s02_three_pieces")
        hdr = self.make_header("3 mảnh ghép bắt buộc", "Đặt u = g(x) phải đổi trọn bộ")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("1. Biểu thức hàm:  f(g(x))  →  f(u)", 27, CYAN),
            ("2. Vi phân:  g′(x) dx  →  du", 27, EMERALD),
            ("3. Hai cận:  [a, b]  →  [g(a), g(b)]", 27, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        pill = self.make_pill("Quy tắc vàng", "Thiếu 1 trong 3 mảnh là tích phân sai ngay!", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_ex_setup
        self.start_seg("s03_ex_setup")
        hdr2 = self.make_header("Ví dụ 1: Chọn phần lõi", "Đặt u ở nơi đạo hàm xuất hiện ngay cạnh")
        b2 = VGroup(
            Text("I = ∫₀¹ 2x · e^(x²) dx", font=FONT, font_size=33, color=WHITE),
            Text("Chọn:  u = x²", font=FONT, font_size=30, color=CYAN),
            Text("⇒  du = 2x dx  (khớp hoàn hảo!)", font=FONT, font_size=26, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b2:
            fitw(m, 6.9)
        p2 = self.make_pill("Mẹo nhận diện", "Nhìn thấy hàm hợp và đạo hàm của phần lõi!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_ex_bounds
        self.start_seg("s04_ex_bounds")
        hdr3 = self.make_header("Đổi cận & ra đáp số", "Không cần đổi ngược lại biến x")
        b3 = left_block([
            ("• Khi x = 0  ⇒  u = 0² = 0", 26, AMBER),
            ("• Khi x = 1  ⇒  u = 1² = 1", 26, AMBER),
            ("⇒  I = ∫₀¹ eᵘ du = e¹ − e⁰ = e − 1  ✓", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p3 = self.make_pill("Kết quả: I = e − 1", "Đổi cận xong là tính thẳng trên biến u!", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_trap_bounds
        self.start_seg("s05_trap_bounds")
        hdr4 = self.make_header("BẪY 1: Quên đổi cận!", "Lỗi mất điểm phổ biến nhất")
        b4 = VGroup(
            Text("∫₁²  2x / (x² + 1) dx", font=FONT, font_size=31, color=WHITE),
            Text("Đặt u = x² + 1  ⇒  du = 2x dx", font=FONT, font_size=26, color=CYAN),
            Text("ĐÚNG: ∫₂⁵ du / u = ln(5/2)  ✓", font=FONT, font_size=26, color=EMERALD),
            Text("SAI: ∫₁² du / u = ln 2  ✗", font=FONT, font_size=26, color=ROSE),
        ).arrange(DOWN, buff=0.38).move_to(card)
        for m in b4:
            fitw(m, 6.9)
        p4 = self.make_pill("Luôn cập nhật cận!", "Mỗi khi viết du, kiểm tra ngay cả 2 cận.", ROSE)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_trap_order
        self.start_seg("s06_trap_order")
        hdr5 = self.make_header("BẪY 2: Đảo thứ tự cận", "Giữ nguyên vị trí dưới → dưới, trên → trên")
        b5 = left_block([
            ("Đặt u = 1 − x  trên đoạn [0, 2]:", 26, WHITE),
            ("• x = 0 (cận dưới)  ⇒  u = 1", 25, AMBER),
            ("• x = 2 (cận trên)  ⇒  u = −1", 25, AMBER),
            ("⇒ ∫₁⁻¹ (−du) = + ∫₋₁¹ du", 26, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Đảo cận = thêm dấu trừ!", "∫ₐᵇ = − ∫ᵇₐ — không tự ý xếp lại cận!", AMBER)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_odd_magic
        self.start_seg("s07_odd_magic")
        hdr6 = self.make_header("Siêu năng lực: Hàm lẻ", "Đoạn đối xứng [−a, a]")
        ax = Axes(
            x_range=[-2.6, 2.6, 1], y_range=[-2.2, 2.2, 1],
            x_length=6.4, y_length=3.9,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 2.0},
        ).move_to(card.get_center() + UP * 0.25)
        curve = ax.plot(lambda x: 0.35 * x ** 3, x_range=[-1.8, 1.8], color=CYAN, stroke_width=4.0)
        area_pos = ax.get_area(curve, x_range=[0, 1.7], color=EMERALD, opacity=0.45)
        area_neg = ax.get_area(curve, x_range=[-1.7, 0], color=ROSE, opacity=0.45)
        lbl = Text("Phần dương (+) và phần âm (−) triệt tiêu!", font=FONT, font_size=22, color=AMBER)
        fitw(lbl, 6.8)
        lbl.next_to(ax, DOWN, buff=0.22)
        g6 = VGroup(ax, area_neg, area_pos, curve, lbl)
        p6 = self.make_pill("f(−x) = −f(x) ⇒ ∫₋ₐᵃ = 0", "Chứng minh trực tiếp bằng phép đổi u = −x!", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, g6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_odd_ex
        self.start_seg("s08_odd_ex")
        hdr7 = self.make_header("Ví dụ 2: Xong trong 1 giây", "Không cần tìm nguyên hàm!")
        b7 = VGroup(
            Text("∫₋π^π  x³ · cos x  dx", font=FONT, font_size=34, color=WHITE),
            Text("x³ (lẻ)  ×  cos x (chẵn)  =  hàm LẺ", font=FONT, font_size=26, color=CYAN),
            Text("⇒  Đáp số = 0  ✓", font=FONT, font_size=32, color=EMERALD),
        ).arrange(DOWN, buff=0.45).move_to(card)
        for m in b7:
            fitw(m, 6.9)
        p7 = self.make_pill("Đoạn đối xứng [−π, π]", "Luôn kiểm tra chẵn lẻ trước khi đặt bút tính!", CYAN)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(g6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_even_ex
        self.start_seg("s09_even_ex")
        hdr8 = self.make_header("Với hàm chẵn trên [−a, a]", "Hai nửa trái phải bằng nhau")
        b8 = VGroup(
            Text("f(−x) = f(x)  ⇒  ∫₋ₐᵃ f(x) dx = 2 ∫₀ᵃ f(x) dx", font=FONT, font_size=25, color=VIOLET),
            Text("Ví dụ:  ∫₋₁¹ x⁴ dx = 2 ∫₀¹ x⁴ dx = 2/5", font=FONT, font_size=26, color=WHITE),
            Text("Bớt một nửa công tính, tránh lỗi dấu âm!", font=FONT, font_size=23, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b8:
            fitw(m, 6.9)
        p8 = self.make_pill("Tận dụng tính đối xứng", "Thay cận 0 luôn gọn và ít nhầm dấu hơn!", VIOLET)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Tổng kết Đổi biến", "Nhanh, gọn và không mất điểm oan")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.5, 0])
        sum_txt = left_block([
            ("1. Đổi đủ: hàm, vi phân du, và 2 cận", 25, CYAN),
            ("2. Giữ đúng thứ tự cận (đổi chỗ → dấu −)", 24, ROSE),
            ("3. Đoạn [−a, a]: kiểm tra chẵn / lẻ trước!", 25, AMBER),
        ], max_w=6.9, buff=0.42).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
