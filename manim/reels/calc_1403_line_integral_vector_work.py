"""Reel calc-1403-line-integral-vector-work:
Tích phân đường loại hai ∫_C F·dr = ∫_C (P dx + Q dy), quy trình 3 bước, trường xoáy (−y, x), mẹo bảo toàn và 2 bẫy.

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
from vo_scripts_calc_1403_line_integral_vector_work import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1403_liv")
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


class LineIntegralVectorWork(Scene):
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
        hero = Text("Tích phân đường\nloại hai  ∫_C F · dr", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Công của trường lực dọc đường cong định hướng C", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Gió cùng chiều cộng công, ngược chiều trừ công", 24, WHITE),
            ("• Đổi chiều đường cong C làm đổi dấu kết quả!", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_two_forms
        self.start_seg("s02_two_forms")
        hdr = self.make_header("2 cách viết tương đương", "Dạng vectơ và dạng tọa độ")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với trường vectơ  F(x, y) = (P, Q):", 25, WHITE),
            ("• Dạng vectơ (bản chất công):", 25, CYAN),
            ("  W = ∫_C F · dr", 30, CYAN),
            ("• Dạng tọa độ (dùng để tính):", 25, AMBER),
            ("  W = ∫_C (P dx + Q dy)", 30, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Trong không gian 3D:", "Chỉ việc thêm thành phần thứ ba:  ∫_C (P dx + Q dy + R dz)!", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_vs_type1
        self.start_seg("s03_vs_type1")
        hdr2 = self.make_header("So sánh Loại 1 vs Loại 2", "Đừng bao giờ nhầm quy tắc đổi chiều!")
        body2 = left_block([
            ("• Loại 1 (theo vi phân cung ds):", 25, EMERALD),
            ("  ∫_C f ds  =  Khối lượng dây cong", 24, WHITE),
            ("  Đảo chiều:  ∫_{−C} f ds  =  + ∫_C f ds", 24, EMERALD),
            ("• Loại 2 (theo vectơ dịch chuyển dr):", 25, ROSE),
            ("  ∫_C F · dr  =  Công cơ học", 24, WHITE),
            ("  Đảo chiều:  ∫_{−C} F · dr  =  − ∫_C F · dr", 24, ROSE),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Đi xuôi gió khác đi ngược gió!", "Vì thế tích phân đường loại hai phụ thuộc chặt chẽ vào mũi tên C.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_three_steps
        self.start_seg("s04_three_steps")
        hdr2 = self.make_header("Quy trình 3 bước tính trực tiếp", "Đưa mọi trường lực về biến t")
        body2 = left_block([
            ("1. Tham số hóa r(t) = (x(t), y(t)),  t ∈ [a, b]", 24, WHITE),
            ("   (Kiểm tra r(a) là điểm đầu, r(b) là điểm cuối!)", 22, GREY_A),
            ("2. Tính đạo hàm r'(t) = (x'(t), y'(t))", 25, CYAN),
            ("3. Lấy tích vô hướng và tích phân theo t:", 25, AMBER),
            ("   ∫_C F · dr = ∫ₐᵇ F(r(t)) · r'(t) dt", 28, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Chú ý cận đúng chiều!", "Nếu tham số hóa chạy ngược chiều mũi tên thì đổi cận hoặc thêm dấu −.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_notice_cancel
        self.start_seg("s05_notice_cancel")
        hdr2 = self.make_header("Vì sao KHÔNG có căn bậc hai?", "Nhân tử ‖r'(t)‖ đã tự triệt tiêu!")
        body2 = left_block([
            ("• Vectơ tiếp tuyến đơn vị:  T = r'(t) / ‖r'(t)‖", 24, CYAN),
            ("• Vi phân độ dài cung:     ds = ‖r'(t)‖ dt", 24, AMBER),
            ("• Nhân lại với nhau:", 25, WHITE),
            ("  F · T ds = F · (r' / ‖r'‖) · ‖r'‖ dt", 25, EMERALD),
            ("          = F(r(t)) · r'(t) dt  ✓", 28, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Tính nhẹ hơn loại 1 rất nhiều!", "Chỉ cần tích vô hướng đại số, không phải lo căn của bình phương!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_example_setup
        self.start_seg("s06_example_setup")
        hdr2 = self.make_header("Ví dụ: Trường xoáy F = (−y, x)", "C là đường tròn đơn vị ngược chiều KĐH")
        body2 = left_block([
            ("• Tham số hóa đúng chiều ngược KĐH:", 24, CYAN),
            ("  r(t) = (cos t, sin t),   0 ≤ t ≤ 2π", 26, WHITE),
            ("• Đạo hàm tiếp tuyến:", 24, AMBER),
            ("  r'(t) = (−sin t, cos t)", 27, EMERALD),
            ("• Thay vào trường lực F(x, y) = (−y, x):", 24, WHITE),
            ("  F(r(t)) = (−sin t, cos t)", 27, CYAN),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Trường lực trùng khít vectơ tiếp tuyến!", "Gió luôn thổi đúng 100% theo chiều bạn bước đi.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_example_calc
        self.start_seg("s07_example_calc")
        hdr2 = self.make_header("Tính trọn vẹn công cơ học", "Tích vô hướng siêu gọn!")
        body2 = left_block([
            ("F(r(t)) · r'(t) = (−sin t)² + (cos t)²", 26, CYAN),
            ("                = sin²t + cos²t = 1", 28, AMBER),
            ("Tổng công dọc trọn 1 vòng tròn:", 25, WHITE),
            ("W = ∫₀^{2π} 1 dt = 2π  >  0  ✓", 32, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Công vòng kín ≠ 0!", "Điều này chứng minh trường xoáy (−y, x) KHÔNG phải trường bảo toàn.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_shortcut_conservative
        self.start_seg("s08_shortcut_conservative")
        hdr2 = self.make_header("Mẹo kiểm tra trường bảo toàn", "Bỏ qua mọi tham số hóa trong 5 giây!")
        body2 = left_block([
            ("Trên miền đơn liên D, kiểm tra điều kiện:", 24, WHITE),
            ("∂P / ∂y  =  ∂Q / ∂x  ?", 32, AMBER),
            ("• Nếu BẰNG ⇒ tồn tại hàm thế f với ∇f = F!", 24, EMERALD),
            ("• Công chỉ phụ thuộc 2 đầu mút A → B:", 24, CYAN),
            ("  ∫_C F · dr = f(B) − f(A)   (vòng kín = 0!)", 25, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Định lý cơ bản của tích phân đường!", "Thử với F = (−y, x): ∂P/∂y = −1 ≠ ∂Q/∂x = +1 (không bảo toàn).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_traps
        self.start_seg("s09_traps")
        hdr2 = self.make_header("2 cái bẫy hay mất điểm", "Luôn kiểm tra trước khi thay cận")
        body2 = left_block([
            ("1. Ngược chiều mũi tên của C:", 25, ROSE),
            ("   Đoạn B → A nhưng lại đặt cận từ A đến B ⇒ sai dấu!", 22, WHITE),
            ("2. Nhầm dấu trong dạng tọa độ:", 25, AMBER),
            ("   Viết nhầm ∫ (P dx − Q dy) thành cộng, hoặc sót dấu −", 22, WHITE),
            ("   từ dy = y'(t) dt khi hàm y(t) đang giảm!", 22, GREY_A),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Luôn kiểm chứng điểm đầu r(a) và cuối r(b)!", "Một phép kiểm tra 2 giây giúp loại bỏ hoàn toàn lỗi ngược dấu.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt tích phân đường loại 2", "Luồng xử lý nhanh và chính xác")
        body2 = left_block([
            ("1. Kiểm tra ∂P/∂y = ∂Q/∂x (bảo toàn → f(B) − f(A))", 24, EMERALD),
            ("2. Tham số hóa r(t) đúng chiều mũi tên C", 25, WHITE),
            ("3. Tính tích vô hướng F(r(t)) · r'(t) dt", 25, CYAN),
            ("4. Nhớ: ∫_{−C} F · dr = −∫_C F · dr (đổi dấu!)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cánh cửa sang định lý Green & Stokes!", "Kết nối vi phân trường vectơ với thông lượng và độ xoáy.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
