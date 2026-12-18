"""Reel calc-0105-discontinuity-types:
Hàm liên tục và 3 loại gián đoạn (bỏ được, bước nhảy, vô cực) + bài toán tìm tham số k.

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
from vo_scripts_calc_0105_discontinuity_types import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0105_dsc")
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


class DiscontinuityTypes(Scene):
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
        hero = Text("Liên tục &\nCác loại gián đoạn", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Phân loại đúng 3 kiểu gián đoạn trong 5 giây!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("Lỗ hổng  •  Bước nhảy  •  Vô cực", font=FONT, font_size=28, color=CYAN)
        h2 = Text("Kiểu nào vá lại được? Kiểu nào bó tay?", font=FONT, font_size=25, color=EMERALD)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_three_conds
        self.start_seg("s02_three_conds")
        hdr2 = self.make_header("3 điều kiện liên tục tại a", "Thiếu 1 trong 3 là gián đoạn ngay")
        b2 = left_block([
            ("1. Giá trị f(a) xác định", 27, CYAN),
            ("2. Giới hạn lim (x→a) f(x) tồn tại hữu hạn", 26, AMBER),
            ("3. Hai giá trị khớp nhau: lim f(x) = f(a)", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p2 = self.make_pill("Viết gọn thành 1 dòng!", "lim (x→a⁻) f(x)  =  lim (x→a⁺) f(x)  =  f(a).", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_removable
        self.start_seg("s03_removable")
        hdr3 = self.make_header("Loại 1: Gián đoạn bỏ được", "Lỗ hổng (Removable) — VÁ ĐƯỢC!")
        ax3 = Axes(x_range=[-2, 2, 1], y_range=[-0.5, 2.2, 1], x_length=5.6, y_length=2.8, tips=False, axis_config={"color": GREY_B}).move_to([0, 2.0, 0])
        c3_l = ax3.plot(lambda x: 0.35 * x ** 2 + 1.0, x_range=[-1.7, -0.08], color=CYAN, stroke_width=4.0)
        c3_r = ax3.plot(lambda x: 0.35 * x ** 2 + 1.0, x_range=[0.08, 1.7], color=CYAN, stroke_width=4.0)
        hole = Circle(radius=0.11, color=AMBER, stroke_width=3.2, fill_color=CARD_BG, fill_opacity=1.0).move_to(ax3.c2p(0, 1.0))
        cap3 = Text("lim⁻ = lim⁺ = L hữu hạn, nhưng thiếu/sai f(a)!", font=FONT, font_size=22, color=AMBER)
        fitw(cap3, 6.9)
        cap3.move_to([0, -0.35, 0])
        b3 = VGroup(ax3, c3_l, c3_r, hole, cap3)
        p3 = self.make_pill("Ví dụ: (x² − 1)/(x − 1) hay sin(x)/x", "Chỉ bị khoét mất đúng 1 điểm duy nhất trên đồ thị.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_patch_hole
        self.start_seg("s04_patch_hole")
        hdr4 = self.make_header("Cách vá lỗ hổng trong 1 giây", "Định nghĩa lại f(a) = L")
        b4 = left_block([
            ("Xét hàm f(x) = sin(x) / x  (không xác định tại 0)", 24, WHITE),
            ("Ta có:  lim (x→0) sin(x)/x = 1", 27, CYAN),
            ("Định nghĩa bổ sung:  f(0) := 1", 28, EMERALD),
            ("⇒ Hàm trở nên LIÊN TỤC trên toàn ℝ! ✓", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Đó là lý do gọi là 'bỏ được'!", "Chỉ cần lấp đúng 1 điểm bằng giá trị giới hạn L.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_jump
        self.start_seg("s05_jump")
        hdr5 = self.make_header("Loại 2: Gián đoạn bước nhảy", "Trái ≠ Phải (Jump) — KHÔNG vá được!")
        ax5 = Axes(x_range=[-2, 2, 1], y_range=[-1.6, 1.6, 1], x_length=5.6, y_length=2.8, tips=False, axis_config={"color": GREY_B}).move_to([0, 2.0, 0])
        l5 = Line(ax5.c2p(-1.8, -1), ax5.c2p(-0.04, -1), color=ROSE, stroke_width=4.0)
        r5 = Line(ax5.c2p(0.04, 1), ax5.c2p(1.8, 1), color=EMERALD, stroke_width=4.0)
        d5_l = Circle(radius=0.09, color=ROSE, stroke_width=3.0, fill_color=CARD_BG, fill_opacity=1.0).move_to(ax5.c2p(0, -1))
        d5_r = Dot(ax5.c2p(0, 1), color=EMERALD, radius=0.09)
        cap5 = Text("lim⁻ = −1  ≠  lim⁺ = +1  (ví dụ: sgn(x), ⌊x⌋)", font=FONT, font_size=22, color=AMBER)
        fitw(cap5, 6.9)
        cap5.move_to([0, -0.35, 0])
        b5 = VGroup(ax5, l5, r5, d5_l, d5_r, cap5)
        p5 = self.make_pill("Hai nhánh lệch bậc thang!", "Dù sửa f(a) thế nào cũng không nối liền được.", ROSE)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_infinite
        self.start_seg("s06_infinite")
        hdr6 = self.make_header("Loại 3: Gián đoạn vô cực", "Tiệm cận đứng — phóng thẳng ra ±∞")
        b6 = left_block([
            ("• Ít nhất 1 giới hạn một phía bằng +∞ hoặc −∞", 24, ROSE),
            ("• Ví dụ 1: f(x) = 1 / x  tại x = 0", 26, CYAN),
            ("   lim⁻ = −∞   •   lim⁺ = +∞", 25, WHITE),
            ("• Ví dụ 2: f(x) = 1 / x²  tại x = 0  (cả 2 → +∞)", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Ngoài ra còn gián đoạn dao động!", "Như sin(1/x) tại 0: dao động liên tục giữa −1 và 1.", ROSE)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_piecewise_ex
        self.start_seg("s07_piecewise_ex")
        hdr7 = self.make_header("Bài toán kinh điển: Hàm chia nhánh", "Tìm tham số k để liên tục tại x = 2")
        b7 = left_block([
            ("Cho hàm số:", 25, GREY_B),
            ("• f(x) = x² + k     khi  x < 2", 28, CYAN),
            ("• f(x) = 3x − 1     khi  x ≥ 2", 28, AMBER),
            ("Tìm k để f liên tục tại ranh giới x = 2?", 25, WHITE),
        ], max_w=6.8, buff=0.42).move_to(card)
        p7 = self.make_pill("Chiến thuật cực gọn!", "Ép nhánh trái và nhánh phải khớp nhau đúng tại x = 2.", CYAN)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_piecewise_solve
        self.start_seg("s08_piecewise_solve")
        hdr8 = self.make_header("Giải nhanh trong 3 dòng", "Ép lim⁻ = lim⁺ = f(2)")
        b8 = left_block([
            ("• lim (x→2⁻) f(x) = 2² + k = 4 + k", 26, CYAN),
            ("• lim (x→2⁺) f(x) = f(2) = 3(2) − 1 = 5", 26, AMBER),
            ("Để liên tục:  4 + k = 5", 27, WHITE),
            ("⇒ k = 1   ✓", 32, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Nhớ kiểm tra dấu '='!", "Nhánh có dấu ≥ cho luôn cả giá trị f(2).", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_elementary_rule
        self.start_seg("s09_elementary_rule")
        hdr9 = self.make_header("Mẹo tiết kiệm thời gian", "Tính liên tục của hàm sơ cấp")
        b9 = left_block([
            ("• Đa thức, sin, cos, eˣ: liên tục trên toàn ℝ", 25, EMERALD),
            ("• Phân thức, căn, ln, tan: liên tục trên miền XĐ", 25, CYAN),
            ("⇒ Chỉ cần kiểm tra tại:", 25, AMBER),
            ("  (1) Điểm mẫu = 0   •   (2) Điểm chia nhánh!", 25, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Đừng chứng minh lại từng điểm!", "Chỉ tập trung soi các điểm nghi ngờ gián đoạn.", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Tính liên tục", "Nhận diện chuẩn • Xử lý gọn")
        b10 = left_block([
            ("• Liên tục ⇔ lim⁻ = lim⁺ = f(a) hữu hạn", 26, CYAN),
            ("• Bỏ được (lỗ hổng) vá được • Nhảy/Vô cực: không", 24, AMBER),
            ("• Hàm chia nhánh: ép giới hạn 2 phía bằng f(a)!", 25, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
