"""Reel calc-0106-ivt-bisection:
Định lý giá trị trung gian (IVT), thuật toán chia đôi và phản ví dụ mất tính liên tục.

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
from vo_scripts_calc_0106_ivt_bisection import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0106_ivt")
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


class IVTBisection(Scene):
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

    def end_seg(self, pad: float = 8.45):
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
        hero = Text("Giá trị trung gian\n& Chia đôi", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đổi dấu chưa chắc có nghiệm nếu thiếu liên tục!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f(a) < 0  và  f(b) > 0", font=FONT, font_size=30, color=CYAN)
        h2 = Text("Chỉ cần liền mạch ⇒ chắc chắn cắt y = 0!", font=FONT, font_size=25, color=EMERALD)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_ivt_statement
        self.start_seg("s02_ivt_statement")
        hdr2 = self.make_header("Định lý giá trị trung gian", "Ba điều kiện bắt buộc của IVT")
        b2 = left_block([
            ("1. Hàm f xác định trên đoạn đóng [a, b]", 26, CYAN),
            ("2. Hàm f LIÊN TỤC trên cả đoạn [a, b]", 26, AMBER),
            ("3. Hai đầu trái dấu: f(a) · f(b) < 0", 26, WHITE),
            ("⇒ ∃ c ∈ (a, b) sao cho f(c) = 0", 28, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(card)
        p2 = self.make_pill("Không bỏ sót điều kiện!", "Chỉ cần đứt gãy 1 điểm, kết luận có thể sụp đổ ngay.", ROSE)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_geom_intuition (live graph!)
        self.start_seg("s03_geom_intuition")
        hdr3 = self.make_header("Trực giác hình học", "Không thể nhảy qua trục hoành")
        ax3 = Axes(
            x_range=[-0.3, 3.3, 1], y_range=[-2.2, 2.2, 1],
            x_length=6.0, y_length=3.3,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 1.8},
        ).move_to([0, 1.85, 0])
        curve3 = ax3.plot(lambda x: 0.7 * (x - 1.55) ** 3 + 0.55 * (x - 1.55), x_range=[0.2, 2.9], color=CYAN, stroke_width=4.0)
        d_a = Dot(ax3.c2p(0.2, 0.7 * (0.2 - 1.55) ** 3 + 0.55 * (0.2 - 1.55)), color=ROSE, radius=0.09)
        d_b = Dot(ax3.c2p(2.9, 0.7 * (2.9 - 1.55) ** 3 + 0.55 * (2.9 - 1.55)), color=EMERALD, radius=0.09)
        d_c = Dot(ax3.c2p(1.55, 0.0), color=AMBER, radius=0.11)
        cap3 = Text("f(a) < 0  →  cắt y = 0 tại c  →  f(b) > 0", font=FONT, font_size=23, color=AMBER)
        fitw(cap3, 6.9)
        cap3.move_to([0, -0.35, 0])
        b3 = VGroup(ax3, curve3, d_a, d_b, d_c, cap3)
        p3 = self.make_pill("Cây cầu liền mạch", "Đi từ bờ âm sang bờ dương phải bước qua mực 0.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_jump_counter
        self.start_seg("s04_jump_counter")
        hdr4 = self.make_header("Phản ví dụ kinh điển", "f(x) = 1/x trên đoạn [−1, 1]")
        ax4 = Axes(
            x_range=[-1.4, 1.4, 0.5], y_range=[-3.5, 3.5, 1],
            x_length=5.8, y_length=3.3,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 1.8},
        ).move_to([0, 1.85, 0])
        c4_l = ax4.plot(lambda x: 1.0 / x, x_range=[-1.2, -0.32], color=ROSE, stroke_width=4.0)
        c4_r = ax4.plot(lambda x: 1.0 / x, x_range=[0.32, 1.2], color=ROSE, stroke_width=4.0)
        asym = DashedLine(ax4.c2p(0, -3.3), ax4.c2p(0, 3.3), color=AMBER, stroke_width=2.0)
        cap4 = Text("f(−1) = −1, f(1) = +1 nhưng VÔ NGHIỆM!", font=FONT, font_size=24, color=ROSE)
        fitw(cap4, 6.9)
        cap4.move_to([0, -0.35, 0])
        b4 = VGroup(ax4, c4_l, c4_r, asym, cap4)
        p4 = self.make_pill("Lỗ hổng tại x = 0!", "Nhảy vọt qua tiệm cận đứng nên không cắt trục hoành.", ROSE)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_bisection_idea
        self.start_seg("s05_bisection_idea")
        hdr5 = self.make_header("Thuật toán chia đôi", "Thu hẹp đoạn chứa nghiệm làm đôi")
        b5 = left_block([
            ("• Khởi đầu: f(a) · f(b) < 0", 26, CYAN),
            ("• Lấy trung điểm:  m = (a + b) / 2", 27, AMBER),
            ("• Nếu f(a) · f(m) < 0 ⇒ giữ [a, m]", 26, EMERALD),
            ("• Ngược lại ⇒ giữ [m, b]", 26, WHITE),
        ], max_w=6.8, buff=0.42).move_to(card)
        p5 = self.make_pill("Cứ lặp lại là trúng!", "Chậm hơn Newton nhưng không bao giờ phân kỳ.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_bisection_example
        self.start_seg("s06_bisection_example")
        hdr6 = self.make_header("Ví dụ: x³ + x − 1 = 0", "Bước 1 trên đoạn [0, 1]")
        b6 = left_block([
            ("f(0) = 0 + 0 − 1 = −1   (< 0)", 26, ROSE),
            ("f(1) = 1 + 1 − 1 = +1   (> 0)", 26, EMERALD),
            ("Trung điểm m₁ = 0.5:", 26, AMBER),
            ("f(0.5) = 0.125 + 0.5 − 1 = −0.375 (< 0)", 24, WHITE),
            ("⇒ Nghiệm nằm trong [0.5, 1]!", 27, CYAN),
        ], max_w=6.8, buff=0.36).move_to(card)
        p6 = self.make_pill("Loại ngay nửa trái [0, 0.5]", "Vì hai đầu mút [0.5, 1] vẫn trái dấu!", AMBER)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_step2
        self.start_seg("s07_step2")
        hdr7 = self.make_header("Ví dụ: x³ + x − 1 = 0", "Bước 2 trên đoạn [0.5, 1]")
        b7 = left_block([
            ("f(0.5) = −0.375   (< 0)", 26, ROSE),
            ("f(1.0) = +1.000   (> 0)", 26, EMERALD),
            ("Trung điểm m₂ = 0.75:", 26, AMBER),
            ("f(0.75) = 0.422 + 0.75 − 1 = +0.172 (> 0)", 24, WHITE),
            ("⇒ Nghiệm nằm trong [0.5, 0.75]!", 27, EMERALD),
        ], max_w=6.8, buff=0.36).move_to(card)
        p7 = self.make_pill("Độ dài còn đúng 1/4!", "Nghiệm thật ≈ 0.6823 đã nằm gọn ở giữa.", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_error_bound
        self.start_seg("s08_error_bound")
        hdr8 = self.make_header("Đánh giá sai số chia đôi", "Chặn chắc chắn sau n bước")
        b8 = left_block([
            ("Công thức sai số:", 26, CYAN),
            ("|c − mₙ|  ≤  (b − a) / 2ⁿ", 30, AMBER),
            ("• n = 5 bước:  giảm 32 lần", 25, WHITE),
            ("• n = 10 bước: giảm 1024 lần (~10⁻³)", 25, EMERALD),
            ("• n = 20 bước: giảm > 1 000 000 lần!", 25, CYAN),
        ], max_w=6.8, buff=0.36).move_to(card)
        p8 = self.make_pill("Độ chính xác dự đoán trước!", "Không cần đoán mò xem khi nào nên dừng lặp.", CYAN)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_checklist
        self.start_seg("s09_checklist")
        hdr9 = self.make_header("3 bước dùng IVT an toàn", "Không bao giờ mất điểm trình bày")
        b9 = left_block([
            ("1. Chọn rõ đoạn đóng [a, b]", 27, CYAN),
            ("2. Khẳng định f liên tục trên [a, b]", 27, AMBER),
            ("3. Tính và so dấu f(a) · f(b) < 0", 27, EMERALD),
        ], max_w=6.8, buff=0.52).move_to(card)
        p9 = self.make_pill("Mẹo thi cử!", "Chứng minh liên tục trước khi kết luận tồn tại nghiệm.", AMBER)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết IVT & Chia đôi", "Tồn tại chắc chắn • Tính gần đúng bền vững")
        b10 = left_block([
            ("• Liên tục trên [a, b] là điều kiện sống còn", 26, ROSE),
            ("• IVT bảo đảm nghiệm c ∈ (a, b) tồn tại", 26, CYAN),
            ("• Chia đôi co khoảng còn (b − a) / 2ⁿ", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=8.95)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
