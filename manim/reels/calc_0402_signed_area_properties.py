"""Reel calc-0402-signed-area-properties:
Diện tích có dấu, 3 quy tắc cận, đối xứng chẵn/lẻ, tính chất vua và 2 bẫy kinh điển của tích phân xác định.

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
from vo_scripts_calc_0402_signed_area_properties import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0402_sap")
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


class SignedAreaProperties(Scene):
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
        hero = Text("Tích phân xác định\n& Diện tích có dấu", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Vì sao ∫₀^{2π} sin(x) dx = 0 dù đồ thị không rỗng?", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Đối xứng chẵn/lẻ, tuần hoàn & tính chất vua", 24, WHITE),
            ("• Đánh giá chặn và 2 bẫy cực hay mất điểm", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_signed_area
        self.start_seg("s02_signed_area")
        hdr = self.make_header("Diện tích có dấu", "Khác biệt cốt lõi với diện tích hình học")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Phần trên Ox (f > 0): tính dấu CỘNG (+)", 25, EMERALD),
            ("• Phần dưới Ox (f < 0): tính dấu TRỪ (−)", 25, ROSE),
            ("⇒  ∫ₐᵇ f(x) dx  =  S_trên − S_dưới", 27, CYAN),
            ("• Muốn diện tích hình học thuần túy:", 24, AMBER),
            ("   S = ∫ₐᵇ |f(x)| dx  (luôn ≥ 0)", 26, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Ví dụ sin(x) trên [0, 2π]:", "Tích phân = 2 − 2 = 0 • Diện tích hình học = 2 + 2 = 4!", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_bounds_rules
        self.start_seg("s03_bounds_rules")
        hdr2 = self.make_header("3 quy tắc đổi cận", "Nền tảng đại số mọi phép tách tích phân")
        body2 = left_block([
            ("1. Cận trùng nhau:", 25, WHITE),
            ("   ∫ₐᵃ f(x) dx = 0", 28, CYAN),
            ("2. Đảo ngược cận trên và cận dưới:", 25, WHITE),
            ("   ∫_b^a f(x) dx = − ∫ₐᵇ f(x) dx", 28, ROSE),
            ("3. Cộng đoạn tại điểm c bất kỳ:", 25, WHITE),
            ("   ∫ₐᵇ f(x) dx = ∫ₐᶜ f(x) dx + ∫_c^b f(x) dx", 26, EMERALD),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Điểm c không cần nằm trong [a, b]!", "Chỉ cần hàm f khả tích trên đoạn lớn nhất bao cả a, b, c.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_symmetry_even_odd
        self.start_seg("s04_symmetry_even_odd")
        hdr2 = self.make_header("Mẹo đối xứng trên [−a, a]", "Cắt giảm 50% đến 100% phép tính!")
        body2 = left_block([
            ("• Hàm lẻ:  f(−x) = −f(x)  (x³, sin x, tan x)", 25, ROSE),
            ("  ∫_{−a}^a f(x) dx  =  0   (triệt tiêu ngay!)", 27, ROSE),
            ("• Hàm chẵn:  f(−x) = f(x)  (x², cos x, |x|)", 25, EMERALD),
            ("  ∫_{−a}^a f(x) dx  =  2 · ∫₀ᵃ f(x) dx", 27, EMERALD),
            ("• Tích (chẵn) × (lẻ) = (lẻ) ⇒ tích phân = 0!", 24, AMBER),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Luôn kiểm tra cận có đối xứng không!", "Thấy [−a, a] là soi chẵn lẻ đầu tiên trước khi tìm nguyên hàm.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_periodicity
        self.start_seg("s05_periodicity")
        hdr2 = self.make_header("Tính chất tuần hoàn", "Tịnh tiến cận về đoạn đẹp nhất")
        body2 = left_block([
            ("Nếu  f(x + T) = f(x)  với mọi x:", 25, WHITE),
            ("∫ₐ^{a+T} f(x) dx  =  ∫₀ᵀ f(x) dx", 29, CYAN),
            ("• Không phụ thuộc điểm bắt đầu a!", 24, EMERALD),
            ("• Với n chu kỳ nguyên liên tiếp:", 24, AMBER),
            ("  ∫ₐ^{a+nT} f(x) dx  =  n · ∫₀ᵀ f(x) dx", 27, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Tịnh tiến tự do!", "Chọn đoạn [0, T] hoặc [−T/2, T/2] để khai thác thêm chẵn lẻ.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_king_property
        self.start_seg("s06_king_property")
        hdr2 = self.make_header("Tuyệt chiêu Tính chất vua", "Phép đổi biến phản chiếu u = a + b − x")
        body2 = left_block([
            ("Với mọi hàm f liên tục trên [a, b]:", 25, WHITE),
            ("∫ₐᵇ f(x) dx  =  ∫ₐᵇ f(a + b − x) dx", 29, AMBER),
            ("• Trường hợp cận [0, a]:", 25, CYAN),
            ("  ∫₀ᵃ f(x) dx  =  ∫₀ᵃ f(a − x) dx", 28, EMERALD),
            ("• Cộng bản gốc với bản phản chiếu ⇒ ra 2I!", 24, WHITE),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill2 = self.make_pill("Vũ khí giải nhanh tích phân đối xứng!", "Rất hiệu quả với hàm lượng giác có sin(x) và cos(x) ở mẫu.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_king_example
        self.start_seg("s07_king_example")
        hdr2 = self.make_header("Ví dụ áp dụng Tính chất vua", "Không hề cần tìm nguyên hàm!")
        body2 = left_block([
            ("I = ∫₀^{π/2} sin³x / (sin³x + cos³x) dx", 25, CYAN),
            ("Đổi x → π/2 − x  (sin ↔ cos):", 24, WHITE),
            ("I = ∫₀^{π/2} cos³x / (sin³x + cos³x) dx", 25, AMBER),
            ("Cộng hai phương trình lại:", 24, WHITE),
            ("2I = ∫₀^{π/2} 1 dx = π/2  ⇒  I = π/4  ✓", 28, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Đúng với mọi số mũ α!", "sin^α x / (sin^α x + cos^α x) trên [0, π/2] luôn bằng π/4.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_inequalities
        self.start_seg("s08_inequalities")
        hdr2 = self.make_header("Bất đẳng thức chặn tích phân", "Ước lượng khi không có nguyên hàm sơ cấp")
        body2 = left_block([
            ("Nếu  m ≤ f(x) ≤ M  trên [a, b]:", 26, WHITE),
            ("m(b − a)  ≤  ∫ₐᵇ f(x) dx  ≤  M(b − a)", 27, CYAN),
            ("• Tính đơn điệu:  f ≤ g  ⇒  ∫ f ≤ ∫ g", 25, EMERALD),
            ("• Bất đẳng thức tam giác:", 25, AMBER),
            ("  | ∫ₐᵇ f(x) dx |  ≤  ∫ₐᵇ |f(x)| dx", 26, AMBER),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Ví dụ nhanh e^{−x²} trên [0, 1]:", "Vì e⁻¹ ≤ e^{−x²} ≤ 1 nên 0.368 ≤ ∫₀¹ e^{−x²} dx ≤ 1!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_traps
        self.start_seg("s09_traps")
        hdr2 = self.make_header("2 sai lầm kinh điển", "Rất dễ dính nếu làm quá vội!")
        body2 = left_block([
            ("1. Tách rời tích phân của một tích:", 25, ROSE),
            ("   ∫ₐᵇ f(x)·g(x) dx  ≠  (∫ₐᵇ f)(∫ₐᵇ g)  ✗", 24, ROSE),
            ("   (Phải dùng tích phân từng phần hoặc đổi biến)", 22, GREY_A),
            ("2. Bỏ qua điểm gián đoạn trong [a, b]:", 25, AMBER),
            ("   ∫_{−1}^1 (1/x²) dx ≠ [−1/x]_{−1}^1 = −2  ✗", 24, AMBER),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Luôn kiểm tra miền xác định!", "Hàm 1/x² > 0 không thể cho tích phân âm — đó là tích phân suy rộng.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt tính chất cốt lõi", "Quét nhanh 4 bước trước khi tích phân")
        body2 = left_block([
            ("1. Nhớ bản chất: diện tích có dấu (trên +, dưới −)", 25, WHITE),
            ("2. Soi cận [−a, a] (chẵn/lẻ) và tính tuần hoàn", 25, CYAN),
            ("3. Dùng tính chất vua cho phân thức đối xứng", 25, AMBER),
            ("4. Kiểm tra hàm liên tục trên toàn đoạn [a, b]", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tiết kiệm thời gian & tránh bẫy!", "Nhìn cấu trúc trước khi lao vào tính nguyên hàm.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
