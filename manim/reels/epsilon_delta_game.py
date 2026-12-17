"""Reel epsilon-delta-game (bài 01_02): Giải mã vì sao định nghĩa ε–δ có cấu trúc như vậy.

Đặc điểm phiên bản nâng cấp:
- Audio-first (đo độ dài thực của từng đoạn WAV VieNeu-TTS trước khi dựng, assert 0 ms đè tiếng).
- Hệ lưới toạ độ thích ứng (major + minor gridlines, nhãn số động) khi Zoom In / Zoom Out mượt.
- Tập trung giải thích *vì sao* định nghĩa có thứ tự ∀ε ∃δ, vì sao có 0 < |x - a|, và phép phủ định.
- Vùng phụ đề đáy (y ∈ [-8.0, -5.0]) hoàn toàn trống sạch.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from manim import *

from common import FONT, GOLD, DIM, RED, BLUE, GREEN, fitw
from fx_glow import glow_dot, spectral
from reel_bg import add_bg, TITLE_FONT

# ── Khung hình chuẩn 9:16 @ 24fps ─────────────────────────────────────────
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

# ── Tham số đồ thị & bảng màu ─────────────────────────────────────────────
A, L = 2.0, 4.0
HW, HH, PY = 3.65, 3.55, 0.85        # khung đồ thị: x ∈ [-3.65, 3.65], y ∈ [-2.70, 4.40]
EPS_C = "#f5c542"                    # vàng ấm: dải ε (đầu ra)
DEL_C = "#38bdf8"                    # cyan sáng: dải δ (đầu vào)
CURVE_C = "#93c5fd"                  # xanh lam sáng: đồ thị hàm
OK_C = "#34d399"                     # xanh ngọc: nằm gọn trong dải
BAD_C = "#fb7185"                    # đỏ san hô: tràn ra ngoài / lỗi
HOLE_C = "#c084fc"                   # tím sáng: điều kiện 0 < |x - a|
CARD_BG = "#11162a"
GRID_MAJ = "#2c395e"
GRID_MIN = "#1c2440"

TIMELINE_PATH = Path("/tmp/ed_timeline.json")
CUES_OUT_PATH = Path("/tmp/ed_cues.json")


def best_delta(e: float) -> float:
    return math.sqrt(4.0 + e) - 2.0


# Kiểm tra toán học trước khi dựng
for _e in (1.0, 0.25, 0.06):
    _d = best_delta(_e)
    _xs = np.linspace(A - _d, A + _d, 4001)[1:-1]
    assert np.all(np.abs(_xs ** 2 - L) < _e + 1e-12)
assert abs(0.06 / best_delta(0.06) - 4.0) < 0.02
assert min(1.0, 0.06 / 5.0) < best_delta(0.06)


def nice_step(span: float, target_lines: float = 5.0) -> float:
    """Chọn bước lưới đẹp dạng 1, 2, 5 × 10^k theo độ rộng cửa sổ hiện tại."""
    raw = span / target_lines
    if raw <= 0:
        return 1.0
    exp = math.floor(math.log10(raw))
    base = 10.0 ** exp
    frac = raw / base
    if frac < 1.5:
        return 1.0 * base
    if frac < 3.5:
        return 2.0 * base
    if frac < 7.5:
        return 5.0 * base
    return 10.0 * base


def fmt_num(v: float, step: float) -> str:
    if abs(v) < 1e-9:
        return "0"
    if step >= 1.0:
        return f"{v:.0f}"
    if step >= 0.1:
        return f"{v:.1f}"
    if step >= 0.01:
        return f"{v:.2f}"
    return f"{v:.3f}"



_TXT_CACHE = {}

def cached_text(s: str, font_size: int, color: str) -> Text:
    key = (s, font_size, color)
    if key not in _TXT_CACHE:
        _TXT_CACHE[key] = Text(s, font=FONT, font_size=font_size, color=color)
    return _TXT_CACHE[key].copy()


def smart_redraw(func, key_fn):
    mob = func()
    state = {"k": key_fn()}
    def _upd(m):
        k = key_fn()
        if k != state["k"]:
            state["k"] = k
            m.become(func())
    mob.add_updater(_upd)
    return mob

def fast_glow_dot(pos, color, radius=0.075) -> VGroup:
    return VGroup(
        Circle(radius=radius * 2.4, stroke_width=0, fill_color=color, fill_opacity=0.22).move_to(pos),
        Circle(radius=radius * 1.45, stroke_width=0, fill_color=color, fill_opacity=0.45).move_to(pos),
        Dot(pos, radius=radius, color=WHITE),
    )


def make_pill(text: str, color: str, width: float = 7.6, height: float = 0.88, font_size: int = 24) -> VGroup:
    rect = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.18,
        fill_color=CARD_BG,
        fill_opacity=0.92,
        stroke_color=color,
        stroke_width=2.0,
    )
    lbl = Text(text, font=FONT, font_size=font_size, color=WHITE)
    if lbl.width > width - 0.45:
        lbl.scale_to_fit_width(width - 0.45)
    lbl.move_to(rect.get_center())
    return VGroup(rect, lbl)


class EpsilonDeltaGame(Scene):
    def _load_timeline(self):
        if TIMELINE_PATH.exists():
            data = json.loads(TIMELINE_PATH.read_text(encoding="utf-8"))
            self._durs = data["durations"]
        else:
            self._durs = {}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 8.0))
        self._cues.append((seg_id, t, dur))
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 0.72):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = max(0.0, self._seg_dur - elapsed) + pad
        if rem > 0.02:
            self.wait(rem, frozen_frame=True)

    def swap_sub(self, text: str, color=WHITE, rt: float = 0.45):
        new = Text(text, font=FONT, font_size=26, color=color)
        if new.width > 8.1:
            new.scale_to_fit_width(8.1)
        new.move_to([0, 5.35, 0])
        self.play(FadeTransform(self.sub, new), run_time=rt)
        self.sub = new

    def swap_card(self, new_card: Mobject, rt: float = 0.45):
        new_card.move_to([0, -3.95, 0])
        if self.card is None:
            self.play(FadeIn(new_card, shift=UP * 0.15), run_time=rt)
        else:
            self.play(FadeTransform(self.card, new_card), run_time=rt)
        self.card = new_card

    def construct(self):
        self._load_timeline()
        add_bg(self)

        # ── Tiêu đề cố định phía trên (không số chương/bài) ───────────────
        title = Text("Vì sao định nghĩa giới hạn dùng ε và δ?", font=TITLE_FONT, font_size=39, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.sub = Text("Từ trực giác “gần tuỳ ý” đến trò chơi sai số", font=FONT, font_size=26, color=BLUE)
        fitw(self.sub, 8.1).move_to([0, 5.35, 0])
        self.card = None

        # ── Trackers điều khiển camera, dải ε/δ và hàm số ────────────────
        z = ValueTracker(1.0)            # cửa sổ: x ∈ 2 ± 2z, y ∈ 4 ± 4z  (×1 → ×4 → ×16)
        eps = ValueTracker(0.0)
        dl = ValueTracker(0.0)
        jump_h = ValueTracker(0.0)       # 0: x², 1: nhảy lên +1 tại x ≥ 2
        hole_mode = ValueTracker(0.0)    # 0: bình thường, 1: khoét lỗ tại (2,4) & đẩy f(2)=6
        puncture = ValueTracker(0.0)     # 0: chưa loại x=2, 1: khoét đường x=2 (0 < |x-2|)
        lock_delta = ValueTracker(0.0)   # 1: hiển thị trạng thái khoá δ cố định

        wx = lambda: 2.0 * z.get_value()
        wy = lambda: 4.0 * z.get_value()

        def f_val(x: float) -> float:
            jh = jump_h.get_value()
            if jh > 1e-4 and x >= A:
                return x * x + jh
            return x * x

        def S(x: float, y: float) -> np.ndarray:
            return np.array([(x - A) / wx() * HW, PY + (y - L) / wy() * HH, 0.0])

        def in_box(x: float, y: float) -> bool:
            return abs(x - A) <= wx() + 1e-9 and abs(y - L) <= wy() + 1e-9

        # ── Khung đồ thị nền tối ─────────────────────────────────────────
        plot_bg = Rectangle(
            width=2 * HW, height=2 * HH,
            fill_color="#090d1a", fill_opacity=0.88,
            stroke_color="#475569", stroke_width=1.6,
        ).move_to([0, PY, 0])

        # ── 1. Hệ lưới toạ độ thích ứng (Adaptive Grid + Nhãn động) ──────
        def build_grid():
            g = VGroup()
            x0, x1 = A - wx(), A + wx()
            y0, y1 = L - wy(), L + wy()

            sx = nice_step(2.0 * wx(), 5.0)
            sy = nice_step(2.0 * wy(), 5.0)
            msx, msy = sx / 2.0, sy / 2.0

            # Lưới phụ mờ (minor)
            kx0 = math.ceil(x0 / msx)
            kx1 = math.floor(x1 / msx)
            for k in range(kx0, kx1 + 1):
                xv = k * msx
                if abs((xv / sx) - round(xv / sx)) < 0.05:
                    continue
                px = S(xv, L)[0]
                g.add(Line([px, PY - HH, 0], [px, PY + HH, 0], stroke_color=GRID_MIN, stroke_width=0.75, stroke_opacity=0.55))

            ky0 = math.ceil(y0 / msy)
            ky1 = math.floor(y1 / msy)
            for k in range(ky0, ky1 + 1):
                yv = k * msy
                if abs((yv / sy) - round(yv / sy)) < 0.05:
                    continue
                py = S(A, yv)[1]
                g.add(Line([-HW, py, 0], [HW, py, 0], stroke_color=GRID_MIN, stroke_width=0.75, stroke_opacity=0.55))

            # Lưới chính (major) + nhãn số trên mép khung
            jx0 = math.ceil(x0 / sx)
            jx1 = math.floor(x1 / sx)
            for j in range(jx0, jx1 + 1):
                xv = j * sx
                px = S(xv, L)[0]
                is_ref = abs(xv - A) < 1e-6
                col = DEL_C if is_ref else GRID_MAJ
                op = 0.45 if is_ref else 0.72
                sw = 1.4 if is_ref else 1.05
                g.add(Line([px, PY - HH, 0], [px, PY + HH, 0], stroke_color=col, stroke_width=sw, stroke_opacity=op))
                if abs(px) <= HW - 0.25:
                    lbl = cached_text(fmt_num(xv, sx), 17, DEL_C if is_ref else DIM)
                    lbl.move_to([px, PY - HH - 0.22, 0])
                    g.add(lbl)

            jy0 = math.ceil(y0 / sy)
            jy1 = math.floor(y1 / sy)
            for j in range(jy0, jy1 + 1):
                yv = j * sy
                py = S(A, yv)[1]
                is_ref = abs(yv - L) < 1e-6
                col = EPS_C if is_ref else GRID_MAJ
                op = 0.45 if is_ref else 0.72
                sw = 1.4 if is_ref else 1.05
                g.add(Line([-HW, py, 0], [HW, py, 0], stroke_color=col, stroke_width=sw, stroke_opacity=op))
                if abs(py - PY) <= HH - 0.22:
                    lbl = cached_text(fmt_num(yv, sy), 17, EPS_C if is_ref else DIM)
                    lbl.next_to([-HW, py, 0], RIGHT, buff=0.10)
                    g.add(lbl)

            # Đường tâm đứt nét x = 2, y = 4
            g.add(DashedLine([-HW, PY, 0], [HW, PY, 0], dash_length=0.09, stroke_color=EPS_C, stroke_width=1.3, stroke_opacity=0.55))
            g.add(DashedLine([0, PY - HH, 0], [0, PY + HH, 0], dash_length=0.09, stroke_color=DEL_C, stroke_width=1.3, stroke_opacity=0.55))

            # Huy hiệu độ phóng đại ở góc trên phải
            zoom_factor = 1.0 / z.get_value()
            z_txt = f"×{zoom_factor:.0f}" if zoom_factor >= 1.95 else f"×{zoom_factor:.1f}"
            z_badge = RoundedRectangle(
                width=1.22, height=0.42, corner_radius=0.10,
                fill_color="#0f172a", fill_opacity=0.88,
                stroke_color="#64748b", stroke_width=1.1,
            ).move_to([HW - 0.74, PY + HH - 0.34, 0])
            z_lbl = cached_text(f"Zoom {z_txt}", 17, GOLD).move_to(z_badge.get_center())
            g.add(z_badge, z_lbl)

            # Nhãn hàm số ở góc trên trái
            if jump_h.get_value() > 0.25:
                fn_s = "Hàm bước nhảy tại x = 2"
            elif hole_mode.get_value() > 0.25:
                fn_s = "y = x² (nhưng f(2) = 6)"
            else:
                fn_s = "y = x²   (a = 2, L = 4)"
            fn_lbl = cached_text(fn_s, 18, "#e2e8f0")
            fn_bg = RoundedRectangle(
                width=fn_lbl.width + 0.30, height=0.42, corner_radius=0.10,
                fill_color="#0f172a", fill_opacity=0.88,
                stroke_color="#475569", stroke_width=1.0,
            ).move_to([-HW + (fn_lbl.width + 0.30) / 2 + 0.14, PY + HH - 0.34, 0])
            fn_lbl.move_to(fn_bg.get_center())
            g.add(fn_bg, fn_lbl)

            return g

        grid = smart_redraw(build_grid, lambda: (round(z.get_value(), 4), jump_h.get_value() > 0.25, hole_mode.get_value() > 0.25))

        # ── 2. Dải ngang ε & Dải dọc δ ─────────────────────────────────
        def build_eps_band():
            e = eps.get_value()
            if e <= 1e-5:
                return VGroup()
            h = min(e / wy() * HH, HH)
            rect = Rectangle(width=2 * HW, height=2 * h, stroke_width=0, fill_color=EPS_C, fill_opacity=0.15).move_to([0, PY, 0])
            top = DashedLine([-HW, PY + h, 0], [HW, PY + h, 0], dash_length=0.10, stroke_color=EPS_C, stroke_width=1.9)
            bot = DashedLine([-HW, PY - h, 0], [HW, PY - h, 0], dash_length=0.10, stroke_color=EPS_C, stroke_width=1.9)
            g = VGroup(rect, top, bot)
            if h < HH - 0.15:
                t1 = cached_text("4 + ε", 17, EPS_C).move_to([HW - 0.48, PY + h + 0.18, 0])
                t2 = cached_text("4 − ε", 17, EPS_C).move_to([HW - 0.48, PY - h - 0.18, 0])
                g.add(t1, t2)
            return g

        eband = smart_redraw(build_eps_band, lambda: (round(z.get_value(), 4), round(eps.get_value(), 4)))

        def build_del_band():
            d = dl.get_value()
            if d <= 1e-6:
                return VGroup()
            w = min(d / wx() * HW, HW)
            rect = Rectangle(width=2 * w, height=2 * HH, stroke_width=0, fill_color=DEL_C, fill_opacity=0.14).move_to([0, PY, 0])
            left = DashedLine([-w, PY - HH, 0], [-w, PY + HH, 0], dash_length=0.10, stroke_color=DEL_C, stroke_width=1.9)
            right = DashedLine([w, PY - HH, 0], [w, PY + HH, 0], dash_length=0.10, stroke_color=DEL_C, stroke_width=1.9)
            g = VGroup(rect, left, right)
            if lock_delta.get_value() > 0.5:
                lk = cached_text("δ cố định", 18, BAD_C).move_to([0, PY - HH + 0.35, 0])
                g.add(lk)
            if puncture.get_value() > 0.3:
                # Dải khoét mỏng tại x = 2 minh hoạ 0 < |x - 2|
                cut = Line([0, PY - HH, 0], [0, PY + HH, 0], stroke_color=HOLE_C, stroke_width=3.2, stroke_opacity=0.85)
                tag = cached_text("x ≠ 2", 18, HOLE_C).move_to([0.48, PY - HH + 0.38, 0])
                g.add(cut, tag)
            return g

        dband = smart_redraw(build_del_band, lambda: (round(z.get_value(), 4), round(dl.get_value(), 5), round(lock_delta.get_value(), 2), round(puncture.get_value(), 2)))

        # ── 3. Đường cong & tô màu đoạn trong dải δ (xanh = thắng, đỏ = thua) ──
        def make_poly(pts, color, width):
            m = VMobject().set_stroke(color, width)
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m

        def build_curves():
            g = VGroup()
            x0, x1 = A - wx(), A + wx()
            e = eps.get_value()
            d = dl.get_value()
            jh = jump_h.get_value()

            def add_branch(xs_arr):
                # Nền đường cong chính
                pts = []
                for x in xs_arr:
                    y = f_val(x)
                    if abs(y - L) <= wy():
                        pts.append(S(x, y))
                    else:
                        if len(pts) >= 2:
                            g.add(make_poly(pts, CURVE_C, 3.0))
                        pts = []
                if len(pts) >= 2:
                    g.add(make_poly(pts, CURVE_C, 3.0))

                # Nếu cả ε và δ đều bật, tô màu đoạn nằm trong dải δ
                if e > 1e-5 and d > 1e-6:
                    ok_pts, bad_pts = [], []
                    for x in xs_arr:
                        if abs(x - A) < d and abs(x - A) > 1e-7:
                            y = f_val(x)
                            if abs(y - L) <= wy():
                                if abs(y - L) < e:
                                    ok_pts.append(S(x, y))
                                    if len(bad_pts) >= 2:
                                        g.add(make_poly(bad_pts, BAD_C, 5.0))
                                    bad_pts = []
                                else:
                                    bad_pts.append(S(x, y))
                                    if len(ok_pts) >= 2:
                                        g.add(make_poly(ok_pts, OK_C, 4.6))
                                    ok_pts = []
                            else:
                                if len(ok_pts) >= 2:
                                    g.add(make_poly(ok_pts, OK_C, 4.6))
                                if len(bad_pts) >= 2:
                                    g.add(make_poly(bad_pts, BAD_C, 5.0))
                                ok_pts, bad_pts = [], []
                        else:
                            if len(ok_pts) >= 2:
                                g.add(make_poly(ok_pts, OK_C, 4.6))
                            if len(bad_pts) >= 2:
                                g.add(make_poly(bad_pts, BAD_C, 5.0))
                            ok_pts, bad_pts = [], []
                    if len(ok_pts) >= 2:
                        g.add(make_poly(ok_pts, OK_C, 4.6))
                    if len(bad_pts) >= 2:
                        g.add(make_poly(bad_pts, BAD_C, 5.0))

            if jh > 1e-4:
                xs_l = np.linspace(x0, A - 1e-5, 130)
                xs_r = np.linspace(A + 1e-5, x1, 130)
                add_branch(xs_l)
                add_branch(xs_r)
                # Vòng tròn rỗng ở nhánh trái (2, 4) và chấm đặc ở nhánh phải (2, 4+jh)
                g.add(Circle(radius=0.08, stroke_color=WHITE, stroke_width=2.2, fill_color="#090d1a", fill_opacity=1.0).move_to(S(A, L)))
                if abs(L + jh - L) <= wy():
                    col_pt = BAD_C if (e > 1e-5 and jh >= e) else CURVE_C
                    g.add(Dot(S(A, L + jh), radius=0.09, color=col_pt))
            else:
                xs = np.linspace(x0, x1, 240)
                add_branch(xs)
                # Điểm (2, 4)
                if hole_mode.get_value() > 0.25:
                    # Lỗ thủng tại (2, 4) và điểm nhảy f(2) = 6
                    g.add(Circle(radius=0.09, stroke_color=WHITE, stroke_width=2.4, fill_color="#090d1a", fill_opacity=1.0).move_to(S(A, L)))
                    y_jump = L + 2.0 * hole_mode.get_value()
                    if abs(y_jump - L) <= wy():
                        p_j = S(A, y_jump)
                        g.add(DashedLine(S(A, L), p_j, dash_length=0.08, stroke_color=BAD_C, stroke_width=1.4, stroke_opacity=0.6))
                        if puncture.get_value() > 0.5:
                            # Đã loại x = 2 -> mờ đi và khoanh tím "bỏ qua"
                            g.add(Dot(p_j, radius=0.085, color=DIM, fill_opacity=0.55))
                            g.add(Circle(radius=0.17, stroke_color=HOLE_C, stroke_width=2.0).move_to(p_j))
                        else:
                            g.add(Dot(p_j, radius=0.10, color=BAD_C))
                            g.add(Circle(radius=0.19, stroke_color=BAD_C, stroke_width=2.2).move_to(p_j))
                else:
                    g.add(Circle(radius=0.08, stroke_color=WHITE, stroke_width=2.0, fill_color="#090d1a", fill_opacity=1.0).move_to(S(A, L)))

            return g

        curves = smart_redraw(build_curves, lambda: (round(z.get_value(), 4), round(eps.get_value(), 4), round(dl.get_value(), 5), round(jump_h.get_value(), 3), round(hole_mode.get_value(), 3), round(puncture.get_value(), 2)))

        # ── Đưa sân khấu chính vào ───────────────────────────────────────
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(self.sub), FadeIn(plot_bg), FadeIn(grid), FadeIn(curves), run_time=0.9)
        self.add(eband, dband)
        # Đảm bảo thứ tự lớp: plot_bg < grid < eband < dband < curves
        self.bring_to_front(curves)

        # ==================================================================
        # HỒI 1: Nỗi đau của trực giác "gần tuỳ ý"
        # ==================================================================
        self.start_seg("act1_hook")
        t_left = ValueTracker(0.55)
        t_right = ValueTracker(3.10)
        d_left = always_redraw(lambda: fast_glow_dot(S(t_left.get_value(), f_val(t_left.get_value())), color=DEL_C, radius=0.075))
        d_right = always_redraw(lambda: fast_glow_dot(S(t_right.get_value(), f_val(t_right.get_value())), color=GOLD, radius=0.075))
        self.add(d_left, d_right)
        self.play(
            t_left.animate.set_value(1.94),
            t_right.animate.set_value(2.06),
            run_time=4.8,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.end_seg(0.65)

        self.start_seg("act1_why_error")
        self.swap_sub("“Gần tuỳ ý” là gần bao nhiêu? 0,1 hay 10⁻⁶?", color=GOLD)
        q1 = make_pill("“Gần 0,1” đủ chưa?  Hay phải “gần 0,000001”?", GOLD, width=7.8, height=0.82, font_size=23)
        self.swap_card(q1)
        self.play(
            t_left.animate.set_value(1.2),
            t_right.animate.set_value(2.7),
            run_time=1.8,
        )
        self.play(
            t_left.animate.set_value(1.96),
            t_right.animate.set_value(2.04),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.end_seg(0.65)

        self.start_seg("act1_sensor")
        self.remove(d_left, d_right)
        self.swap_sub("Tư duy kỹ thuật: Đầu ra (ε) quyết định Đầu vào (δ)", color=BLUE)
        sensor_card = make_pill("Sai số đầu ra (ε)   ➜   Chỉnh dung sai đầu vào (δ)", DEL_C, width=7.9, height=0.88, font_size=23)
        self.swap_card(sensor_card)
        # Nhá nhẹ 2 dải trên đồ thị để gieo trực giác
        self.play(eps.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        self.play(dl.animate.set_value(0.236), run_time=1.6, rate_func=smooth)
        self.play(dl.animate.set_value(0.0), eps.animate.set_value(0.0), run_time=1.2)
        self.end_seg(0.75)

        # ==================================================================
        # HỒI 2: Vì sao phải là ∀ε trước, ∃δ sau?
        # ==================================================================
        self.start_seg("act2_eps_first")
        self.swap_sub("Bước 1: Người thách chốt dải ngang ε quanh 4", color=EPS_C)
        self.play(eps.animate.set_value(1.0), run_time=2.2, rate_func=rate_functions.ease_in_out_cubic)
        c_eps = make_pill("Thách thức: giữ f(x) trong dải vàng 4 ± ε  (ε = 1,0)", EPS_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_eps)
        self.end_seg(0.65)

        self.start_seg("act2_delta_reply")
        self.swap_sub("Bước 2: Ta đáp lại bằng dải dọc δ quanh 2", color=DEL_C)
        # Quá rộng -> báo đỏ thua
        self.play(dl.animate.set_value(0.58), run_time=1.8, rate_func=smooth)
        c_lose = make_pill("δ = 0,58 quá rộng  ➜  đồ thị tràn khỏi dải vàng (✖ Thua)", BAD_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_lose, rt=0.35)
        self.wait(1.6, frozen_frame=True)
        # Thu hẹp -> bật xanh thắng
        self.play(dl.animate.set_value(best_delta(1.0)), run_time=2.2, rate_func=rate_functions.ease_in_out_cubic)
        c_win = make_pill("Thu hẹp δ ≈ 0,236  ➜  đoạn cong nằm gọn bên trong (✔ Thắng)", OK_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_win, rt=0.35)
        self.end_seg(0.75)

        self.start_seg("act2_order_matters")
        self.swap_sub("Nếu đảo ngược: chốt cứng δ trước mọi ε?", color=BAD_C)
        lock_delta.set_value(1.0)
        c_rev = make_pill("Thử đảo ngược ∃δ ∀ε: giữ cứng δ = 0,236, siết ε ↓", BAD_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_rev)
        self.play(eps.animate.set_value(0.28), run_time=2.4, rate_func=rate_functions.ease_in_out_cubic)
        self.wait(1.2, frozen_frame=True)
        c_rev2 = make_pill("✖ Xuyên thủng ngay!  ⇒  δ BẮT BUỘC phụ thuộc vào ε", BAD_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_rev2, rt=0.35)
        self.wait(1.2, frozen_frame=True)
        lock_delta.set_value(0.0)
        self.play(eps.animate.set_value(1.0), dl.animate.set_value(best_delta(1.0)), run_time=1.2)
        self.end_seg(0.80)

        # ==================================================================
        # HỒI 3: Zoom In mượt trên lưới thích ứng (×1 → ×4 → ×16) + Công thức
        # ==================================================================
        self.start_seg("act3_zoom1")
        self.swap_sub("Vòng 1 (×1): ε = 1,00  ➜  δ ≈ 0,236  (ε/δ ≈ 4,24)", color=OK_C)
        c_z1 = make_pill("ε = 1,00   |   δ ≈ 0,236   |   ε / δ ≈ 4,24   ✔", OK_C, width=7.9, height=0.86, font_size=23)
        self.swap_card(c_z1)
        # Zoom nhẹ từ ×1 → ×1.4 cho mượt mắt
        self.play(z.animate.set_value(0.75), run_time=2.4, rate_func=rate_functions.ease_in_out_cubic)
        self.end_seg(0.65)

        self.start_seg("act3_zoom2")
        self.swap_sub("Vòng 2 (Zoom ×4): siết ε = 0,25 — lưới tự chia mịn", color=GOLD)
        # Siết ε xuống 0.25 -> khoảnh khắc đỏ -> Zoom In ×4 + co δ về 0.061 -> xanh
        self.play(eps.animate.set_value(0.25), run_time=1.3, rate_func=smooth)
        self.play(
            z.animate.set_value(0.25),
            dl.animate.set_value(best_delta(0.25)),
            run_time=2.8,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c_z2 = make_pill("ε = 0,25   |   δ ≈ 0,061   |   ε / δ ≈ 4,06   ✔", OK_C, width=7.9, height=0.86, font_size=23)
        self.swap_card(c_z2, rt=0.35)
        self.end_seg(0.65)

        self.start_seg("act3_zoom3")
        self.swap_sub("Vòng 3 (Zoom ×16): ε = 0,06 — parabol duỗi gần như thẳng", color=OK_C)
        self.play(eps.animate.set_value(0.06), run_time=1.2, rate_func=smooth)
        self.play(
            z.animate.set_value(1.0 / 16.0),
            dl.animate.set_value(best_delta(0.06)),
            run_time=3.0,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c_z3 = make_pill("ε = 0,06   |   δ ≈ 0,0149   |   ε / δ → 4 (độ dốc tại 2)", GOLD, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_z3, rt=0.35)
        self.end_seg(0.75)

        self.start_seg("act3_formula_bridge")
        self.swap_sub("Không cần zoom mãi: 1 công thức thắng mọi ε!", color=GOLD)
        # Co nhẹ δ từ 0.0149 xuống 0.012 (= ε/5) để thấy công thức an toàn vẫn nằm gọn bên trong!
        proof_box = RoundedRectangle(
            width=8.0, height=1.52, corner_radius=0.18,
            fill_color=CARD_BG, fill_opacity=0.94,
            stroke_color=OK_C, stroke_width=2.0,
        )
        l1 = Text("|x² − 4| = |x − 2| · |x + 2|", font=FONT, font_size=23, color=WHITE)
        l2 = Text("Ép |x − 2| < 1  ⇒  |x + 2| < 5", font=FONT, font_size=22, color=DEL_C)
        l3 = Text("Chọn  δ = min(1, ε / 5)  ⇒  |x² − 4| < ε  ✔", font=FONT, font_size=23, color=OK_C)
        p_txt = VGroup(l1, l2, l3).arrange(DOWN, buff=0.14).move_to(proof_box.get_center())
        proof_card = VGroup(proof_box, p_txt)
        self.swap_card(proof_card)
        self.play(dl.animate.set_value(0.06 / 5.0), run_time=2.2, rate_func=smooth)
        self.end_seg(0.85)

        # ==================================================================
        # HỒI 4: Vì sao có điều kiện 0 < |x - a| (khoét lỗ tại x = a)?
        # ==================================================================
        self.start_seg("act4_hole")
        self.swap_sub("Zoom Out toàn cảnh: khoét lỗ tại x = 2, đẩy f(2) = 6", color=BAD_C)
        # Zoom Out mượt về ×1
        self.play(
            z.animate.set_value(1.0),
            eps.animate.set_value(0.8),
            dl.animate.set_value(best_delta(0.8)),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        # Bật lỗ thủng & đẩy chấm đỏ f(2) lên 6
        self.play(hole_mode.animate.set_value(1.0), run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        c_h1 = make_pill("Tại đúng x = 2: f(2) = 6 văng khỏi dải vàng (✖ lỗi!)", BAD_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_h1)
        # Zoom nhẹ vào ×1.6 để nhìn rõ chấm đỏ và lỗ thủng
        self.play(z.animate.set_value(0.65), run_time=2.0, rate_func=rate_functions.ease_in_out_cubic)
        self.end_seg(0.65)

        self.start_seg("act4_why_gt0")
        self.swap_sub("Điều kiện 0 < |x − 2| loại bỏ đúng đường x = 2", color=HOLE_C)
        self.play(puncture.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        c_h2 = make_pill("0 < |x − 2| < δ  ➜  bỏ qua x = 2, chỉ đo lân cận ✔", HOLE_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_h2)
        self.end_seg(0.80)

        # ==================================================================
        # HỒI 5: Khi nào trò chơi thua? (Hàm bước nhảy + Zoom In ×12)
        # ==================================================================
        self.start_seg("act5_jump")
        self.swap_sub("Zoom Out & đổi sang hàm bước nhảy tại x = 2", color=BAD_C)
        # Zoom Out mượt về ×1, tắt lỗ thủng, bật bước nhảy
        self.play(
            z.animate.set_value(1.0),
            hole_mode.animate.set_value(0.0),
            puncture.animate.set_value(0.0),
            eps.animate.set_value(0.5),
            dl.animate.set_value(0.35),
            run_time=2.2,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.play(jump_h.animate.set_value(1.0), run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        c_j1 = make_pill("Chốt ε = 0,5: nhánh phải nhảy lên 5 — nằm ngoài dải vàng!", BAD_C, width=7.9, height=0.86, font_size=22)
        self.swap_card(c_j1)
        # Thử Zoom In ×4 và co δ nhưng vẫn đỏ
        self.play(
            z.animate.set_value(0.28),
            dl.animate.set_value(0.12),
            run_time=3.2,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.end_seg(0.65)

        self.start_seg("act5_zoom_fail")
        self.swap_sub("Zoom ×12: thu nhỏ δ mãi, nhánh phải vẫn thoát ra ngoài!", color=BAD_C)
        self.play(
            z.animate.set_value(1.0 / 12.0),
            dl.animate.set_value(0.03),
            run_time=3.0,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c_j2 = make_pill("Phủ định: ∃ε = 0,5 mà ∀δ > 0 đều thất bại  ⇒  không có giới hạn", BAD_C, width=8.0, height=0.88, font_size=21)
        self.swap_card(c_j2)
        self.end_seg(0.85)

        # ==================================================================
        # HỒI 6: Ghép trọn vẹn định nghĩa màu sắc & Đúc kết 3 chìa khoá
        # ==================================================================
        self.start_seg("act6_formula")
        self.swap_sub("Ghép trọn vẹn định nghĩa ε–δ của giới hạn", color=GOLD)
        # Zoom Out mượt về toàn cảnh ×1 trên y = x² sạch đẹp
        self.play(
            z.animate.set_value(1.0),
            jump_h.animate.set_value(0.0),
            eps.animate.set_value(1.0),
            dl.animate.set_value(best_delta(1.0)),
            puncture.animate.set_value(1.0),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )

        # Thẻ định nghĩa đầy đủ mã hoá màu sắc nằm gọn ở y = -3.95 (trên vùng phụ đề!)
        f_box = RoundedRectangle(
            width=8.1, height=1.55, corner_radius=0.18,
            fill_color=CARD_BG, fill_opacity=0.95,
            stroke_color=GOLD, stroke_width=2.2,
        )
        row1 = VGroup(
            Text("∀ε > 0", font=FONT, font_size=26, color=EPS_C),
            Text("   ∃δ > 0", font=FONT, font_size=26, color=DEL_C),
            Text("   ∀x :", font=FONT, font_size=26, color=WHITE),
        ).arrange(RIGHT, buff=0.14)
        row2 = VGroup(
            Text("0 < ", font=FONT, font_size=25, color=HOLE_C),
            Text("|x − a| < δ", font=FONT, font_size=25, color=DEL_C),
            Text("  ⇒  ", font=FONT, font_size=25, color=WHITE),
            Text("|f(x) − L| < ε", font=FONT, font_size=25, color=OK_C),
        ).arrange(RIGHT, buff=0.06)
        f_rows = VGroup(row1, row2).arrange(DOWN, buff=0.22).move_to(f_box.get_center())
        formula_card = VGroup(f_box, f_rows)
        self.swap_card(formula_card)

        # Nhấn nhá từng phần khớp lời đọc
        self.play(Indicate(row1[0], color=EPS_C, scale_factor=1.12), run_time=1.0)
        self.play(Indicate(row1[1], color=DEL_C, scale_factor=1.12), run_time=1.0)
        self.play(Indicate(row2[0], color=HOLE_C, scale_factor=1.15), Indicate(row2[1], color=DEL_C, scale_factor=1.08), run_time=1.2)
        self.play(Indicate(row2[3], color=OK_C, scale_factor=1.12), run_time=1.2)
        self.end_seg(0.75)

        self.start_seg("act6_outro")
        self.swap_sub("3 chìa khoá để hiểu thấu mọi chứng minh giới hạn", color=OK_C)
        # Zoom nhẹ vào điểm (2,4) rồi nhẹ nhàng ổn định
        self.play(
            z.animate.set_value(0.55),
            eps.animate.set_value(0.55),
            dl.animate.set_value(best_delta(0.55)),
            run_time=2.6,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        p1 = make_pill("1. ε đi trước", EPS_C, width=2.45, height=0.72, font_size=20)
        p2 = make_pill("2. δ đáp trả", DEL_C, width=2.45, height=0.72, font_size=20)
        p3 = make_pill("3. 0 < bỏ a", HOLE_C, width=2.45, height=0.72, font_size=20)
        keys_row = VGroup(p1, p2, p3).arrange(RIGHT, buff=0.22)
        self.swap_card(keys_row)
        self.end_seg(1.10)

        # ── Lưu cues và kiểm tra tuyệt đối 0 ms chồng tiếng ──────────────
        for i in range(len(self._cues) - 1):
            id_a, st_a, dur_a = self._cues[i]
            id_b, st_b, _ = self._cues[i + 1]
            gap = st_b - (st_a + dur_a)
            assert gap >= 0.35, f"AUDIO OVERLAP between {id_a} (end {st_a+dur_a:.2f}) and {id_b} (start {st_b:.2f}): gap={gap:.2f}s"

        CUES_OUT_PATH.write_text(
            json.dumps({"total_sec": round(float(self.renderer.time), 3), "cues": self._cues}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"RENDER DONE: {self.renderer.time:.2f}s, {len(self._cues)} non-overlapping cues", flush=True)
