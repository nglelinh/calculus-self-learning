"""Reel calc-0403-ftc-area-rate:
Định lý cơ bản của giải tích: Vì sao đạo hàm của diện tích lại chính là chiều cao?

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
from vo_scripts_calc_0403_ftc_area_rate import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0403_ftc")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def f_demo(t: float) -> float:
    return 0.55 + 0.35 * math.sin(0.95 * t) + 0.14 * t


def area_demo(x: float, a: float = 0.6) -> float:
    if x <= a:
        return 0.0
    ts = np.linspace(a, x, 160)
    ys = [f_demo(float(t)) for t in ts]
    return float(np.trapezoid(ys, ts))


# Verify math numerically
assert abs((area_demo(3.001) - area_demo(3.0)) / 0.001 - f_demo(3.0)) < 0.01
assert abs((2.0**3 / 3.0) - (0.0**3 / 3.0) - 8.0 / 3.0) < 1e-12


def safe_clear(group: VGroup):
    for sub in group.family_members_with_points():
        sub.points = np.zeros((0, 3))
    group.submobjects = []


class FtcAreaRate(Scene):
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

    def end_seg(self, pad: float = 4.6):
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
        h_title = Text("Định lý cơ bản\ncủa Giải tích", font=TITLE_FONT, font_size=56, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Cầu nối giữa đạo hàm và tích phân", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        box_d = RoundedRectangle(corner_radius=0.22, width=3.15, height=1.9, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([-2.0, -0.45, 0])
        td1 = Text("Đạo hàm", font=FONT, font_size=28, color=CYAN).move_to([-2.0, -0.10, 0])
        td2 = Text("độ dốc tiếp tuyến", font=FONT, font_size=20, color="#cbd5e1").move_to([-2.0, -0.78, 0])

        box_i = RoundedRectangle(corner_radius=0.22, width=3.15, height=1.9, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=EMERALD, stroke_width=2.4).move_to([2.0, -0.45, 0])
        ti1 = Text("Tích phân", font=FONT, font_size=28, color=EMERALD).move_to([2.0, -0.10, 0])
        ti2 = Text("diện tích dưới cong", font=FONT, font_size=20, color="#cbd5e1").move_to([2.0, -0.78, 0])

        arr_lr = DoubleArrow([-0.35, -0.45, 0], [0.35, -0.45, 0], buff=0.05, stroke_color=AMBER, stroke_width=4.0, tip_length=0.18)

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(VGroup(box_d, td1, td2)), FadeIn(VGroup(box_i, ti1, ti2)), Create(arr_lr), run_time=1.4)
        self.play(Indicate(arr_lr, color=WHITE, scale_factor=1.25), run_time=1.0)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(h_title, h_sub, box_d, td1, td2, box_i, ti1, ti2, arr_lr)), run_time=0.55)

        # ── SHARED PLOT STAGE ─────────────────────────────────────────────
        PX0, PX1 = -3.35, 3.35
        PY0, PY1 = -0.85, 3.85

        def to_pt(x: float, y: float):
            sx = PX0 + (x / 5.4) * (PX1 - PX0)
            sy = PY0 + (y / 1.85) * (PY1 - PY0)
            return np.array([sx, sy, 0.0])

        stage = RoundedRectangle(
            corner_radius=0.22, width=7.55, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, 1.45, 0])
        ax_x = Line(to_pt(0, 0), to_pt(5.3, 0), stroke_color="#94a3b8", stroke_width=2.4)
        ax_y = Line(to_pt(0, 0), to_pt(0, 1.75), stroke_color="#94a3b8", stroke_width=2.4)
        xs_c = np.linspace(0.15, 5.15, 180)
        curve = VMobject(stroke_color=CYAN, stroke_width=4.2).set_points_as_corners([to_pt(float(x), f_demo(float(x))) for x in xs_c])
        lbl_f = Text("y = f(t)", font=FONT, font_size=24, color=CYAN).move_to(to_pt(4.55, f_demo(4.55) + 0.25))

        hdr = self.make_header("Hàm diện tích A(x) = ∫ₐˣ f(t) dt", "Ranh giới phải x trượt dọc theo trục hoành")
        card = self.make_card("A(x) = diện tích quét từ a đến x", "Khi x tăng lên, vùng tô xanh lớn dần theo", CYAN)

        A_START = 0.6
        x_tr = ValueTracker(1.2)
        h_tr = ValueTracker(0.0)
        dyn_area = VGroup()

        def update_area(mob):
            safe_clear(mob)
            xv = x_tr.get_value()
            hv = h_tr.get_value()

            # Main shaded area [A_START, xv]
            if xv > A_START + 0.02:
                ts = np.linspace(A_START, xv, 80)
                pts = [to_pt(A_START, 0)] + [to_pt(float(t), f_demo(float(t))) for t in ts] + [to_pt(xv, 0)]
                mob.add(Polygon(*pts, fill_color=CYAN, fill_opacity=0.34, stroke_width=0))

            # Vertical boundary at x
            px0 = to_pt(xv, 0)
            px1 = to_pt(xv, f_demo(xv))
            mob.add(Line(px0, px1, stroke_color=WHITE, stroke_width=2.8))
            mob.add(Dot(px1, radius=0.08, color=WHITE))
            mob.add(Text("a", font=FONT, font_size=22, color="#cbd5e1").move_to(to_pt(A_START, -0.18)))
            mob.add(Text("x", font=FONT, font_size=22, color=WHITE).move_to(to_pt(xv, -0.18)))

            # Optional growing strip [xv, xv + hv]
            if hv > 0.015:
                ts2 = np.linspace(xv, xv + hv, 25)
                pts2 = [to_pt(xv, 0)] + [to_pt(float(t), f_demo(float(t))) for t in ts2] + [to_pt(xv + hv, 0)]
                mob.add(Polygon(*pts2, fill_color=AMBER, fill_opacity=0.68, stroke_color=AMBER, stroke_width=2.0))
                # Reference rectangle height f(x)
                r_pts = [to_pt(xv, 0), to_pt(xv, f_demo(xv)), to_pt(xv + hv, f_demo(xv)), to_pt(xv + hv, 0)]
                mob.add(Polygon(*r_pts, stroke_color=ROSE, stroke_width=2.2, fill_opacity=0))
                if hv > 0.25:
                    mob.add(Text("h", font=FONT, font_size=21, color=AMBER).move_to(to_pt(xv + hv / 2, -0.18)))
                    mob.add(Text("ΔA", font=FONT, font_size=22, color="#0f172a").move_to(to_pt(xv + hv / 2, f_demo(xv) * 0.45)))

            # Live readout inside stage top-left
            aval = area_demo(xv, A_START)
            if hv > 0.015:
                da = area_demo(xv + hv, A_START) - aval
                ratio = da / hv
                fx = f_demo(xv)
                txt = f"h = {hv:.3f}  |  ΔA/h = {ratio:.3f}  vs  f(x) = {fx:.3f}"
                col = EMERALD if abs(ratio - fx) < 0.05 else AMBER
            else:
                txt = f"x = {xv:.2f}  |  A(x) = {aval:.3f}  |  f(x) = {f_demo(xv):.3f}"
                col = CYAN
            lbl_r = Text(txt, font=FONT, font_size=22, color=col)
            fitw(lbl_r, 6.9)
            lbl_r.move_to([0, 4.02, 0])
            lbl_r.set_z_index(15)
            mob.add(lbl_r)

        dyn_area.add_updater(update_area)
        update_area(dyn_area)

        self.start_seg("s02_area_function")
        self.play(FadeIn(hdr), FadeIn(stage), Create(ax_x), Create(ax_y), Create(curve), FadeIn(lbl_f), FadeIn(dyn_area), FadeIn(card), run_time=1.2)
        self.play(x_tr.animate.set_value(3.3), run_time=3.5, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.start_seg("s03_tiny_strip")
        card2 = self.make_card("Nhích x thêm đoạn nhỏ h", "Diện tích tăng thêm ΔA = dải màu vàng", AMBER)
        self.play(ReplacementTransform(card, card2), run_time=0.5)
        card = card2
        self.play(x_tr.animate.set_value(2.65), run_time=1.2, rate_func=smooth)
        self.play(h_tr.animate.set_value(0.85), run_time=2.2, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.start_seg("s04_strip_approx")
        card3 = self.make_card("ΔA ≈ f(x) · h", "Đáy rộng h, cao xấp xỉ f(x) (chóp cong rất nhỏ)", AMBER)
        self.play(ReplacementTransform(card, card3), run_time=0.5)
        card = card3
        self.play(h_tr.animate.set_value(0.55), run_time=2.2, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.start_seg("s05_divide_h")
        card4 = self.make_card("ΔA / h → f(x)  khi h → 0", "Chênh lệch giữa ΔA/h và f(x) co nhanh về 0", EMERALD)
        self.play(ReplacementTransform(card, card4), run_time=0.5)
        card = card4
        self.play(h_tr.animate.set_value(0.22), run_time=2.4, rate_func=smooth)
        self.wait(0.8)
        self.play(h_tr.animate.set_value(0.05), run_time=2.4, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.start_seg("s06_ftc1_result")
        card5 = self.make_card("A'(x) = f(x)", "Đạo hàm của diện tích = chiều cao đồ thị!", EMERALD)
        self.play(ReplacementTransform(card, card5), h_tr.animate.set_value(0.0), run_time=0.8)
        card = card5
        self.play(x_tr.animate.set_value(4.4), run_time=2.8, rate_func=smooth)
        self.play(x_tr.animate.set_value(1.5), run_time=2.4, rate_func=smooth)
        self.end_seg(pad=4.4)

        dyn_area.clear_updaters()
        self.play(FadeOut(VGroup(dyn_area, curve, lbl_f, ax_x, ax_y)), run_time=0.5)

        # ── ACT 2: CAR / VELOCITY & FTC PART 2 ────────────────────────────
        self.start_seg("s07_car_intuition")
        hdr2 = self.make_header("Vận tốc & Quãng đường", "Diện tích dưới đường cong v(t) = quãng đường s(t)")
        card_car = self.make_card("∫ₐᵇ v(t) dt = s(b) − s(a)", "Cộng mọi mẩu v(t)·dt = độ dời từ a đến b", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card_car), run_time=0.6)
        hdr, card = hdr2, card_car

        # Simple velocity bars + moving car on road inside stage
        road = Line([-3.1, 0.3, 0], [3.1, 0.3, 0], stroke_color="#64748b", stroke_width=4.0)
        car = VGroup(
            RoundedRectangle(corner_radius=0.1, width=0.95, height=0.45, fill_color=CYAN, fill_opacity=0.95, stroke_width=0),
            Circle(radius=0.12, fill_color="#0f172a", fill_opacity=1, stroke_color=WHITE, stroke_width=2).shift([-0.28, -0.22, 0]),
            Circle(radius=0.12, fill_color="#0f172a", fill_opacity=1, stroke_color=WHITE, stroke_width=2).shift([0.28, -0.22, 0]),
        ).move_to([-2.4, 0.65, 0])
        lbl_sa = Text("s(a)", font=FONT, font_size=22, color="#cbd5e1").move_to([-2.4, -0.05, 0])
        lbl_sb = Text("s(b)", font=FONT, font_size=22, color=EMERALD).move_to([2.4, -0.05, 0])

        # Mini speedometer bar above
        sp_lbl = Text("v(t) = s'(t)", font=FONT, font_size=26, color=AMBER).move_to([0, 2.85, 0])
        v_note = Text("Tốc độ thay đổi tích lũy = độ dài đi được", font=FONT, font_size=23, color="#cbd5e1").move_to([0, 2.15, 0])

        self.play(Create(road), FadeIn(car), FadeIn(lbl_sa), FadeIn(lbl_sb), FadeIn(sp_lbl), FadeIn(v_note), run_time=0.9)
        self.play(car.animate.move_to([2.4, 0.65, 0]), run_time=4.0, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(road, car, lbl_sa, lbl_sb, sp_lbl, v_note)), run_time=0.45)

        # ── FTC PART 2 FORMULA DERIVATION ─────────────────────────────────
        self.start_seg("s08_ftc2_telescope")
        card_f2 = self.make_card("Định lý cơ bản (phần 2)", "∫ₐᵇ f(x) dx = F(b) − F(a)", EMERALD)
        self.play(ReplacementTransform(card, card_f2), run_time=0.5)
        card = card_f2
        steps = VGroup(
            Text("1. A'(x) = f(x) = F'(x)", font=FONT, font_size=29, color=CYAN).move_to([0, 3.10, 0]),
            Text("2. Suy ra  A(x) = F(x) + C", font=FONT, font_size=29, color=WHITE).move_to([0, 2.05, 0]),
            Text("3. A(a) = 0  ⇒  C = −F(a)", font=FONT, font_size=29, color=AMBER).move_to([0, 1.00, 0]),
            Text("4. ∫ₐᵇ f(x) dx = F(b) − F(a)", font=FONT, font_size=31, color=EMERALD).move_to([0, -0.15, 0]),
        )
        self.play(LaggedStart(*[FadeIn(st, shift=RIGHT * 0.25) for st in steps], lag_ratio=0.55), run_time=4.0)
        self.end_seg(pad=4.4)

        self.play(FadeOut(steps), run_time=0.45)

        # ── NUMERIC EXAMPLE: ∫_0^2 x^2 dx = 8/3 ──────────────────────────
        self.start_seg("s09_numeric_demo")
        card_num = self.make_card("Ví dụ: ∫₀² x² dx = 8/3", "Không cần cộng hàng nghìn hình chữ nhật Riemann!", AMBER)
        self.play(ReplacementTransform(card, card_num), run_time=0.5)
        card = card_num
        n_rows = VGroup(
            Text("f(x) = x²   ⇒   nguyên hàm F(x) = x³/3", font=FONT, font_size=28, color=CYAN).move_to([0, 3.05, 0]),
            Text("F(2) = 2³ / 3 = 8/3", font=FONT, font_size=30, color=WHITE).move_to([0, 1.95, 0]),
            Text("F(0) = 0³ / 3 = 0", font=FONT, font_size=30, color="#cbd5e1").move_to([0, 1.05, 0]),
            Text("∫₀² x² dx = 8/3 − 0 = 8/3 ≈ 2,667", font=FONT, font_size=30, color=EMERALD).move_to([0, -0.10, 0]),
        )
        for r in n_rows:
            fitw(r, 7.0)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in n_rows], lag_ratio=0.5), run_time=3.8)
        self.play(Indicate(n_rows[3], color=AMBER, scale_factor=1.06), run_time=1.3)
        self.end_seg(pad=4.4)

        self.play(FadeOut(n_rows), FadeOut(stage), FadeOut(card), run_time=0.5)

        # ── TWO DIRECTIONS & SUMMARY ──────────────────────────────────────
        self.start_seg("s10_two_directions")
        hdr_s = self.make_header("Hai chiều của Định lý cơ bản", "Đạo hàm và tích phân triệt tiêu nhau")
        self.play(ReplacementTransform(hdr, hdr_s), run_time=0.5)

        b1 = RoundedRectangle(corner_radius=0.22, width=7.5, height=2.25, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=CYAN, stroke_width=2.4).move_to([0, 2.55, 0])
        b1t = Text("Phần 1 — Đạo hàm của tích phân", font=FONT, font_size=24, color=CYAN).move_to([0, 3.20, 0])
        b1e = Text("d/dx ∫ₐˣ f(t) dt  =  f(x)", font=FONT, font_size=34, color=WHITE).move_to([0, 2.30, 0])

        b2 = RoundedRectangle(corner_radius=0.22, width=7.5, height=2.25, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.4).move_to([0, -0.35, 0])
        b2t = Text("Phần 2 — Tích phân của đạo hàm", font=FONT, font_size=24, color=EMERALD).move_to([0, 0.30, 0])
        b2e = Text("∫ₐᵇ F'(x) dx  =  F(b) − F(a)", font=FONT, font_size=34, color=WHITE).move_to([0, -0.60, 0])

        self.play(FadeIn(VGroup(b1, b1t, b1e), shift=UP * 0.2), run_time=1.0)
        self.play(FadeIn(VGroup(b2, b2t, b2e), shift=UP * 0.2), run_time=1.0)
        self.end_seg(pad=4.4)

        self.start_seg("s11_summary")
        f_box = RoundedRectangle(corner_radius=0.20, width=7.5, height=1.35, fill_color="#112233", fill_opacity=0.94, stroke_color=AMBER, stroke_width=2.4).move_to([0, -3.15, 0])
        f_txt = Text("Tổng vô hạn các mảnh nhỏ  →  một phép trừ gọn gàng", font=FONT, font_size=25, color=AMBER)
        fitw(f_txt, 7.0)
        f_txt.move_to(f_box.get_center())
        self.play(FadeIn(f_box), Write(f_txt), run_time=1.1)
        self.end_seg(pad=4.6)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
