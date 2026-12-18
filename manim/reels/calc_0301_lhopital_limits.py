"""Reel calc-0301-lhopital-limits:
Quy tắc L'Hôpital: Cuộc đua tốc độ và những cái bẫy cần tránh.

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
from vo_scripts_calc_0301_lhopital_limits import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0301_lho")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs((math.exp(2 * 1e-5) - 1.0) / 1e-5 - 2.0) < 1e-3
assert abs((1.0 - math.cos(1e-3)) / (1e-3 ** 2) - 0.5) < 1e-4


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class LHopitalLimits(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 11.0))
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 6.2):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=38, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_badge(self, line1: str, line2: str, color=CYAN):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.9, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=color, stroke_width=2.5,
        ).move_to([0, -3.55, 0])
        t1 = Text(line1, font=FONT, font_size=27, color=color)
        fitw(t1, 7.3)
        t2 = Text(line2, font=FONT, font_size=21, color=WHITE)
        fitw(t2, 7.3)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to(box.get_center())
        grp.set_z_index(30)
        return VGroup(box, grp)

    def construct(self):
        add_bg(self)
        self._load_timeline()

        wm = Text("Giải tích", font=FONT, font_size=20, color=WHITE).set_opacity(0.35)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        panel = RoundedRectangle(
            corner_radius=0.26, width=7.9, height=5.8,
            fill_color="#0b1020", fill_opacity=0.82,
            stroke_color="#2a3554", stroke_width=2.0,
        ).move_to([0, 1.45, 0])

        # ---- s01_hook ----
        self.start_seg("s01_hook")
        h_title = Text("Quy tắc\nL'Hôpital", font=TITLE_FONT, font_size=52, color=WHITE, line_spacing=1.20)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Cuộc đua tốc độ 0/0 và những cái bẫy cần tránh", font=FONT, font_size=24, color=AMBER)
        fitw(h_sub, 7.7)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("lim f(x) / g(x)  =  lim f′(x) / g′(x)", font=FONT, font_size=30, color=CYAN)
        h_f2 = Text("Chỉ áp dụng khi đúng dạng 0/0 hoặc ∞/∞!", font=FONT, font_size=24, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_intuition ----
        self.start_seg("s02_intuition")
        header = self.make_header("Trực giác tiếp tuyến tại a", "Phóng to khi f(a) = g(a) = 0")
        int_txt = left_block([
            ("•  f(x)  ≈  f′(a) · (x − a)", 30, CYAN),
            ("•  g(x)  ≈  g′(a) · (x − a)", 30, AMBER),
            ("•  Rút gọn (x − a):", 26, WHITE),
            ("⇒  f(x) / g(x)  ≈  f′(a) / g′(a)", 31, EMERALD),
        ], max_w=6.9, buff=0.40).move_to([0, 1.5, 0])
        badge = self.make_badge("Tỉ số hai độ dốc!", "Ai lao nhanh hơn qua gốc sẽ quyết định giới hạn.", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(int_txt), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_statement ----
        self.start_seg("s03_statement")
        hdr2 = self.make_header("Điều kiện chuẩn xác", "Đạo hàm riêng tử & mẫu — KHÔNG quy tắc thương")
        st_txt = left_block([
            ("1. Phải có dạng 0/0  hoặc  ∞/∞", 28, EMERALD),
            ("2. Đạo hàm riêng:  f′(x) / g′(x)", 28, CYAN),
            ("3. TUYỆT ĐỐI không dùng (f/g)′!", 28, ROSE),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b2 = self.make_badge("lim f/g = lim f′/g′", "Miễn là giới hạn vế phải tồn tại (hoặc ±∞).", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(int_txt), FadeIn(st_txt), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_ex_0_0 ----
        self.start_seg("s04_ex_0_0")
        hdr3 = self.make_header("Ví dụ 1: Dạng 0/0", "Kiểm tra dạng trước rồi mới đạo hàm")
        ex1 = VGroup(
            Text("lim_{x→0}  (e²ˣ − 1) / x   [dạng 0/0 ✓]", font=FONT, font_size=28, color=WHITE),
            Text("=  lim_{x→0}  (2e²ˣ) / 1", font=FONT, font_size=31, color=CYAN),
            Text("=  2e⁰ / 1  =  2", font=FONT, font_size=36, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in ex1:
            fitw(row, 7.1)
        b3 = self.make_badge("Đáp số: 2", "e²ˣ − 1 tăng nhanh gấp đôi x ngay sát 0!", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(st_txt), FadeIn(ex1), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_ex_inf ----
        self.start_seg("s05_ex_inf")
        hdr4 = self.make_header("Ví dụ 2: Dạng ∞/∞", "Cuộc đua tốc độ khi x → ∞")
        ex2 = VGroup(
            Text("lim_{x→∞}  ln(x) / x   [dạng ∞/∞ ✓]", font=FONT, font_size=28, color=WHITE),
            Text("=  lim_{x→∞}  (1/x) / 1", font=FONT, font_size=31, color=AMBER),
            Text("=  0", font=FONT, font_size=40, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in ex2:
            fitw(row, 7.1)
        b4 = self.make_badge("x thắng tuyệt đối ln(x)!", "Đường thẳng tăng nhanh hơn lô-ga-rít rất xa ở ∞.", AMBER)
        self.play(ReplacementTransform(header, hdr4), FadeOut(ex1), FadeIn(ex2), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_repeat ----
        self.start_seg("s06_repeat")
        hdr5 = self.make_header("Áp dụng liên tiếp", "Nếu vẫn còn 0/0 thì đạo hàm thêm lần nữa")
        rep = VGroup(
            Text("lim_{x→0} (1 − cos x) / x²   [0/0]", font=FONT, font_size=28, color=WHITE),
            Text("→  lim_{x→0} sin x / (2x)    [0/0]", font=FONT, font_size=28, color=CYAN),
            Text("→  lim_{x→0} cos x / 2  =  1/2  ✓", font=FONT, font_size=31, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in rep:
            fitw(row, 7.1)
        b5 = self.make_badge("Khớp chuẩn 1 − cos x ~ x²/2!", "Dừng ngay khi không còn dạng vô định!", CYAN)
        self.play(ReplacementTransform(header, hdr5), FadeOut(ex2), FadeIn(rep), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_other_forms ----
        self.start_seg("s07_other_forms")
        hdr6 = self.make_header("Đưa các dạng khác về 0/0, ∞/∞", "Biến đổi đại số trước khi gọi L'Hôpital")
        oth = left_block([
            ("•  0 · ∞  →  đẩy một thừa số xuống mẫu", 27, CYAN),
            ("•  ∞ − ∞  →  quy đồng thành 1 phân số", 27, AMBER),
            ("•  1^∞, 0⁰, ∞⁰  →  lấy ln hạ số mũ xuống!", 27, VIOLET),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        b6 = self.make_badge("Mọi dạng vô định đều quy về được!", "Nhớ lấy e^(kết quả) ở cuối khi đã lấy ln.", VIOLET)
        self.play(ReplacementTransform(header, hdr6), FadeOut(rep), FadeIn(oth), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_trap_nonind ----
        self.start_seg("s08_trap_nonind")
        hdr7 = self.make_header("BẪY 1: Quên kiểm tra dạng!", "Không phải 0/0 mà vẫn đạo hàm")
        t1 = VGroup(
            Text("lim_{x→0}  (x + 2) / (x + 1)", font=FONT, font_size=31, color=WHITE),
            Text("ĐÚNG: thay thẳng  =  2 / 1  =  2  ✓", font=FONT, font_size=29, color=EMERALD),
            Text("SAI: đạo hàm bừa  =  1 / 1  =  1  ✗", font=FONT, font_size=29, color=ROSE),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in t1:
            fitw(row, 7.1)
        b7 = self.make_badge("Luôn thay số kiểm tra trước!", "Đây là lỗi mất điểm phổ biến nhất khi dùng L'Hôpital.", ROSE)
        self.play(ReplacementTransform(header, hdr7), FadeOut(oth), FadeIn(t1), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_trap_loop ----
        self.start_seg("s09_trap_loop")
        hdr8 = self.make_header("BẪY 2: Vòng lặp vô tận", "Đạo hàm mãi không rút gọn được")
        t2 = VGroup(
            Text("lim_{x→∞}  √(x² + 1) / x", font=FONT, font_size=31, color=WHITE),
            Text("L'Hôpital 2 lần → quay lại đúng ban đầu!", font=FONT, font_size=26, color=ROSE),
            Text("Mẹo nhanh: chia tử mẫu cho x  ⇒  √(1 + 1/x²) → 1", font=FONT, font_size=25, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in t2:
            fitw(row, 7.1)
        b8 = self.make_badge("L'Hôpital không phải thuốc vạn năng!", "Gặp căn thức ở ∞, chia bậc cao nhất luôn nhanh hơn.", AMBER)
        self.play(ReplacementTransform(header, hdr8), FadeOut(t1), FadeIn(t2), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(t2), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết L'Hôpital", "Nhanh, mạnh nhưng phải đúng điều kiện")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("1. Kiểm tra đúng dạng 0/0 hoặc ∞/∞", 27, EMERALD),
            ("2. Đạo hàm riêng tử / mẫu:  f′ / g′", 27, CYAN),
            ("3. Dừng ngay khi hết vô định / tránh vòng lặp", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
