"""Reel calc-0504-trig-sub-strategy:
Đổi biến lượng giác cho tích phân chứa căn √(a² − x²), √(a² + x²), √(x² − a²).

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
from vo_scripts_calc_0504_trig_sub_strategy import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0504_trg")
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


class TrigSubStrategy(Scene):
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
        hero = Text("Đổi biến\nlượng giác", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("3 phép thế xóa sạch mọi dấu căn bậc hai!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("√(a² − x²)   •   √(a² + x²)   •   √(x² − a²)", font=FONT, font_size=26, color=CYAN)
        h2 = Text("+ Tam giác vuông trả về biến x cực gọn!", font=FONT, font_size=25, color=EMERALD)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_three_forms
        self.start_seg("s02_three_forms")
        hdr2 = self.make_header("3 hằng đẳng thức gốc", "Bí mật phá tan dấu căn")
        b2 = left_block([
            ("• 1 − sin²θ  =  cos²θ", 29, CYAN),
            ("• 1 + tan²θ  =  sec²θ   (1 / cos²θ)", 27, AMBER),
            ("• sec²θ − 1  =  tan²θ", 29, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p2 = self.make_pill("Biến hiệu/tổng thành 1 bình phương!", "Bình phương dưới căn bậc hai là triệt tiêu ngay.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_map_table
        self.start_seg("s03_map_table")
        hdr3 = self.make_header("Bảng ghép cặp thuộc lòng", "Nhìn dấu trong căn → chọn phép thế")
        b3 = left_block([
            ("√(a² − x²)  →  x = a sin θ   (→ a cos θ)", 25, CYAN),
            ("√(a² + x²)  →  x = a tan θ   (→ a sec θ)", 25, AMBER),
            ("√(x² − a²)  →  x = a sec θ   (→ a tan θ)", 25, EMERALD),
        ], max_w=6.8, buff=0.50).move_to(card)
        p3 = self.make_pill("Chụp màn hình bảng này!", "Đúng 3 mẫu duy nhất phủ gần như mọi bài tích phân căn.", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_dont_forget_dx
        self.start_seg("s04_dont_forget_dx")
        hdr4 = self.make_header("Bẫy quên đổi vi phân dx!", "Lỗi phổ biến nhất khi đổi biến")
        b4 = left_block([
            ("• x = a sin θ   ⇒   dx = a cos θ dθ", 26, CYAN),
            ("• x = a tan θ   ⇒   dx = a sec²θ dθ", 26, AMBER),
            ("• x = a sec θ   ⇒   dx = a sec θ tan θ dθ", 25, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p4 = self.make_pill("Viết dx NGAY cạnh phép đặt!", "Đừng bao giờ để lại dx lẫn với biến θ.", ROSE)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_example_setup
        self.start_seg("s05_example_setup")
        hdr5 = self.make_header("Ví dụ: ∫ √(4 − x²) dx", "Dạng a² − x² với a = 2")
        b5 = left_block([
            ("Đặt:  x = 2 sin θ", 28, CYAN),
            ("Vi phân:  dx = 2 cos θ dθ", 28, AMBER),
            ("Miền góc:  θ ∈ [−π/2, π/2]  (⇒ cos θ ≥ 0)", 24, EMERALD),
            ("Căn trở thành:  √(4 − 4sin²θ) = 2 cos θ", 25, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Gọn sạch dấu giá trị tuyệt đối!", "Nhờ θ ∈ [−π/2, π/2] nên |cos θ| = cos θ.", EMERALD)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_example_simplify
        self.start_seg("s06_example_simplify")
        hdr6 = self.make_header("Rút gọn & Hạ bậc", "Thay đồng thời cả căn và dx")
        b6 = left_block([
            ("∫ (2 cos θ) · (2 cos θ dθ)", 28, CYAN),
            ("=  4 ∫ cos²θ dθ", 29, WHITE),
            ("Dùng công thức hạ bậc cos²θ = (1 + cos 2θ) / 2:", 23, GREY_B),
            ("=  2 ∫ (1 + cos 2θ) dθ", 29, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Không còn bóng dáng dấu căn!", "Chỉ còn tổng lượng giác cơ bản ai cũng tính được.", CYAN)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_example_integrate
        self.start_seg("s07_example_integrate")
        hdr7 = self.make_header("Lấy nguyên hàm theo θ", "Chuẩn bị trả về biến x")
        b7 = left_block([
            ("2 ∫ (1 + cos 2θ) dθ  =  2θ + sin 2θ + C", 26, CYAN),
            ("Dùng sin 2θ = 2 sin θ cos θ:", 24, GREY_B),
            ("=  2θ  +  2 sin θ cos θ  +  C", 29, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p7 = self.make_pill("Tách sin 2θ trước khi trả biến!", "Vì tam giác vuông đọc thẳng sin θ và cos θ.", AMBER)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_triangle_back (with right triangle graphic!)
        self.start_seg("s08_triangle_back")
        hdr8 = self.make_header("Tam giác vuông trả biến x", "Đọc thẳng từ sin θ = x / 2")
        tri = Polygon([-2.5, 0.7, 0], [0.2, 0.7, 0], [0.2, 2.7, 0], color=CYAN, stroke_width=3.6)
        lbl_opp = Text("x", font=FONT, font_size=26, color=AMBER).next_to(tri, RIGHT, buff=0.20)
        lbl_hyp = Text("2", font=FONT, font_size=26, color=CYAN).move_to([-1.4, 2.0, 0])
        lbl_adj = Text("√(4 − x²)", font=FONT, font_size=23, color=EMERALD).next_to(tri, DOWN, buff=0.20)
        res8 = Text("⇒ 2 arcsin(x/2) + (x/2)√(4 − x²) + C ✓", font=FONT, font_size=23, color=WHITE)
        fitw(res8, 6.9)
        res8.move_to([0, -0.35, 0])
        b8 = VGroup(tri, lbl_opp, lbl_hyp, lbl_adj, res8)
        p8 = self.make_pill("Không cần nhớ công thức cos(arcsin)!", "Tam giác vuông giải quyết mọi hàm lượng giác ngược.", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_trig_power_tip
        self.start_seg("s09_trig_power_tip")
        hdr9 = self.make_header("Mẹo tích sinᵐx · cosⁿx", "Quyết định nhanh trong 2 giây")
        b9 = left_block([
            ("• Có ít nhất 1 mũ LẺ:", 26, CYAN),
            ("  Tách 1 thừa số làm du  (sin x dx hoặc cos x dx)", 23, WHITE),
            ("• Cả hai mũ đều CHẴN:", 26, AMBER),
            ("  Dùng hạ bậc cos² = (1+cos 2x)/2, sin² = (1−cos 2x)/2", 22, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Áp dụng được ngay!", "Đừng vội hạ bậc khi đã có sẵn một mũ lẻ.", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Đổi biến lượng giác", "Xóa căn sạch • Trả biến chuẩn")
        b10 = left_block([
            ("1. Thuộc bảng 3 phép thế: sin • tan • sec", 26, CYAN),
            ("2. Luôn đổi dx ngay cạnh phép đặt x", 26, ROSE),
            ("3. Vẽ tam giác vuông đọc thẳng về biến x!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
