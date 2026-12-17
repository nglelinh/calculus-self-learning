"""Reel calc-0702-geometric-p-series (Bài 07_02):
Hình vuông vô hạn của chuỗi hình học và ranh giới hội tụ của p-chuỗi.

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
from vo_scripts_calc_0702_geometric_p_series import SEGMENTS

# ── 9:16 @ 24fps ──────────────────────────────────────────────────────────
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0702_gp")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# ── Mathematical verification ─────────────────────────────────────────────
assert abs(sum(0.5**n for n in range(1, 50)) - 1.0) < 1e-12
assert abs(sum(0.25**n for n in range(1, 40)) - 1.0 / 3.0) < 1e-12
assert abs(math.pi**2 / 6.0 - 1.6449340668) < 1e-6
assert sum(1.0 / n for n in range(1, 13)) > math.log(13.0)
assert sum(1.0 / (n * n) for n in range(1, 1000)) < 2.0


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class GeometricPSeries(Scene):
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

    def end_seg(self, pad: float = 1.25):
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
        h_title = Text("Chuỗi hình học &\nRanh giới p-chuỗi", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Cộng vô hạn số dương: khi nào hữu hạn?", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(
            corner_radius=0.24, width=7.2, height=2.5,
            fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4,
        ).move_to([0, -0.55, 0])
        q1 = Text("1/2 + 1/4 + 1/8 + …  =  1", font=FONT, font_size=32, color=EMERALD).move_to([0, -0.05, 0])
        q2 = Text("1 + 1/2 + 1/3 + 1/4 + …  =  +∞", font=FONT, font_size=32, color=ROSE).move_to([0, -1.05, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.3)
        self.play(Write(q2), run_time=1.3)
        self.end_seg(pad=3.1)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        # ── ACT 1: UNIT SQUARE HALVING (r = 1/2) ─────────────────────────
        hdr = self.make_header("Hình vuông vô hạn (r = 1/2)", "Mỗi bước tô đúng một nửa phần còn lại")
        S = 5.10
        CY_SQ = 1.65
        sq_frame = Square(side_length=S, fill_color="#090e1c", fill_opacity=0.95, stroke_color="#64748b", stroke_width=3.0).move_to([0, CY_SQ, 0])
        card = self.make_card("1/2 + 1/4 + 1/8 + 1/16 + …", "Diện tích hình vuông đơn vị = 1", CYAN)

        # Gauge bar below square at y = -1.65
        gbar_bg = RoundedRectangle(
            corner_radius=0.12, width=6.6, height=0.46,
            fill_color="#111827", fill_opacity=0.95, stroke_color="#475569", stroke_width=1.8,
        ).move_to([0, -1.55, 0])
        gbar_fill = RoundedRectangle(
            corner_radius=0.10, width=0.08, height=0.34,
            fill_color=EMERALD, fill_opacity=0.9, stroke_width=0,
        ).move_to(gbar_bg.get_center()).align_to(gbar_bg, LEFT).shift(RIGHT * 0.08)
        gbar_lbl = Text("Tổng S₀ = 0,0000", font=FONT, font_size=22, color=EMERALD).move_to([0, -2.08, 0])

        self.start_seg("s02_half_square")
        self.play(FadeIn(hdr), FadeIn(sq_frame), FadeIn(card), FadeIn(gbar_bg), FadeIn(gbar_fill), FadeIn(gbar_lbl), run_time=0.9)

        # Subdivide iteratively inside [-S/2, S/2] x [CY_SQ - S/2, CY_SQ + S/2]
        x0, x1 = -S / 2, S / 2
        y0, y1 = CY_SQ - S / 2, CY_SQ + S / 2
        half_colors = ["#0284c7", "#0ea5e9", "#38bdf8", "#818cf8", "#a78bfa", "#c084fc", "#f5c542"]
        tiles_half = VGroup()
        running = 0.0

        for k in range(1, 8):
            if k % 2 == 1:
                xm = (x0 + x1) / 2
                rect = Rectangle(
                    width=xm - x0, height=y1 - y0,
                    fill_color=half_colors[k - 1], fill_opacity=0.68,
                    stroke_color=WHITE, stroke_width=1.8,
                ).move_to([(x0 + xm) / 2, (y0 + y1) / 2, 0])
                x0 = xm
            else:
                ym = (y0 + y1) / 2
                rect = Rectangle(
                    width=x1 - x0, height=y1 - ym,
                    fill_color=half_colors[k - 1], fill_opacity=0.68,
                    stroke_color=WHITE, stroke_width=1.8,
                ).move_to([(x0 + x1) / 2, (ym + y1) / 2, 0])
                y1 = ym

            tile = VGroup(rect)
            if k <= 5:
                lbl = Text(f"1/{2**k}", font=FONT, font_size=max(16, 36 - 4 * k), color=WHITE).move_to(rect.get_center())
                tile.add(lbl)
            tiles_half.add(tile)
            running += 0.5**k

            new_w = max(0.12, 6.44 * running)
            new_fill = RoundedRectangle(
                corner_radius=0.10, width=new_w, height=0.34,
                fill_color=EMERALD, fill_opacity=0.9, stroke_width=0,
            ).move_to(gbar_bg.get_center()).align_to(gbar_bg, LEFT).shift(RIGHT * 0.08)
            new_lbl = Text(f"Tổng S_{k} = {running:.4f}", font=FONT, font_size=22, color=EMERALD).move_to([0, -2.08, 0])

            self.play(
                FadeIn(tile, scale=0.95),
                Transform(gbar_fill, new_fill),
                Transform(gbar_lbl, new_lbl),
                run_time=1.05 if k <= 4 else 0.7,
            )
        self.end_seg(pad=3.1)

        self.start_seg("s03_half_sum")
        card_h2 = self.make_card("∑ (1/2)ⁿ = 1   (n = 1 → ∞)", "Phần trống (1/2)ⁿ → 0, lấp kín hình vuông đơn vị", EMERALD)
        rem_box = Rectangle(width=x1 - x0, height=y1 - y0, stroke_color=AMBER, stroke_width=3.5).move_to([(x0 + x1) / 2, (y0 + y1) / 2, 0])
        self.play(ReplacementTransform(card, card_h2), Create(rem_box), run_time=0.8)
        card = card_h2
        self.play(Indicate(rem_box, color=ROSE, scale_factor=1.35), run_time=1.4)
        self.end_seg(pad=3.1)

        self.play(FadeOut(tiles_half), FadeOut(rem_box), FadeOut(gbar_bg), FadeOut(gbar_fill), FadeOut(gbar_lbl), run_time=0.5)

        # ── ACT 2: QUARTER SQUARE SYMMETRY (r = 1/4 => 1/3) ──────────────
        self.start_seg("s04_quarter_square")
        hdr_q = self.make_header("Đối xứng 3 màu (r = 1/4)", "1/4 + 1/16 + 1/64 + … bằng bao nhiêu?")
        card_q = self.make_card("Chia hình vuông thành 4 phần bằng nhau", "Tô 3 góc (vàng, xanh, tím), lặp lại ở góc trên phải", AMBER)
        self.play(ReplacementTransform(hdr, hdr_q), ReplacementTransform(card, card_q), run_time=0.6)
        hdr, card = hdr_q, card_q

        # Recursive 4-way split on [qx0, qx1] x [qy0, qy1]
        qx0, qx1 = -S / 2, S / 2
        qy0, qy1 = CY_SQ - S / 2, CY_SQ + S / 2
        q_levels = VGroup()
        for lv in range(1, 6):
            xm, ym = (qx0 + qx1) / 2, (qy0 + qy1) / 2
            w, h = xm - qx0, ym - qy0
            # BL: gold (our target series), TL: cyan, BR: violet
            bl = Rectangle(width=w, height=h, fill_color=AMBER, fill_opacity=0.72, stroke_color=WHITE, stroke_width=1.4).move_to([(qx0 + xm) / 2, (qy0 + ym) / 2, 0])
            tl = Rectangle(width=w, height=h, fill_color=CYAN, fill_opacity=0.60, stroke_color=WHITE, stroke_width=1.4).move_to([(qx0 + xm) / 2, (ym + qy1) / 2, 0])
            br = Rectangle(width=w, height=h, fill_color=VIOLET, fill_opacity=0.60, stroke_color=WHITE, stroke_width=1.4).move_to([(xm + qx1) / 2, (qy0 + ym) / 2, 0])
            grp = VGroup(bl, tl, br)
            if lv <= 2:
                txt_bl = Text(f"1/{4**lv}", font=FONT, font_size=30 if lv == 1 else 20, color="#0f172a").move_to(bl.get_center())
                grp.add(txt_bl)
            q_levels.add(grp)
            self.play(FadeIn(grp, scale=0.92), run_time=1.35 if lv <= 3 else 0.85)
            qx0, qy0 = xm, ym
        self.end_seg(pad=3.1)

        self.start_seg("s05_quarter_sum")
        card_q2 = self.make_card("∑ (1/4)ⁿ = 1/3   (n = 1 → ∞)", "Ba màu luôn bằng nhau & lấp kín hình vuông → mỗi màu = 1/3", AMBER)
        self.play(ReplacementTransform(card, card_q2), run_time=0.55)
        card = card_q2
        # Pulse all gold squares
        golds = VGroup(*[lv[0] for lv in q_levels])
        self.play(Indicate(golds, color=WHITE, scale_factor=1.03), run_time=1.5)
        self.end_seg(pad=3.1)

        self.play(FadeOut(q_levels), FadeOut(sq_frame), run_time=0.5)

        # ── ACT 3: GENERAL GEOMETRIC RULE (|r|<1 vs |r|>=1) ──────────────
        self.start_seg("s06_general_geo")
        hdr_g = self.make_header("Công thức tổng quát chuỗi hình học", "S = a + ar + ar² + …")
        card_g = self.make_card("|r| < 1: ∑ a·rⁿ = a / (1 − r)", "|r| ≥ 1: số hạng không tiến về 0 → Phân kỳ", EMERALD)
        self.play(ReplacementTransform(hdr, hdr_g), ReplacementTransform(card, card_g), run_time=0.6)
        hdr, card = hdr_g, card_g

        # Side-by-side mini bar charts: r = 0.65 (left, emerald) vs r = 1.18 (right, rose)
        left_ax = Line([-3.4, -0.35, 0], [-0.35, -0.35, 0], stroke_color="#94a3b8", stroke_width=2.2)
        right_ax = Line([0.35, -0.35, 0], [3.4, -0.35, 0], stroke_color="#94a3b8", stroke_width=2.2)
        l_lbl = Text("r = 0,65 (Hội tụ)", font=FONT, font_size=24, color=EMERALD).move_to([-1.88, -0.82, 0])
        r_lbl = Text("r = 1,18 (Phân kỳ)", font=FONT, font_size=24, color=ROSE).move_to([1.88, -0.82, 0])

        bars_l = VGroup()
        bars_r = VGroup()
        for k in range(8):
            hl = 2.6 * (0.65**k)
            hr = min(4.2, 0.95 * (1.18**k))
            bl = Rectangle(width=0.28, height=hl, fill_color=EMERALD, fill_opacity=0.82, stroke_width=0)
            bl.move_to([-3.15 + k * 0.36, -0.35 + hl / 2, 0])
            br = Rectangle(width=0.28, height=hr, fill_color=ROSE, fill_opacity=0.82, stroke_width=0)
            br.move_to([0.60 + k * 0.36, -0.35 + hr / 2, 0])
            bars_l.add(bl)
            bars_r.add(br)

        self.play(Create(left_ax), Create(right_ax), FadeIn(l_lbl), FadeIn(r_lbl), run_time=0.7)
        self.play(
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_l], lag_ratio=0.12),
            LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_r], lag_ratio=0.12),
            run_time=2.8,
        )
        self.end_seg(pad=3.1)

        self.play(FadeOut(VGroup(left_ax, right_ax, l_lbl, r_lbl, bars_l, bars_r)), run_time=0.5)

        # ── ACT 4: p-SERIES INTEGRAL COMPARISON ──────────────────────────
        # Plot box for 1/x^p on x ∈ [0.8, 9.2], y ∈ [0, 1.18]
        PX0, PX1 = -3.35, 3.35
        PY0, PY1 = -1.15, 4.05

        def pt_p(x: float, y: float):
            sx = PX0 + ((x - 0.8) / (9.2 - 0.8)) * (PX1 - PX0)
            sy = PY0 + (y / 1.18) * (PY1 - PY0)
            return np.array([sx, sy, 0.0])

        plot_bg = RoundedRectangle(
            corner_radius=0.22, width=7.5, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, 1.45, 0])
        x_axis = Line(pt_p(0.8, 0), pt_p(9.1, 0), stroke_color="#94a3b8", stroke_width=2.2)
        y_axis = Line(pt_p(1.0, 0), pt_p(1.0, 1.12), stroke_color="#94a3b8", stroke_width=2.2)
        ticks = VGroup()
        for n in range(1, 9):
            p = pt_p(n, 0)
            ticks.add(Line(p + DOWN * 0.08, p + UP * 0.08, stroke_color="#94a3b8", stroke_width=1.8))
            ticks.add(Text(str(n), font=FONT, font_size=18, color="#cbd5e1").move_to(p + DOWN * 0.28))

        self.start_seg("s07_p_series_intro")
        hdr_p = self.make_header("Họ p-chuỗi: ∑ 1 / nᵖ", "Ngưỡng p = 1 đảo ngược hoàn toàn sự hội tụ")
        card_p = self.make_card("So sánh diện tích cột với y = 1/xᵖ", "p = 1 (điều hòa)  vs  p = 2 (Basel)", VIOLET)
        self.play(
            ReplacementTransform(hdr, hdr_p), ReplacementTransform(card, card_p),
            FadeIn(plot_bg), Create(x_axis), Create(y_axis), FadeIn(ticks),
            run_time=1.0,
        )
        hdr, card = hdr_p, card_p
        self.end_seg(pad=3.1)

        # Case p = 1: Harmonic series — bars ABOVE y = 1/x
        xs_c = np.linspace(1.0, 9.0, 200)
        curve_p1 = VMobject(stroke_color=AMBER, stroke_width=4.0).set_points_as_corners([pt_p(x, 1.0 / x) for x in xs_c])
        area_p1 = Polygon(
            pt_p(1.0, 0), *[pt_p(x, 1.0 / x) for x in xs_c], pt_p(9.0, 0),
            fill_color=AMBER, fill_opacity=0.22, stroke_width=0,
        )
        bars_p1 = VGroup()
        for n in range(1, 9):
            pL = pt_p(n, 0)
            pR = pt_p(n + 1, 1.0 / n)
            r = Rectangle(
                width=pR[0] - pL[0], height=pR[1] - pL[1],
                fill_color=ROSE, fill_opacity=0.38, stroke_color=ROSE, stroke_width=2.0,
            ).move_to([(pL[0] + pR[0]) / 2, (pL[1] + pR[1]) / 2, 0])
            bars_p1.add(r)

        lbl_p1 = Text("y = 1/x", font=FONT, font_size=24, color=AMBER).move_to(pt_p(3.2, 0.52))

        self.start_seg("s08_p1_harmonic")
        card_p1 = self.make_card("p = 1: 1 + 1/2 + 1/3 + 1/4 + …", "Các cột rộng 1, cao 1/n nằm TRÊN đường cong y = 1/x", ROSE)
        self.play(ReplacementTransform(card, card_p1), Create(curve_p1), FadeIn(lbl_p1), run_time=1.0)
        card = card_p1
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_p1], lag_ratio=0.16), run_time=3.2)
        self.end_seg(pad=3.1)

        self.start_seg("s09_p1_diverge")
        card_p1b = self.make_card("∑(1/n) > ∫₁ᴺ (1/x) dx = ln(N) → +∞", "N = 10⁶ ⇒ S ≈ 14,39 — tăng chậm nhưng vô hạn!", ROSE)
        self.play(ReplacementTransform(card, card_p1b), FadeIn(area_p1), run_time=1.0)
        card = card_p1b
        self.play(Indicate(area_p1, color=AMBER, scale_factor=1.02), run_time=1.4)
        self.end_seg(pad=3.1)

        # Case p = 2: Basel series — bars n>=2 tucked UNDER y = 1/x^2
        curve_p2 = VMobject(stroke_color=CYAN, stroke_width=4.0).set_points_as_corners([pt_p(x, 1.0 / (x * x)) for x in xs_c])
        area_p2 = Polygon(
            pt_p(1.0, 0), *[pt_p(x, 1.0 / (x * x)) for x in xs_c], pt_p(9.0, 0),
            fill_color=CYAN, fill_opacity=0.25, stroke_width=0,
        )
        lbl_p2 = Text("y = 1/x²", font=FONT, font_size=24, color=CYAN).move_to(pt_p(2.7, 0.42))

        # Bar n=1 stands at [1,2]? Better: bar n=2 sits on [1,2], n=3 on [2,3], ..., all under 1/x^2!
        bars_p2 = VGroup()
        for n in range(2, 10):
            pL = pt_p(n - 1, 0)
            pR = pt_p(n, 1.0 / (n * n))
            r = Rectangle(
                width=pR[0] - pL[0], height=pR[1] - pL[1],
                fill_color=EMERALD, fill_opacity=0.55, stroke_color=EMERALD, stroke_width=2.0,
            ).move_to([(pL[0] + pR[0]) / 2, (pL[1] + pR[1]) / 2, 0])
            bars_p2.add(r)

        self.start_seg("s10_p2_basel")
        card_p2 = self.make_card("p = 2: 1 + 1/4 + 1/9 + 1/16 + …", "Từ n ≥ 2, các cột chui gọn DƯỚI đường cong y = 1/x²", EMERALD)
        self.play(
            FadeOut(bars_p1), FadeOut(area_p1),
            ReplacementTransform(curve_p1, curve_p2),
            ReplacementTransform(lbl_p1, lbl_p2),
            ReplacementTransform(card, card_p2),
            run_time=1.0,
        )
        card = card_p2
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars_p2], lag_ratio=0.16), run_time=3.2)
        self.end_seg(pad=3.1)

        self.start_seg("s11_p2_converge")
        card_p2b = self.make_card("∑(1/n²) < 1 + ∫₁^∞ (1/x²) dx = 2", "Hội tụ chính xác về π²/6 ≈ 1,6449 (Euler)", EMERALD)
        self.play(ReplacementTransform(card, card_p2b), FadeIn(area_p2), run_time=1.0)
        card = card_p2b
        self.play(Indicate(bars_p2, color=AMBER, scale_factor=1.03), run_time=1.4)
        self.end_seg(pad=3.1)

        self.play(FadeOut(VGroup(plot_bg, x_axis, y_axis, ticks, curve_p2, area_p2, lbl_p2, bars_p2, card)), run_time=0.55)

        # ── SUMMARY: SHARP BOUNDARY AT p = 1 ──────────────────────────────
        self.start_seg("s12_summary")
        sum_hdr = self.make_header("Ranh giới hội tụ của p-chuỗi", "Tóm tắt hai chuỗi kinh điển")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.55)

        # p-axis ruler
        ruler_y = 2.55
        div_seg = Line([-3.4, ruler_y, 0], [-0.15, ruler_y, 0], stroke_color=ROSE, stroke_width=12.0)
        conv_seg = Line([0.15, ruler_y, 0], [3.4, ruler_y, 0], stroke_color=EMERALD, stroke_width=12.0)
        p1_dot = Dot([0, ruler_y, 0], radius=0.16, color=AMBER)
        p1_lbl = Text("p = 1", font=FONT, font_size=28, color=AMBER).move_to([0, ruler_y + 0.55, 0])
        div_lbl = Text("p ≤ 1\nPhân kỳ (+∞)", font=FONT, font_size=26, color=ROSE, line_spacing=1.15).move_to([-1.85, ruler_y - 0.85, 0])
        conv_lbl = Text("p > 1\nHội tụ (hữu hạn)", font=FONT, font_size=26, color=EMERALD, line_spacing=1.15).move_to([1.85, ruler_y - 0.85, 0])

        s_box = RoundedRectangle(
            corner_radius=0.22, width=7.5, height=2.65,
            fill_color=CARD_BG, fill_opacity=0.94, stroke_color=CYAN, stroke_width=2.4,
        ).move_to([0, -1.55, 0])
        s_t1 = Text("Chuỗi hình học:  |r| < 1  ⇔  ∑ a·rⁿ = a/(1−r)", font=FONT, font_size=25, color=CYAN)
        fitw(s_t1, 7.0)
        s_t1.move_to([0, -0.95, 0])
        s_t2 = Text("p-chuỗi:  ∑ 1/nᵖ  hội tụ  ⇔  p > 1", font=FONT, font_size=27, color=EMERALD)
        fitw(s_t2, 7.0)
        s_t2.move_to([0, -2.05, 0])

        self.play(Create(div_seg), Create(conv_seg), FadeIn(p1_dot), FadeIn(p1_lbl), run_time=1.0)
        self.play(FadeIn(div_lbl), FadeIn(conv_lbl), run_time=0.8)
        self.play(FadeIn(s_box), Write(s_t1), Write(s_t2), run_time=1.4)
        self.end_seg(pad=3.0)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
