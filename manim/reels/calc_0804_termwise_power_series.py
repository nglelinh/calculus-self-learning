"""Reel calc-0804-termwise-power-series:
Đạo hàm và tích phân từng số hạng chuỗi lũy thừa — bán kính R giữ nguyên, biên có thể đổi.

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
from vo_scripts_calc_0804_termwise_power_series import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0804_trm")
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


class TermwisePowerSeries(Scene):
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
        hero = Text("Đạo hàm & Tích phân\ntừng số hạng", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Sinh chuỗi ln(1+x), arctan(x) trong 2 dòng!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f(x) = Σ aₙ xⁿ   (|x| < R)", font=FONT, font_size=30, color=CYAN)
        h2 = Text("Bán kính R giữ nguyên • Biên ±R có thể đổi!", font=FONT, font_size=24, color=AMBER)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_core_theorem
        self.start_seg("s02_core_theorem")
        hdr2 = self.make_header("Định lý vàng chuỗi lũy thừa", "Xử lý như đa thức trong (−R, R)")
        b2 = left_block([
            ("Cho  f(x) = Σ (n≥0) aₙ xⁿ   với |x| < R:", 25, WHITE),
            ("• Đạo hàm:   f′(x) = Σ (n≥1) n·aₙ xⁿ⁻¹", 26, CYAN),
            ("• Tích phân: ∫ f(x) dx = C + Σ aₙ xⁿ⁺¹ / (n + 1)", 24, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p2 = self.make_pill("Không cần dùng công thức Taylor!", "Đạo hàm/tích phân thẳng từng số hạng siêu nhanh.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_radius_same
        self.start_seg("s03_radius_same")
        hdr3 = self.make_header("Bán kính R không đổi!", "Nhưng 2 đầu mút ±R thì phải kiểm tra lại")
        b3 = left_block([
            ("• R(f′)  =  R(f)  =  R(∫ f)", 30, EMERALD),
            ("• Khoảng mở (−R, R) giữ nguyên 100%", 25, CYAN),
            ("• CẢNH BÁO: tại x = −R và x = +R,", 25, AMBER),
            ("  tính hội tụ CÓ THỂ THAY ĐỔI!", 26, ROSE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Bẫy phổ biến nhất bài thi!", "Đừng bê nguyên ngoặc vuông/tròn ở biên sang chuỗi mới.", ROSE)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_endpoint_rule
        self.start_seg("s04_endpoint_rule")
        hdr4 = self.make_header("Quy luật đổi dấu ngoặc ở biên", "Tích phân làm mượt • Đạo hàm làm gắt")
        b4 = left_block([
            ("• Tích phân (chia thêm n + 1):", 26, EMERALD),
            ("  Số hạng nhỏ hơn ⇒ có thể THÊM biên hội tụ!", 24, WHITE),
            ("• Đạo hàm (nhân thêm n):", 26, ROSE),
            ("  Số hạng lớn hơn ⇒ có thể MẤT biên hội tụ!", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Trực giác siêu dễ nhớ!", "Chia cho (n+1) kéo về 0 nhanh hơn; nhân n thì ngược lại.", AMBER)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_geom_seed
        self.start_seg("s05_geom_seed")
        hdr5 = self.make_header("Hạt giống vạn năng", "Chuỗi hình học 1 / (1 − u)")
        b5 = left_block([
            ("1 / (1 − u) = 1 + u + u² + u³ + ...   (|u| < 1)", 25, CYAN),
            ("Thay u = −x:", 24, GREY_B),
            ("1 / (1 + x) = 1 − x + x² − x³ + ...   (|x| < 1)", 25, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p5 = self.make_pill("1 công thức đẻ ra cả chục chuỗi!", "Thay u rồi lấy tích phân hoặc đạo hàm.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_derive_ln
        self.start_seg("s06_derive_ln")
        hdr6 = self.make_header("Sinh chuỗi ln(1 + x)", "Tích phân từng số hạng 1 / (1 + t)")
        b6 = left_block([
            ("ln(1 + x) = ∫₀ˣ (1 − t + t² − t³ + ...) dt", 25, CYAN),
            ("= x − x²/2 + x³/3 − x⁴/4 + ...", 27, EMERALD),
            ("= Σ (n≥1) (−1)ⁿ⁻¹ · xⁿ / n   (R = 1)", 26, AMBER),
        ], max_w=6.8, buff=0.46).move_to(card)
        p6 = self.make_pill("Cực gọn, khỏi tính đạo hàm cấp n!", "Hằng số C = 0 vì tại x = 0 ta có ln(1) = 0.", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_ln_endpoints
        self.start_seg("s07_ln_endpoints")
        hdr7 = self.make_header("Minh họa biên đổi sau tích phân", "Kiểm tra x = ±1 của ln(1 + x)")
        b7 = left_block([
            ("• Chuỗi gốc 1/(1 + x): hội tụ trên (−1, 1)", 25, WHITE),
            ("• Sau tích phân ln(1 + x):", 25, CYAN),
            ("  x = −1: −Σ 1/n (phân kỳ)", 25, ROSE),
            ("  x = +1: 1 − 1/2 + 1/3 − ... = ln 2 (HỘI TỤ! ✓)", 24, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Miền hội tụ mở rộng thành (−1, 1]!", "Tích phân đã cứu sống đầu mút x = +1.", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_derive_arctan
        self.start_seg("s08_derive_arctan")
        hdr8 = self.make_header("Sinh chuỗi arctan(x)", "Từ 1 / (1 + x²) = 1 − x² + x⁴ − ...")
        b8 = left_block([
            ("arctan(x) = ∫₀ˣ (1 − t² + t⁴ − t⁶ + ...) dt", 24, CYAN),
            ("= x − x³/3 + x⁵/5 − x⁷/7 + ...", 27, EMERALD),
            ("Miền hội tụ:  [−1, 1]  (cứu sống CẢ HAI biên!)", 24, AMBER),
            ("Thay x = 1 ⇒ π / 4 = 1 − 1/3 + 1/5 − 1/7 + ...!", 24, WHITE),
        ], max_w=6.8, buff=0.38).move_to(card)
        p8 = self.make_pill("Công thức π/4 kinh điển của Leibniz!", "Chỉ cần tích phân chuỗi hình học thay u = −x².", AMBER)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_diff_example
        self.start_seg("s09_diff_example")
        hdr9 = self.make_header("Đạo hàm chuỗi hình học", "Tìm chuỗi cho 1 / (1 − x)²")
        b9 = left_block([
            ("1 / (1 − x) = 1 + x + x² + x³ + ...   (|x| < 1)", 25, CYAN),
            ("Đạo hàm hai vế theo x:", 24, GREY_B),
            ("1 / (1 − x)² = 1 + 2x + 3x² + 4x³ + ...", 26, EMERALD),
            ("= Σ (n≥1) n · xⁿ⁻¹   (vẫn R = 1, miền (−1, 1))", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Tiện lợi cho xác suất & tổ hợp!", "Tính ngay tổng Σ n·rⁿ bằng cách nhân thêm x!", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Chuỗi lũy thừa", "Nhanh • Gọn • Đúng đầu mút")
        b10 = left_block([
            ("• Trong (−R, R): đạo hàm/tích phân như đa thức", 25, CYAN),
            ("• Bán kính R GIỮ NGUYÊN — nhớ soi lại ±R!", 25, ROSE),
            ("• 1/(1−u) sinh nhanh ln(1+x), arctan(x), 1/(1−x)²", 24, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
