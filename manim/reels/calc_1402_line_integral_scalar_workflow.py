"""Reel calc-1402-line-integral-scalar-workflow:
Quy trình 3 bước tính tích phân đường loại một ∫_C f ds, bộ 3 tham số hóa, ví dụ nửa đường tròn và tính bất biến hướng.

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
from vo_scripts_calc_1402_line_integral_scalar_workflow import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1402_lis")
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


class LineIntegralScalarWorkflow(Scene):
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
        hero = Text("Tích phân đường\nloại một  ∫_C f ds", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("3 bước biến đường cong thành tích phân 1 biến!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Vi phân độ dài cung ds = ‖r'(t)‖ dt", 24, WHITE),
            ("• Tính bất biến theo chiều đi & mẹo đối xứng", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_meaning
        self.start_seg("s02_meaning")
        hdr = self.make_header("2 ý nghĩa trực quan", "Tại sao ta tích phân hàm vô hướng dọc theo C?")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Vật lý (mật độ ρ(x, y)):", 25, CYAN),
            ("  M = ∫_C ρ(x, y) ds  =  Khối lượng sợi dây cong", 24, WHITE),
            ("• Hình học (khi f(x, y) ≥ 0):", 25, AMBER),
            ("  ∫_C f(x, y) ds  =  Diện tích bức rèm cao f trên C", 24, WHITE),
            ("• Trường hợp đặc biệt f ≡ 1  ⇒  Độ dài cung C!", 25, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Mở rộng tích phân 1 biến!", "Đoạn thẳng [a, b] giờ được uốn thành đường cong C.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_ds_formula
        self.start_seg("s03_ds_formula")
        hdr2 = self.make_header("Vi phân độ dài cung ds", "Định lý Pytago trên một cung siêu nhỏ")
        body2 = left_block([
            ("Đường cong tham số hóa:  r(t) = (x(t), y(t))", 24, WHITE),
            ("• Trong mặt phẳng 2D:", 24, CYAN),
            ("  ds = √(x'(t)² + y'(t)²) dt = ‖r'(t)‖ dt", 26, CYAN),
            ("• Trong không gian 3D:", 24, AMBER),
            ("  ds = √(x'(t)² + y'(t)² + z'(t)²) dt", 26, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("‖r'(t)‖ là tốc độ di chuyển!", "Đi nhanh hơn thì quãng đường ds = tốc độ × thời gian dt.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_three_steps
        self.start_seg("s04_three_steps")
        hdr2 = self.make_header("Quy trình 3 bước bất biến", "Đưa mọi tích phân đường về biến t")
        body2 = left_block([
            ("1. Tham số hóa C:  r(t) với  a ≤ t ≤ b", 25, WHITE),
            ("2. Tính đạo hàm r'(t) và tốc độ ‖r'(t)‖", 25, CYAN),
            ("3. Thay tất cả vào tích phân 1 biến:", 25, AMBER),
            ("   ∫_C f ds = ∫ₐᵇ f(r(t)) · ‖r'(t)‖ dt", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Luôn đảm bảo a ≤ b!", "Vì ds > 0 nên cận tích phân theo t luôn đi từ nhỏ đến lớn.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_param_toolkit
        self.start_seg("s05_param_toolkit")
        hdr2 = self.make_header("3 tham số hóa kinh điển", "Chọn đúng công thức — tích phân gọn bất ngờ")
        body2 = left_block([
            ("1. Đoạn thẳng P → Q:", 24, CYAN),
            ("   r(t) = (1 − t)P + tQ,  t ∈ [0, 1]  ⇒  ds = |PQ| dt", 22, WHITE),
            ("2. Đồ thị y = g(x),  x ∈ [a, b]:", 24, AMBER),
            ("   x = t,  y = g(t)  ⇒  ds = √(1 + g'(t)²) dt", 22, WHITE),
            ("3. Đường tròn bán kính R:", 24, EMERALD),
            ("   x = R cos t,  y = R sin t  ⇒  ds = R dt  ✓", 23, EMERALD),
        ], max_w=7.0, buff=0.24).move_to(card)
        pill2 = self.make_pill("Cung tròn siêu đẹp!", "Tốc độ không đổi bằng R nên không còn căn bậc hai!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_example_setup
        self.start_seg("s06_example_setup")
        hdr2 = self.make_header("Ví dụ: ∫_C (2 + x²y) ds", "C là nửa đường tròn trên x² + y² = 1")
        body2 = left_block([
            ("• Bước 1 (Tham số hóa):", 24, CYAN),
            ("  x = cos t,   y = sin t,   0 ≤ t ≤ π", 26, WHITE),
            ("• Bước 2 (Tính ds):", 24, AMBER),
            ("  x' = −sin t,  y' = cos t  ⇒  ‖r'(t)‖ = 1", 25, EMERALD),
            ("  ⇒ ds = 1 · dt = dt", 26, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Thay vào hàm f(x, y):", "f(cos t, sin t) = 2 + cos²t · sin t.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_example_calc
        self.start_seg("s07_example_calc")
        hdr2 = self.make_header("Tính trọn vẹn tích phân", "Đổi biến u = cos t cực kỳ nhẹ nhàng")
        body2 = left_block([
            ("I = ∫₀^π (2 + cos²t · sin t) dt", 27, CYAN),
            ("• Nguyên hàm của 2 là  2t", 24, WHITE),
            ("• Nguyên hàm của cos²t sin t là  −⅓ cos³t", 24, AMBER),
            ("I = [ 2t − ⅓ cos³t ]₀^π", 27, WHITE),
            ("  = (2π + ⅓) − (0 − ⅓) = 2π + 2/3  ✓", 28, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Kiểm tra nhanh hợp lý!", "Trên nửa đường tròn trên, 2 + x²y ≥ 2 ⇒ I ≥ 2π ≈ 6.28 ✓", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_orientation
        self.start_seg("s08_orientation")
        hdr2 = self.make_header("Bất biến theo chiều đi!", "Điểm khác biệt sống còn với loại hai")
        body2 = left_block([
            ("• Tích phân đường LOẠI MỘT (theo ds):", 25, EMERALD),
            ("  ∫_{−C} f ds  =  + ∫_C f ds   (KHÔNG đổi dấu!)", 26, EMERALD),
            ("  (Khối lượng sợi dây không phụ thuộc đầu bắt đầu)", 22, GREY_A),
            ("• Tích phân đường LOẠI HAI (theo dr):", 25, ROSE),
            ("  ∫_{−C} F · dr  =  − ∫_C F · dr   (ĐỔI DẤU!)", 26, ROSE),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Và bất biến theo cách tham số hóa!", "Đổi biến t tự do — giá trị ∫_C f ds vẫn giữ nguyên.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_symmetry_trap
        self.start_seg("s09_symmetry_trap")
        hdr2 = self.make_header("Mẹo đối xứng & Cái bẫy số 1", "Tránh sai sót và rút ngắn 80% phép tính")
        body2 = left_block([
            ("• Mẹo đối xứng:", 25, EMERALD),
            ("  C đối xứng qua Oy, f(−x, y) = −f(x, y) ⇒ ∫ = 0!", 23, WHITE),
            ("• Cái bẫy chết người:", 25, ROSE),
            ("  Viết nhầm ds = dt hoặc ds = dx mà quên ‖r'(t)‖!", 23, ROSE),
            ("  Ví dụ y = 2x ⇒ ds = √(1 + 4) dx = √5 dx ≠ dx!", 23, AMBER),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Luôn kiểm tra ‖r'(t)‖!", "Chỉ khi tham số hóa theo độ dài cung mới có ds = dt.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt tích phân đường loại 1", "3 bước chuẩn — 0 nhầm lẫn")
        body2 = left_block([
            ("1. Chọn tham số hóa r(t),  a ≤ t ≤ b", 25, WHITE),
            ("2. Tính chuẩn ds = ‖r'(t)‖ dt", 25, CYAN),
            ("3. Rút gọn bằng đối xứng rồi tích phân theo t", 25, AMBER),
            ("4. Nhớ: ∫_{−C} f ds = +∫_C f ds (không đổi dấu)", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nền tảng cho giải tích vectơ!", "Bước đệm trực tiếp sang công lực trường & định lý Green.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
