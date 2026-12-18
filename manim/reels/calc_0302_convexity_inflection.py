"""Reel calc-0302-convexity-inflection:
Hàm lồi, lõm và điểm uốn — trực giác dây cung, đạo hàm cấp 2 và bẫy f″(x₀) = 0.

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
from vo_scripts_calc_0302_convexity_inflection import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0302_cvx")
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


class ConvexityInflection(Scene):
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
        hero = Text("Lồi, lõm &\nĐiểm uốn", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("f″ = 0 chưa chắc là điểm uốn!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f″ > 0: bát ngửa   •   f″ < 0: vòm úp", font=FONT, font_size=27, color=CYAN)
        h2 = Text("Điểm uốn bắt buộc f″ phải ĐỔI DẤU!", font=FONT, font_size=25, color=ROSE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_bowl_intuition
        self.start_seg("s02_bowl_intuition")
        hdr2 = self.make_header("Mẹo nhớ độ cong f″", "Nhìn ngay hình dáng cái bát")
        ax_l = Axes(x_range=[-1.5, 1.5, 1], y_range=[0, 2.5, 1], x_length=2.8, y_length=2.1, tips=False, axis_config={"color": GREY_B}).move_to([-1.8, 2.0, 0])
        bowl = ax_l.plot(lambda x: x ** 2, x_range=[-1.3, 1.3], color=EMERALD, stroke_width=4.0)
        lbl_l = Text("f″ > 0  (đựng nước)", font=FONT, font_size=22, color=EMERALD).next_to(ax_l, DOWN, buff=0.28)
        ax_r = Axes(x_range=[-1.5, 1.5, 1], y_range=[-2.5, 0, 1], x_length=2.8, y_length=2.1, tips=False, axis_config={"color": GREY_B}).move_to([1.8, 2.0, 0])
        dome = ax_r.plot(lambda x: -(x ** 2), x_range=[-1.3, 1.3], color=ROSE, stroke_width=4.0)
        lbl_r = Text("f″ < 0  (úp xuống)", font=FONT, font_size=22, color=ROSE).next_to(ax_r, DOWN, buff=0.28)
        b2 = VGroup(ax_l, bowl, lbl_l, ax_r, dome, lbl_r)
        p2 = self.make_pill("Dương = cười, Âm = buồn!", "Hình ảnh trực quan giúp không bao giờ nhầm dấu.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_slope_meaning
        self.start_seg("s03_slope_meaning")
        hdr3 = self.make_header("Bản chất của dấu f″", "Độ dốc f′ đang tăng hay giảm?")
        b3 = left_block([
            ("• f″(x) > 0  ⇔  f′(x) đang TĂNG", 26, EMERALD),
            ("  ⇒ tiếp tuyến nằm DƯỚI đồ thị", 24, WHITE),
            ("• f″(x) < 0  ⇔  f′(x) đang GIẢM", 26, ROSE),
            ("  ⇒ tiếp tuyến nằm TRÊN đồ thị", 24, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Đạo hàm cấp 2 = độ cong", "Là tốc độ xoay của tiếp tuyến khi đi sang phải.", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_chord_jensen
        self.start_seg("s04_chord_jensen")
        hdr4 = self.make_header("Dây cung & Bất đẳng thức Jensen", "Góc nhìn không cần đạo hàm")
        b4 = left_block([
            ("Hàm lồi trên khoảng I:", 25, CYAN),
            ("f(tx₁ + (1−t)x₂)  ≤  t·f(x₁) + (1−t)·f(x₂)", 23, AMBER),
            ("với mọi t ∈ [0, 1]", 24, GREY_B),
            ("⇒ Mọi dây cung nằm TRÊN đồ thị! ✓", 25, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Nền tảng tối ưu lồi!", "Cực tiểu địa phương của hàm lồi luôn là cực tiểu toàn cục.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_inflection_def
        self.start_seg("s05_inflection_def")
        hdr5 = self.make_header("Điểm uốn là gì?", "Ranh giới chuyển đổi độ cong")
        b5 = left_block([
            ("• Bên trái và bên phải x₀ có dấu f″ TRÁI NHAU", 25, CYAN),
            ("• (+ → −)  hoặc  (− → +)", 28, AMBER),
            ("• Tại điểm uốn, tiếp tuyến XUYÊN QUA đồ thị!", 25, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p5 = self.make_pill("Đổi cong ≠ Đổi chiều!", "Điểm uốn không cần là cực trị hay f′ = 0.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_x3_ex
        self.start_seg("s06_x3_ex")
        hdr6 = self.make_header("Ví dụ chuẩn: f(x) = x³", "Đổi dấu rõ ràng tại x = 0")
        ax6 = Axes(x_range=[-1.6, 1.6, 1], y_range=[-3.5, 3.5, 1], x_length=5.6, y_length=3.1, tips=False, axis_config={"color": GREY_B}).move_to([0, 1.9, 0])
        c6_l = ax6.plot(lambda x: x ** 3, x_range=[-1.45, 0], color=ROSE, stroke_width=4.0)
        c6_r = ax6.plot(lambda x: x ** 3, x_range=[0, 1.45], color=EMERALD, stroke_width=4.0)
        d6 = Dot(ax6.c2p(0, 0), color=AMBER, radius=0.11)
        cap6 = Text("f″(x) = 6x :  x < 0 (âm)  →  x > 0 (dương)  ✓", font=FONT, font_size=22, color=AMBER)
        fitw(cap6, 6.9)
        cap6.move_to([0, -0.35, 0])
        b6 = VGroup(ax6, c6_l, c6_r, d6, cap6)
        p6 = self.make_pill("(0, 0) là điểm uốn thật!", "Độ cong chuyển từ vòm úp sang bát ngửa.", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_x4_trap
        self.start_seg("s07_x4_trap")
        hdr7 = self.make_header("Bẫy kinh điển: f(x) = x⁴", "f″(0) = 0 nhưng KHÔNG là điểm uốn!")
        b7 = left_block([
            ("f(x) = x⁴   ⇒   f′(x) = 4x³", 27, CYAN),
            ("f″(x) = 12x²", 30, AMBER),
            ("• f″(0) = 0", 26, WHITE),
            ("• Nhưng f″(x) > 0 ở CẢ HAI BÊN x = 0!  ✗", 25, ROSE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Không đổi dấu ⇒ LOẠI!", "Đồ thị chỉ hơi phẳng ở đáy bát cực tiểu (0, 0).", ROSE)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_cusp_inflection
        self.start_seg("s08_cusp_inflection")
        hdr8 = self.make_header("Ứng viên không khả vi", "f(x) = ∛x tại x = 0")
        b8 = left_block([
            ("• Tại x = 0: f′ và f″ KHÔNG tồn tại", 26, AMBER),
            ("• Với x < 0: f″(x) > 0  (bát ngửa)", 26, EMERALD),
            ("• Với x > 0: f″(x) < 0  (vòm úp)", 26, ROSE),
            ("⇒ Vẫn CÓ điểm uốn tại (0, 0)!  ✓", 27, CYAN),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Đừng bỏ sót điểm gãy/đứng!", "Xét cả nơi f″ = 0 lẫn nơi f″ không tồn tại.", CYAN)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_checklist
        self.start_seg("s09_checklist")
        hdr9 = self.make_header("3 bước xét điểm uốn", "Không bao giờ mất điểm trình bày")
        b9 = left_block([
            ("1. Tìm đủ f″ = 0 và nơi f″ không tồn tại", 26, CYAN),
            ("2. Lập bảng xét dấu f″ trên từng khoảng", 26, AMBER),
            ("3. Chỉ kết luận điểm uốn nơi f″ ĐỔI DẤU!", 26, EMERALD),
        ], max_w=6.8, buff=0.50).move_to(card)
        p9 = self.make_pill("Giống hệt tìm cực trị!", "Cực trị xét dấu f′  •  Điểm uốn xét dấu f″.", AMBER)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Lồi, lõm & Điểm uốn", "Nhìn dấu f″ • Kiểm tra đổi dấu")
        b10 = left_block([
            ("• f″ > 0: bát ngửa (lồi)  •  f″ < 0: vòm úp", 25, CYAN),
            ("• f″ = 0 chỉ là ứng viên, CHƯA phải điểm uốn", 25, ROSE),
            ("• Chốt điểm uốn khi f″ thực sự ĐỔI DẤU!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
