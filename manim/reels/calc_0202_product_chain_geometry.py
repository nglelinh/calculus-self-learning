"""Reel calc-0202-product-chain-geometry (Bài 02_02):
Hình học của Quy tắc tích và Quy tắc chuỗi.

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
from vo_scripts_calc_0202_product_chain_geometry import SEGMENTS

# ── 9:16 @ 24fps ──────────────────────────────────────────────────────────
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0202_pc")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# ── Mathematical verification ─────────────────────────────────────────────
# Product rule check: u = x^2, v = x^3 at x = 2
u2, v2 = 2**2, 2**3
du2, dv2 = 2 * 2, 3 * (2**2)
assert u2 * dv2 + v2 * du2 == 80
assert 5 * (2**4) == 80
assert du2 * dv2 == 48
# Chain rule check: u = x^2, y = u^3 at x = 1 => du/dx = 2, dy/du = 3, dy/dx = 6
assert 2 * 3 == 6
assert 6 * (1**5) == 6


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class ProductChainGeometry(Scene):
    def _load_timeline(self):
        if TIMELINE_PATH.exists():
            self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
        else:
            self._durs = {}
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

    def end_seg(self, pad: float = 1.6):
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
        h_title = Text("Quy tắc tích &\nQuy tắc chuỗi", font=TITLE_FONT, font_size=56, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Nhìn bằng hình học — hiểu ngay bản chất", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        wrong_box = RoundedRectangle(
            corner_radius=0.22, width=6.8, height=1.65,
            fill_color="#2a121b", fill_opacity=0.92, stroke_color=ROSE, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        wrong_eq = Text("(u · v)'  ≠  u' · v'", font=FONT, font_size=40, color=ROSE).move_to([0, -0.15, 0])
        wrong_sub = Text("Vì sao đoán nhanh này lại sai?", font=FONT, font_size=22, color="#fda4af").move_to([0, -0.82, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(wrong_box, scale=0.92), Write(wrong_eq), FadeIn(wrong_sub), run_time=1.3)
        self.play(Indicate(wrong_eq, color=AMBER, scale_factor=1.08), run_time=1.1)
        self.end_seg(pad=4.2)

        self.play(FadeOut(VGroup(h_title, h_sub, wrong_box, wrong_eq, wrong_sub)), run_time=0.55)

        # ── ACT 1: PRODUCT RULE RECTANGLE ─────────────────────────────────
        hdr = self.make_header("Hình học Quy tắc tích", "Diện tích hình chữ nhật A(x) = u(x) · v(x)")
        stage = RoundedRectangle(
            corner_radius=0.24, width=7.6, height=6.1,
            fill_color="#090e1c", fill_opacity=0.92, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, 1.45, 0])

        # Anchor bottom-left of rectangle at (-2.75, -0.85)
        OX, OY = -2.75, -0.85
        U0, V0 = 3.85, 2.95
        dx_t = ValueTracker(0.0)  # scales Δu, Δv visually from 0 to 1.0

        rect_grp = VGroup()

        def update_rect(mob):
            safe_clear(mob)
            d = dx_t.get_value()
            du = 1.45 * d
            dv = 1.15 * d

            # Base u * v
            base = Rectangle(
                width=U0, height=V0,
                fill_color="#1d4ed8", fill_opacity=0.42,
                stroke_color=BLUE, stroke_width=2.8,
            ).move_to([OX + U0 / 2, OY + V0 / 2, 0])
            lbl_uv = Text("u · v", font=FONT, font_size=38, color=WHITE).move_to(base.get_center())
            lbl_u = Text("u(x)", font=FONT, font_size=26, color=BLUE).move_to([OX + U0 / 2, OY - 0.38, 0])
            lbl_v = Text("v(x)", font=FONT, font_size=26, color=BLUE).move_to([OX - 0.52, OY + V0 / 2, 0])
            mob.add(base, lbl_uv, lbl_u, lbl_v)

            if d > 0.015:
                # Right strip: v * Δu (cyan)
                r_strip = Rectangle(
                    width=du, height=V0,
                    fill_color=CYAN, fill_opacity=0.45,
                    stroke_color=CYAN, stroke_width=2.4,
                ).move_to([OX + U0 + du / 2, OY + V0 / 2, 0])
                # Top strip: u * Δv (gold)
                t_strip = Rectangle(
                    width=U0, height=dv,
                    fill_color=AMBER, fill_opacity=0.45,
                    stroke_color=AMBER, stroke_width=2.4,
                ).move_to([OX + U0 / 2, OY + V0 + dv / 2, 0])
                # Corner: Δu * Δv (rose)
                corner = Rectangle(
                    width=du, height=dv,
                    fill_color=ROSE, fill_opacity=0.65,
                    stroke_color=ROSE, stroke_width=2.6,
                ).move_to([OX + U0 + du / 2, OY + V0 + dv / 2, 0])
                mob.add(r_strip, t_strip, corner)

                if d > 0.25:
                    l_du = Text("Δu", font=FONT, font_size=24, color=CYAN).move_to([OX + U0 + du / 2, OY - 0.38, 0])
                    l_dv = Text("Δv", font=FONT, font_size=24, color=AMBER).move_to([OX - 0.52, OY + V0 + dv / 2, 0])
                    mob.add(l_du, l_dv)
                if d > 0.45:
                    l_r = Text("v·Δu", font=FONT, font_size=24, color=WHITE).move_to(r_strip.get_center())
                    l_t = Text("u·Δv", font=FONT, font_size=24, color=WHITE).move_to(t_strip.get_center())
                    l_c = Text("Δu·Δv", font=FONT, font_size=19, color=WHITE)
                    fitw(l_c, max(0.4, du - 0.12))
                    l_c.move_to(corner.get_center())
                    mob.add(l_r, l_t, l_c)

        rect_grp.add_updater(update_rect)
        update_rect(rect_grp)

        self.start_seg("s02_rect_setup")
        card = self.make_card("A(x) = u(x) · v(x)", "Chiều rộng u(x), chiều cao v(x)", BLUE)
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(rect_grp), FadeIn(card), run_time=1.0)
        self.end_seg(pad=4.4)

        self.start_seg("s03_rect_grow")
        card2 = self.make_card("ΔA = v·Δu + u·Δv + Δu·Δv", "Khi x tăng Δx, diện tích nở thêm đúng 3 mảnh", AMBER)
        self.play(ReplacementTransform(card, card2), run_time=0.5)
        card = card2
        self.play(dx_t.animate.set_value(1.0), run_time=3.2, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.start_seg("s04_three_pieces")
        # Highlight each piece with a quick pulse ring
        r_hi = Rectangle(width=1.45, height=V0, stroke_color=WHITE, stroke_width=4.0).move_to([OX + U0 + 1.45 / 2, OY + V0 / 2, 0])
        t_hi = Rectangle(width=U0, height=1.15, stroke_color=WHITE, stroke_width=4.0).move_to([OX + U0 / 2, OY + V0 + 1.15 / 2, 0])
        c_hi = Rectangle(width=1.45, height=1.15, stroke_color=WHITE, stroke_width=4.5).move_to([OX + U0 + 1.45 / 2, OY + V0 + 1.15 / 2, 0])
        self.play(ShowPassingFlash(r_hi, time_width=0.6), run_time=1.8)
        self.play(ShowPassingFlash(t_hi, time_width=0.6), run_time=1.8)
        self.play(ShowPassingFlash(c_hi, time_width=0.6), run_time=1.8)
        self.end_seg(pad=4.4)

        self.start_seg("s05_shrink_corner")
        card3 = self.make_card("(u·v)' = u'·v + u·v'", "Chia Δx rồi Δx → 0: góc đỏ (Δu/Δx)·Δv → 0!", EMERALD)
        self.play(ReplacementTransform(card, card3), run_time=0.5)
        card = card3
        # Live corner-term shrinking badge inside stage top
        ratio_grp = VGroup()

        def update_ratio(mob):
            safe_clear(mob)
            d = dx_t.get_value()
            dx_val = 0.50 * d
            corner_term = 6.0 * dx_val  # representative (du/dx)*dv
            txt = f"Δx = {dx_val:.3f}   |   góc đỏ / Δx ≈ {corner_term:.3f}"
            t = Text(txt, font=FONT, font_size=22, color=ROSE if d > 0.12 else EMERALD)
            fitw(t, 7.0)
            t.move_to([0, 4.05, 0])
            mob.add(t)

        ratio_grp.add_updater(update_ratio)
        update_ratio(ratio_grp)
        self.add(ratio_grp)
        self.play(dx_t.animate.set_value(0.32), run_time=2.6, rate_func=smooth)
        self.wait(0.8)
        self.play(dx_t.animate.set_value(0.08), run_time=2.6, rate_func=smooth)
        self.wait(0.8)
        self.play(dx_t.animate.set_value(0.01), run_time=2.6, rate_func=smooth)
        self.end_seg(pad=4.4)

        rect_grp.clear_updaters()
        ratio_grp.clear_updaters()
        self.play(FadeOut(rect_grp), FadeOut(ratio_grp), run_time=0.45)

        # ── NUMERIC CHECK ─────────────────────────────────────────────────
        self.start_seg("s06_numeric_check")
        card_num = self.make_card("Kiểm chứng số tại x = 2", "u = x², v = x³  ⇒  u·v = x⁵", AMBER)
        self.play(ReplacementTransform(card, card_num), run_time=0.45)
        card = card_num

        rows = VGroup(
            Text("u(2) = 4,  u'(2) = 4   |   v(2) = 8,  v'(2) = 12", font=FONT, font_size=25, color=CYAN).move_to([0, 3.35, 0]),
            Text("Đạo hàm thật (x⁵)' = 5·2⁴ = 80", font=FONT, font_size=29, color=WHITE).move_to([0, 2.35, 0]),
            Text("✓  u'v + uv' = 4·8 + 4·12 = 32 + 48 = 80", font=FONT, font_size=28, color=EMERALD).move_to([0, 1.15, 0]),
            Text("✗  u'·v' = 4·12 = 48  (thiếu hẳn 32!)", font=FONT, font_size=27, color=ROSE).move_to([0, 0.05, 0]),
        )
        for r in rows:
            fitw(r, 7.0)
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in rows], lag_ratio=0.45), run_time=3.6)
        self.play(Indicate(rows[2], color=AMBER, scale_factor=1.06), run_time=1.2)
        self.end_seg(pad=4.2)

        self.play(FadeOut(rows), run_time=0.45)

        # ── ACT 2: CHAIN RULE (3 PARALLEL AXES MAGNIFIER) ────────────────
        self.start_seg("s07_chain_hook")
        hdr2 = self.make_header("Hình học Quy tắc chuỗi", "Cỗ máy phóng đại 2 tầng: x → u = g(x) → y = f(u)")
        card_ch = self.make_card("f(g(x)) = (x²)³", "Mỗi tầng kéo giãn khoảng nhỏ theo đạo hàm của nó", VIOLET)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card_ch), run_time=0.65)
        hdr, card = hdr2, card_ch
        self.end_seg(pad=4.4)

        # Build 3 parallel axes inside stage (y ∈ [-1.6, 4.5])
        Y_X, Y_U, Y_Y = 3.25, 1.35, -0.55
        ax_x = Line([-3.1, Y_X, 0], [3.1, Y_X, 0], stroke_color="#64748b", stroke_width=3.0)
        ax_u = Line([-3.1, Y_U, 0], [3.1, Y_U, 0], stroke_color="#64748b", stroke_width=3.0)
        ax_y = Line([-3.1, Y_Y, 0], [3.1, Y_Y, 0], stroke_color="#64748b", stroke_width=3.0)

        lbl_ax_x = Text("x", font=FONT, font_size=28, color=CYAN).move_to([-3.45, Y_X, 0])
        lbl_ax_u = Text("u", font=FONT, font_size=28, color=AMBER).move_to([-3.45, Y_U, 0])
        lbl_ax_y = Text("y", font=FONT, font_size=28, color=EMERALD).move_to([-3.45, Y_Y, 0])

        arr_g = Arrow([-3.10, Y_X - 0.18, 0], [-3.10, Y_U + 0.18, 0], buff=0.05, stroke_color=AMBER, stroke_width=3.0)
        lbl_g = Text("g(x) = x²", font=FONT, font_size=21, color=AMBER).move_to([-2.22, (Y_X + Y_U) / 2, 0])
        arr_f = Arrow([-3.10, Y_U - 0.18, 0], [-3.10, Y_Y + 0.18, 0], buff=0.05, stroke_color=EMERALD, stroke_width=3.0)
        lbl_f = Text("f(u) = u³", font=FONT, font_size=21, color=EMERALD).move_to([-2.22, (Y_U + Y_Y) / 2, 0])

        axes_grp = VGroup(ax_x, ax_u, ax_y, lbl_ax_x, lbl_ax_u, lbl_ax_y, arr_g, lbl_g, arr_f, lbl_f)

        self.start_seg("s08_three_axes")
        self.play(LaggedStart(*[Create(a) for a in (ax_x, ax_u, ax_y)], lag_ratio=0.3), run_time=1.5)
        self.play(FadeIn(VGroup(lbl_ax_x, lbl_ax_u, lbl_ax_y, arr_g, lbl_g, arr_f, lbl_f)), run_time=1.0)
        self.end_seg(pad=4.4)

        # Stage 1: Δx = 0.10 -> Δu = 0.20 (×2)
        # Visual scale: 0.10 unit = 0.70 screen units around x0 = 0.0
        CX_PT = 0.78
        W_DX = 0.56
        W_DU = W_DX * 2.0   # 1.44
        W_DY = W_DU * 3.0   # 4.32

        self.start_seg("s09_stage1_stretch")
        seg_x = Line([CX_PT - W_DX / 2, Y_X, 0], [CX_PT + W_DX / 2, Y_X, 0], stroke_color=CYAN, stroke_width=10.0)
        tag_x = Text("Δx = 0,10", font=FONT, font_size=23, color=CYAN).move_to([CX_PT, Y_X + 0.42, 0])
        seg_u = Line([CX_PT - W_DU / 2, Y_U, 0], [CX_PT + W_DU / 2, Y_U, 0], stroke_color=AMBER, stroke_width=10.0)
        tag_u = Text("Δu ≈ 0,20 (×2)", font=FONT, font_size=21, color=AMBER).move_to([CX_PT, Y_U + 0.36, 0])

        ray1_L = DashedLine([CX_PT - W_DX / 2, Y_X, 0], [CX_PT - W_DU / 2, Y_U, 0], stroke_color=AMBER, stroke_width=2.2)
        ray1_R = DashedLine([CX_PT + W_DX / 2, Y_X, 0], [CX_PT + W_DU / 2, Y_U, 0], stroke_color=AMBER, stroke_width=2.2)
        badge_x2 = Text("du/dx = 2", font=FONT, font_size=23, color=AMBER).move_to([2.55, (Y_X + Y_U) / 2, 0])

        card_s1 = self.make_card("Tầng 1: du/dx = 2x = 2 (tại x = 1)", "Khoảng Δx = 0,10 bị kéo giãn gấp đôi → Δu = 0,20", AMBER)
        self.play(ReplacementTransform(card, card_s1), run_time=0.45)
        card = card_s1
        self.play(Create(seg_x), FadeIn(tag_x), run_time=1.0)
        self.play(Create(ray1_L), Create(ray1_R), Create(seg_u), FadeIn(tag_u), FadeIn(badge_x2), run_time=2.2)
        self.end_seg(pad=4.4)

        # Stage 2: Δu = 0.20 -> Δy = 0.60 (×3)
        self.start_seg("s10_stage2_stretch")
        seg_y = Line([CX_PT - W_DY / 2, Y_Y, 0], [CX_PT + W_DY / 2, Y_Y, 0], stroke_color=EMERALD, stroke_width=10.0)
        tag_y = Text("Δy ≈ 0,60  (×3 tiếp)", font=FONT, font_size=24, color=EMERALD).move_to([CX_PT, Y_Y - 0.48, 0])
        ray2_L = DashedLine([CX_PT - W_DU / 2, Y_U, 0], [CX_PT - W_DY / 2, Y_Y, 0], stroke_color=EMERALD, stroke_width=2.2)
        ray2_R = DashedLine([CX_PT + W_DU / 2, Y_U, 0], [CX_PT + W_DY / 2, Y_Y, 0], stroke_color=EMERALD, stroke_width=2.2)
        badge_x3 = Text("dy/du = 3", font=FONT, font_size=23, color=EMERALD).move_to([2.65, (Y_U + Y_Y) / 2, 0])

        card_s2 = self.make_card("Tầng 2: dy/du = 3u² = 3 (tại u = 1)", "Khoảng Δu = 0,20 bị kéo giãn tiếp ×3 → Δy = 0,60", EMERALD)
        self.play(ReplacementTransform(card, card_s2), run_time=0.45)
        card = card_s2
        self.play(Create(ray2_L), Create(ray2_R), Create(seg_y), FadeIn(tag_y), FadeIn(badge_x3), run_time=2.4)
        self.end_seg(pad=4.4)

        # Animated synchronized tracer across all 3 axes showing total ×6
        self.start_seg("s11_multiply_rates")
        card_m = self.make_card("dy/dx = (dy/du) · (du/dx) = 3 · 2 = 6", "Độ phóng đại tổng = tích các độ phóng đại từng tầng", VIOLET)
        self.play(ReplacementTransform(card, card_m), run_time=0.45)
        card = card_m

        u_sweep = ValueTracker(-0.5)
        dots_grp = VGroup()

        def update_dots(mob):
            safe_clear(mob)
            s = u_sweep.get_value()  # -0.5 .. +0.5
            px = np.array([CX_PT + s * W_DX, Y_X, 0])
            pu = np.array([CX_PT + s * W_DU, Y_U, 0])
            py = np.array([CX_PT + s * W_DY, Y_Y, 0])
            mob.add(
                Line(px, pu, stroke_color=AMBER, stroke_width=2.5, stroke_opacity=0.8),
                Line(pu, py, stroke_color=EMERALD, stroke_width=2.5, stroke_opacity=0.8),
                Dot(px, radius=0.10, color=CYAN),
                Dot(pu, radius=0.10, color=AMBER),
                Dot(py, radius=0.11, color=EMERALD),
            )

        dots_grp.add_updater(update_dots)
        update_dots(dots_grp)
        self.add(dots_grp)
        self.play(u_sweep.animate.set_value(0.5), run_time=3.2, rate_func=smooth)
        self.play(u_sweep.animate.set_value(-0.5), run_time=2.6, rate_func=smooth)
        self.play(u_sweep.animate.set_value(0.5), run_time=2.6, rate_func=smooth)
        self.end_seg(pad=4.4)

        dots_grp.clear_updaters()
        chain_all = VGroup(
            axes_grp, seg_x, tag_x, seg_u, tag_u, ray1_L, ray1_R, badge_x2,
            seg_y, tag_y, ray2_L, ray2_R, badge_x3, dots_grp, stage, card,
        )

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s12_summary")
        self.play(FadeOut(chain_all), run_time=0.55)
        sum_hdr = self.make_header("Hai hình ảnh cốt lõi", "Nhớ bằng trực giác, không cần học vẹt")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)

        b1 = RoundedRectangle(
            corner_radius=0.24, width=7.5, height=2.55,
            fill_color=CARD_BG, fill_opacity=0.94, stroke_color=CYAN, stroke_width=2.5,
        ).move_to([0, 2.55, 0])
        b1_t = Text("Quy tắc tích", font=FONT, font_size=28, color=CYAN).move_to([0, 3.30, 0])
        b1_eq = Text("(u · v)' = u'·v + u·v'", font=FONT, font_size=36, color=WHITE).move_to([0, 2.50, 0])
        b1_d = Text("Hai dải diện tích nở thêm (góc Δu·Δv → 0)", font=FONT, font_size=22, color="#cbd5e1")
        fitw(b1_d, 7.0)
        b1_d.move_to([0, 1.75, 0])

        b2 = RoundedRectangle(
            corner_radius=0.24, width=7.5, height=2.55,
            fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, -0.85, 0])
        b2_t = Text("Quy tắc chuỗi", font=FONT, font_size=28, color=EMERALD).move_to([0, -0.10, 0])
        b2_eq = Text("[f(g(x))]' = f'(g(x)) · g'(x)", font=FONT, font_size=34, color=WHITE)
        fitw(b2_eq, 7.0)
        b2_eq.move_to([0, -0.90, 0])
        b2_d = Text("Tích các hệ số phóng đại nối tiếp nhau", font=FONT, font_size=22, color="#cbd5e1")
        fitw(b2_d, 7.0)
        b2_d.move_to([0, -1.65, 0])

        self.play(FadeIn(VGroup(b1, b1_t, b1_eq, b1_d), shift=UP * 0.25), run_time=1.0)
        self.play(FadeIn(VGroup(b2, b2_t, b2_eq, b2_d), shift=UP * 0.25), run_time=1.0)
        self.end_seg(pad=4.2)

        # Ensure total >= 184s
        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
