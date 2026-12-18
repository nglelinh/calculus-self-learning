"""Reel calc-1202-closed-domain-boundary:
Giá trị lớn nhất và nhỏ nhất trên miền đóng — quét đủ bên trong, biên và đỉnh góc.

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
from vo_scripts_calc_1202_closed_domain_boundary import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1202_bnd")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification: f(x, y) = x^2 - 2xy + 2y on [0, 3] x [0, 2]
def f_val(x, y):
    return x * x - 2 * x * y + 2 * y

cands = [(1, 1), (0, 0), (3, 0), (3, 2), (0, 2), (2, 2)]
vals = [f_val(x, y) for x, y in cands]
assert max(vals) == 9 and min(vals) == 0
assert f_val(1, 1) == 1 and f_val(2, 2) == 0 and f_val(0, 2) == 4 and f_val(3, 2) == 1


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class ClosedDomainBoundary(Scene):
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
        hero = Text("Max & Min trên\nmiền đóng", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đừng chỉ giải ∇f = 0 bên trong!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.0, y=0.2, stroke=CYAN)
        h1 = Text("Bên trong  •  Cạnh biên  •  Đỉnh góc", font=FONT, font_size=28, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("Cực trị toàn cục rất hay nấp ngay trên biên!", font=FONT, font_size=23, color=ROSE)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_weierstrass
        self.start_seg("s02_weierstrass")
        hdr = self.make_header("Định lý Weierstrass", "Bảo đảm 100% có cả Max và Min")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("• Hàm f liên tục trên miền D", 27, CYAN),
            ("• Miền D vừa ĐÓNG vừa BỊ CHẶN", 27, AMBER),
            ("⇒  Chắc chắn đạt cả Max & Min toàn cục!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        pill = self.make_pill("Không lo vô nghiệm!", "Chỉ cần lập đủ danh sách ứng viên rồi so sánh.", EMERALD)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_three_zones
        self.start_seg("s03_three_zones")
        hdr2 = self.make_header("Quy trình 3 vùng bắt buộc", "Không bỏ sót bất kỳ ứng viên nào")
        b2 = left_block([
            ("1. Bên trong miền mở:  giải ∇f = (0, 0)", 26, CYAN),
            ("2. Từng cạnh biên:  rút về hàm 1 biến", 26, AMBER),
            ("3. Các đỉnh góc:  nơi hai cạnh gặp nhau", 26, ROSE),
        ], max_w=6.8, buff=0.48).move_to(card)
        p2 = self.make_pill("Lập bảng so sánh duy nhất!", "Lấy giá trị f lớn nhất và nhỏ nhất toàn bảng.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_example_fn
        self.start_seg("s04_example_fn")
        hdr3 = self.make_header("Ví dụ thực chiến", "Hình chữ nhật D = [0, 3] × [0, 2]")
        b3 = VGroup(
            Text("f(x, y)  =  x² − 2xy + 2y", font=FONT, font_size=33, color=WHITE),
            Text("0 ≤ x ≤ 3    •    0 ≤ y ≤ 2", font=FONT, font_size=28, color=AMBER),
            Text("4 cạnh biên  +  4 đỉnh góc  +  bên trong", font=FONT, font_size=24, color=CYAN),
        ).arrange(DOWN, buff=0.46).move_to(card)
        for m in b3:
            fitw(m, 6.9)
        p3 = self.make_pill("Quét lần lượt từng vùng", "Giữ gọn từng dòng để không sót điểm nào.", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_interior
        self.start_seg("s05_interior")
        hdr4 = self.make_header("Vùng 1: Bên trong D", "Giải hệ phương trình ∇f = (0, 0)")
        b4 = left_block([
            ("• fₓ = 2x − 2y = 0   ⇒   x = y", 27, CYAN),
            ("• f_y = −2x + 2 = 0  ⇒   x = 1", 27, AMBER),
            ("⇒ Điểm dừng: (1, 1) ∈ D", 27, EMERALD),
            ("   Giá trị: f(1, 1) = 1 − 2 + 2 = 1", 26, WHITE),
        ], max_w=6.8, buff=0.38).move_to(card)
        p4 = self.make_pill("Ứng viên đầu tiên: f(1, 1) = 1", "Kiểm tra (1, 1) thực sự nằm trong miền D ✓", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_bottom_right
        self.start_seg("s06_bottom_right")
        hdr5 = self.make_header("Vùng 2a: Cạnh dưới & phải", "Mỗi cạnh trở thành hàm 1 biến")
        b5 = left_block([
            ("• Cạnh dưới (y = 0, x ∈ [0, 3]):", 25, CYAN),
            ("  f(x, 0) = x²  ⇒  đầu mút (0, 0): 0  •  (3, 0): 9", 23, WHITE),
            ("• Cạnh phải (x = 3, y ∈ [0, 2]):", 25, AMBER),
            ("  f(3, y) = 9 − 4y  ⇒  đầu mút (3, 0): 9  •  (3, 2): 1", 23, WHITE),
        ], max_w=6.8, buff=0.36).move_to(card)
        p5 = self.make_pill("Đã thấy f(3, 0) = 9!", "Nhớ kiểm tra cả hai đầu mút mỗi cạnh.", AMBER)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_top_left
        self.start_seg("s07_top_left")
        hdr6 = self.make_header("Vùng 2b: Cạnh trên & trái", "Phát hiện điểm dừng mới ngay trên biên!")
        b6 = left_block([
            ("• Cạnh trên (y = 2, x ∈ [0, 3]):", 25, VIOLET),
            ("  f(x, 2) = x² − 4x + 4 = (x − 2)²", 25, WHITE),
            ("  ⇒ Điểm dừng biên (2, 2): f = 0!", 25, EMERALD),
            ("• Cạnh trái (x = 0, y ∈ [0, 2]): f = 2y ∈ [0, 4]", 23, GREY_B),
        ], max_w=6.8, buff=0.36).move_to(card)
        p6 = self.make_pill("Cực trị ẩn trên biên: (2, 2)!", "Nếu bỏ qua cạnh biên sẽ sót nghiệm f = 0 này.", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_compare_all
        self.start_seg("s08_compare_all")
        hdr7 = self.make_header("Tổng hợp mọi ứng viên", "So sánh thẳng để chốt Max & Min")
        b7 = left_block([
            ("• (1, 1) → 1       • (3, 0) → 9  (MAX!)", 26, AMBER),
            ("• (0, 0) → 0       • (3, 2) → 1", 26, WHITE),
            ("• (2, 2) → 0       • (0, 2) → 4", 26, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p7 = self.make_pill("Max = 9 tại (3, 0)", "Min = 0 tại (0, 0) và (2, 2)!", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_no_hessian
        self.start_seg("s09_no_hessian")
        hdr8 = self.make_header("Mẹo tiết kiệm thời gian", "KHÔNG cần dùng ma trận Hessian!")
        b8 = VGroup(
            Text("Tìm Max / Min toàn cục trên miền đóng:", font=FONT, font_size=26, color=WHITE),
            Text("KHÔNG cần tính D = f_xx f_yy − (f_xy)²", font=FONT, font_size=26, color=ROSE),
            Text("Chỉ cần tính f(x, y) rồi so sánh thẳng!", font=FONT, font_size=27, color=EMERALD),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b8:
            fitw(m, 6.9)
        p8 = self.make_pill("Tiết kiệm 50% thời gian!", "Hessian chỉ dùng khi phân loại cực trị địa phương.", CYAN)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Tổng kết Miền đóng", "Đủ 3 vùng là chắc chắn đúng")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.5, 0])
        sum_txt = left_block([
            ("1. Giải ∇f = (0, 0) lấy điểm trong miền", 25, CYAN),
            ("2. Xét từng cạnh biên như hàm 1 biến", 25, AMBER),
            ("3. Đỉnh góc + so sánh thẳng giá trị f!", 25, EMERALD),
        ], max_w=6.9, buff=0.42).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
