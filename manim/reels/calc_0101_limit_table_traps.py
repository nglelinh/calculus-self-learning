"""Reel calc-0101-limit-table-traps:
Trực giác giới hạn: lân cận ≠ tại điểm, bẫy bảng số & làm tròn, trái = phải và 3 kiểu không tồn tại.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0101_limit_table_traps import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0101_ltt")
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


class LimitTableTraps(Scene):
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
        self._cues.append({"id": seg_id, "start": t, "end": round(t + dur, 3), "vtt": self._vtt_map.get(seg_id, "")})
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float | None = None):
        p = self._auto_pad if pad is None else pad
        rem = (self._seg_dur + p) - (float(self.renderer.time) - self._seg_start)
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
        return VGroup(box, VGroup(m, s).arrange(DOWN, buff=0.14).move_to(box))

    def construct(self):
        self._load_timeline()
        add_bg(self)
        self.add(Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42))

        self.start_seg("s01_hook")
        hero = Text("Trực giác giới hạn\n& Bẫy bảng số", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đồ thị bị thủng lỗ vẫn có giới hạn đẹp!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Giới hạn gần a hoàn toàn khác giá trị f(a)", 24, WHITE),
            ("• Bẫy dao động, làm tròn & 3 kiểu không tồn tại", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_near_not_at")
        hdr = self.make_header("Lân cận a ≠ Tại điểm a", "Luật vàng số 1 của khái niệm giới hạn")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Ý nghĩa của   lim_{x→a} f(x) = L :", 26, WHITE),
            ("• Khi x tiến rất sát a (nhưng  x ≠ a )", 25, CYAN),
            ("  thì f(x) tiến rất sát về số L.", 25, EMERALD),
            ("• Giá trị f(a) có thể khác L hoặc không tồn tại!", 23, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Che đúng điểm x = a lại bằng ngón tay!", "Vẫn đọc được chính xác giới hạn từ xung quanh.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_hole_example", "Ví dụ: Lỗ thủng khả khử", "Tại x = 2 bị chia cho 0 nhưng giới hạn = 4", [
                ("Xét hàm   f(x) = (x² − 4) / (x − 2):", 26, WHITE),
                ("• Tại x = 2: không xác định (dạng 0/0)!", 24, ROSE),
                ("• Với mọi x ≠ 2:  f(x) = x + 2", 26, CYAN),
                ("⇒   lim_{x→2} f(x)  =  2 + 2  =  4 !", 28, EMERALD),
            ], "Giản ước (x − 2) hợp lệ vì x ≠ 2!", "Đồ thị là đường thẳng y = x + 2 bị đục 1 lỗ tại (2, 4).", EMERALD),
            ("s04_table_trap", "Bẫy bảng số #1: Dao động", "Đừng tin mù quáng vài điểm thử trên máy!", [
                ("Xét hàm   f(x) = sin( 1 / x )   khi x → 0:", 25, WHITE),
                ("• Chọn x = 1/(kπ):  máy báo f(x) = 0, 0, 0…!", 23, ROSE),
                ("• Nhưng chọn x = 2/(4k+1)π:  f(x) = +1 !", 23, CYAN),
                ("• Chọn x = 2/(4k+3)π:        f(x) = −1 !", 23, AMBER),
            ], "Dao động vô hạn giữa [−1, +1]!", "Bảng số chỉ lấy mẫu rời rạc nên có thể bỏ lỡ dao động.", ROSE),
            ("s05_cancel_trap", "Bẫy bảng số #2: Làm tròn số", "Sai số dấu phẩy động đánh lừa máy tính", [
                ("Xét  g(x) = (1 − cos x) / x²   khi x → 0:", 24, WHITE),
                ("• Giới hạn đúng giải tích:  L = 1/2 = 0.5", 25, EMERALD),
                ("• Thử x = 10⁻⁸ trên float64:", 24, CYAN),
                ("  cos(10⁻⁸) ≈ 1.0  ⇒  máy báo g = 0.0 (SAI!)", 23, ROSE),
            ], "Không bao giờ dùng x quá bé để thử bảng!", "Dưới ngưỡng 10⁻⁸ hiện tượng triệt tiêu chữ số phá hỏng kết quả.", ROSE),
            ("s06_one_sided", "Giới hạn một phía", "Trái và Phải phải gặp nhau cùng 1 điểm", [
                ("Định lý tương đương cốt lõi:", 25, WHITE),
                ("  lim_{x→a} f(x) = L", 28, CYAN),
                ("  ⇔  lim_{x→a⁻} f(x) = lim_{x→a⁺} f(x) = L", 24, EMERALD),
                ("• Nếu trái ≠ phải ⇒ KHÔNG tồn tại lim tại a!", 23, ROSE),
            ], "Ví dụ: hàm sgn(x) tại 0 (trái −1, phải +1).", "Mọi hàm ghép mảnh đều phải tách kiểm tra 2 phía!", CYAN),
            ("s07_vertical_asym", "Bùng nổ vô cực (±∞)", "Tiệm cận đứng không phải giới hạn hữu hạn", [
                ("Xét hàm   f(x) = 1 / x²   khi x → 0:", 26, WHITE),
                ("• x = ±0.1   ⇒  f(x) = 100", 24, CYAN),
                ("• x = ±0.01  ⇒  f(x) = 10,000", 24, AMBER),
                ("• Viết  lim_{x→0} (1/x²) = +∞  (không hữu hạn!)", 24, ROSE),
            ], "Ký hiệu +∞ chỉ mô tả xu hướng tăng vô hạn!", "Định nghĩa chặt chẽ đòi hỏi L phải là một SỐ THỰC hữu hạn.", AMBER),
            ("s08_three_failures", "3 kiểu giới hạn không tồn tại", "Nhận diện ngay trên đồ thị", [
                ("1) Bước nhảy (Jump):  trái ≠ phải (vd: sgn x).", 24, CYAN),
                ("2) Vô cực (Unbounded): vọt lên ±∞ (vd: 1/x²).", 24, AMBER),
                ("3) Dao động (Oscillation): không ổn định", 24, ROSE),
                ("   (vd: sin(1/x) khi x → 0).", 23, WHITE),
            ], "Gặp 1 trong 3 kiểu ⇒ kết luận DNE ngay!", "DNE = Does Not Exist (không tồn tại giới hạn).", ROSE),
            ("s09_speed_idea", "Vì sao giới hạn lại vĩ đại?", "Giải phóng toán học khỏi phép chia 0/0", [
                ("• Vận tốc trung bình trên [t₀, t]:", 25, WHITE),
                ("    v_TB = [ s(t) − s(t₀) ] / ( t − t₀ )", 25, CYAN),
                ("• Cho t → t₀ (không chạm t₀!):", 24, EMERALD),
                ("    v(t₀) = lim_{t→t₀} v_TB  =  đạo hàm s'(t₀)!", 24, AMBER),
            ], "Cây cầu nối hình học tĩnh và chuyển động!", "Toàn bộ vi phân và tích phân đều xây trên khái niệm lim.", EMERALD),
            ("s10_summary", "Tổng kết trực giác giới hạn", "4 điều khắc cốt ghi tâm", [
                ("• Chỉ quan tâm x gần a (x ≠ a), bỏ qua f(a).", 24, CYAN),
                ("• Cảnh giác bẫy dao động & làm tròn bảng số.", 24, ROSE),
                ("• lim tồn tại ⇔ lim trái = lim phải = L ∈ ℝ.", 24, EMERALD),
                ("• 3 kiểu DNE: nhảy bước, vô cực, dao động.", 24, AMBER),
            ], "Bước kế tiếp: định nghĩa chặt chẽ ε–δ!", "Biến trực giác 'gần bao nhiêu tùy ý' thành công thức thép.", EMERALD),
        ]
        for sid, title, sub_s, lines, p_main, p_sub, p_col in slides:
            self.start_seg(sid)
            hdr2 = self.make_header(title, sub_s)
            body2 = left_block(lines, max_w=7.0, buff=0.38).move_to(card)
            pill2 = self.make_pill(p_main, p_sub, p_col)
            self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.45)
            hdr, body, pill = hdr2, body2, pill2
            self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
