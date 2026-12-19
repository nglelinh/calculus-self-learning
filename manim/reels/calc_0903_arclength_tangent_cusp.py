"""Reel calc-0903-arclength-tangent-cusp:
Đường cong tham số r(t), vectơ tiếp tuyến, điểm mũi nhọn r'(t)=0, độ dài cung và tham số tốc độ đơn vị s.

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
from vo_scripts_calc_0903_arclength_tangent_cusp import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0903_atc")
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


class ArcLengthTangentCusp(Scene):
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
        hero = Text("Đường cong tham số\n& Độ dài cung", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Hàm trơn tru vẫn gãy mũi nhọn khi r'(t) = 0!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Vectơ tiếp tuyến r'(t) & bẫy điểm mũi nhọn", 24, WHITE),
            ("• Độ dài cung & tham số tốc độ đơn vị s", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_param_curve
        self.start_seg("s02_param_curve")
        hdr = self.make_header("Hàm vectơ r(t)", "Giải phóng đường cong khỏi dạng y = f(x)")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Vị trí hạt tại thời điểm t ∈ [a, b]:", 25, WHITE),
            ("  r(t)  =  ( x(t),  y(t),  z(t) )", 29, CYAN),
            ("• Vẽ được đường tròn, đường xoắn ốc 3D…", 24, EMERALD),
            ("• Cho phép quỹ đạo tự cắt nhau dễ dàng!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Một quỹ đạo = vô số cách tham số hóa!", "Tốc độ chạy khác nhau nhưng hình vẽ trên giấy giống hệt.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_tangent_vector
        self.start_seg("s03_tangent_vector")
        hdr2 = self.make_header("Vectơ tiếp tuyến & Độ dốc", "Đạo hàm từng thành phần theo t")
        body2 = left_block([
            ("Vectơ vận tốc (tiếp tuyến quỹ đạo):", 25, WHITE),
            ("  r'(t)  =  ( x'(t),  y'(t),  z'(t) )", 28, EMERALD),
            ("• Trong mặt phẳng ℝ² (khi x'(t) ≠ 0):", 24, CYAN),
            ("  dy / dx  =  y'(t) / x'(t)", 29, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tốc độ tức thời là độ dài vectơ!", "v(t) = |r'(t)| = √(x'² + y'² + z'²).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_cusp_trap
        self.start_seg("s04_cusp_trap")
        hdr2 = self.make_header("Điểm gãy mũi nhọn (Cusp)", "Vì sao hàm khả vi vẫn tạo góc nhọn?")
        body2 = left_block([
            ("Ví dụ:  r(t) = ( t²,  t³ )", 28, CYAN),
            ("• r'(t) = ( 2t,  3t² )", 27, AMBER),
            ("• Tại t = 0:   r'(0) = ( 0, 0 )  (vectơ không!)", 25, ROSE),
            ("⇒ Hạt dừng lại rồi bật ngược tạo mũi nhọn!", 24, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Điều kiện trơn: r'(t) ≠ 0 với mọi t!", "Chỉ khi tốc độ khác 0 mới bảo đảm đường cong không có góc gãy.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_cycloid_example
        self.start_seg("s05_cycloid_example")
        hdr2 = self.make_header("Đường cong Cycloid", "Dấu vết của một điểm trên vành bánh xe")
        body2 = left_block([
            ("Phương trình cycloid (bán kính R):", 25, WHITE),
            ("  x(t) = R(t − sin t),   y(t) = R(1 − cos t)", 24, CYAN),
            ("• Tại t = 2kπ:  x' = 0  và  y' = 0 !", 25, ROSE),
            ("⇒ Mũi nhọn chạm đất sau mỗi vòng lăn!", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đường cong nhanh nhất (Brachistochrone)!", "Cycloid cũng là quỹ đạo lăn xuống nhanh nhất dưới trọng lực.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_arc_length
        self.start_seg("s06_arc_length")
        hdr2 = self.make_header("Công thức độ dài cung", "Cộng dồn các đoạn thẳng vi phân ds")
        body2 = left_block([
            ("Đoạn cung nhỏ trong thời gian dt:   ds = |r'(t)| dt", 23, WHITE),
            ("Tổng chiều dài trên đoạn [a, b]:", 24, CYAN),
            ("  L  =  ∫_a^b | r'(t) | dt", 30, EMERALD),
            ("     =  ∫_a^b √( x'(t)² + y'(t)² + z'(t)² ) dt", 23, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Quãng đường = Tích phân tốc độ!", "Hoàn toàn khớp với trực giác vật lý cơ bản.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_reparam_intuition
        self.start_seg("s07_reparam_intuition")
        hdr2 = self.make_header("Hàm độ dài cung s(t)", "Dùng thước dây đo chính quãng đường đã đi")
        body2 = left_block([
            ("Định nghĩa hàm tích lũy từ mốc a:", 25, WHITE),
            ("  s(t)  =  ∫_a^t | r'(u) | du", 29, CYAN),
            ("• Đạo hàm:   ds / dt  =  | r'(t) |  >  0", 26, EMERALD),
            ("• Vì tăng ngặt nên luôn có hàm ngược t(s)!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Loại bỏ hoàn toàn yếu tố nhanh/chậm!", "s chỉ phụ thuộc vào hình dáng thuần túy của đường cong.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_unit_speed
        self.start_seg("s08_unit_speed")
        hdr2 = self.make_header("Tham số tốc độ đơn vị", "Phép chuẩn hóa tuyệt đẹp của hình học vi phân")
        body2 = left_block([
            ("Sau khi đổi biến sang độ dài cung s:", 25, WHITE),
            ("• | r'(s) |  ≡  1    (tốc độ luôn bằng 1!)", 27, EMERALD),
            ("• Đạo hàm tích vô hướng r'(s) · r'(s) = 1:", 24, CYAN),
            ("  ⇒   r'(s) · r''(s)  =  0   (luôn vuông góc! ✓)", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Chạy đều ⇒ gia tốc chỉ để bẻ lái!", "Không có phần tăng/giảm tốc dọc theo phương tiếp tuyến.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_animation_app
        self.start_seg("s09_animation_app")
        hdr2 = self.make_header("Ứng dụng: Đồ họa & Game", "Khi nhân vật chạy theo đường cong Bézier")
        body2 = left_block([
            ("• Đi theo tham số t gốc của đường Bézier:", 24, ROSE),
            ("  Chỗ thưa lao nhanh, chỗ cong bò rất chậm!", 23, WHITE),
            ("• Đi theo tham số độ dài cung s (LUT):", 24, EMERALD),
            ("  Nhân vật di chuyển mượt & đều tốc độ! ✓", 23, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Mọi engine Unity/Unreal đều dùng!", "Arc-length parameterization là kỹ thuật cơ bản trong animation.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết đường cong tham số", "4 công thức cốt lõi")
        body2 = left_block([
            ("• Tiếp tuyến: r'(t)  |  Độ dốc: y'(t)/x'(t).", 25, CYAN),
            ("• Mũi nhọn: xảy ra khi r'(t₀) = 0.", 25, ROSE),
            ("• Độ dài cung: L = ∫_a^b |r'(t)| dt.", 25, EMERALD),
            ("• Tốc độ đơn vị: |r'(s)| ≡ 1 ⇒ r' ⊥ r''.", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bước đệm sang độ cong & khung Frenet!", "Mọi chuyển động 3D đều dựa trên r(t) và s.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
