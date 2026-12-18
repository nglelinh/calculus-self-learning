"""Reel calc-1204-least-squares-normal:
Bình phương tối thiểu & hồi quy tuyến tính — đạo hàm riêng ∇L = 0, tâm khối (x̄, ȳ) và phương trình chuẩn AᵀAθ = Aᵀy.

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
from vo_scripts_calc_1204_least_squares_normal import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1204_lsq")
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


class LeastSquaresNormal(Scene):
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
        hero = Text("Bình phương\ntối thiểu", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đường hồi quy khớp dữ liệu bằng ∇L = 0!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("min L(a, b) = Σ ( yᵢ − a xᵢ − b )²", font=FONT, font_size=28, color=EMERALD)
        h2 = Text("Cầu nối từ Giải tích nhiều biến sang Học máy!", font=FONT, font_size=24, color=WHITE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_residual_loss (live scatter + regression line + vertical residuals!)
        self.start_seg("s02_residual_loss")
        hdr2 = self.make_header("Tổng bình phương phần dư", "Đo khoảng cách DỌC tới đường thẳng")
        ax2 = Axes(x_range=[0, 4, 1], y_range=[0, 6, 1], x_length=5.6, y_length=3.1, tips=False, axis_config={"color": GREY_B}).move_to([0, 1.9, 0])
        line2 = ax2.plot(lambda x: 1.5 * x + 1.0 / 3.0, x_range=[0.3, 3.6], color=CYAN, stroke_width=3.6)
        pts_data = [(1, 2), (2, 3), (3, 5)]
        dots2 = VGroup(*[Dot(ax2.c2p(x, y), color=AMBER, radius=0.09) for x, y in pts_data])
        res_lines = VGroup(*[
            Line(ax2.c2p(x, y), ax2.c2p(x, 1.5 * x + 1.0 / 3.0), color=ROSE, stroke_width=3.0)
            for x, y in pts_data
        ])
        cap2 = Text("rᵢ = yᵢ − (a xᵢ + b)   ⇒   L(a, b) = Σ rᵢ²", font=FONT, font_size=23, color=EMERALD)
        fitw(cap2, 6.9)
        cap2.move_to([0, -0.35, 0])
        b2 = VGroup(ax2, line2, res_lines, dots2, cap2)
        p2 = self.make_pill("Tối thiểu hóa sai số dọc!", "Tìm cặp (a, b) làm tổng diện tích các hình vuông rᵢ² nhỏ nhất.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_why_square
        self.start_seg("s03_why_square")
        hdr3 = self.make_header("Tại sao bình phương rᵢ²?", "Không dùng |rᵢ| vì 2 lý do vàng")
        b3 = left_block([
            ("1. Trơn mượt & khả vi khắp nơi:", 26, CYAN),
            ("   Lấy đạo hàm ∂L/∂a, ∂L/∂b ra hệ tuyến tính!", 24, WHITE),
            ("2. Phạt nặng điểm lệch xa:", 26, AMBER),
            ("   Sai số gấp 2 ⇒ bị phạt gấp 4 lần!", 24, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Giải tích biến thành Đại số!", "Nhờ rᵢ² bậc 2 nên đạo hàm chỉ còn bậc nhất.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_grad_zero
        self.start_seg("s04_grad_zero")
        hdr4 = self.make_header("Đặt gradient ∇L(a, b) = (0, 0)", "Đạo hàm riêng theo từng tham số")
        b4 = left_block([
            ("• ∂L/∂b = −2 Σ (yᵢ − a xᵢ − b) = 0", 25, CYAN),
            ("• ∂L/∂a = −2 Σ xᵢ (yᵢ − a xᵢ − b) = 0", 25, AMBER),
            ("⇒ Hệ 2 phương trình tuyến tính ẩn (a, b)!", 25, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p4 = self.make_pill("Ẩn là (a, b), không phải (x, y)!", "Dữ liệu (xᵢ, yᵢ) lúc này là các hằng số đã biết.", CYAN)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_centroid_pass
        self.start_seg("s05_centroid_pass")
        hdr5 = self.make_header("Tính chất tâm khối (x̄, ȳ)", "Rút ngay từ phương trình ∂L/∂b = 0")
        b5 = left_block([
            ("Σ yᵢ  =  a Σ xᵢ  +  n · b", 27, WHITE),
            ("Chia hai vế cho số điểm n:", 24, GREY_B),
            ("ȳ  =  a · x̄  +  b", 34, EMERALD),
            ("⇒ Đường hồi quy LUÔN đi qua (x̄, ȳ)! ✓", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Bẫy kiểm tra nhanh!", "Tính ra (a, b) mà không thỏa ȳ = ax̄ + b là sai ngay.", AMBER)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_slope_formula
        self.start_seg("s06_slope_formula")
        hdr6 = self.make_header("Công thức nghiệm (a, b)", "Sạch sẽ & giàu ý nghĩa thống kê")
        b6 = left_block([
            ("a  =  Σ (xᵢ − x̄)(yᵢ − ȳ)  /  Σ (xᵢ − x̄)²", 25, CYAN),
            ("   =  Cov(x, y) / Var(x)", 29, EMERALD),
            ("b  =  ȳ  −  a · x̄", 29, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        p6 = self.make_pill("Không cần nhớ ma trận cho 1 biến!", "Chỉ cần tính x̄, ȳ rồi lập bảng độ lệch.", CYAN)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_example_3pts
        self.start_seg("s07_example_3pts")
        hdr7 = self.make_header("Ví dụ 3 điểm thực chiến", "(1, 2)  •  (2, 3)  •  (3, 5)")
        b7 = left_block([
            ("• x̄ = 2,   ȳ = 10/3", 25, WHITE),
            ("• xᵢ − x̄:  −1,  0,  +1   ⇒  Σ(xᵢ − x̄)² = 2", 24, CYAN),
            ("• Σ(xᵢ − x̄)(yᵢ − ȳ) = (−1)(−4/3) + 0 + 1(5/3) = 3", 22, AMBER),
            ("⇒ a = 3/2 = 1.5,   b = 10/3 − 3 = 1/3  ✓", 25, EMERALD),
        ], max_w=6.8, buff=0.38).move_to(card)
        p7 = self.make_pill("Đường khớp nhất: y = 1.5x + 1/3!", "Thử x = 2: y = 3.33 = ȳ — khớp tâm khối 100%!", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_normal_eq
        self.start_seg("s08_normal_eq")
        hdr8 = self.make_header("Tổng quát nhiều biến", "Phương trình chuẩn (Normal Equation)")
        b8 = left_block([
            ("Mô hình tuyến tính:  y ≈ A · θ", 27, CYAN),
            ("Tối thiểu hóa:  ‖Aθ − y‖²", 27, WHITE),
            ("Aᵀ A · θ  =  Aᵀ y", 34, EMERALD),
            ("⇒ θ = (Aᵀ A)⁻¹ Aᵀ y   (khi A đủ hạng cột)", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Một dòng cho mọi số chiều!", "Hồi quy đa thức hay nhiều đặc trưng đều chung công thức.", CYAN)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_convex_guarantee
        self.start_seg("s09_convex_guarantee")
        hdr9 = self.make_header("Đảm bảo cực tiểu toàn cục", "Tại sao không cần lo điểm yên ngựa?")
        b9 = left_block([
            ("• L(a, b) là tổng các hàm bình phương lồi", 25, CYAN),
            ("• Ma trận Hessian = 2 Aᵀ A nửa xác định dương", 24, AMBER),
            ("⇒ Mặt đồ thị L(a, b) là một CÁI BÁT LỒI!", 25, WHITE),
            ("⇒ Nghiệm ∇L = 0 là CỰC TIỂU TOÀN CỤC! ✓", 25, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Yên tâm tuyệt đối!", "Gradient Descent hay Normal Equation đều về đúng 1 đáy.", EMERALD)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Bình phương tối thiểu", "Giải tích + Đại số + Dữ liệu")
        b10 = left_block([
            ("• Tối thiểu L(a, b) = Σ(yᵢ − axᵢ − b)² bằng ∇L = 0", 24, CYAN),
            ("• Đường hồi quy luôn qua (x̄, ȳ), a = Cov/Var", 25, AMBER),
            ("• Nhiều biến: phương trình chuẩn AᵀAθ = Aᵀy!", 25, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
