"""Reel calc-0204-leibniz-linear-approx:
Đạo hàm cấp cao, quy tắc Leibniz cho tích (u·v)^(n) và xấp xỉ tuyến tính tính nhẩm căn bậc hai.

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
from vo_scripts_calc_0204_leibniz_linear_approx import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0204_lbn")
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


class LeibnizLinearApprox(Scene):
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
        hero = Text("Xấp xỉ tuyến tính &\nQuy tắc Leibniz", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Nhẩm √4.04 trong 3 giây + Đạo hàm cấp 100!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f(x₀ + Δx) ≈ f(x₀) + f′(x₀)·Δx", font=FONT, font_size=30, color=EMERALD)
        fitw(h1, 7.1)
        h2 = Text("Và tuyệt chiêu (u·v)^(n) rút gọn trong 30 giây!", font=FONT, font_size=24, color=ROSE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        # s02_linear_formula
        self.start_seg("s02_linear_formula")
        hdr = self.make_header("Xấp xỉ tuyến tính", "Thay đường cong bằng tiếp tuyến")
        card = self.make_card(h=5.2, y=1.35)
        ax = Axes(x_range=[0, 5, 1], y_range=[0, 3, 1], x_length=5.6, y_length=3.1,
                  axis_config={"color": GREY_B, "stroke_width": 2}).move_to([0, 1.85, 0])
        curve = ax.plot(lambda x: (x ** 0.5), x_range=[0.1, 4.9], color=CYAN, stroke_width=4)
        tan_line = ax.plot(lambda x: 2.0 + 0.25 * (x - 4.0), x_range=[1.5, 4.9], color=AMBER, stroke_width=3.5)
        pt = Dot(ax.c2p(4.0, 2.0), color=EMERALD, radius=0.09)
        cap = Text("Quanh x₀ = 4: tiếp tuyến ôm sát đường cong √x", font=FONT, font_size=22, color=EMERALD)
        fitw(cap, 6.8)
        cap.move_to([0, -0.45, 0])
        body = VGroup(ax, curve, tan_line, pt, cap)
        pill = self.make_pill("Công thức tiếp tuyến", "f(x₀ + Δx) ≈ f(x₀) + f′(x₀)·Δx", stroke=CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_sqrt_example
        self.start_seg("s03_sqrt_example")
        hdr2 = self.make_header("Nhẩm √4.04 không cần máy", "Chọn mốc đẹp x₀ = 4 gần 4.04")
        b3 = left_block([
            ("• Hàm số:  f(x) = √x", 28, CYAN),
            ("• Điểm gốc đẹp:  x₀ = 4  ⇒  f(4) = 2", 26, WHITE),
            ("• Bước nhảy nhỏ:  Δx = +0.04", 26, AMBER),
            ("• Đạo hàm:  f′(x) = 1 / (2√x)", 26, WHITE),
            ("⇒ f′(4) = 1 / 4 = 0.25", 28, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Luôn chọn mốc x₀ tính nhẩm được!", "Với √4.04 chọn 4; với √9.06 chọn 9.", stroke=AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b3), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b3, pill2
        self.end_seg()

        # s04_sqrt_result
        self.start_seg("s04_sqrt_result")
        hdr2 = self.make_header("Kết quả chính xác kinh ngạc", "Sai số chỉ cỡ 2 phần triệu!")
        b4 = left_block([
            ("√4.04  ≈  f(4) + f′(4) · Δx", 28, CYAN),
            ("       =  2 + 0.25 × 0.04", 28, AMBER),
            ("       =  2.01 ✓", 34, EMERALD),
            ("Giá trị thật:  2.00997512...", 25, WHITE),
            ("Độ lệch:  0.000025  (chỉ 0.0012%!)", 25, ROSE),
        ]).move_to(card)
        pill2 = self.make_pill("Tốc độ nhẩm 3 giây!", "Cực hữu ích trong vật lý, kỹ thuật và trắc nghiệm.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b4), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b4, pill2
        self.end_seg()

        # s05_higher_deriv
        self.start_seg("s05_higher_deriv")
        hdr2 = self.make_header("Đạo hàm cấp cao", "Các mẫu lặp chu kỳ quen thuộc")
        b5 = left_block([
            ("• (e^(ax))^(n)  =  aⁿ · e^(ax)", 27, CYAN),
            ("• (sin x)^(n)   =  sin(x + nπ/2)", 27, AMBER),
            ("• (cos x)^(n)   =  cos(x + nπ/2)", 27, AMBER),
            ("• (1 / x)^(n)   =  (−1)ⁿ · n! / x^(n+1)", 26, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Đừng tính tay từng bậc!", "Tính 3–4 bậc đầu để nhìn ngay quy luật tổng quát.", stroke=CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b5), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b5, pill2
        self.end_seg()

        # s06_leibniz_rule
        self.start_seg("s06_leibniz_rule")
        hdr2 = self.make_header("Quy tắc Leibniz cho tích", "Giống hệt khai triển nhị thức Newton!")
        b6 = left_block([
            ("(u · v)^(n)  =  Σ (k=0..n)  C(n, k) · u^(k) · v^(n−k)", 26, CYAN),
            ("Khai triển 3 số hạng đầu:", 24, WHITE),
            ("= u·v^(n) + n·u′·v^(n−1) + C(n,2)·u″·v^(n−2) + ...", 24, AMBER),
            ("Quy ước:  u^(0) = u,  v^(0) = v", 24, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Dễ thuộc tuyệt đối!", "Chỉ thay (a + b)ⁿ thành tổng các bậc đạo hàm u^(k) v^(n−k).", stroke=AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b6), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b6, pill2
        self.end_seg()

        # s07_leibniz_trick
        self.start_seg("s07_leibniz_trick")
        hdr2 = self.make_header("Bí kíp chọn u và v", "Đưa đa thức vào vị trí u!")
        b7 = left_block([
            ("Bài toán:  Tính (x² · e^x)^(100)", 28, CYAN),
            ("Chọn  u = x²   và   v = e^x:", 27, AMBER),
            ("• u^(0) = x²,   u′ = 2x,   u″ = 2", 26, EMERALD),
            ("• u^(k) = 0   với MỌI k ≥ 3!  (cắt cụt sạch!)", 26, ROSE),
            ("• v^(m) = e^x   với mọi m ≥ 0", 26, WHITE),
        ]).move_to(card)
        pill2 = self.make_pill("Từ 101 số hạng ⇒ còn đúng 3!", "Luôn đặt đa thức bậc thấp là u để tổng tự cụt đuôi.", stroke=ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b7), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b7, pill2
        self.end_seg()

        # s08_leibniz_calc
        self.start_seg("s08_leibniz_calc")
        hdr2 = self.make_header("Chốt đáp số trong 30 giây", "Thay k = 0, 1, 2 vào Leibniz")
        b8 = left_block([
            ("(x² e^x)^(100) =", 27, WHITE),
            ("  C(100,0)·x²·e^x  +  C(100,1)·2x·e^x", 25, CYAN),
            ("  +  C(100,2)·2·e^x", 25, AMBER),
            ("Vì C(100,2) = 100×99 / 2 = 4950:", 24, GREY_B),
            ("= (x² + 200x + 9900) · e^x ✓", 29, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Nhanh gọn không tì vết!", "Cách làm y hệt cho x³·sin x hay x²·ln x.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b8), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b8, pill2
        self.end_seg()

        # s09_error_bound
        self.start_seg("s09_error_bound")
        hdr2 = self.make_header("Sai số của xấp xỉ tuyến tính", "Vai trò của đạo hàm cấp 2 f″")
        b9 = left_block([
            ("Công thức sai số Lagrange bậc 2:", 25, WHITE),
            ("|E|  =  |f(x₀ + Δx) − L(x₀ + Δx)|", 26, CYAN),
            ("     ≤  ½ · max|f″(c)| · (Δx)²", 28, AMBER),
            ("• Δx giảm 10 lần ⇒ sai số giảm 100 lần!", 25, EMERALD),
            ("• Đồ thị càng phẳng (|f″| nhỏ) ⇒ càng chính xác!", 25, ROSE),
        ]).move_to(card)
        pill2 = self.make_pill("Mối liên kết tự nhiên!", "Đạo hàm cấp 1 dựng tiếp tuyến; cấp 2 đo độ lệch.", stroke=CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b9), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b9, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết Cấp cao & Tuyến tính", "3 công cụ cốt lõi cần nhớ")
        b10 = left_block([
            ("1. Xấp xỉ tuyến tính: f(x₀+Δx) ≈ f(x₀) + f′(x₀)·Δx", 25, CYAN),
            ("2. Quy tắc Leibniz: giống nhị thức Newton, đặt u = đa thức", 25, EMERALD),
            ("3. Sai số tuyến tính cỡ ½ |f″|·(Δx)² — cực nhỏ khi Δx nhỏ", 25, AMBER),
        ], buff=0.45).move_to(card)
        self.play(FadeOut(pill), run_time=0.6)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b10), run_time=1.4)
        hdr, body = hdr2, b10
        self.end_seg()

        rem_floor = 183.0 - float(self.renderer.time)
        if rem_floor > 0.1:
            self.wait(rem_floor)
        self._save_cues()
        self.wait(0.8)
