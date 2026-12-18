"""Reel calc-0601-volume-disk-shell:
Thể tích vật thể tròn xoay: Đĩa tròn và Vỏ trụ — hai góc nhìn một thể tích.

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
from vo_scripts_calc_0601_volume_disk_shell import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0601_vol")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification: V = 2π ∫₀¹ x(x − x²) dx = 2π(1/3 − 1/4) = π/6
assert abs(2 * math.pi * (1 / 3 - 1 / 4) - math.pi / 6) < 1e-12


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class VolumeDiskShell(Scene):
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
        h_title = Text("Đĩa tròn &\nVỏ trụ", font=TITLE_FONT, font_size=52, color=WHITE, line_spacing=1.20)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Hai cách cắt — cùng một thể tích tròn xoay!", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("Đĩa:   dV = π (R² − r²) dx", font=FONT, font_size=29, color=CYAN)
        h_f2 = Text("Vỏ trụ:  dV = 2π r h dx", font=FONT, font_size=29, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_disk_idea ----
        self.start_seg("s02_disk_idea")
        header = self.make_header("Phương pháp Đĩa / Vành khăn", "Lát cắt VUÔNG GÓC với trục quay")
        d_txt = left_block([
            ("•  Lát đĩa đặc:   dV = π R² · (độ dày)", 28, CYAN),
            ("•  Có lỗ rỗng:    dV = π (R² − r²) · (độ dày)", 28, AMBER),
            ("•  Nhận diện: dải cắt vuông góc trục quay", 26, WHITE),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        badge = self.make_badge("Cắt như thái củ cải!", "Mỗi lát là một đồng xu tròn mỏng dày dx (hoặc dy).", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(d_txt), FadeIn(badge), run_time=1.5)
        self.end_seg(pad=6.0)

        # ---- s03_shell_idea ----
        self.start_seg("s03_shell_idea")
        hdr2 = self.make_header("Phương pháp Vỏ trụ", "Dải cắt SONG SONG với trục quay")
        sh_txt = left_block([
            ("•  Bóc từng ống trụ mỏng như củ hành tây", 27, WHITE),
            ("•  Trải phẳng ống trụ thành hộp chữ nhật:", 27, AMBER),
            ("   Dài = 2πr  •  Cao = h  •  Dày = dx", 27, CYAN),
            ("⇒  dV = 2π r h dx", 32, EMERALD),
        ], max_w=7.1, buff=0.40).move_to([0, 1.5, 0])
        b2 = self.make_badge("Cắt song song trục quay!", "Tránh giải ngược hàm khi quay quanh Oy!", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(d_txt), FadeIn(sh_txt), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_same_solid ----
        self.start_seg("s04_same_solid")
        hdr3 = self.make_header("Cùng một khối: y = x − x²", "Quay quanh trục tung Oy (x ∈ [0, 1])")
        ax = Axes(
            x_range=[0, 1.15, 0.5], y_range=[0, 0.34, 0.1],
            x_length=6.2, y_length=3.8,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0, 1.35, 0])
        c_arch = ax.plot(lambda x: x - x * x, x_range=[0, 1], color=CYAN, stroke_width=4)
        a_arch = ax.get_area(c_arch, x_range=[0, 1], color=CYAN, opacity=0.30)
        strip = Rectangle(width=0.32, height=1.8, color=AMBER, fill_color=AMBER, fill_opacity=0.45, stroke_width=2).move_to(ax.c2p(0.5, 0.125))
        g_arch = VGroup(ax, a_arch, c_arch, strip)
        b3 = self.make_badge("Thử cả Vỏ trụ lẫn Vành khăn", "Cả hai đều phải cho đúng cùng một thể tích!", AMBER)
        self.play(ReplacementTransform(header, hdr3), FadeOut(sh_txt), Create(ax), FadeIn(a_arch), Create(c_arch), FadeIn(strip), ReplacementTransform(badge, b3), run_time=1.6)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_solve_shell ----
        self.start_seg("s05_solve_shell")
        hdr4 = self.make_header("Cách 1: Vỏ trụ (cực nhanh!)", "r = x   •   h = x − x²")
        s_calc = VGroup(
            Text("V = 2π ∫₀¹ x(x − x²) dx", font=FONT, font_size=30, color=WHITE),
            Text("= 2π ∫₀¹ (x² − x³) dx", font=FONT, font_size=30, color=CYAN),
            Text("= 2π [x³/3 − x⁴/4]₀¹  =  2π(1/12)", font=FONT, font_size=28, color=AMBER),
            Text("=  π / 6", font=FONT, font_size=38, color=EMERALD),
        ).arrange(DOWN, buff=0.40).move_to([0, 1.5, 0])
        for row in s_calc:
            fitw(row, 7.1)
        b4 = self.make_badge("Kết quả Vỏ trụ: π/6", "Chỉ mất 2 dòng — không cần giải ngược hàm!", EMERALD)
        self.play(ReplacementTransform(header, hdr4), FadeOut(g_arch), FadeIn(s_calc), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_solve_washer ----
        self.start_seg("s06_solve_washer")
        hdr5 = self.make_header("Cách 2: Vành khăn theo y", "Phải giải ngược x − x² = y")
        w_setup = VGroup(
            Text("x² − x + y = 0   (y ∈ [0, 1/4])", font=FONT, font_size=29, color=WHITE),
            Text("R(y) = (1 + √(1 − 4y)) / 2", font=FONT, font_size=29, color=CYAN),
            Text("r(y) = (1 − √(1 − 4y)) / 2", font=FONT, font_size=29, color=ROSE),
            Text("⇒  R² − r²  =  √(1 − 4y)", font=FONT, font_size=31, color=AMBER),
        ).arrange(DOWN, buff=0.42).move_to([0, 1.5, 0])
        for row in w_setup:
            fitw(row, 7.1)
        b5 = self.make_badge("Phức tạp hơn hẳn!", "Giải phương trình bậc 2 để tìm 2 bán kính R và r.", ROSE)
        self.play(ReplacementTransform(header, hdr5), FadeOut(s_calc), FadeIn(w_setup), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_washer_result ----
        self.start_seg("s07_washer_result")
        hdr6 = self.make_header("Kiểm chứng Vành khăn", "Khớp hoàn toàn 100% với Vỏ trụ")
        w_ans = VGroup(
            Text("V = π ∫₀^{1/4} √(1 − 4y) dy", font=FONT, font_size=30, color=WHITE),
            Text("= π [−(1/6)(1 − 4y)^{3/2}]₀^{1/4}", font=FONT, font_size=28, color=CYAN),
            Text("=  π / 6   ✓", font=FONT, font_size=38, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in w_ans:
            fitw(row, 7.1)
        b6 = self.make_badge("Vỏ trụ = Vành khăn = π/6!", "Hai góc nhìn hình học cho cùng một thể tích.", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(w_setup), FadeIn(w_ans), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_when_which ----
        self.start_seg("s08_when_which")
        hdr7 = self.make_header("Mẹo chọn trong 2 giây", "Hàm viết theo y(x) thì nên dùng gì?")
        ch = left_block([
            ("•  Quay quanh Ox  →  Đĩa / Vành khăn (π r² dx)", 26, CYAN),
            ("•  Quay quanh Oy  →  Vỏ trụ (2π r h dx)", 26, EMERALD),
            ("   ⇒ Khỏi mất công giải ngược x theo y!", 24, AMBER),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        b7 = self.make_badge("Ưu tiên cách giữ nguyên biến sẵn có!", "Tiết kiệm thời gian và giảm tối đa sai số tính toán.", CYAN)
        self.play(ReplacementTransform(header, hdr7), FadeOut(w_ans), FadeIn(ch), ReplacementTransform(badge, b7), run_time=1.4)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_axis_shift ----
        self.start_seg("s09_axis_shift")
        hdr8 = self.make_header("Khi trục quay bị dịch", "Luôn lấy khoảng cách không âm |·|")
        shf = left_block([
            ("•  Quay quanh x = c:   r = |x − c|", 29, CYAN),
            ("•  Quay quanh y = d:   r = |y − d|", 29, AMBER),
            ("•  Thay đúng r vào công thức cũ!", 27, EMERALD),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b8 = self.make_badge("Bán kính luôn ≥ 0!", "Kiểm tra dấu trên cả miền tích phân trước khi tính.", AMBER)
        self.play(ReplacementTransform(header, hdr8), FadeOut(ch), FadeIn(shf), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(shf), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Tròn xoay", "Chọn lát cắt thông minh = giải cực nhanh")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("•  Đĩa / Vành khăn: vuông góc (π(R²−r²)dx)", 25, CYAN),
            ("•  Vỏ trụ: song song trục quay (2πrh dx)", 25, EMERALD),
            ("•  Luôn kiểm tra bán kính r ≥ 0!", 27, AMBER),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
