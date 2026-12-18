"""Reel calc-0404-antiderivative-ivp:
Ý nghĩa +C, bẫy miền rời rạc 1/x, 5 công thức lõi, bài toán giá trị đầu (IVP) và tự kiểm tra bằng đạo hàm ngược.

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
from vo_scripts_calc_0404_antiderivative_ivp import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0404_ivp")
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


class AntiderivativeIVP(Scene):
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
        hero = Text("Nguyên hàm &\nBài toán giá trị đầu", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Bí mật của hằng số +C và cách khóa chặt nó!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Họ đường cong song song & bẫy miền rời rạc", 24, WHITE),
            ("• 3 bước giải IVP và mẹo đạo hàm ngược kiểm chứng", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_definition
        self.start_seg("s02_definition")
        hdr = self.make_header("Định nghĩa nguyên hàm", "Phép toán ngược lại của đạo hàm")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Hàm F là nguyên hàm của f trên khoảng I nếu:", 24, WHITE),
            ("F'(x) = f(x)   với mọi x ∈ I", 30, CYAN),
            ("• Tập hợp tất cả các nguyên hàm (tích phân bất định):", 23, AMBER),
            ("  ∫ f(x) dx  =  F(x) + C", 30, EMERALD),
            ("• Đạo hàm của ∫ f(x) dx luôn trả về đúng f(x)!", 23, GREY_A),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Không phải 1 hàm duy nhất!", "Tích phân bất định là CẢ MỘT HỌ vô số hàm số.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_parallel_curves
        self.start_seg("s03_parallel_curves")
        hdr2 = self.make_header("Ý nghĩa hình học của +C", "Vì sao các nguyên hàm song song với nhau?")
        body2 = left_block([
            ("Giả sử F'(x) = G'(x) trên khoảng liên thông I:", 24, WHITE),
            ("⇒  (F − G)'(x) = 0   với mọi x ∈ I", 27, CYAN),
            ("⇒  F(x) − G(x) = C   (hằng số C ∈ ℝ)", 27, EMERALD),
            ("• Đổi C chỉ dịch đồ thị lên/xuống theo trục Oy", 24, AMBER),
            ("• Độ dốc tiếp tuyến tại cùng x₀ không hề đổi!", 24, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Cả họ đường cong song song!", "C điều chỉnh độ cao, còn đạo hàm f giữ nguyên hình dáng.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_domain_trap
        self.start_seg("s04_domain_trap")
        hdr2 = self.make_header("Bẫy miền rời rạc", "Một hằng số C duy nhất KHÔNG đủ khi miền bị đứt!")
        body2 = left_block([
            ("Xét hàm  f(x) = 1 / x  trên  ℝ \\ {0}:", 26, WHITE),
            ("• Miền gồm 2 khoảng rời: (−∞, 0) và (0, +∞)", 24, AMBER),
            ("• Nguyên hàm tổng quát thật sự là:", 24, CYAN),
            ("  F(x) = ln|x| + C₁   khi x > 0", 26, EMERALD),
            ("  F(x) = ln|x| + C₂   khi x < 0", 26, ROSE),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Đừng quên dấu trị tuyệt đối!", "Viết ln(x) sẽ mất hẳn nhánh x < 0 — phải viết ln|x|.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_core_table
        self.start_seg("s05_core_table")
        hdr2 = self.make_header("5 công thức nguyên hàm lõi", "Thuộc lòng như bảng cửu chương!")
        body2 = left_block([
            ("1. ∫ xⁿ dx  =  xⁿ⁺¹ / (n + 1) + C   (n ≠ −1)", 25, CYAN),
            ("2. ∫ (1/x) dx  =  ln|x| + C", 25, EMERALD),
            ("3. ∫ eˣ dx  =  eˣ + C", 25, AMBER),
            ("4. ∫ sin(x) dx  =  −cos(x) + C   (chú ý dấu −!)", 25, ROSE),
            ("5. ∫ cos(x) dx  =  sin(x) + C", 25, WHITE),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill2 = self.make_pill("Ngoại lệ hay quên nhất: n = −1!", "Không được chia cho 0 — phải rẽ sang ln|x| + C.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_linearity
        self.start_seg("s06_linearity")
        hdr2 = self.make_header("Tính chất tuyến tính", "Được tách gì và KHÔNG được tách gì?")
        body2 = left_block([
            ("• ĐƯỢC tách cộng, trừ & kéo hằng số ra ngoài:", 24, EMERALD),
            ("  ∫ [αf(x) + βg(x)] dx = α∫ f(x) dx + β∫ g(x) dx", 23, WHITE),
            ("• TUYỆT ĐỐI KHÔNG tách tích hay thương:", 24, ROSE),
            ("  ∫ f(x)·g(x) dx  ≠  (∫ f dx) · (∫ g dx)   ✗", 24, ROSE),
            ("  ∫ [f(x)/g(x)] dx  ≠  (∫ f dx) / (∫ g dx)   ✗", 24, ROSE),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Gặp tích/thương dùng gì?", "Đổi biến u-sub, tách phân thức, hoặc tích phân từng phần!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_ivp_steps
        self.start_seg("s07_ivp_steps")
        hdr2 = self.make_header("Bài toán giá trị đầu (IVP)", "3 bước khóa chặt 1 đường cong duy nhất")
        body2 = left_block([
            ("Cho:  y' = f(x)  và điều kiện đầu  y(x₀) = y₀", 25, AMBER),
            ("1. Tìm họ nguyên hàm tổng quát:  y = F(x) + C", 25, WHITE),
            ("2. Thay (x₀, y₀) để giải ra C = y₀ − F(x₀)", 25, CYAN),
            ("3. Viết lại nghiệm duy nhất:  y = F(x) + y₀ − F(x₀)", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Điều kiện đầu ghim đồ thị!", "Trong vô số đường cong song song, chỉ 1 đường đi qua (x₀, y₀).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_ivp_example
        self.start_seg("s08_ivp_example")
        hdr2 = self.make_header("Ví dụ: Chuyển động rơi tự do", "2 lần lấy nguyên hàm + 2 điều kiện đầu")
        body2 = left_block([
            ("Gia tốc không đổi:  a(t) = v'(t) = −g", 26, ROSE),
            ("• Tích phân 1 (với v(0) = v₀):", 24, WHITE),
            ("  v(t) = −gt + v₀", 28, CYAN),
            ("• Tích phân 2 (với y(0) = h₀):", 24, WHITE),
            ("  y(t) = −½ gt² + v₀t + h₀  ✓", 28, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Vật lý sinh ra từ giải tích!", "Công thức ném thẳng đứng quen thuộc chính là 2 bước IVP.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_check_rule
        self.start_seg("s09_check_rule")
        hdr2 = self.make_header("Mẹo tự kiểm tra đúng 100%", "Không bao giờ mất điểm oan vì sai dấu!")
        body2 = left_block([
            ("Sau khi tìm ra đáp án  F(x) + C:", 25, WHITE),
            ("Hãy lấy đạo hàm ngược lại  d/dx [ F(x) + C ]", 26, AMBER),
            ("• Khớp từng hệ số và dấu với f(x)  ⇒  ĐÚNG ✓", 25, EMERALD),
            ("• Lệch dấu (−sin vs +sin) hoặc lệch hệ số  ⇒  SỬA NGAY!", 23, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đạo hàm dễ hơn nguyên hàm gấp 5 lần!", "Dành 5 giây đạo hàm ngược để đảm bảo điểm tuyệt đối.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt nguyên hàm & IVP", "4 nguyên tắc giữ trọn điểm")
        body2 = left_block([
            ("1. Luôn ghi +C (riêng từng khoảng nếu miền rời rạc)", 24, WHITE),
            ("2. Nhớ trị tuyệt đối ln|x| và dấu trừ của ∫ sin x dx", 24, CYAN),
            ("3. Thay điều kiện đầu (x₀, y₀) để khóa hằng số C", 24, AMBER),
            ("4. Luôn đạo hàm ngược để tự kiểm chứng kết quả", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cầu nối sang tích phân xác định!", "Kết hợp với công thức Newton–Leibniz để tính diện tích chính xác.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
