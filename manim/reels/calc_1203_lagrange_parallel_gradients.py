"""Reel calc-1203-lagrange-parallel-gradients:
Nhân tử Lagrange: Vì sao cực trị có điều kiện xảy ra khi hai gradient cùng phương?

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

from common import FONT, GOLD, DIM, BLUE, GREEN, RED, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1203_lagrange_parallel_gradients import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1203_lag")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: max/min of xy subject to x^2 + y^2 = 2
assert abs(1.0 * 1.0 - 1.0) < 1e-12
assert abs(1.0**2 + 1.0**2 - 2.0) < 1e-12
# Shadow price check: k = 2.2 => max xy = 1.1, delta = 0.1 = lambda * 0.2
assert abs(0.5 * 0.2 - 0.1) < 1e-12


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class LagrangeParallelGradients(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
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

    def end_seg(self, pad: float = 4.8):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=40, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_card(self, line1: str, line2: str, accent=CYAN, y=-3.35):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.6, height=1.75,
            fill_color=CARD_BG, fill_opacity=0.92, stroke_color=accent, stroke_width=2.2,
        ).move_to([0, y, 0])
        t1 = Text(line1, font=FONT, font_size=30, color=accent)
        fitw(t1, 7.1)
        t1.move_to([0, y + 0.36, 0])
        t2 = Text(line2, font=FONT, font_size=23, color="#e2e8f0")
        fitw(t2, 7.1)
        t2.move_to([0, y - 0.36, 0])
        return VGroup(box, t1, t2)

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Nhân tử Lagrange\n& hai gradient cùng phương", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Tối ưu khi bị trói trên một đường ràng buộc", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.15, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("max f(x, y)  với  g(x, y) = k", font=FONT, font_size=32, color=CYAN).move_to([0, -0.15, 0])
        q2 = Text("⇒   ∇f  =  λ · ∇g", font=FONT, font_size=34, color=EMERALD).move_to([0, -1.00, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.2)
        self.play(Write(q2), run_time=1.2)
        self.end_seg(pad=4.6)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        # ── SHARED 2D CONTOUR STAGE ───────────────────────────────────────
        CX, CY = 0.0, 1.45
        SC = 1.25  # 1 math unit = 1.25 screen units

        def pt(x: float, y: float):
            return np.array([CX + x * SC, CY + y * SC, 0.0])

        stage = RoundedRectangle(
            corner_radius=0.22, width=7.4, height=6.15,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY, 0])
        ax_x = Line(pt(-2.5, 0), pt(2.5, 0), stroke_color="#475569", stroke_width=1.8)
        ax_y = Line(pt(0, -2.1), pt(0, 2.1), stroke_color="#475569", stroke_width=1.8)
        # Constraint circle x^2 + y^2 = 2 (radius = sqrt(2))
        R_C = math.sqrt(2.0)
        circle = Circle(radius=R_C * SC, stroke_color=CYAN, stroke_width=3.8).move_to([CX, CY, 0])

        hdr = self.make_header("f(x, y) = x · y  trên  x² + y² = 2", "Các đường mức hypebol x·y = c và đường tròn ràng buộc")
        card = self.make_card("g(x, y) = x² + y² = 2", "Điểm (x, y) bị buộc nằm trên đường tròn bán kính √2", CYAN)

        self.start_seg("s02_setup")
        self.play(FadeIn(hdr), FadeIn(stage), Create(ax_x), Create(ax_y), Create(circle), FadeIn(card), run_time=1.2)
        self.end_seg(pad=4.6)

        def build_hyperbola(c_val: float, color=AMBER, width=2.8) -> VGroup:
            g = VGroup()
            if abs(c_val) < 0.04:
                return g
            # Clamp inside stage box
            xs_pos = np.linspace(max(0.18, abs(c_val) / 1.95), 2.35, 90)
            for sgn in (1.0, -1.0):
                pts = []
                for xv in xs_pos:
                    x = sgn * xv
                    y = c_val / x
                    if abs(y) <= 1.95:
                        pts.append(pt(x, y))
                if len(pts) >= 2:
                    vm = VMobject(stroke_color=color, stroke_width=width)
                    vm.set_points_as_corners(pts)
                    g.add(vm)
            return g

        # Background faint contours
        faint_c = VGroup(*[build_hyperbola(cv, color="#334155", width=1.6) for cv in (0.35, 0.70, 1.35)])

        c_tr = ValueTracker(0.42)
        live_hyp = VGroup()

        def update_hyp(mob):
            safe_clear(mob)
            cv = c_tr.get_value()
            col = EMERALD if abs(cv - 1.0) < 0.06 else (ROSE if cv > 1.06 else AMBER)
            mob.add(build_hyperbola(cv, color=col, width=3.8))
            lbl = Text(f"c = {cv:.2f}", font=FONT, font_size=24, color=col).move_to([-2.45, CY + 2.45, 0])
            lbl.set_z_index(20)
            mob.add(lbl)

        live_hyp.add_updater(update_hyp)
        update_hyp(live_hyp)

        self.start_seg("s03_contours")
        card2 = self.make_card("Đường đồng mức hypebol x·y = c", "Tăng c dần: các đường mức dịch ra xa gốc tọa độ", AMBER)
        self.play(ReplacementTransform(card, card2), FadeIn(faint_c), FadeIn(live_hyp), run_time=0.9)
        card = card2
        self.play(c_tr.animate.set_value(0.75), run_time=2.8, rate_func=smooth)
        self.end_seg(pad=4.6)

        # Show crossing point on circle with non-parallel gradients
        self.start_seg("s04_crossing")
        card3 = self.make_card("Đường mức CẮT qua đường tròn", "∇f có thành phần dọc đường tròn → vẫn tăng được f!", ROSE)
        self.play(ReplacementTransform(card, card3), run_time=0.5)
        card = card3

        # Pick theta = pi/10 on circle where x*y ~ 0.59
        th = 0.34
        px_m, py_m = R_C * math.cos(th), R_C * math.sin(th)
        c_cross = px_m * py_m
        self.play(c_tr.animate.set_value(c_cross), run_time=1.0)

        p_dot = Dot(pt(px_m, py_m), radius=0.09, color=WHITE)
        # ∇f = (y, x), ∇g = (2x, 2y)
        arr_f = Arrow(pt(px_m, py_m), pt(px_m + 0.55 * py_m, py_m + 0.55 * px_m), buff=0, stroke_color=EMERALD, stroke_width=4.0, tip_length=0.18)
        arr_g = Arrow(pt(px_m, py_m), pt(px_m + 0.38 * 2 * px_m, py_m + 0.38 * 2 * py_m), buff=0, stroke_color=CYAN, stroke_width=4.0, tip_length=0.18)
        lf = Text("∇f", font=FONT, font_size=22, color=EMERALD).move_to(arr_f.get_end() + UP * 0.22)
        lg = Text("∇g", font=FONT, font_size=22, color=CYAN).move_to(arr_g.get_end() + RIGHT * 0.25)
        cross_vecs = VGroup(p_dot, arr_f, arr_g, lf, lg)
        self.play(FadeIn(cross_vecs), run_time=1.2)
        self.end_seg(pad=4.6)

        # Slide up to tangency (1, 1) where c = 1.0
        self.start_seg("s05_tangent_moment")
        card4 = self.make_card("Vừa chạm TIẾP XÚC tại (1, 1)", "Đẩy c > 1 sẽ tách hẳn khỏi đường tròn!", EMERALD)
        self.play(ReplacementTransform(card, card4), FadeOut(cross_vecs), run_time=0.6)
        card = card4
        self.play(c_tr.animate.set_value(1.0), run_time=2.8, rate_func=smooth)
        self.play(c_tr.animate.set_value(1.30), run_time=2.2, rate_func=smooth)
        self.play(c_tr.animate.set_value(1.0), run_time=2.2, rate_func=smooth)
        self.end_seg(pad=4.6)

        # Parallel gradients at (1, 1)
        self.start_seg("s06_parallel_gradients")
        card5 = self.make_card("∇f(1, 1) = (1, 1)  ∥  ∇g(1, 1) = (2, 2)", "Chung tiếp tuyến ⇒ hai pháp tuyến cùng phương!", EMERALD)
        self.play(ReplacementTransform(card, card5), run_time=0.5)
        card = card5

        p_opt = Dot(pt(1.0, 1.0), radius=0.11, color=AMBER)
        vec_g_opt = Arrow(pt(1.0, 1.0), pt(1.95, 1.95), buff=0, stroke_color=CYAN, stroke_width=4.6, tip_length=0.20)
        vec_f_opt = Arrow(pt(1.0, 1.0), pt(1.50, 1.50), buff=0, stroke_color=EMERALD, stroke_width=5.4, tip_length=0.19)
        lbl_g_opt = Text("∇g = (2, 2)", font=FONT, font_size=21, color=CYAN).move_to(pt(2.05, 1.15))
        lbl_f_opt = Text("∇f = (1, 1)", font=FONT, font_size=21, color=EMERALD).move_to(pt(0.45, 1.72))
        opt_vecs = VGroup(p_opt, vec_g_opt, vec_f_opt, lbl_g_opt, lbl_f_opt)
        self.play(FadeIn(opt_vecs), run_time=1.3)
        self.play(Indicate(opt_vecs, color=AMBER, scale_factor=1.06), run_time=1.4)
        self.end_seg(pad=4.6)

        self.start_seg("s07_lambda_meaning")
        card6 = self.make_card("∇f = λ · ∇g  với  λ = 1/2", "λ đo độ nhạy của f_max khi nới ràng buộc k", AMBER)
        self.play(ReplacementTransform(card, card6), run_time=0.5)
        card = card6
        self.end_seg(pad=4.6)

        live_hyp.clear_updaters()
        self.play(FadeOut(VGroup(live_hyp, faint_c, opt_vecs)), run_time=0.5)

        # ── SOLVE ALGEBRAIC SYSTEM ────────────────────────────────────────
        self.start_seg("s08_solve_algebra")
        self.play(FadeOut(VGroup(circle, ax_x, ax_y)), run_time=0.4)
        alg_rows = VGroup(
            Text("y = 2λx", font=FONT, font_size=31, color=CYAN).move_to([0, 3.10, 0]),
            Text("x = 2λy", font=FONT, font_size=31, color=CYAN).move_to([0, 2.25, 0]),
            Text("x² + y² = 2", font=FONT, font_size=31, color=AMBER).move_to([0, 1.40, 0]),
            Text("⇒  4 điểm: (±1, ±1)", font=FONT, font_size=33, color=EMERALD).move_to([0, 0.25, 0]),
        )
        card7 = self.make_card("Giải hệ Lagrange", "Tất cả ứng viên đối xứng ở 4 góc phần tư", CYAN)
        self.play(ReplacementTransform(card, card7), LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in alg_rows], lag_ratio=0.45), run_time=3.0)
        card = card7
        self.end_seg(pad=4.6)

        self.play(FadeOut(alg_rows), run_time=0.4)

        # ── 4 CANDIDATE POINTS ON CIRCLE ──────────────────────────────────
        self.start_seg("s09_max_and_min")
        self.play(Create(ax_x), Create(ax_y), Create(circle), run_time=0.6)
        pts_info = [
            (1, 1, "MAX +1\nλ = +½", EMERALD, 0.42, 0.42),
            (-1, -1, "MAX +1\nλ = +½", EMERALD, -0.45, -0.42),
            (1, -1, "MIN −1\nλ = −½", ROSE, 0.48, -0.42),
            (-1, 1, "MIN −1\nλ = −½", ROSE, -0.48, 0.42),
        ]
        cand_grp = VGroup()
        for xv, yv, txt, col, dx, dy in pts_info:
            d = Dot(pt(xv, yv), radius=0.11, color=col)
            l = Text(txt, font=FONT, font_size=20, color=col, line_spacing=1.05).move_to(pt(xv + dx, yv + dy))
            cand_grp.add(VGroup(d, l))
        card8 = self.make_card("Cực đại f = +1  |  Cực tiểu f = −1", "λ > 0: cùng chiều  •  λ < 0: ngược chiều", EMERALD)
        self.play(ReplacementTransform(card, card8), LaggedStart(*[FadeIn(c, scale=0.8) for c in cand_grp], lag_ratio=0.35), run_time=2.5)
        card = card8
        self.end_seg(pad=4.6)

        # ── SHADOW PRICE CHECK ────────────────────────────────────────────
        self.start_seg("s10_shadow_price")
        card9 = self.make_card("Giá bóng: k = 2 → 2,2 (Δk = 0,2)", "f_max tăng 1,0 → 1,1  =  λ · Δk = 0,5 · 0,2!", AMBER)
        circle_big = Circle(radius=math.sqrt(2.2) * SC, stroke_color=AMBER, stroke_width=3.2).move_to([CX, CY, 0])
        self.play(ReplacementTransform(card, card9), Create(circle_big), run_time=1.8)
        card = card9
        self.play(Indicate(circle_big, color=WHITE, scale_factor=1.03), run_time=1.4)
        self.end_seg(pad=4.6)

        self.play(FadeOut(VGroup(stage, ax_x, ax_y, circle, circle_big, cand_grp, card)), run_time=0.55)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Nguyên lý vàng Lagrange", "Tối ưu có điều kiện bằng hình học")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)

        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.6, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("∇f(x, y)  =  λ · ∇g(x, y)", font=FONT, font_size=36, color=EMERALD).move_to([0, 2.25, 0])
        st2 = Text("g(x, y)  =  k", font=FONT, font_size=34, color=CYAN).move_to([0, 1.25, 0])
        st3 = Text("Đường mức f vừa chạm tiếp xúc đường ràng buộc g", font=FONT, font_size=23, color="#e2e8f0")
        fitw(st3, 7.0)
        st3.move_to([0, 0.25, 0])

        self.play(FadeIn(sbox), Write(st1), Write(st2), FadeIn(st3), run_time=1.6)
        self.end_seg(pad=4.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
