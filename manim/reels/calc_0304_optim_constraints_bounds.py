"""Reel calc-0304-optim-constraints-bounds:
Bài toán tối ưu một biến: Quy trình 4 bước và cái bẫy điểm biên.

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
from vo_scripts_calc_0304_optim_constraints_bounds import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0304_opt")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
def A(x: float) -> float:
    return x * (120.0 - 2.0 * x)

def g(x: float) -> float:
    return x**3 - 3.0 * x**2 + 2.0

assert abs(A(0) - 0.0) < 1e-12
assert abs(A(30) - 1800.0) < 1e-12
assert abs(A(60) - 0.0) < 1e-12
assert abs(g(0) - 2.0) < 1e-12
assert abs(g(2) - (-2.0)) < 1e-12
assert abs(g(4) - 18.0) < 1e-12


class OptimConstraintsBounds(Scene):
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
        h_title = Text("Tối ưu một biến\n& Bẫy điểm biên", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.25)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("120 m dây lưới rào sát tường — diện tích tối đa?", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.7)
        h_sub.move_to([0, 2.05, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("x + y + x = 120 m   ⇒   A(x) = x(120 − 2x)", font=FONT, font_size=26, color=CYAN)
        fitw(h_f1, 6.8)
        h_f2 = Text("Quy trình 4 bước để không bao giờ sót cực trị", font=FONT, font_size=24, color=EMERALD)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_model ----
        self.start_seg("s02_model")
        header = self.make_header("Bước 1: Mô hình hóa", "Dùng 120 m dây lưới cho 3 cạnh sát tường")
        wall = Line([-3.1, 2.9, 0], [3.1, 2.9, 0], color="#64748b", stroke_width=10)
        wall_lbl = Text("Bờ tường cố định", font=FONT, font_size=21, color="#94a3b8").next_to(wall, UP, buff=0.16)
        fence = Polygon(
            [-2.2, 2.9, 0], [-2.2, 0.2, 0], [2.2, 0.2, 0], [2.2, 2.9, 0],
            color=CYAN, stroke_width=4, fill_color=CYAN, fill_opacity=0.16,
        )
        lbl_x_l = Text("x", font=FONT, font_size=28, color=AMBER).next_to([-2.2, 1.55, 0], LEFT, buff=0.22)
        lbl_x_r = Text("x", font=FONT, font_size=28, color=AMBER).next_to([2.2, 1.55, 0], RIGHT, buff=0.22)
        lbl_y = Text("y = 120 − 2x", font=FONT, font_size=26, color=EMERALD).next_to([0, 0.2, 0], DOWN, buff=0.26)
        area_lbl = Text("A(x) = x · y", font=FONT, font_size=28, color=WHITE).move_to([0, 1.55, 0])
        model_grp = VGroup(wall, wall_lbl, fence, lbl_x_l, lbl_x_r, lbl_y, area_lbl)
        badge = self.make_badge("A(x) = x(120 − 2x)", "Khai triển: A(x) = 120x − 2x²", CYAN)
        self.play(FadeIn(header), FadeIn(panel), Create(wall), FadeIn(wall_lbl), Create(fence),
                  FadeIn(lbl_x_l), FadeIn(lbl_x_r), FadeIn(lbl_y), FadeIn(area_lbl), FadeIn(badge), run_time=1.8)
        self.end_seg(pad=5.8)

        # ---- s03_domain ----
        self.start_seg("s03_domain")
        hdr2 = self.make_header("Bước 2: Miền khả thi", "Điều kiện vật lý khóa chặt biến x")
        dom_txt = VGroup(
            Text("•  Chiều rộng không âm:   x ≥ 0", font=FONT, font_size=26, color=WHITE),
            Text("•  Chiều dài không âm:   120 − 2x ≥ 0  ⇒  x ≤ 60", font=FONT, font_size=26, color=WHITE),
            Text("⇒  Đoạn đóng khả thi:   x ∈ [0, 60]", font=FONT, font_size=28, color=AMBER),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.38).move_to([0, 2.35, 0])
        for row in dom_txt:
            fitw(row, 6.9)
        seg_line = Line([-2.8, 0.15, 0], [2.8, 0.15, 0], color=EMERALD, stroke_width=8)
        d0 = Dot([-2.8, 0.15, 0], radius=0.11, color=AMBER)
        d60 = Dot([2.8, 0.15, 0], radius=0.11, color=AMBER)
        l0 = Text("0 m", font=FONT, font_size=22, color=AMBER).next_to(d0, DOWN, buff=0.2)
        l60 = Text("60 m", font=FONT, font_size=22, color=AMBER).next_to(d60, DOWN, buff=0.2)
        dom_bar = VGroup(seg_line, d0, d60, l0, l60)
        b2 = self.make_badge("Miền đóng [0, 60]", "Có thể tồn tại cực trị ở giữa hoặc tại hai đầu mút!", AMBER)
        self.play(ReplacementTransform(header, hdr2), FadeOut(model_grp), FadeIn(dom_txt),
                  Create(seg_line), FadeIn(d0), FadeIn(d60), FadeIn(l0), FadeIn(l60),
                  ReplacementTransform(badge, b2), run_time=1.6)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_critical ----
        self.start_seg("s04_critical")
        hdr3 = self.make_header("Bước 3: Điểm tới hạn", "Giải phương trình đạo hàm bằng 0")
        crit_txt = VGroup(
            Text("A(x) = 120x − 2x²", font=FONT, font_size=30, color=CYAN),
            Text("A′(x) = 120 − 4x", font=FONT, font_size=32, color=AMBER),
            Text("A′(x) = 0   ⇒   4x = 120   ⇒   x = 30 m", font=FONT, font_size=28, color=EMERALD),
            Text("Suy ra:   y = 120 − 2(30) = 60 m", font=FONT, font_size=28, color=WHITE),
        ).arrange(DOWN, buff=0.42).move_to([0, 1.55, 0])
        for row in crit_txt:
            fitw(row, 7.0)
        b3 = self.make_badge("x = 30 m  |  y = 60 m", "Điểm dừng duy nhất bên trong (0, 60)", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(dom_txt), FadeOut(dom_bar),
                  FadeIn(crit_txt), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_curve_peak ----
        self.start_seg("s05_curve_peak")
        hdr4 = self.make_header("Đồ thị diện tích A(x)", "Đỉnh parabol nằm ngay tại x = 30 m")
        axes = Axes(
            x_range=[0, 62, 15], y_range=[0, 2100, 600],
            x_length=6.4, y_length=4.0,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0.05, 1.35, 0])
        curve_a = axes.plot(lambda x: A(x), x_range=[0, 60], color=CYAN, stroke_width=4)
        peak_dot = Dot(axes.c2p(30, 1800), radius=0.12, color=EMERALD)
        peak_dash = DashedLine(axes.c2p(30, 0), axes.c2p(30, 1800), color=EMERALD, stroke_width=2.2)
        lbl_pk = Text("(30 ; 1 800)", font=FONT, font_size=23, color=EMERALD).next_to(peak_dot, UP, buff=0.16)
        lbl_inc = Text("A′ > 0", font=FONT, font_size=22, color=AMBER).move_to(axes.c2p(12, 1150))
        lbl_dec = Text("A′ < 0", font=FONT, font_size=22, color=ROSE).move_to(axes.c2p(48, 1150))
        graph_a = VGroup(axes, curve_a, peak_dash, peak_dot, lbl_pk, lbl_inc, lbl_dec)
        b4 = self.make_badge("Cực đại tại x = 30 m", "A(30) = 30 × 60 = 1 800 m²", CYAN)
        self.play(ReplacementTransform(header, hdr4), FadeOut(crit_txt), Create(axes),
                  Create(curve_a), Create(peak_dash), FadeIn(peak_dot), FadeIn(lbl_pk),
                  FadeIn(lbl_inc), FadeIn(lbl_dec), ReplacementTransform(badge, b4), run_time=1.8)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_second_deriv ----
        self.start_seg("s06_second_deriv")
        hdr5 = self.make_header("Kiểm tra đạo hàm cấp hai", "Xác nhận chắc chắn đây là cực đại")
        b5 = self.make_badge("A″(x) = −4 < 0", "Đồ thị lõm xuống toàn miền ⇒ cực đại toàn cục!", EMERALD)
        self.play(ReplacementTransform(header, hdr5), ReplacementTransform(badge, b5),
                  peak_dot.animate.scale(1.3), run_time=1.2)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_boundary_check ----
        self.start_seg("s07_boundary_check")
        hdr6 = self.make_header("Bước 4: So sánh hai biên", "Không bao giờ bỏ qua đầu mút đoạn đóng")
        d_left = Dot(axes.c2p(0, 0), radius=0.11, color=AMBER)
        d_right = Dot(axes.c2p(60, 0), radius=0.11, color=AMBER)
        l_left = Text("A(0) = 0", font=FONT, font_size=21, color=AMBER).next_to(d_left, UR, buff=0.14)
        l_right = Text("A(60) = 0", font=FONT, font_size=21, color=AMBER).next_to(d_right, UL, buff=0.14)
        bnd_grp = VGroup(d_left, d_right, l_left, l_right)
        b6 = self.make_badge("0  <  1 800  >  0", "Thắng lớn nhất vẫn là A(30) = 1 800 m²!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeIn(bnd_grp),
                  ReplacementTransform(badge, b6), run_time=1.4)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_trap_intro ----
        self.start_seg("s08_trap_intro")
        hdr7 = self.make_header("Cái bẫy điểm biên", "Điểm dừng f′ = 0 chưa chắc thắng biên!")
        trap_txt = VGroup(
            Text("Nhiều bài toán trên đoạn đóng [a, b]:", font=FONT, font_size=26, color=WHITE),
            Text("•  Điểm dừng có thể chỉ là cực tiểu", font=FONT, font_size=26, color=AMBER),
            Text("•  Giá trị lớn nhất lại nằm ngay ở biên!", font=FONT, font_size=28, color=ROSE),
        ).arrange(DOWN, buff=0.38).move_to([0, 1.55, 0])
        for row in trap_txt:
            fitw(row, 7.0)
        b7 = self.make_badge("Cảnh báo quan trọng!", "Luôn lập bảng giá trị gồm điểm dừng và hai đầu mút.", ROSE)
        self.play(ReplacementTransform(header, hdr7), FadeOut(graph_a), FadeOut(bnd_grp),
                  FadeIn(trap_txt), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.2)

        # ---- s09_trap_example ----
        self.start_seg("s09_trap_example")
        hdr8 = self.make_header("Ví dụ bẫy biên", "g(x) = x³ − 3x² + 2 trên [0, 4]")
        ax2 = Axes(
            x_range=[0, 4.2, 1], y_range=[-4, 20, 6],
            x_length=6.4, y_length=4.0,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0.05, 1.35, 0])
        cg = ax2.plot(lambda x: g(x), x_range=[0, 4], color=VIOLET, stroke_width=4)
        p0 = Dot(ax2.c2p(0, 2), radius=0.1, color=AMBER)
        p2 = Dot(ax2.c2p(2, -2), radius=0.11, color=CYAN)
        p4 = Dot(ax2.c2p(4, 18), radius=0.13, color=ROSE)
        t0 = Text("g(0)=2", font=FONT, font_size=20, color=AMBER).next_to(p0, UR, buff=0.1)
        t2 = Text("g(2)=−2 (min)", font=FONT, font_size=20, color=CYAN).next_to(p2, UR, buff=0.1)
        t4 = Text("g(4)=18 (MAX!)", font=FONT, font_size=22, color=ROSE).next_to(p4, UL, buff=0.12)
        g_grp = VGroup(ax2, cg, p0, p2, p4, t0, t2, t4)
        b8 = self.make_badge("MAX nằm tại biên x = 4!", "g(0) = 2  •  g(2) = −2  •  g(4) = 18", ROSE)
        self.play(ReplacementTransform(header, hdr8), FadeOut(trap_txt),
                  Create(ax2), Create(cg), FadeIn(p0), FadeIn(p2), FadeIn(p4),
                  FadeIn(t0), FadeIn(t2), FadeIn(t4), ReplacementTransform(badge, b8), run_time=1.8)
        header, badge = hdr8, b8
        self.end_seg(pad=6.2)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(g_grp), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Tối ưu một biến", "Bốn bước bất biến — không sót đáp số")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = VGroup(
            Text("1. Mô hình hóa hàm mục tiêu f(x)", font=FONT, font_size=27, color=WHITE),
            Text("2. Khóa chặt miền khả thi [a, b]", font=FONT, font_size=27, color=WHITE),
            Text("3. Giải f′(x) = 0 tìm điểm tới hạn", font=FONT, font_size=27, color=CYAN),
            Text("4. So sánh điểm tới hạn & hai biên!", font=FONT, font_size=27, color=EMERALD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.34).move_to(s_card.get_center())
        for row in s_lines:
            fitw(row, 6.9)
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        # Pad to >= 184s
        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
