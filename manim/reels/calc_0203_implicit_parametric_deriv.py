"""Reel calc-0203-implicit-parametric-deriv:
Đạo hàm hàm ẩn, hàm tham số và bẫy đạo hàm cấp 2 d²y/dx² quên chia dx/dt.

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0203_implicit_parametric_deriv import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0203_imp")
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


class ImplicitParametricDeriv(Scene):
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
        hero = Text("Hàm ẩn &\nHàm tham số", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đừng rút y(x) — đạo hàm thẳng gọn gấp 3 lần!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("Ẩn: g′(y) · y′    •    Tham số: y′(t) / x′(t)", font=FONT, font_size=26, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("Và cái bẫy d²y/dx² 90% hay sai!", font=FONT, font_size=25, color=ROSE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_implicit_rule
        self.start_seg("s02_implicit_rule")
        hdr2 = self.make_header("Quy tắc vàng hàm ẩn", "Coi y là hàm của x: y = y(x)")
        b2 = left_block([
            ("Mỗi khi đạo hàm theo x một biểu thức chứa y:", 24, WHITE),
            ("d/dx [ g(y) ]  =  g′(y) · y′", 30, EMERALD),
            ("• d/dx (y²) = 2y · y′", 26, CYAN),
            ("• d/dx (sin y) = cos(y) · y′", 26, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p2 = self.make_pill("Luôn gắn đuôi y′!", "Đó chính là quy tắc dây chuyền áp lên y(x).", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_circle_ex (with live circle + tangent visual!)
        self.start_seg("s03_circle_ex")
        hdr3 = self.make_header("Ví dụ: x² + y² = 25", "Đạo hàm 2 vế chỉ mất 1 dòng")
        circ = Circle(radius=1.35, color=CYAN, stroke_width=3.6).move_to([-1.6, 1.85, 0])
        pt = circ.point_at_angle(math.radians(53))
        dot3 = Dot(pt, color=AMBER, radius=0.09)
        tang = Line(pt + np.array([-0.9, 0.675, 0]), pt + np.array([0.9, -0.675, 0]), color=EMERALD, stroke_width=3.4)
        eq3 = left_block([
            ("2x + 2y·y′ = 0", 26, WHITE),
            ("⇒ y′ = −x / y", 28, EMERALD),
            ("Tại (3, 4):", 23, GREY_B),
            ("y′ = −3 / 4 ✓", 26, AMBER),
        ], max_w=3.2, buff=0.28).move_to([1.75, 1.85, 0])
        b3 = VGroup(circ, tang, dot3, eq3)
        p3 = self.make_pill("Không cần dấu ±√!", "Một công thức duy nhất dùng cho cả 4 góc phần tư.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_product_trap
        self.start_seg("s04_product_trap")
        hdr4 = self.make_header("Bẫy số hạng tích x·y", "Đừng quên quy tắc đạo hàm tích!")
        b4 = left_block([
            ("SAI:   d/dx (x·y) = y   ✗", 27, ROSE),
            ("ĐÚNG:  d/dx (x·y) = 1·y + x·y′   ✓", 27, EMERALD),
            ("Tương tự với x²·y³:", 24, GREY_B),
            ("d/dx (x²y³) = 2x·y³ + x²·(3y²·y′)", 25, CYAN),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Tách thành (u·v)′ = u′v + uv′", "Kiểm tra lại mọi số hạng có cả x và y!", ROSE)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_param_first
        self.start_seg("s05_param_first")
        hdr5 = self.make_header("Đạo hàm hàm tham số", "Tỉ số vận tốc đứng / vận tốc ngang")
        b5 = left_block([
            ("Cho đường cong:  x = x(t),  y = y(t)", 26, WHITE),
            ("dy / dx  =  (dy / dt) / (dx / dt)", 28, CYAN),
            ("         =  y′(t) / x′(t)", 30, EMERALD),
            ("Điều kiện: x′(t) ≠ 0", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Trực giác vật lý!", "Độ dốc quỹ đạo = vận tốc v_y chia cho vận tốc v_x.", CYAN)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_param_ex
        self.start_seg("s06_param_ex")
        hdr6 = self.make_header("Ví dụ hàm tham số", "x = t²,  y = t³ − 3t  tại t = 2")
        b6 = left_block([
            ("• x′(t) = 2t", 26, CYAN),
            ("• y′(t) = 3t² − 3", 26, AMBER),
            ("⇒ dy/dx = (3t² − 3) / (2t)", 27, WHITE),
            ("Tại t = 2:  (12 − 3) / 4 = 9 / 4 = 2.25 ✓", 26, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Không cần khử tham số t!", "Thay thẳng t = 2 vào tỉ số y′(t)/x′(t).", EMERALD)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_second_deriv_trap
        self.start_seg("s07_second_deriv_trap")
        hdr7 = self.make_header("Bẫy đạo hàm cấp 2!", "Sai lầm phổ biến nhất đề thi")
        b7 = left_block([
            ("TUYỆT ĐỐI KHÔNG VIẾT:", 25, AMBER),
            ("d²y / dx²  =  y″(t) / x″(t)   ✗✗", 30, ROSE),
            ("Tại sao sai?", 25, CYAN),
            ("Vì d/dx khác d/dt — thiếu hệ số 1 / x′(t)!", 24, WHITE),
        ], max_w=6.8, buff=0.42).move_to(card)
        p7 = self.make_pill("Thử ngay với x = t², y = t³!", "y″/x″ = 6t/2 = 3t — SAI hoàn toàn với 3/(4t)!", ROSE)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_second_deriv_fix
        self.start_seg("s08_second_deriv_fix")
        hdr8 = self.make_header("Công thức cấp 2 ĐÚNG", "Chia thêm dx/dt một lần nữa!")
        b8 = left_block([
            ("Đặt  m(t) = dy / dx", 26, CYAN),
            ("d²y / dx²  =  dm / dx  =  m′(t) / x′(t)", 27, EMERALD),
            ("=  [ d/dt (dy/dx) ]  /  (dx/dt)", 26, AMBER),
            ("Ví dụ trên: m = 3t/2 − 3/(2t) ⇒ m′ / (2t) ✓", 23, WHITE),
        ], max_w=6.8, buff=0.40).move_to(card)
        p8 = self.make_pill("Nhớ câu thần chú!", "Đạo hàm theo t xong, LUÔN chia thêm cho x′(t).", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_log_deriv
        self.start_seg("s09_log_deriv")
        hdr9 = self.make_header("Tuyệt chiêu đạo hàm logarit", "Khi cả cơ số lẫn số mũ đều chứa x")
        b9 = left_block([
            ("Cho  y = xˣ   (x > 0)", 27, CYAN),
            ("Bước 1: ln y = x · ln x", 27, WHITE),
            ("Bước 2: y′ / y = 1·ln x + x·(1/x) = ln x + 1", 25, AMBER),
            ("⇒ y′ = xˣ · (ln x + 1)  ✓", 28, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Hạ mũ siêu gọn!", "Cũng cực mạnh khi đạo hàm tích/thương nhiều nhân tử.", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết 3 kỹ thuật đạo hàm", "Nhanh • Sạch • Không sập bẫy")
        b10 = left_block([
            ("1. Hàm ẩn: đạo hàm y luôn nhân thêm y′", 26, CYAN),
            ("2. Tham số: d²y/dx² = [d/dt (dy/dx)] / x′(t)", 26, ROSE),
            ("3. Mũ biến y = uᵛ: lấy ln hai vế trước!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
