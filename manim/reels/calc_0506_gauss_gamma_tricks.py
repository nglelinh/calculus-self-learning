"""Reel calc-0506-gauss-gamma-tricks:
Mẹo tọa độ cực cho tích phân Gauss, thủ thuật Feynman đạo hàm theo tham số, hàm Gamma và cầu nối Γ(½) = √π.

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
from vo_scripts_calc_0506_gauss_gamma_tricks import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0506_ggt")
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


class GaussGammaTricks(Scene):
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
        hero = Text("Tích phân Gauss\n& Hàm Gamma", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tại sao ∫ e^{−x²} dx lại sinh ra √π?", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Mẹo bình phương sang tọa độ cực của Gauss", 24, WHITE),
            ("• Đạo hàm theo tham số & cầu nối Γ(½) = √π", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_polar_trick
        self.start_seg("s02_polar_trick")
        hdr = self.make_header("Mẹo bình phương sang 2D", "Tăng lên 2 chiều để bài toán tự mở khóa!")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Đặt  I = ∫_{−∞}^∞ e^{−x²} dx", 27, WHITE),
            ("• Bình phương lên tích phân kép trên ℝ²:", 24, CYAN),
            ("  I² = ∬_{ℝ²} e^{−(x² + y²)} dx dy", 27, CYAN),
            ("• Chuyển sang tọa độ cực (r ∈ [0, ∞), θ ∈ [0, 2π]):", 23, AMBER),
            ("  I² = ∫₀^{2π} dθ · ∫₀^∞ e^{−r²} · r dr", 26, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill = self.make_pill("Nhân tử Jacobian r là phép màu!", "Thiếu r không làm được — thêm r đổi biến u = r² cực gọn!", EMERALD)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_gauss_result
        self.start_seg("s03_gauss_result")
        hdr2 = self.make_header("Kết quả đẹp nhất giải tích", "Tính trọn vẹn tích phân Gauss")
        body2 = left_block([
            ("• Tích phân theo góc θ:  ∫₀^{2π} dθ = 2π", 25, CYAN),
            ("• Tích phân theo bán kính r (đặt u = r²):", 25, AMBER),
            ("  ∫₀^∞ r e^{−r²} dr = [ −½ e^{−r²} ]₀^∞ = ½", 26, WHITE),
            ("• Nhân lại:", 25, WHITE),
            ("  I² = 2π · ½ = π   ⇒   I = √π  ✓", 30, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Vì e^{−x²} > 0 nên chọn I = +√π!", "Nền tảng chuẩn hóa của phân phối chuẩn trong xác suất.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_gauss_scaled
        self.start_seg("s04_gauss_scaled")
        hdr2 = self.make_header("Công thức Gauss tổng quát", "Mọi hệ số a > 0 trong số mũ")
        body2 = left_block([
            ("Đổi biến  u = √a · x  (dx = du / √a):", 24, GREY_A),
            ("• Toàn trục số ℝ:", 25, CYAN),
            ("  ∫_{−∞}^∞ e^{−ax²} dx  =  √(π / a)", 29, EMERALD),
            ("• Nửa trục [0, ∞) (do hàm chẵn):", 25, AMBER),
            ("  ∫₀^∞ e^{−ax²} dx  =  ½ √(π / a)", 28, CYAN),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Đặt a = 1 / (2σ²):", "Thu được ngay hằng số chuẩn hóa √(2π)·σ của đường cong chuông!", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_feynman_trick
        self.start_seg("s05_feynman_trick")
        hdr2 = self.make_header("Thủ thuật Feynman", "Đạo hàm theo tham số a thay cho từng phần!")
        body2 = left_block([
            ("Bắt đầu từ:  F(a) = ∫_{−∞}^∞ e^{−ax²} dx = √π · a^{−½}", 23, WHITE),
            ("Đạo hàm hai vế theo a:", 25, AMBER),
            ("  F'(a) = ∫_{−∞}^∞ (−x²) e^{−ax²} dx", 26, CYAN),
            ("  = −½ √π · a^{−3/2}", 26, EMERALD),
            ("⇒ ∫_{−∞}^∞ x² e^{−ax²} dx = ½ √(π / a³)  ✓", 26, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Mỗi lần đạo hàm thêm 1 thừa số x²!", "Tạo ra toàn bộ dãy mô men chẵn của phân phối Gauss.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_gamma_def
        self.start_seg("s06_gamma_def")
        hdr2 = self.make_header("Hàm Gamma Γ(s)", "Tổng quát hóa giai thừa ra mọi số thực dương")
        body2 = left_block([
            ("Định nghĩa (với mọi s > 0):", 25, WHITE),
            ("Γ(s) = ∫₀^∞ t^{s−1} e^{−t} dt", 32, CYAN),
            ("• Hội tụ ở t → ∞ nhờ e^{−t} giảm siêu nhanh", 23, EMERALD),
            ("• Hội tụ ở t → 0⁺ vì s > 0 (tức s − 1 > −1)", 23, AMBER),
        ], max_w=7.0, buff=0.36).move_to(card)
        pill2 = self.make_pill("Nhớ đúng số mũ s − 1!", "Đừng nhầm với t^s — đây là quy ước giúp Γ(n+1) = n!.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_gamma_factorial
        self.start_seg("s07_gamma_factorial")
        hdr2 = self.make_header("Tính chất vàng & Giai thừa", "Chứng minh chỉ bằng 1 bước từng phần")
        body2 = left_block([
            ("Tích phân từng phần (u = t^s, dv = e^{−t} dt):", 23, GREY_A),
            ("Γ(s + 1) = s · Γ(s)", 34, EMERALD),
            ("• Giá trị gốc:  Γ(1) = ∫₀^∞ e^{−t} dt = 1", 25, CYAN),
            ("• Với mọi số nguyên dương n:", 25, WHITE),
            ("  Γ(n + 1) = n!   (Γ(2)=1, Γ(3)=2, Γ(4)=6...)", 24, AMBER),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Cầu nối liên tục cho n!", "Nhờ hàm Gamma, ta định nghĩa được cả (1/2)! và (3/2)!.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_gamma_half
        self.start_seg("s08_gamma_half")
        hdr2 = self.make_header("Cầu nối Gauss ↔ Gamma", "Chứng minh Γ(½) = √π trong 3 dòng")
        body2 = left_block([
            ("Γ(½) = ∫₀^∞ t^{−½} e^{−t} dt", 28, CYAN),
            ("Đặt  t = x²   ⇒   dt = 2x dx,   t^{−½} = 1/x:", 24, AMBER),
            ("Γ(½) = ∫₀^∞ (1/x) · e^{−x²} · 2x dx", 26, WHITE),
            ("     = 2 ∫₀^∞ e^{−x²} dx = 2 · (½√π) = √π  ✓", 26, EMERALD),
        ], max_w=7.0, buff=0.36).move_to(card)
        pill2 = self.make_pill("Một giá trị — cả họ nửa nguyên!", "Suy ra ngay Γ(3/2) = ½√π,  Γ(5/2) = ¾√π!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_gamma_workflow
        self.start_seg("s09_gamma_workflow")
        hdr2 = self.make_header("Mẹo đổi biến đưa về Gamma", "Dạng ∫₀^∞ x^p · e^{−a x^q} dx")
        body2 = left_block([
            ("Quy tắc 1 bước đặt biến:", 26, AMBER),
            ("Đặt  t = a · x^q   ⇒   số mũ e^{−t} xuất hiện!", 25, CYAN),
            ("• Tính x = (t/a)^{1/q} và dx = (1/q)a^{−1/q} t^{1/q−1} dt", 22, WHITE),
            ("• Thu gọn trực tiếp về hằng số × Γ((p + 1) / q)", 24, EMERALD),
            ("Ví dụ: ∫₀^∞ x³ e^{−x²} dx = ½ Γ(2) = ½!", 25, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Nhanh hơn từng phần nhiều lần!", "Hầu hết tích phân mũ trên [0, ∞) đều gói gọn trong 1 dòng Gamma.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Bộ ba Gauss – Feynman – Gamma", "Những công cụ kinh điển nhất giải tích")
        body2 = left_block([
            ("• Gauss:   ∫_{−∞}^∞ e^{−ax²} dx = √(π / a)", 25, CYAN),
            ("• Feynman: đạo hàm theo a sinh thừa số x²", 25, AMBER),
            ("• Gamma:   Γ(s + 1) = s·Γ(s),  Γ(n + 1) = n!", 25, WHITE),
            ("• Cầu nối: Γ(½) = √π", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Từ giải tích đến xác suất & vật lý!", "Xương sống của thống kê, cơ học lượng tử và phương trình vi phân.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
