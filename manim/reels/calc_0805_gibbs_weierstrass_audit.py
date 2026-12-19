"""Reel calc-0805-gibbs-weierstrass-audit:
Hội tụ từng điểm vs hội tụ đều, Weierstrass M-test, đổi dấu lim với tích phân/đạo hàm và hiện tượng Gibbs.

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
from vo_scripts_calc_0805_gibbs_weierstrass_audit import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0805_gwa")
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


class GibbsWeierstrassAudit(Scene):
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
        hero = Text("Hội tụ đều, M-test\n& Hiện tượng Gibbs", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Cộng nghìn sóng sin vẫn còn gai nhọn ~9%!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Vì sao giới hạn dãy hàm liên tục có thể đứt gãy?", 24, WHITE),
            ("• Khi nào được đổi lim với ∫ và đạo hàm?", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_pointwise_trap
        self.start_seg("s02_pointwise_trap")
        hdr = self.make_header("Bẫy hội tụ từng điểm", "Ví dụ kinh điển: f_n(x) = xⁿ trên [0, 1]")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với mọi n, hàm f_n(x) = xⁿ đều LIÊN TỤC.", 24, WHITE),
            ("• Nếu 0 ≤ x < 1:  lim xⁿ = 0", 26, CYAN),
            ("• Nếu x = 1:      lim 1ⁿ = 1", 26, AMBER),
            ("⇒ Hàm giới hạn f(x) bị NHẢY BẬC tại x = 1!", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Hội tụ từng điểm KHÔNG giữ tính liên tục!", "Mỗi điểm x có một tốc độ tiến về giới hạn khác nhau.", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_uniform_tube
        self.start_seg("s03_uniform_tube")
        hdr2 = self.make_header("Hội tụ đều là gì?", "Một cái ống bề rộng 2ε bao quanh f(x)")
        body2 = left_block([
            ("Định nghĩa qua chuẩn cực đại (sup-norm):", 24, WHITE),
            ("sup_{x ∈ D} | f_n(x) − f(x) |  →  0", 28, CYAN),
            ("• Một chỉ số N(ε) duy nhất dùng cho MỌI x ∈ D!", 24, EMERALD),
            ("• Đồ thị f_n nằm gọn trong [ f(x)−ε, f(x)+ε ]", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hội tụ đều mạnh hơn từng điểm!", "Với xⁿ trên [0, 1]: sup |xⁿ − f(x)| = 1 ↛ 0 (không đều!).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_m_test
        self.start_seg("s04_m_test")
        hdr2 = self.make_header("Tiêu chuẩn Weierstrass M-test", "Vũ khí nhanh nhất cho chuỗi hàm ∑ u_n(x)")
        body2 = left_block([
            ("Tìm hằng số M_n ≥ 0 (không phụ thuộc x) sao cho:", 23, WHITE),
            ("1.  | u_n(x) | ≤ M_n   với mọi x ∈ D", 26, CYAN),
            ("2.  Chuỗi số  ∑ M_n  hội tụ", 26, AMBER),
            ("⇒ ∑ u_n(x) hội tụ ĐỀU và tuyệt đối trên D!", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không cần biết trước hàm tổng!", "Ví dụ: ∑ sin(nx)/n² bị chặn bởi M_n = 1/n² (hội tụ).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_swap_limits
        self.start_seg("s05_swap_limits")
        hdr2 = self.make_header("Đổi thứ tự phép toán", "Đặc quyền của hội tụ đều")
        body2 = left_block([
            ("Nếu f_n → f ĐỀU trên [a, b] và f_n liên tục:", 24, WHITE),
            ("• Hàm giới hạn f(x) chắc chắn LIÊN TỤC ✓", 25, EMERALD),
            ("• Đổi được giới hạn và tích phân:", 24, CYAN),
            ("  lim_{n→∞} ∫_a^b f_n(x) dx  =  ∫_a^b f(x) dx", 26, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tương tự với chuỗi hàm!", "Được lấy tích phân từng số hạng khi chuỗi hội tụ đều.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_derivative_caution
        self.start_seg("s06_derivative_caution")
        hdr2 = self.make_header("Cẩn thận với đạo hàm!", "Hội tụ đều của f_n là chưa đủ")
        body2 = left_block([
            ("Xét ví dụ:  f_n(x) = sin(nx) / n", 27, CYAN),
            ("• |f_n(x)| ≤ 1/n → 0  (hội tụ ĐỀU về 0!)", 24, EMERALD),
            ("• Nhưng  f_n'(x) = cos(nx)  (dao động, KHÔNG hội tụ!)", 23, ROSE),
            ("Điều kiện đủ:  f_n'  phải hội tụ ĐỀU!", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đạo hàm khuếch đại dao động cao tần!", "Chính dãy đạo hàm f_n' cần có chuẩn cực đại tiến về 0.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_square_wave
        self.start_seg("s07_square_wave")
        hdr2 = self.make_header("Chuỗi Fourier sóng vuông", "Lắp ghép sóng vuông từ các sóng sin lẻ")
        body2 = left_block([
            ("Sóng vuông lẻ:  f(x) = +1 (0<x<π),  −1 (−π<x<0)", 23, WHITE),
            ("Chỉ gồm các hài bậc lẻ (cos đều bằng 0):", 24, CYAN),
            ("S_N(x) = (4/π) · [ sin(x) + sin(3x)/3", 25, EMERALD),
            ("                 + sin(5x)/5 + … + sin((2N−1)x)/(2N−1) ]", 22, EMERALD),
        ], max_w=7.0, buff=0.36).move_to(card)
        pill2 = self.make_pill("Hệ số giảm chậm theo 1/k!", "Càng nhiều số hạng, thân sóng càng phẳng nhưng góc càng sắc.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_gibbs_phenomenon
        self.start_seg("s08_gibbs_phenomenon")
        hdr2 = self.make_header("Hiện tượng Gibbs", "Cái gai vọt lố không chịu biến mất")
        body2 = left_block([
            ("Tại sát điểm nhảy bậc x = 0:", 25, WHITE),
            ("• Độ cao đỉnh sóng tiến về:  (2/π) ∫₀^π (sin t / t) dt", 24, CYAN),
            ("• Giá trị xấp xỉ:  ≈ 1.179  (cao hơn mức +1!)", 25, AMBER),
            ("• So với bước nhảy Δ = 2:  0.179 / 2 ≈ 8.95%!", 26, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dù N = 10 hay N = 10 triệu!", "Đỉnh vọt lố ~9% chỉ bị ép sát vào x = 0 chứ không triệt tiêu.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_why_gibbs
        self.start_seg("s09_why_gibbs")
        hdr2 = self.make_header("Bản chất giải tích của Gibbs", "Hai mảnh ghép khớp nhau hoàn hảo")
        body2 = left_block([
            ("• Mỗi tổng riêng S_N(x) là hàm LIÊN TỤC.", 25, WHITE),
            ("• Sóng vuông f(x) bị GIÁN ĐOẠN tại x = 0, ±π.", 25, ROSE),
            ("⇒ S_N KHÔNG THỂ hội tụ đều gần điểm nhảy!", 25, AMBER),
            ("• Trên miền cách xa điểm nhảy: vẫn hội tụ đều ✓", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nguyên nhân gây 'ringing' trong xử lý ảnh!", "Khi nén JPEG/âm thanh cắt cụt tần số cao sẽ xuất hiện viền giả.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết nhanh", "3 điều cần nhớ về hội tụ hàm")
        body2 = left_block([
            ("1. Từng điểm ≠ Đều (giữ liên tục cần đều).", 25, CYAN),
            ("2. Weierstrass M-test: |u_n| ≤ M_n & ∑M_n < ∞.", 25, EMERALD),
            ("3. Đổi lim với đạo hàm đòi hỏi f_n' hội tụ đều.", 25, AMBER),
            ("4. Gibbs (~8.95%) tại bước nhảy sóng vuông.", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Phân tích hàm chặt chẽ & trực quan!", "Biết rõ khi nào được đổi thứ tự lim để tránh bẫy tính toán.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
