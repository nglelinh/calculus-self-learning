"""Reel calc-0704-alternating-leibniz-test:
Chuỗi đan dấu — tiêu chuẩn Leibniz, chặn sai số |R_N| ≤ b_{N+1}, hội tụ tuyệt đối vs bán hội tụ.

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
from vo_scripts_calc_0704_alternating_leibniz_test import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0704_leb")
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


class AlternatingLeibnizTest(Scene):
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
        hero = Text("Chuỗi đan dấu\n& Leibniz", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đổi dấu xen kẽ biến chuỗi phân kỳ thành hội tụ!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("1 + 1/2 + 1/3 + ...  =  +∞   (phân kỳ)", font=FONT, font_size=26, color=ROSE)
        h2 = Text("1 − 1/2 + 1/3 − 1/4 + ...  =  ln 2   (hội tụ!)", font=FONT, font_size=26, color=EMERALD)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_leibniz_cond
        self.start_seg("s02_leibniz_cond")
        hdr2 = self.make_header("Tiêu chuẩn Leibniz", "Hai điều kiện cực kỳ gọn gàng")
        b2 = left_block([
            ("Chuỗi:  Σ (−1)ⁿ⁻¹ · bₙ   (với bₙ > 0)", 27, CYAN),
            ("1. Dãy giảm dần:   bₙ₊₁ ≤ bₙ", 27, AMBER),
            ("2. Tiến về 0:      lim (n→∞) bₙ = 0", 27, WHITE),
            ("⇒ Chuỗi đan dấu HỘI TỤ!  ✓", 28, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p2 = self.make_pill("Không cần tính tổng!", "Chỉ cần giảm dần (từ một n₀ nào đó) và về 0.", EMERALD)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_zigzag_geom (visual partial sums oscillating!)
        self.start_seg("s03_zigzag_geom")
        hdr3 = self.make_header("Trực giác con lắc thu hẹp", "Tổng riêng Sₙ kẹp dần giới hạn S")
        ax3 = Axes(
            x_range=[0, 7, 1], y_range=[0.35, 1.15, 0.2],
            x_length=6.0, y_length=3.2,
            tips=False, axis_config={"color": GREY_B, "stroke_width": 1.8},
        ).move_to([0, 1.85, 0])
        vals = [1.0, 0.5, 0.833, 0.583, 0.783, 0.617]
        pts = [ax3.c2p(i + 1, v) for i, v in enumerate(vals)]
        poly = VMobject(color=CYAN, stroke_width=3.5)
        poly.set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, color=AMBER if i % 2 == 0 else ROSE, radius=0.08) for i, p in enumerate(pts)])
        ln2_line = DashedLine(ax3.c2p(0.2, 0.693), ax3.c2p(6.8, 0.693), color=EMERALD, stroke_width=2.4)
        cap3 = Text("S₁=1, S₂=0.5, S₃=0.833... hội tụ về ln 2 ≈ 0.693", font=FONT, font_size=22, color=EMERALD)
        fitw(cap3, 6.9)
        cap3.move_to([0, -0.35, 0])
        b3 = VGroup(ax3, ln2_line, poly, dots, cap3)
        p3 = self.make_pill("S lẻ giảm • S chẵn tăng!", "Hai dãy con kẹp chặt lấy đúng một giới hạn S.", CYAN)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_error_bound
        self.start_seg("s04_error_bound")
        hdr4 = self.make_header("Chặn sai số Leibniz", "Đơn giản nhất trong mọi loại chuỗi")
        b4 = left_block([
            ("Dừng ở tổng riêng thứ N:  S_N", 26, WHITE),
            ("Phần dư còn lại:  R_N = S − S_N", 26, CYAN),
            ("|R_N|  ≤  b_{N+1}", 36, EMERALD),
            ("(nhỏ hơn ngay số hạng bỏ lại đầu tiên!)", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Không cần đạo hàm hay tích phân!", "Chỉ cần nhìn thẳng vào số hạng kế tiếp b_{N+1}.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_error_ex
        self.start_seg("s05_error_ex")
        hdr5 = self.make_header("Ví dụ ước lượng sai số", "Tính ln 2 chính xác đến 0.01")
        b5 = left_block([
            ("Chuỗi:  Σ (−1)ⁿ⁻¹ / n  (bₙ = 1/n)", 26, CYAN),
            ("Yêu cầu:  |R_N| ≤ 1 / (N + 1) < 0.01", 26, AMBER),
            ("⇒ N + 1 > 100   ⇒   N ≥ 100", 28, EMERALD),
            ("Cộng 100 số hạng ⇒ chắc chắn sai số < 0.01!", 24, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Hội tụ khá chậm với 1/n", "Nhưng với 1/n! thì chỉ cần vài số hạng đã siêu sát!", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_abs_vs_cond
        self.start_seg("s06_abs_vs_cond")
        hdr6 = self.make_header("Tuyệt đối vs Bán hội tụ", "Hai cấp độ hội tụ hoàn toàn khác nhau")
        b6 = left_block([
            ("• Hội tụ TUYỆT ĐỐI:", 26, EMERALD),
            ("   Σ |aₙ| hội tụ  (⇒ Σ aₙ tự động hội tụ!)", 24, WHITE),
            ("• BÁN hội tụ (có điều kiện):", 26, AMBER),
            ("   Σ aₙ hội tụ  NHƯNG  Σ |aₙ| phân kỳ!", 24, ROSE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Độ bền khác hẳn nhau!", "Hội tụ tuyệt đối giữ nguyên tổng khi đổi thứ tự cộng.", AMBER)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_two_examples
        self.start_seg("s07_two_examples")
        hdr7 = self.make_header("So sánh 2 chuỗi kinh điển", "Chỉ khác nhau đúng số mũ dưới mẫu")
        b7 = left_block([
            ("1. Σ (−1)ⁿ / n² :", 26, CYAN),
            ("   Σ 1/n² hội tụ (p = 2 > 1) ⇒ TUYỆT ĐỐI ✓", 24, EMERALD),
            ("2. Σ (−1)ⁿ / n :", 26, AMBER),
            ("   Σ 1/n phân kỳ, Leibniz đạt ⇒ BÁN HỘI TỤ!", 24, ROSE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Luôn xét p-series làm mốc!", "p > 1: tuyệt đối  •  0 < p ≤ 1: bán hội tụ.", CYAN)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_leibniz_trap
        self.start_seg("s08_leibniz_trap")
        hdr8 = self.make_header("Hai bẫy dễ mất điểm", "Đừng suy ngược tiêu chuẩn Leibniz!")
        b8 = left_block([
            ("• Bẫy 1: Quên chứng minh bₙ giảm dần", 25, AMBER),
            ("• Bẫy 2: Thấy bₙ không giảm ⇒ kết luận phân kỳ!", 25, ROSE),
            ("SỰ THẬT: Leibniz chỉ là điều kiện ĐỦ!", 26, CYAN),
            ("Chỉ chắc phân kỳ khi lim bₙ ≠ 0!", 26, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Kiểm tra lim bₙ = 0 trước!", "Nếu lim bₙ ≠ 0 ⇒ phân kỳ ngay theo điều kiện cần.", ROSE)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_workflow
        self.start_seg("s09_workflow")
        hdr9 = self.make_header("Quy trình 3 bước chuẩn", "Xử lý gọn mọi bài chuỗi đan dấu")
        b9 = left_block([
            ("1. Kiểm tra lim bₙ = 0  (khác 0 ⇒ phân kỳ!)", 25, ROSE),
            ("2. Xét Σ |aₙ| trước  (hội tụ ⇒ TUYỆT ĐỐI!)", 25, EMERALD),
            ("3. Nếu Σ |aₙ| phân kỳ ⇒ dùng Leibniz", 25, CYAN),
            ("   (đạt ⇒ BÁN HỘI TỤ)", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Đi đúng thứ tự!", "Xét tuyệt đối trước giúp khỏi làm Leibniz thừa.", EMERALD)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Chuỗi đan dấu", "Gọn gàng • Chính xác • Dễ kiểm soát")
        b10 = left_block([
            ("• Leibniz: bₙ > 0, giảm dần, lim bₙ = 0 ⇒ hội tụ", 25, CYAN),
            ("• Sai số dừng ở N:  |R_N| ≤ b_{N+1}", 26, EMERALD),
            ("• Luôn xét Σ |aₙ| trước để phân loại đúng!", 25, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
