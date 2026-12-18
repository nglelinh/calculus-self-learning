"""Reel calc-0301-critical-points-tests:
Tính đơn điệu và cực trị — điểm tới hạn, đạo hàm cấp 1 và đạo hàm cấp 2.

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
from vo_scripts_calc_0301_critical_points_tests import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0301_crit")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class CriticalPointsTests(Scene):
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
        hero = Text("Điểm tới hạn\n& Cực trị", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Phân biệt ứng viên với cực trị thật sự!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("x³: f′(0) = 0 nhưng KHÔNG phải cực trị!", font=FONT, font_size=26, color=ROSE)
        fitw(h1, 7.1)
        h2 = Text("|x|: f′(0) không tồn tại nhưng LÀ cực tiểu!", font=FONT, font_size=26, color=EMERALD)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.24).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_critical_def
        self.start_seg("s02_critical_def")
        hdr = self.make_header("2 loại điểm tới hạn", "Danh sách mọi ứng viên cực trị")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("• Loại 1:  f′(x₀) = 0", 29, CYAN),
            ("  → Tiếp tuyến nằm ngang", 24, GREY_B),
            ("• Loại 2:  f′(x₀) không tồn tại", 29, AMBER),
            ("  → Điểm nhọn, gãy, tiếp tuyến đứng", 24, GREY_B),
        ], max_w=6.8, buff=0.34).move_to(card)
        pill = self.make_pill("Chỉ là danh sách ứng viên!", "Phải kiểm tra thêm dấu f′ để chốt cực trị.", AMBER)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_not_extrema
        self.start_seg("s03_not_extrema")
        hdr2 = self.make_header("Phản ví dụ: f(x) = x³", "f′(0) = 0 nhưng không có cực trị")
        ax = Axes(
            x_range=[-2.0, 2.0, 1], y_range=[-2.5, 2.5, 1],
            x_length=5.6, y_length=3.9,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 2.0},
        ).move_to(card.get_center() + UP * 0.25)
        c3 = ax.plot(lambda x: 0.32 * x ** 3, x_range=[-1.9, 1.9], color=CYAN, stroke_width=4.0)
        d0 = Dot(ax.c2p(0, 0), color=ROSE, radius=0.11)
        lbl = Text("f′(x) = 3x² ≥ 0 hai bên — hàm vẫn TĂNG đều!", font=FONT, font_size=22, color=ROSE)
        fitw(lbl, 6.8)
        lbl.next_to(ax, DOWN, buff=0.22)
        g2 = VGroup(ax, c3, d0, lbl)
        p2 = self.make_pill("Không đổi dấu ⇒ loại!", "Đây là điểm uốn nằm ngang, không phải đỉnh/đáy.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, g2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_first_deriv
        self.start_seg("s04_first_deriv")
        hdr3 = self.make_header("Tiêu chuẩn đạo hàm cấp 1", "Vũ khí an toàn 100% cho mọi hàm")
        b3 = left_block([
            ("• f′ đổi từ  +  sang  −   ⇒   CỰC ĐẠI", 27, EMERALD),
            ("• f′ đổi từ  −  sang  +   ⇒   CỰC TIỂU", 27, CYAN),
            ("• f′ không đổi dấu        ⇒   KHÔNG PHẢI", 26, ROSE),
        ], max_w=6.8, buff=0.48).move_to(card)
        p3 = self.make_pill("Luôn hoạt động!", "Dùng được cả khi f′ không tồn tại tại điểm đó.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(g2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_cusp_ex
        self.start_seg("s05_cusp_ex")
        hdr4 = self.make_header("Ví dụ điểm nhọn: |x|", "Không khả vi nhưng vẫn có cực tiểu")
        ax2 = Axes(
            x_range=[-2.2, 2.2, 1], y_range=[-0.4, 2.6, 1],
            x_length=5.6, y_length=3.9,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 2.0},
        ).move_to(card.get_center() + UP * 0.25)
        cv = ax2.plot(lambda x: abs(x), x_range=[-2.1, 2.1], color=AMBER, stroke_width=4.0)
        dv = Dot(ax2.c2p(0, 0), color=EMERALD, radius=0.11)
        lv = Text("Trái: f′ = −1   |   Phải: f′ = +1", font=FONT, font_size=24, color=EMERALD)
        fitw(lv, 6.8)
        lv.next_to(ax2, DOWN, buff=0.22)
        g4 = VGroup(ax2, cv, dv, lv)
        p4 = self.make_pill("Đổi dấu − → + ⇒ CỰC TIỂU!", "Đừng bao giờ bỏ quên điểm không tồn tại f′!", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, g4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_second_deriv
        self.start_seg("s06_second_deriv")
        hdr5 = self.make_header("Tiêu chuẩn đạo hàm cấp 2", "Mẹo siêu nhanh tại điểm dừng f′ = 0")
        b5 = VGroup(
            Text("Tại x₀ có f′(x₀) = 0:", font=FONT, font_size=28, color=WHITE),
            Text("f″(x₀) > 0   ⇒   Đáy bát (CỰC TIỂU)", font=FONT, font_size=28, color=CYAN),
            Text("f″(x₀) < 0   ⇒   Đỉnh vòm (CỰC ĐẠI)", font=FONT, font_size=28, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b5:
            fitw(m, 6.9)
        p5 = self.make_pill("Kiểm tra độ cong!", "Mặt cười (+) là cực tiểu • Mặt buồn (−) là cực đại.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(g4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_d2_zero
        self.start_seg("s07_d2_zero")
        hdr6 = self.make_header("BẪY lớn: f″(x₀) = 0", "Tiêu chuẩn cấp 2 hoàn toàn bất lực!")
        b6 = left_block([
            ("• f(x) =  x⁴   ⇒  f″(0) = 0  (CỰC TIỂU)", 26, CYAN),
            ("• f(x) = −x⁴   ⇒  f″(0) = 0  (CỰC ĐẠI)", 26, EMERALD),
            ("• f(x) =  x³   ⇒  f″(0) = 0  (KHÔNG CÓ)", 26, ROSE),
        ], max_w=6.8, buff=0.46).move_to(card)
        p6 = self.make_pill("Quay về xét dấu f′!", "Đừng bao giờ kết luận khi thấy f″(x₀) = 0.", ROSE)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_monotone_gap
        self.start_seg("s08_monotone_gap")
        hdr7 = self.make_header("Bẫy khoảng đơn điệu", "Không nối 2 khoảng qua tiệm cận đứng")
        b7 = VGroup(
            Text("Hàm f(x) = 1 / x  (f′ = −1/x² < 0)", font=FONT, font_size=29, color=WHITE),
            Text("ĐÚNG: giảm trên (−∞, 0) và (0, +∞)  ✓", font=FONT, font_size=25, color=EMERALD),
            Text("SAI: giảm trên (−∞, 0) ∪ (0, +∞)  ✗", font=FONT, font_size=25, color=ROSE),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b7:
            fitw(m, 6.9)
        p7 = self.make_pill("Vì f(−1) = −1 < f(1) = +1!", "Hai nhánh bị đứt không tạo thành một hàm giảm.", AMBER)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_checklist
        self.start_seg("s09_checklist")
        hdr8 = self.make_header("Quy trình 3 bước chuẩn", "Không bao giờ sót điểm cực trị")
        b8 = left_block([
            ("1. Tìm đủ f′ = 0 và f′ không tồn tại", 26, CYAN),
            ("2. Lập bảng xét dấu f′ hai bên từng điểm", 26, EMERALD),
            ("3. Ghi khoảng đơn điệu rời nhau (tránh dấu ∪)", 25, AMBER),
        ], max_w=6.8, buff=0.46).move_to(card)
        p8 = self.make_pill("Gọn gàng & chặt chẽ", "Áp dụng cho mọi bài khảo sát hàm số.", CYAN)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Tổng kết Cực trị", "Xét dấu f′ luôn là chuẩn vàng")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.5, 0])
        sum_txt = left_block([
            ("• Đủ ứng viên: f′ = 0 và f′ không tồn tại", 25, CYAN),
            ("• Chốt chắc chắn: bảng xét dấu f′", 25, EMERALD),
            ("• f″ nhanh nhưng f″ = 0 → quay về f′!", 25, ROSE),
        ], max_w=6.9, buff=0.42).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
