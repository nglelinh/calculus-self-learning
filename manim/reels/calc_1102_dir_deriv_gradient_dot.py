"""Reel calc-1102-dir-deriv-gradient-dot:
Đạo hàm theo hướng và Gradient: Tích vô hướng quyết định tốc độ tăng.

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1102_dir_deriv_gradient_dot import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1102_dir")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
GRAD_NORM = math.sqrt(2**2 + 4**2)
assert abs(GRAD_NORM - math.sqrt(20.0)) < 1e-12
assert abs(2 * 0.6 + 4 * 0.8 - 4.4) < 1e-12


def safe_clear(mob: VMobject):
    for m in mob.family_members_with_points():
        m.set_points(np.zeros((0, 3)))
    mob.submobjects.clear()


class DirDerivGradientDot(Scene):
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
        h_title = Text("Đạo hàm theo hướng\n& Gradient", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.25)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Một tích vô hướng đo độ dốc theo mọi hướng!", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 2.05, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("D_u f = ∇f · u = ‖∇f‖ · cos θ", font=FONT, font_size=30, color=CYAN)
        h_f2 = Text("Xoay vector đơn vị u để thấy mọi giá trị", font=FONT, font_size=24, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_unit_vec ----
        self.start_seg("s02_unit_vec")
        header = self.make_header("Bước 1: Chuẩn hóa hướng đi", "Luôn dùng vector đơn vị ‖u‖ = 1")
        u_txt = VGroup(
            Text("Nếu dùng vector v quá dài → tốc độ bị phóng đại giả!", font=FONT, font_size=25, color=ROSE),
            Text("Luôn chuẩn hóa về độ dài 1:", font=FONT, font_size=27, color=WHITE),
            Text("u  =  v / ‖v‖   (‖u‖ = 1)", font=FONT, font_size=32, color=CYAN),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in u_txt:
            fitw(row, 7.1)
        badge = self.make_badge("Công bằng cho mọi hướng", "So sánh độ dốc trên cùng một bước đi dài 1 đơn vị", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(u_txt), FadeIn(badge), run_time=1.5)
        self.end_seg(pad=6.0)

        # ---- s03_dot_formula ----
        self.start_seg("s03_dot_formula")
        hdr2 = self.make_header("Công thức tích vô hướng", "Chiếu gradient lên hướng đi u")
        dot_txt = VGroup(
            Text("D_u f(P)  =  ∇f(P) · u", font=FONT, font_size=34, color=EMERALD),
            Text("=  ‖∇f(P)‖ · cos θ", font=FONT, font_size=34, color=AMBER),
            Text("θ là góc giữa vector ∇f và hướng đi u", font=FONT, font_size=24, color=WHITE),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in dot_txt:
            fitw(row, 7.1)
        b2 = self.make_badge("−‖∇f‖  ≤  D_u f  ≤  +‖∇f‖", "Bởi vì cos θ luôn nằm trong đoạn [−1, 1]!", AMBER)
        self.play(ReplacementTransform(header, hdr2), FadeOut(u_txt),
                  FadeIn(dot_txt), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_example_grad ----
        self.start_seg("s04_example_grad")
        hdr3 = self.make_header("Ví dụ: f(x, y) = x² + 2y²", "Tính gradient tại điểm P(1, 1)")
        ex_txt = VGroup(
            Text("∂f/∂x = 2x   ⇒   fₓ(1, 1) = 2", font=FONT, font_size=29, color=CYAN),
            Text("∂f/∂y = 4y   ⇒   fᵧ(1, 1) = 4", font=FONT, font_size=29, color=VIOLET),
            Text("∇f(1, 1) = (2, 4)", font=FONT, font_size=34, color=EMERALD),
            Text("‖∇f‖ = √(2² + 4²) = √20 ≈ 4,47", font=FONT, font_size=29, color=AMBER),
        ).arrange(DOWN, buff=0.38).move_to([0, 1.5, 0])
        for row in ex_txt:
            fitw(row, 7.0)
        b3 = self.make_badge("Độ lớn cực đại: √20 ≈ 4,47", "Gradient chỉ sẵn hướng tăng nhanh nhất!", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(dot_txt),
                  FadeIn(ex_txt), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_rotate_sweep ----
        self.start_seg("s05_rotate_sweep")
        hdr4 = self.make_header("Xoay hướng u quanh P(1, 1)", "Độ dốc chạy đúng theo hình sóng cos θ")

        center = np.array([0.0, 2.2, 0.0])
        radius = 1.65
        circ = Circle(radius=radius, color="#475569", stroke_width=2.5).move_to(center)
        base_ang = math.atan2(4.0, 2.0)  # gradient direction
        g_end = center + radius * np.array([math.cos(base_ang), math.sin(base_ang), 0.0])
        g_arr = Arrow(center, g_end, buff=0, color=EMERALD, stroke_width=6, max_tip_length_to_length_ratio=0.18)
        g_lbl = Text("∇f", font=FONT, font_size=24, color=EMERALD).next_to(g_end, UR, buff=0.08)

        theta_tracker = ValueTracker(0.0)

        # Dynamic unit vector + projection
        dyn_grp = VGroup()
        def update_dyn(mob):
            safe_clear(mob)
            th = theta_tracker.get_value()
            ang = base_ang + th
            u_end = center + radius * np.array([math.cos(ang), math.sin(ang), 0.0])
            u_arr = Arrow(center, u_end, buff=0, color=CYAN, stroke_width=5, max_tip_length_to_length_ratio=0.18)
            proj_len = radius * math.cos(th)
            p_end = center + proj_len * np.array([math.cos(base_ang), math.sin(base_ang), 0.0])
            proj_line = Line(u_end, p_end, color=AMBER, stroke_width=2.5, stroke_opacity=0.8)
            proj_seg = Line(center, p_end, color=AMBER, stroke_width=7)
            mob.add(proj_line, proj_seg, u_arr)
        update_dyn(dyn_grp)
        dyn_grp.add_updater(update_dyn)

        # Cosine readout bar below circle inside panel
        wave_ax = Axes(
            x_range=[0, 2 * math.pi, math.pi / 2], y_range=[-4.8, 4.8, 4.47],
            x_length=5.8, y_length=1.45,
            axis_config={"color": "#64748b", "stroke_width": 1.8, "include_tip": False},
        ).move_to([0, -0.35, 0])
        wave_curve = wave_ax.plot(lambda x: GRAD_NORM * math.cos(x), x_range=[0, 2 * math.pi], color=AMBER, stroke_width=3)
        w_dot = Dot(color=CYAN, radius=0.10)
        w_dot.add_updater(lambda d: d.move_to(wave_ax.c2p(theta_tracker.get_value() % (2 * math.pi), GRAD_NORM * math.cos(theta_tracker.get_value()))))

        b4 = self.make_badge("D_u f = √20 · cos θ", "Xoay u một vòng: tốc độ biến thiên từ +4,47 đến −4,47", AMBER)
        self.play(ReplacementTransform(header, hdr4), FadeOut(ex_txt),
                  Create(circ), GrowArrow(g_arr), FadeIn(g_lbl),
                  Create(wave_ax), Create(wave_curve), FadeIn(w_dot),
                  ReplacementTransform(badge, b4), run_time=1.6)
        self.add(dyn_grp)
        self.play(theta_tracker.animate.set_value(2 * math.pi), run_time=5.5, rate_func=linear)
        header, badge = hdr4, b4
        self.end_seg(pad=5.5)

        # ---- s06_max_ascent ----
        self.start_seg("s06_max_ascent")
        hdr5 = self.make_header("Mốc 1: θ = 0° (cùng chiều ∇f)", "Hướng leo dốc nhanh nhất")
        b5 = self.make_badge("D_u f = +√20 ≈ +4,47", "cos 0° = 1  ⇒  cực đại tuyệt đối!", EMERALD)
        self.play(ReplacementTransform(header, hdr5), ReplacementTransform(badge, b5),
                  theta_tracker.animate.set_value(0.0), run_time=1.6)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_zero_level ----
        self.start_seg("s07_zero_level")
        hdr6 = self.make_header("Mốc 2: θ = 90° (vuông góc ∇f)", "Đi dọc đường mức — độ cao không đổi")
        b6 = self.make_badge("D_u f = 0", "cos 90° = 0  ⇒  gradient luôn vuông góc đường mức!", CYAN)
        self.play(ReplacementTransform(header, hdr6), ReplacementTransform(badge, b6),
                  theta_tracker.animate.set_value(math.pi / 2), run_time=1.8)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_min_descent ----
        self.start_seg("s08_min_descent")
        hdr7 = self.make_header("Mốc 3: θ = 180° (ngược chiều ∇f)", "Hướng hạ dốc nhanh nhất — Gradient Descent")
        b7 = self.make_badge("D_u f = −√20 ≈ −4,47", "cos 180° = −1  ⇒  bước ngược −∇f để giảm nhanh nhất!", ROSE)
        self.play(ReplacementTransform(header, hdr7), ReplacementTransform(badge, b7),
                  theta_tracker.animate.set_value(math.pi), run_time=1.8)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_check_vec ----
        self.start_seg("s09_check_vec")
        dyn_grp.clear_updaters()
        w_dot.clear_updaters()
        hdr8 = self.make_header("Thử hướng bất kỳ v = (3, 4)", "Chuẩn hóa trước rồi mới nhân vô hướng")
        chk_txt = VGroup(
            Text("‖v‖ = √(3² + 4²) = 5", font=FONT, font_size=29, color=WHITE),
            Text("u = v / 5 = (0,6 ; 0,8)", font=FONT, font_size=30, color=CYAN),
            Text("D_u f = ∇f · u = 2(0,6) + 4(0,8)", font=FONT, font_size=29, color=AMBER),
            Text("= 1,2 + 3,2 = 4,40  (gần max 4,47!)", font=FONT, font_size=30, color=EMERALD),
        ).arrange(DOWN, buff=0.40).move_to([0, 1.5, 0])
        for row in chk_txt:
            fitw(row, 7.1)
        b8 = self.make_badge("Kết quả: D_u f = 4,40", "Đừng quên bước chia cho ‖v‖ = 5!", EMERALD)
        self.play(ReplacementTransform(header, hdr8),
                  FadeOut(circ), FadeOut(g_arr), FadeOut(g_lbl),
                  FadeOut(wave_ax), FadeOut(wave_curve), FadeOut(dyn_grp), FadeOut(w_dot),
                  FadeIn(chk_txt), ReplacementTransform(badge, b8), run_time=1.5)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(chk_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Gradient", "Tích vô hướng quyết định tốc độ tăng")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_items = [
            Text("1. Chuẩn hóa:  u = v / ‖v‖", font=FONT, font_size=28, color=CYAN),
            Text("2. Tính:  D_u f = ∇f · u = ‖∇f‖ cos θ", font=FONT, font_size=27, color=AMBER),
            Text("3. 0°: tăng max  |  90°: mức  |  180°: giảm max", font=FONT, font_size=25, color=EMERALD),
        ]
        for row in s_items:
            fitw(row, 6.8)
        s_lines = VGroup(*s_items).arrange(DOWN, aligned_edge=LEFT, buff=0.40).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
