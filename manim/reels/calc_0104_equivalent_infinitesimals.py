"""Reel calc-0104-equivalent-infinitesimals:
Vô cùng bé tương đương và cái bẫy triệt tiêu trong tổng, hiệu.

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
from vo_scripts_calc_0104_equivalent_infinitesimals import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0104_inf")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs((math.tan(0.01) - math.sin(0.01)) / (0.01 ** 3) - 0.5) < 1e-3
assert abs((math.sin(3 * 0.001) / math.tan(2 * 0.001)) - 1.5) < 1e-4


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class EquivalentInfinitesimals(Scene):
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
        h_title = Text("Vô cùng bé\ntương đương", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Cái bẫy triệt tiêu trong phép cộng, trừ!", font=FONT, font_size=26, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 2.0, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.5, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=ROSE, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("lim_{x→0} (tan x − sin x) / x³  =  ?", font=FONT, font_size=29, color=CYAN)
        h_f2 = Text("Không phải 0 — đáp số đúng là 1/2!", font=FONT, font_size=26, color=EMERALD)
        fitw(h_f1, 6.9)
        fitw(h_f2, 6.9)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_meaning ----
        self.start_seg("s02_meaning")
        header = self.make_header("Ý nghĩa tương đương", "f(x) ~ g(x) khi x → 0 ⇔ tỉ số tiến về 1")
        ax = Axes(
            x_range=[-1.4, 1.4, 1], y_range=[-1.5, 1.5, 1],
            x_length=6.4, y_length=3.9,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0.0, 1.35, 0])
        c_sin = ax.plot(lambda x: math.sin(x), x_range=[-1.35, 1.35], color=CYAN, stroke_width=4)
        c_lin = ax.plot(lambda x: x, x_range=[-1.35, 1.35], color=AMBER, stroke_width=3)
        c_tan = ax.plot(lambda x: math.tan(x), x_range=[-0.95, 0.95], color=ROSE, stroke_width=3)
        lbl_g = Text("tan x  •  x  •  sin x", font=FONT, font_size=22, color=WHITE).move_to([0, 3.65, 0])
        g_plot = VGroup(ax, c_tan, c_lin, c_sin, lbl_g)
        badge = self.make_badge("lim_{x→0} f(x)/g(x) = 1", "Rất sát gốc 0, ba đường gần như dính chặt vào nhau!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), Create(ax), Create(c_lin), Create(c_sin), Create(c_tan), FadeIn(lbl_g), FadeIn(badge), run_time=1.8)
        self.end_seg(pad=5.8)

        # ---- s03_toolkit ----
        self.start_seg("s03_toolkit")
        hdr2 = self.make_header("5 cặp tương đương vàng", "Khi x → 0 — công cụ rút gọn siêu tốc")
        kit = left_block([
            ("•  sin x   ~   x", 30, CYAN),
            ("•  tan x   ~   x", 30, AMBER),
            ("•  eˣ − 1  ~   x", 30, EMERALD),
            ("•  ln(1 + x)  ~  x", 30, VIOLET),
            ("•  1 − cos x  ~  x² / 2", 30, ROSE),
        ], max_w=6.5, buff=0.38).move_to([0, 1.45, 0])
        b2 = self.make_badge("Lưu ý điều kiện x → 0", "Thay trực tiếp chỉ khi biểu thức con tiến về 0!", AMBER)
        self.play(ReplacementTransform(header, hdr2), FadeOut(g_plot), FadeIn(kit), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_safe_prod ----
        self.start_seg("s04_safe_prod")
        hdr3 = self.make_header("An toàn trong tích & thương", "Thay từng nhân tử tương đương thoải mái")
        prod_txt = VGroup(
            Text("lim_{x→0}  sin(3x) / tan(2x)", font=FONT, font_size=31, color=WHITE),
            Text("=  lim_{x→0}  (3x) / (2x)", font=FONT, font_size=31, color=CYAN),
            Text("=  3 / 2", font=FONT, font_size=38, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in prod_txt:
            fitw(row, 7.0)
        b3 = self.make_badge("Nhân / Chia = AN TOÀN!", "Tỉ số các sai số bậc cao đều tự tiến về 1.", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(kit), FadeIn(prod_txt), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_danger_diff ----
        self.start_seg("s05_danger_diff")
        hdr4 = self.make_header("Cảnh báo trong tổng & hiệu", "Khi số hạng đầu triệt tiêu sạch sẽ")
        warn_txt = left_block([
            ("Nếu  f(x) ~ x  và  g(x) ~ x:", 27, WHITE),
            ("  f(x) − g(x)  =  (x + bậc cao) − (x + bậc cao)", 24, AMBER),
            ("  Phần bậc 1 triệt tiêu:  x − x = 0!", 27, ROSE),
            ("⇒ Phần bậc cao trở thành nhân vật chính!", 27, EMERALD),
        ], max_w=7.0, buff=0.42).move_to([0, 1.5, 0])
        b4 = self.make_badge("Cấm thay thô khi triệt tiêu!", "Vô tình xóa mất chính phần tử quyết định giới hạn.", ROSE)
        self.play(ReplacementTransform(header, hdr4), FadeOut(prod_txt), FadeIn(warn_txt), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_wrong_way ----
        self.start_seg("s06_wrong_way")
        hdr5 = self.make_header("Cách làm SAI kinh điển", "Thay bậc 1 quá sớm làm mất đáp số")
        wrong_txt = VGroup(
            Text("lim_{x→0}  (tan x − sin x) / x³", font=FONT, font_size=30, color=WHITE),
            Text("≠  lim_{x→0}  (x − x) / x³", font=FONT, font_size=32, color=ROSE),
            Text("=  0   (SAI!)", font=FONT, font_size=36, color=ROSE),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in wrong_txt:
            fitw(row, 7.0)
        b5 = self.make_badge("Lỗi mất thông tin bậc 3!", "Vì mẫu là x³, ta PHẢI giữ lại số hạng x³ ở tử!", ROSE)
        self.play(ReplacementTransform(header, hdr5), FadeOut(warn_txt), FadeIn(wrong_txt), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_taylor_fix ----
        self.start_seg("s07_taylor_fix")
        hdr6 = self.make_header("Cách làm ĐÚNG: giữ tới bậc 3", "Khai triển đủ sâu để không còn triệt tiêu")
        fix_txt = left_block([
            ("tan x  ≈  x  +  x³ / 3", 30, AMBER),
            ("sin x  ≈  x  −  x³ / 6", 30, CYAN),
            ("tan x − sin x  ≈  (1/3 + 1/6) x³", 29, WHITE),
            ("                     =  x³ / 2", 32, EMERALD),
        ], max_w=7.0, buff=0.42).move_to([0, 1.5, 0])
        b6 = self.make_badge("Phần x triệt tiêu, còn lại x³/2!", "Hai sai số bậc 3 cộng dồn chứ không hề biến mất!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(wrong_txt), FadeIn(fix_txt), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_exact_ans ----
        self.start_seg("s08_exact_ans")
        hdr7 = self.make_header("Kết quả & Kiểm chứng", "Hai cách đều cho đúng 1/2")
        ans_txt = VGroup(
            Text("lim_{x→0}  (x³ / 2) / x³  =  1/2", font=FONT, font_size=33, color=EMERALD),
            Text("Kiểm chứng bằng tách nhân tử:", font=FONT, font_size=24, color=AMBER),
            Text("(tan x − sin x)/x³ = sin x(1 − cos x) / (x³ cos x)", font=FONT, font_size=24, color=CYAN),
            Text("→  1 · (1/2) / 1  =  1/2  ✓", font=FONT, font_size=30, color=EMERALD),
        ).arrange(DOWN, buff=0.38).move_to([0, 1.5, 0])
        for row in ans_txt:
            fitw(row, 7.1)
        b7 = self.make_badge("Đáp số chính xác: 1/2", "Biến hiệu thành tích cũng là mẹo cực nhanh!", EMERALD)
        self.play(ReplacementTransform(header, hdr7), FadeOut(fix_txt), FadeIn(ans_txt), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_factor_rule ----
        self.start_seg("s09_factor_rule")
        hdr8 = self.make_header("Quy tắc vàng khỏi sai", "Trước khi thay vô cùng bé tương đương")
        rule_txt = left_block([
            ("1. Phép × và ÷: thay tương đương trực tiếp", 27, EMERALD),
            ("2. Phép + và −: kiểm tra có triệt tiêu không", 27, AMBER),
            ("3. Nếu có: tách nhân tử chung hoặc nâng bậc!", 27, CYAN),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b8 = self.make_badge("Giữ bậc ngang với mẫu số", "Mẫu là xⁿ ⇒ tử phải giữ khai triển ít nhất tới xⁿ!", CYAN)
        self.play(ReplacementTransform(header, hdr8), FadeOut(ans_txt), FadeIn(rule_txt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(rule_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Vô cùng bé", "Nhanh gọn nhưng phải đúng chỗ")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("•  Trong × và ÷: thay tương đương an toàn", 27, EMERALD),
            ("•  Trong + và −: cấm thay thô nếu triệt tiêu", 26, ROSE),
            ("•  Giải pháp: tách nhân tử hoặc nâng bậc!", 27, CYAN),
        ], max_w=6.8, buff=0.40).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
