"""Reel calc-0602-arclength-surface-area:
Độ dài cung ds = √(1 + y′²) dx và diện tích mặt tròn xoay S = ∫ 2πr ds — tránh bẫy dùng nhầm dx.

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
from vo_scripts_calc_0602_arclength_surface_area import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0602_arc")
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


class ArcLengthSurfaceArea(Scene):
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
        hero = Text("Độ dài cung &\nMặt tròn xoay", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tại sao diện tích mặt bắt buộc phải dùng ds?", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("L = ∫ ds      •      S = ∫ 2π r · ds", font=FONT, font_size=30, color=EMERALD)
        h2 = Text("Thay nhầm ds bằng dx ⇒ hụt hẳn độ nghiêng!", font=FONT, font_size=24, color=ROSE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_pythagoras_ds (right triangle graphic!)
        self.start_seg("s02_pythagoras_ds")
        hdr2 = self.make_header("Vi phân độ dài cung ds", "Tam giác vuông Pythagoras siêu nhỏ")
        tri = Polygon([-2.2, 0.7, 0], [0.8, 0.7, 0], [0.8, 2.7, 0], color=CYAN, stroke_width=3.6)
        l_dx = Text("dx", font=FONT, font_size=26, color=WHITE).next_to(tri, DOWN, buff=0.18)
        l_dy = Text("dy", font=FONT, font_size=26, color=AMBER).next_to(tri, RIGHT, buff=0.18)
        l_ds = Text("ds", font=FONT, font_size=28, color=EMERALD).move_to([-1.1, 2.05, 0])
        eq2 = Text("ds  =  √( dx² + dy² )", font=FONT, font_size=29, color=EMERALD).move_to([0, -0.35, 0])
        b2 = VGroup(tri, l_dx, l_dy, l_ds, eq2)
        p2 = self.make_pill("Phóng to đường cong mượt!", "Mỗi đoạn cong vi phân là cạnh huyền của dx và dy.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_ds_forms
        self.start_seg("s03_ds_forms")
        hdr3 = self.make_header("3 dạng công thức của ds", "Tùy theo cách cho đường cong")
        b3 = left_block([
            ("• Hàm y = f(x):  ds = √(1 + (y′)²) dx", 26, CYAN),
            ("• Hàm x = g(y):  ds = √(1 + (x′)²) dy", 26, AMBER),
            ("• Tham số (x(t), y(t)):", 24, GREY_B),
            ("  ds = √( x′(t)² + y′(t)² ) dt", 26, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Cùng một gốc Pythagoras!", "Chỉ là rút dx, dy hay dt ra ngoài dấu căn.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_arclength_formula
        self.start_seg("s04_arclength_formula")
        hdr4 = self.make_header("Độ dài cung L", "Cộng dồn mọi mảnh ds từ a đến b")
        b4 = left_block([
            ("L  =  ∫_a^b ds", 32, CYAN),
            ("   =  ∫_a^b √( 1 + [f′(x)]² ) dx", 29, EMERALD),
            ("Lưu ý: nếu f′ = 0 (đoạn ngang) ⇒ L = b − a ✓", 23, WHITE),
        ], max_w=6.8, buff=0.48).move_to(card)
        p4 = self.make_pill("Mọi độ nghiêng đều kéo dài cung!", "Vì √(1 + y′²) ≥ 1 nên L luôn ≥ b − a.", CYAN)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_cone_surface_idea
        self.start_seg("s05_cone_surface_idea")
        hdr5 = self.make_header("Diện tích mặt tròn xoay", "Dải băng nón cụt siêu mảnh")
        b5 = left_block([
            ("Xoay mảnh nghiêng ds quanh trục:", 25, WHITE),
            ("• Chu vi vòng tròn:  2π · r", 27, CYAN),
            ("• Bề rộng dải băng:  ds  (KHÔNG phải dx!)", 26, AMBER),
            ("⇒ dS  =  2π · r · ds", 32, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Khác hẳn thể tích!", "Thể tích đĩa dùng πr²dx, còn diện tích vỏ phải dùng 2πr ds!", AMBER)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_wrong_dx_trap
        self.start_seg("s06_wrong_dx_trap")
        hdr6 = self.make_header("Kiểm chứng trên hình nón", "Dùng nhầm dx sẽ sai ngay!")
        b6 = left_block([
            ("Hình nón: bán kính R, cao h, đường sinh l", 24, WHITE),
            ("• Dùng ds:  S = π R l   (ĐÚNG 100% ✓)", 27, EMERALD),
            ("• Dùng dx:  S = π R h   (SAI hoàn toàn! ✗)", 27, ROSE),
            ("Vì l = √(R² + h²) > h — mất hẳn độ nghiêng!", 23, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Bẫy mất điểm kinh điển!", "Luôn kiểm tra lại xem mình đã nhân √(1 + y′²) chưa.", ROSE)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_radius_rule
        self.start_seg("s07_radius_rule")
        hdr7 = self.make_header("Một công thức cho mọi trục quay", "S = ∫ 2π · r · ds")
        b7 = left_block([
            ("• Quay quanh trục Ox:   r = y = f(x)", 26, CYAN),
            ("• Quay quanh trục Oy:   r = x", 26, AMBER),
            ("• Quay quanh y = c:     r = |f(x) − c|", 26, EMERALD),
            ("r luôn là khoảng cách từ điểm tới trục quay!", 23, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Không cần học vẹt 4 công thức!", "Chỉ cần xác định đúng r và chọn dạng ds thuận tiện nhất.", CYAN)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_example_parabola
        self.start_seg("s08_example_parabola")
        hdr8 = self.make_header("Ví dụ: y = √x trên [0, 2]", "Quay quanh trục Ox")
        b8 = left_block([
            ("• y′ = 1 / (2√x)  ⇒  (y′)² = 1 / (4x)", 25, CYAN),
            ("• r · ds = √x · √(1 + 1/(4x)) dx", 25, WHITE),
            ("Đưa √x vào trong dấu căn:", 24, GREY_B),
            ("= √(x + 1/4) dx   ⇒   tích phân 1 dòng! ✓", 26, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Rút gọn cực kỳ mượt mà!", "Đưa r vào trong căn giúp triệt tiêu mẫu 4x ngay lập tức.", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_algebra_tip
        self.start_seg("s09_algebra_tip")
        hdr9 = self.make_header("Mẹo đại số khi tính tích phân", "Cách xử lý dấu căn √(1 + y′²)")
        b9 = left_block([
            ("1. Kiểm tra 1 + (y′)² có gom thành (A + B)²?", 25, CYAN),
            ("   (Mẹo kinh điển: đổi dấu giữa (A − B)² + 4AB!)", 22, GREY_B),
            ("2. Với mặt tròn xoay: nhân r vào trong căn!", 25, AMBER),
            ("3. Đổi biến u = 1 + (y′)² nếu ngoài căn có y′.", 24, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Đề bài luôn có cửa thoát!", "Hầu hết bài tập đều khử được căn bằng 1 trong 3 mẹo này.", AMBER)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Độ dài & Mặt tròn xoay", "Nhớ ds là làm chủ cả hai!")
        b10 = left_block([
            ("• ds = √(1 + (y′)²) dx  (từ Pythagoras)", 26, CYAN),
            ("• Độ dài cung:  L = ∫ ds", 26, EMERALD),
            ("• Mặt tròn xoay: S = ∫ 2π r ds (đừng nhầm dx!)", 25, ROSE),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
