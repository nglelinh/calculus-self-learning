"""Reel calc-1304-triple-integral-setup:
Lập cận tích phân ba — quy trình 2 bước (bắn tia sàn/trần + chiếu bóng 2D) với khối tứ diện.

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
from vo_scripts_calc_1304_triple_integral_setup import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1304_trp")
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


class TripleIntegralSetup(Scene):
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
        hero = Text("Lập cận\nTích phân ba", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Chỉ 2 bước: Bắn tia + Chiếu bóng xuống mặt phẳng!", font=FONT, font_size=24, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("∭_E f dV  =  ∬_D ( ∫_{sàn}^{trần} f dz ) dA", font=FONT, font_size=26, color=EMERALD)
        h2 = Text("Đưa khối 3D phức tạp về tích phân kép quen thuộc!", font=FONT, font_size=24, color=WHITE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_two_steps
        self.start_seg("s02_two_steps")
        hdr2 = self.make_header("Tách 2 tầng: Trong & Ngoài", "Biến 3D thành 1D + 2D")
        b2 = left_block([
            ("Tầng trong (1D theo z):", 26, CYAN),
            ("   z chạy từ mặt sàn u₁(x, y) → mặt trần u₂(x, y)", 23, WHITE),
            ("Tầng ngoài (2D trên bóng D):", 26, AMBER),
            ("   ∬_D [ ... ] dA   (tích phân kép quen thuộc!)", 24, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p2 = self.make_pill("Không bao giờ bị rối 6 cận!", "Xử lý xong z rồi quên hẳn trục z để làm bài 2D.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_tetrahedron_setup
        self.start_seg("s03_tetrahedron_setup")
        hdr3 = self.make_header("Ví dụ chuẩn: Khối tứ diện E", "Góc phần tám thứ nhất")
        b3 = left_block([
            ("Giới hạn bởi 4 mặt phẳng:", 25, GREY_B),
            ("• x = 0,   y = 0,   z = 0", 27, CYAN),
            ("• Mặt nghiêng:  x + y + z = 1", 28, AMBER),
            ("Các đỉnh: (0,0,0), (1,0,0), (0,1,0), (0,0,1)", 23, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Khối 3D kinh điển nhất đề thi!", "Nắm vững tứ diện là lập cận được hàng loạt khối khác.", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_step1_ray
        self.start_seg("s04_step1_ray")
        hdr4 = self.make_header("Bước 1: Bắn tia theo trục z", "Tìm điểm vào (sàn) và điểm ra (trần)")
        b4 = left_block([
            ("Từ mặt x + y + z = 1, rút z theo (x, y):", 24, GREY_B),
            ("• Mặt sàn (điểm vào):   z = 0", 27, CYAN),
            ("• Mặt trần (điểm ra):   z = 1 − x − y", 27, EMERALD),
            ("⇒  0  ≤  z  ≤  1 − x − y", 30, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Xong ngay cận trong cùng!", "Chứa cả 2 biến x và y — hoàn toàn hợp lệ.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_step2_shadow (2D projection triangle graphic!)
        self.start_seg("s05_step2_shadow")
        hdr5 = self.make_header("Bước 2: Chiếu bóng xuống Oxy", "Cho z = 0 để lấy biên hình chiếu D")
        ax5 = Axes(x_range=[-0.2, 1.4, 0.5], y_range=[-0.2, 1.4, 0.5], x_length=4.2, y_length=3.0, tips=False, axis_config={"color": GREY_B}).move_to([0, 1.95, 0])
        tri5 = Polygon(ax5.c2p(0, 0), ax5.c2p(1, 0), ax5.c2p(0, 1), color=CYAN, fill_color=CYAN, fill_opacity=0.25, stroke_width=3.5)
        cap5 = Text("D:  0 ≤ x ≤ 1   và   0 ≤ y ≤ 1 − x", font=FONT, font_size=24, color=EMERALD).move_to([0, -0.35, 0])
        b5 = VGroup(ax5, tri5, cap5)
        p5 = self.make_pill("Tam giác phẳng quen thuộc!", "Chiếu khối xuống Oxy bằng cách ép sàn = trần (z = 0).", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_write_limits
        self.start_seg("s06_write_limits")
        hdr6 = self.make_header("Ráp đủ 6 cận hoàn chỉnh", "Đọc từ ngoài vào trong")
        b6 = left_block([
            ("• Ngoài cùng (x):  0 → 1", 26, CYAN),
            ("• Ở giữa (y):      0 → 1 − x", 26, AMBER),
            ("• Trong cùng (z):  0 → 1 − x − y", 26, EMERALD),
            ("∫₀¹ ∫₀^{1−x} ∫₀^{1−x−y} f(x, y, z) dz dy dx", 24, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Mạch lạc tuyệt đối!", "Thứ tự vi phân dz dy dx khớp ngược từ trong ra ngoài.", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_volume_check
        self.start_seg("s07_volume_check")
        hdr7 = self.make_header("Kiểm chứng thể tích (f = 1)", "Khớp đúng công thức hình học 1/6!")
        b7 = left_block([
            ("• Tích phân theo z:  (1 − x − y)", 25, CYAN),
            ("• Theo y từ 0 → 1−x:  ½ (1 − x)²", 25, AMBER),
            ("• Theo x từ 0 → 1:    [ −(1 − x)³ / 6 ]₀¹ = 1/6", 25, EMERALD),
            ("Hình học: V = ⅓ · (½·1·1) · 1 = 1/6 ✓", 24, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Khớp đúng thể tích!", "Tự thử f = 1 là mẹo kiểm tra cận siêu nhanh.", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_golden_rule
        self.start_seg("s08_golden_rule")
        hdr8 = self.make_header("Luật kiểm tra cận 3 giây", "Phát hiện lỗi sai biến ngay lập tức")
        b8 = left_block([
            ("• Cận NGOÀI CÙNG:  chỉ được là HẰNG SỐ!", 26, ROSE),
            ("• Cận Ở GIỮA:      chỉ chứa biến ngoài cùng", 26, AMBER),
            ("• Cận TRONG CÙNG:  chứa tối đa 2 biến còn lại", 26, EMERALD),
            ("Cận ngoài còn biến x, y, z ⇒ SAI CHẮC CHẮN! ✗", 23, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Cực kỳ hữu ích khi đi thi!", "Giúp phát hiện ngay nếu bạn viết nhầm thứ tự tích phân.", ROSE)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_choose_axis
        self.start_seg("s09_choose_axis")
        hdr9 = self.make_header("Chọn trục bắn tia khôn ngoan", "Không nhất thiết lúc nào cũng dz trước!")
        b9 = left_block([
            ("Ví dụ khối kẹp giữa  y = x² + z²  và  y = 4:", 24, CYAN),
            ("• Bắn tia theo y trước:  x² + z² ≤ y ≤ 4", 25, EMERALD),
            ("• Chiếu xuống mặt Oxz:  hình tròn x² + z² ≤ 4!", 24, AMBER),
            ("⇒ Chỉ 1 miền duy nhất, không phải cắt nhỏ!", 24, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Nhìn biến nào đã rút sẵn!", "Biến đứng một mình (y = ...) thường là trục bắn tia tốt nhất.", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Tích phân ba", "2 bước gọn • Đúng mọi khối 3D")
        b10 = left_block([
            ("1. Bắn tia dọc trục thuận tiện: tìm sàn → trần", 25, CYAN),
            ("2. Chiếu bóng xuống mặt phẳng → tích phân kép", 25, EMERALD),
            ("3. Soi luật cận: Hằng số → 1 biến → 2 biến!", 25, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
