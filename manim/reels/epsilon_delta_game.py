"""Reel epsilon-delta-game (bài 01_02): Ý nghĩa trực giác của định nghĩa ε–δ.

Tư tưởng xuyên suốt (không dùng ẩn dụ trò chơi):
- Bóp nhỏ sai số ε (vùng vàng quanh L trên trục tung) đến mức nào đi nữa,
  ta luôn tìm được một khoảng δ màu đỏ đủ gần điểm a (trên trục hoành)
  để toàn bộ giá trị f(x) trong lân cận đó đều chui gọn vào vùng ε.
- Lưới toạ độ siêu mịn dạng giấy kẻ ô (chia 5 ô phụ trong mỗi ô chính, tự chia lại khi zoom).
- Tia chiếu động từ các điểm x trong khoảng δ đỏ lên đồ thị và sang trục tung.
- Audio-first (VieNeu-TTS Hải Đăng 48 kHz, kiểm tra 0 ms đè tiếng).
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from manim import *

from common import FONT, GOLD, DIM, BLUE, fitw
from reel_bg import add_bg, TITLE_FONT

# ── Khung hình 9:16 @ 24fps ───────────────────────────────────────────────
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

# ── Tham số khung đồ thị & bảng màu ───────────────────────────────────────
A, L = 2.0, 4.0
HW, HH, PY = 3.65, 3.55, 0.85        # khung đồ thị: x ∈ [-3.65, 3.65], y ∈ [-2.70, 4.40]
EPS_C = "#f5c542"                    # vàng ấm: vùng sai số ε quanh L
DEL_C = "#f43f5e"                    # đỏ tươi: khoảng lân cận δ quanh a ("delta đỏ nhỏ")
CURVE_C = "#93c5fd"                  # xanh lam sáng: đồ thị y = f(x)
OK_C = "#34d399"                     # xanh ngọc: giá trị f(x) chui gọn vào vùng ε
WARN_C = "#fb923c"                   # cam sáng: giá trị f(x) vọt ra ngoài vùng ε
HOLE_C = "#c084fc"                   # tím sáng: điều kiện 0 < |x - a| (bỏ qua đúng a)
CARD_BG = "#101628"
GRID_MAJ = "#364673"                 # lưới chính rõ nét
GRID_MIN = "#222d4d"                 # lưới phụ siêu mịn (chia 5)

TIMELINE_PATH = Path("/tmp/ed_timeline_v2.json")
CUES_OUT_PATH = Path("/tmp/ed_cues_v2.json")


def best_delta(e: float) -> float:
    return math.sqrt(4.0 + e) - 2.0


# Kiểm tra toán học trước khi dựng
for _e in (1.0, 0.25, 0.06):
    _d = best_delta(_e)
    _xs = np.linspace(A - _d, A + _d, 4001)[1:-1]
    assert np.all(np.abs(_xs ** 2 - L) < _e + 1e-12)
assert min(1.0, 0.06 / 5.0) < best_delta(0.06)


def nice_step(span: float, target_lines: float = 6.0) -> float:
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


def batched_segments(seg_list, color: str, width: float, opacity: float) -> VMobject:
    """Vẽ hàng chục đoạn thẳng trong 1 VMobject duy nhất để tăng tốc render gấp 15 lần."""
    m = VMobject()
    m.set_stroke(color=color, width=width, opacity=opacity)
    for p0, p1 in seg_list:
        m.start_new_path(np.array(p0, dtype=float))
        m.add_line_to(np.array(p1, dtype=float))
    return m


def make_pill(text: str, color: str, width: float = 7.9, height: float = 0.86, font_size: int = 22) -> VGroup:
    rect = RoundedRectangle(
        width=width,
        height=height,
        corner_radius=0.18,
        fill_color=CARD_BG,
        fill_opacity=0.94,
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
        dur = float(self._durs.get(seg_id, 10.0))
        self._cues.append((seg_id, t, dur))
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 0.72):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = max(0.0, self._seg_dur - elapsed) + pad
        if rem > 0.02:
            self.wait(rem, frozen_frame=True)

    def swap_sub(self, text: str, color=WHITE, rt: float = 0.42):
        new = Text(text, font=FONT, font_size=26, color=color)
        if new.width > 8.2:
            new.scale_to_fit_width(8.2)
        new.move_to([0, 5.35, 0])
        self.play(FadeTransform(self.sub, new), run_time=rt)
        self.sub = new

    def swap_card(self, new_card: Mobject, rt: float = 0.42):
        new_card.move_to([0, -3.95, 0])
        if self.card is None:
            self.play(FadeIn(new_card, shift=UP * 0.14), run_time=rt)
        else:
            self.play(FadeTransform(self.card, new_card), run_time=rt)
        self.card = new_card

    def construct(self):
        self._load_timeline()
        add_bg(self)

        # ── Tiêu đề cố định (không số chương/bài, không chữ "trò chơi") ──
        title = Text("Ý nghĩa thực sự của định nghĩa ε–δ", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.sub = Text("Bóp nhỏ sai số ε → luôn tìm được khoảng δ đỏ đủ gần", font=FONT, font_size=25, color=BLUE)
        fitw(self.sub, 8.2).move_to([0, 5.35, 0])
        self.card = None

        # ── Trackers điều khiển camera, dải ε, khoảng δ đỏ, tia chiếu & hàm ──
        z = ValueTracker(1.0)            # cửa sổ: x ∈ 2 ± 2z, y ∈ 4 ± 4z
        eps = ValueTracker(0.0)
        dl = ValueTracker(0.0)
        jump_h = ValueTracker(0.0)       # 0: x², 1: hàm bước nhảy (+1 với x ≥ 2)
        hole_mode = ValueTracker(0.0)    # 1: khoét lỗ tại (2, 4) và đẩy f(2) = 6
        puncture = ValueTracker(0.0)     # 1: bật điều kiện 0 < |x - 2| (bỏ qua đúng x = 2)
        lock_delta = ValueTracker(0.0)   # 1: nhấn mạnh δ cố định
        probe_on = ValueTracker(0.0)     # 1: bật tia chiếu động từ x ∈ (a-δ, a+δ) sang trục y
        probe_u = ValueTracker(-0.85)    # vị trí tương đối u ∈ [-0.92, 0.92] trong khoảng δ

        wx = lambda: 2.0 * z.get_value()
        wy = lambda: 4.0 * z.get_value()

        def f_val(x: float) -> float:
            jh = jump_h.get_value()
            if jh > 1e-4 and x >= A:
                return x * x + jh
            return x * x

        def S(x: float, y: float) -> np.ndarray:
            return np.array([(x - A) / wx() * HW, PY + (y - L) / wy() * HH, 0.0])

        # ── Khung đồ thị nền tối ─────────────────────────────────────────
        plot_bg = Rectangle(
            width=2 * HW, height=2 * HH,
            fill_color="#080c18", fill_opacity=0.92,
            stroke_color="#475569", stroke_width=1.6,
        ).move_to([0, PY, 0])

        # ── 1. Lưới giấy kẻ ô SIÊU MỊN (chia 5 ô phụ/ô chính, batched 1 draw call) ──
        def build_grid():
            g = VGroup()
            x0, x1 = A - wx(), A + wx()
            y0, y1 = L - wy(), L + wy()

            sx = nice_step(2.0 * wx(), 6.0)
            sy = nice_step(2.0 * wy(), 6.0)
            msx, msy = sx / 5.0, sy / 5.0

            min_segs = []
            maj_segs = []

            # Lưới phụ siêu mịn (chia 5)
            kx0 = math.ceil(x0 / msx)
            kx1 = math.floor(x1 / msx)
            for k in range(kx0, kx1 + 1):
                xv = k * msx
                if abs((xv / sx) - round(xv / sx)) < 0.04:
                    continue
                px = S(xv, L)[0]
                if -HW < px < HW:
                    min_segs.append(([px, PY - HH, 0], [px, PY + HH, 0]))

            ky0 = math.ceil(y0 / msy)
            ky1 = math.floor(y1 / msy)
            for k in range(ky0, ky1 + 1):
                yv = k * msy
                if abs((yv / sy) - round(yv / sy)) < 0.04:
                    continue
                py = S(A, yv)[1]
                if PY - HH < py < PY + HH:
                    min_segs.append(([-HW, py, 0], [HW, py, 0]))

            if min_segs:
                g.add(batched_segments(min_segs, GRID_MIN, 0.72, 0.65))

            # Lưới chính + nhãn số động gọn gàng
            jx0 = math.ceil(x0 / sx)
            jx1 = math.floor(x1 / sx)
            for j in range(jx0, jx1 + 1):
                xv = j * sx
                px = S(xv, L)[0]
                if -HW <= px <= HW:
                    maj_segs.append(([px, PY - HH, 0], [px, PY + HH, 0]))
                if abs(px) <= HW - 0.25:
                    is_ref = abs(xv - A) < 1e-6
                    lbl = cached_text(fmt_num(xv, sx), 16, DEL_C if is_ref else "#94a3b8")
                    lbl.move_to([px, PY - HH - 0.23, 0])
                    g.add(lbl)

            jy0 = math.ceil(y0 / sy)
            jy1 = math.floor(y1 / sy)
            for j in range(jy0, jy1 + 1):
                yv = j * sy
                py = S(A, yv)[1]
                if PY - HH <= py <= PY + HH:
                    maj_segs.append(([-HW, py, 0], [HW, py, 0]))
                if abs(py - PY) <= HH - 0.22:
                    is_ref = abs(yv - L) < 1e-6
                    lbl = cached_text(fmt_num(yv, sy), 16, EPS_C if is_ref else "#94a3b8")
                    lbl.next_to([-HW, py, 0], RIGHT, buff=0.14)
                    g.add(lbl)

            if maj_segs:
                g.add(batched_segments(maj_segs, GRID_MAJ, 1.15, 0.78))

            # Đường tâm x = 2 và y = 4 nổi bật nhẹ
            g.add(DashedLine([-HW, PY, 0], [HW, PY, 0], dash_length=0.09, stroke_color=EPS_C, stroke_width=1.4, stroke_opacity=0.65))
            g.add(DashedLine([0, PY - HH, 0], [0, PY + HH, 0], dash_length=0.09, stroke_color=DEL_C, stroke_width=1.4, stroke_opacity=0.65))

            # Huy hiệu độ phóng đại ở góc trên phải
            zf = 1.0 / z.get_value()
            z_txt = f"×{zf:.0f}" if zf >= 1.95 else f"×{zf:.1f}"
            z_badge = RoundedRectangle(
                width=1.24, height=0.42, corner_radius=0.10,
                fill_color="#0f172a", fill_opacity=0.90,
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
                fn_s = "y = x²   (x → 2, L = 4)"
            fn_lbl = cached_text(fn_s, 17, "#e2e8f0")
            fn_bg = RoundedRectangle(
                width=fn_lbl.width + 0.30, height=0.42, corner_radius=0.10,
                fill_color="#0f172a", fill_opacity=0.90,
                stroke_color="#475569", stroke_width=1.0,
            ).move_to([-HW + (fn_lbl.width + 0.30) / 2 + 0.14, PY + HH - 0.34, 0])
            fn_lbl.move_to(fn_bg.get_center())
            g.add(fn_bg, fn_lbl)

            return g

        grid = smart_redraw(
            build_grid,
            lambda: (round(z.get_value(), 4), jump_h.get_value() > 0.25, hole_mode.get_value() > 0.25),
        )

        # ── 2. Vùng sai số ε màu vàng (kèm thanh vàng sáng trên trục tung) ──
        def build_eps_band():
            e = eps.get_value()
            if e <= 1e-5:
                return VGroup()
            h = min(e / wy() * HH, HH)
            rect = Rectangle(width=2 * HW, height=2 * h, stroke_width=0, fill_color=EPS_C, fill_opacity=0.15).move_to([0, PY, 0])
            top = DashedLine([-HW, PY + h, 0], [HW, PY + h, 0], dash_length=0.10, stroke_color=EPS_C, stroke_width=1.9)
            bot = DashedLine([-HW, PY - h, 0], [HW, PY - h, 0], dash_length=0.10, stroke_color=EPS_C, stroke_width=1.9)
            # Thanh khoảng ε nổi bật ngay trên mép trái (trục y)
            y_bar = Line([-HW, PY - h, 0], [-HW, PY + h, 0], stroke_color=EPS_C, stroke_width=6.5)
            g = VGroup(rect, top, bot, y_bar)
            if h < HH - 0.16:
                g.add(cached_text("4 + ε", 17, EPS_C).move_to([HW - 0.48, PY + h + 0.18, 0]))
                g.add(cached_text("4 − ε", 17, EPS_C).move_to([HW - 0.48, PY - h - 0.18, 0]))
            return g

        eband = smart_redraw(build_eps_band, lambda: (round(z.get_value(), 4), round(eps.get_value(), 4)))

        # ── 3. Khoảng δ MÀU ĐỎ quanh x = 2 (kèm thanh đỏ sáng trên trục hoành) ──
        def build_del_band():
            d = dl.get_value()
            if d <= 1e-6:
                return VGroup()
            w = min(d / wx() * HW, HW)
            rect = Rectangle(width=2 * w, height=2 * HH, stroke_width=0, fill_color=DEL_C, fill_opacity=0.13).move_to([0, PY, 0])
            left = DashedLine([-w, PY - HH, 0], [-w, PY + HH, 0], dash_length=0.10, stroke_color=DEL_C, stroke_width=1.9)
            right = DashedLine([w, PY - HH, 0], [w, PY + HH, 0], dash_length=0.10, stroke_color=DEL_C, stroke_width=1.9)
            # Thanh khoảng δ đỏ rực ngay trên trục hoành dưới
            x_bar = Line([-w, PY - HH, 0], [w, PY - HH, 0], stroke_color=DEL_C, stroke_width=7.0)
            t_l = Line([-w, PY - HH - 0.10, 0], [-w, PY - HH + 0.10, 0], stroke_color=DEL_C, stroke_width=3.0)
            t_r = Line([w, PY - HH - 0.10, 0], [w, PY - HH + 0.10, 0], stroke_color=DEL_C, stroke_width=3.0)
            g = VGroup(rect, left, right, x_bar, t_l, t_r)
            if w > 0.35:
                g.add(cached_text("δ", 19, DEL_C).move_to([w * 0.52, PY - HH + 0.24, 0]))
            if lock_delta.get_value() > 0.5:
                g.add(cached_text("δ giữ cứng", 18, WARN_C).move_to([0, PY - HH + 0.52, 0]))
            if puncture.get_value() > 0.3:
                cut = Line([0, PY - HH, 0], [0, PY + HH, 0], stroke_color=HOLE_C, stroke_width=3.0, stroke_opacity=0.82)
                ring_x = Circle(radius=0.075, stroke_color=HOLE_C, stroke_width=2.2, fill_color="#080c18", fill_opacity=1.0).move_to([0, PY - HH, 0])
                tag = cached_text("x ≠ 2", 18, HOLE_C).move_to([0.48, PY - HH + 0.52, 0])
                g.add(cut, ring_x, tag)
            return g

        dband = smart_redraw(
            build_del_band,
            lambda: (round(z.get_value(), 4), round(dl.get_value(), 5), round(lock_delta.get_value(), 2), round(puncture.get_value(), 2)),
        )

        # ── 4. Đường cong & tô màu phần giá trị nằm trong khoảng δ đỏ ────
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

                if e > 1e-5 and d > 1e-6:
                    ok_pts, bad_pts = [], []
                    for x in xs_arr:
                        if abs(x - A) < d and abs(x - A) > 1e-7:
                            y = f_val(x)
                            if abs(y - L) <= wy():
                                if abs(y - L) < e:
                                    ok_pts.append(S(x, y))
                                    if len(bad_pts) >= 2:
                                        g.add(make_poly(bad_pts, WARN_C, 5.0))
                                    bad_pts = []
                                else:
                                    bad_pts.append(S(x, y))
                                    if len(ok_pts) >= 2:
                                        g.add(make_poly(ok_pts, OK_C, 4.8))
                                    ok_pts = []
                            else:
                                if len(ok_pts) >= 2:
                                    g.add(make_poly(ok_pts, OK_C, 4.8))
                                if len(bad_pts) >= 2:
                                    g.add(make_poly(bad_pts, WARN_C, 5.0))
                                ok_pts, bad_pts = [], []
                        else:
                            if len(ok_pts) >= 2:
                                g.add(make_poly(ok_pts, OK_C, 4.8))
                            if len(bad_pts) >= 2:
                                g.add(make_poly(bad_pts, WARN_C, 5.0))
                            ok_pts, bad_pts = [], []
                    if len(ok_pts) >= 2:
                        g.add(make_poly(ok_pts, OK_C, 4.8))
                    if len(bad_pts) >= 2:
                        g.add(make_poly(bad_pts, WARN_C, 5.0))

            if jh > 1e-4:
                add_branch(np.linspace(x0, A - 1e-5, 130))
                add_branch(np.linspace(A + 1e-5, x1, 130))
                g.add(Circle(radius=0.08, stroke_color=WHITE, stroke_width=2.2, fill_color="#080c18", fill_opacity=1.0).move_to(S(A, L)))
                if abs(L + jh - L) <= wy():
                    col_pt = WARN_C if (e > 1e-5 and jh >= e) else CURVE_C
                    g.add(Dot(S(A, L + jh), radius=0.09, color=col_pt))
            else:
                add_branch(np.linspace(x0, x1, 240))
                if hole_mode.get_value() > 0.25:
                    g.add(Circle(radius=0.09, stroke_color=WHITE, stroke_width=2.4, fill_color="#080c18", fill_opacity=1.0).move_to(S(A, L)))
                    y_jump = L + 2.0 * hole_mode.get_value()
                    if abs(y_jump - L) <= wy():
                        p_j = S(A, y_jump)
                        g.add(DashedLine(S(A, L), p_j, dash_length=0.08, stroke_color=WARN_C, stroke_width=1.4, stroke_opacity=0.6))
                        if puncture.get_value() > 0.5:
                            g.add(Dot(p_j, radius=0.085, color=DIM, fill_opacity=0.55))
                            g.add(Circle(radius=0.17, stroke_color=HOLE_C, stroke_width=2.0).move_to(p_j))
                        else:
                            g.add(Dot(p_j, radius=0.10, color=WARN_C))
                            g.add(Circle(radius=0.19, stroke_color=WARN_C, stroke_width=2.2).move_to(p_j))
                else:
                    g.add(Circle(radius=0.08, stroke_color=WHITE, stroke_width=2.0, fill_color="#080c18", fill_opacity=1.0).move_to(S(A, L)))

            return g

        curves = smart_redraw(
            build_curves,
            lambda: (round(z.get_value(), 4), round(eps.get_value(), 4), round(dl.get_value(), 5), round(jump_h.get_value(), 3), round(hole_mode.get_value(), 3), round(puncture.get_value(), 2)),
        )

        # ── 5. Tia chiếu động từ điểm x trong khoảng δ đỏ sang trục tung y ──
        def build_probe():
            if probe_on.get_value() < 0.5 or dl.get_value() <= 1e-6:
                return VGroup()
            u = probe_u.get_value()
            if abs(u) < 0.04:
                u = 0.04 if u >= 0 else -0.04
            xv = A + u * dl.get_value()
            yv = f_val(xv)
            if abs(xv - A) > wx() or abs(yv - L) > wy():
                return VGroup()
            px, py, _ = S(xv, yv)
            in_eps = abs(yv - L) < eps.get_value()
            col = OK_C if in_eps else WARN_C
            p_x = np.array([px, PY - HH, 0.0])
            p_c = np.array([px, py, 0.0])
            p_y = np.array([-HW, py, 0.0])
            v_ray = DashedLine(p_x, p_c, dash_length=0.08, stroke_color=DEL_C, stroke_width=1.8, stroke_opacity=0.85)
            h_ray = DashedLine(p_c, p_y, dash_length=0.08, stroke_color=col, stroke_width=2.0, stroke_opacity=0.92)
            dot_x = Dot(p_x, radius=0.08, color=DEL_C)
            dot_c = VGroup(Circle(radius=0.14, stroke_width=0, fill_color=col, fill_opacity=0.35).move_to(p_c), Dot(p_c, radius=0.075, color=WHITE))
            dot_y = VGroup(Circle(radius=0.15, stroke_width=0, fill_color=col, fill_opacity=0.35).move_to(p_y), Dot(p_y, radius=0.08, color=col))
            return VGroup(v_ray, h_ray, dot_x, dot_c, dot_y)

        probe = smart_redraw(
            build_probe,
            lambda: (round(probe_on.get_value(), 2), round(probe_u.get_value(), 3), round(z.get_value(), 4), round(dl.get_value(), 5), round(eps.get_value(), 4), round(jump_h.get_value(), 2)),
        )

        # ── Đưa sân khấu chính vào ───────────────────────────────────────
        self.play(FadeIn(title, shift=DOWN * 0.2), FadeIn(self.sub), FadeIn(plot_bg), FadeIn(grid), FadeIn(curves), run_time=0.9)
        self.add(eband, dband, probe)
        self.bring_to_front(curves, probe)

        # ==================================================================
        # 1. Đặt vấn đề & Ý tưởng cốt lõi (không trò chơi)
        # ==================================================================
        self.start_seg("s01_intro")
        c0 = make_pill("Khi x → 2, f(x) = x² → 4: đo độ “gần” bằng hai khoảng ε và δ", BLUE)
        self.swap_card(c0)
        self.play(z.animate.set_value(0.85), run_time=2.5, rate_func=rate_functions.ease_in_out_cubic)
        self.play(z.animate.set_value(1.0), run_time=2.2, rate_func=rate_functions.ease_in_out_cubic)
        self.end_seg(0.65)

        self.start_seg("s02_core_idea")
        self.swap_sub("Khoanh vùng sai số ε (vàng) quanh 4 trên trục tung", color=EPS_C)
        self.play(eps.animate.set_value(1.0), run_time=2.2, rate_func=rate_functions.ease_in_out_cubic)
        c1 = make_pill("Vùng sai số ε = 1,0 quanh 4 (vàng): cần mọi f(x) chui vào đây", EPS_C)
        self.swap_card(c1)
        self.end_seg(0.65)

        # ==================================================================
        # 2. Thử khoảng δ đỏ rộng (lọt ra ngoài) → Thu hẹp δ đỏ (chui gọn vào ε)
        # ==================================================================
        self.start_seg("s03_delta_too_wide")
        self.swap_sub("Khoảng δ đỏ quá rộng → có giá trị f(x) vọt ra ngoài vùng ε!", color=WARN_C)
        self.play(dl.animate.set_value(0.56), run_time=1.8, rate_func=smooth)
        probe_u.set_value(-0.88)
        probe_on.set_value(1.0)
        c2 = make_pill("δ = 0,56 (đỏ) quá rộng → tia chiếu f(x) vọt khỏi vùng ε vàng", WARN_C)
        self.swap_card(c2, rt=0.35)
        self.play(probe_u.animate.set_value(0.90), run_time=4.4, rate_func=rate_functions.ease_in_out_sine)
        self.end_seg(0.65)

        self.start_seg("s04_delta_fits")
        self.swap_sub("Thu hẹp khoảng δ đỏ ≈ 0,23 → mọi f(x) chui gọn vào vùng ε!", color=OK_C)
        probe_on.set_value(0.0)
        self.play(dl.animate.set_value(best_delta(1.0)), run_time=2.0, rate_func=rate_functions.ease_in_out_cubic)
        probe_u.set_value(-0.90)
        probe_on.set_value(1.0)
        c3 = make_pill("Khoảng δ ≈ 0,23 (đỏ): mọi giá trị f(x) đều chui gọn vào vùng ε ✔", OK_C)
        self.swap_card(c3, rt=0.35)
        self.play(probe_u.animate.set_value(0.90), run_time=4.8, rate_func=rate_functions.ease_in_out_sine)
        probe_on.set_value(0.0)
        self.end_seg(0.70)

        # ==================================================================
        # 3. Dù bóp nhỏ ε bao nhiêu nữa: Zoom In mượt ×1 → ×4 → ×16 trên lưới mịn
        # ==================================================================
        self.start_seg("s05_squeeze_1")
        self.swap_sub("Dù bóp nhỏ ε bao nhiêu nữa, luôn có khoảng δ đỏ đủ gần!", color=GOLD)
        c4 = make_pill("Bóp nhỏ ε đi mãi → khoảng δ đỏ luôn co lại kịp để giữ trọn f(x)", GOLD)
        self.swap_card(c4)
        self.play(z.animate.set_value(0.72), run_time=2.4, rate_func=rate_functions.ease_in_out_cubic)
        self.end_seg(0.65)

        self.start_seg("s06_zoom_4x")
        self.swap_sub("Bóp ε = 0,25 + Zoom ×4 trên lưới mịn → δ đỏ ≈ 0,06", color=OK_C)
        self.play(eps.animate.set_value(0.25), run_time=1.2, rate_func=smooth)
        self.play(
            z.animate.set_value(0.25),
            dl.animate.set_value(best_delta(0.25)),
            run_time=2.8,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c5 = make_pill("ε = 0,25 (vàng)  ➜  δ ≈ 0,06 (đỏ): toàn bộ f(x) chui gọn vào ε ✔", OK_C)
        self.swap_card(c5, rt=0.35)
        probe_u.set_value(-0.90)
        probe_on.set_value(1.0)
        self.play(probe_u.animate.set_value(0.90), run_time=4.4, rate_func=rate_functions.ease_in_out_sine)
        probe_on.set_value(0.0)
        self.end_seg(0.65)

        self.start_seg("s07_zoom_16x")
        self.swap_sub("Bóp tiếp ε = 0,06 + Zoom ×16 → δ đỏ ≈ 0,014 vẫn giữ trọn f(x)", color=OK_C)
        self.play(eps.animate.set_value(0.06), run_time=1.2, rate_func=smooth)
        self.play(
            z.animate.set_value(1.0 / 16.0),
            dl.animate.set_value(best_delta(0.06)),
            run_time=3.0,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c6 = make_pill("ε = 0,06 (vàng)  ➜  δ ≈ 0,014 (đỏ): đồ thị gần như thẳng tắp ✔", GOLD)
        self.swap_card(c6, rt=0.35)
        probe_u.set_value(-0.90)
        probe_on.set_value(1.0)
        self.play(probe_u.animate.set_value(0.90), run_time=4.4, rate_func=rate_functions.ease_in_out_sine)
        probe_on.set_value(0.0)
        self.end_seg(0.70)

        self.start_seg("s08_why_order")
        self.swap_sub("Vì sao ε luôn đứng trước δ? (Giữ cứng δ đỏ sẽ thất bại)", color=WARN_C)
        lock_delta.set_value(1.0)
        c7 = make_pill("Nếu giữ cứng δ đỏ rồi bóp nhỏ ε → hai đầu mút lọt ra ngoài!", WARN_C)
        self.swap_card(c7)
        self.play(eps.animate.set_value(0.022), run_time=2.4, rate_func=rate_functions.ease_in_out_cubic)
        probe_u.set_value(0.88)
        probe_on.set_value(1.0)
        self.wait(1.6, frozen_frame=True)
        probe_on.set_value(0.0)
        lock_delta.set_value(0.0)
        self.play(eps.animate.set_value(0.06), dl.animate.set_value(best_delta(0.06)), run_time=1.4)
        self.end_seg(0.70)

        self.start_seg("s09_formula_guarantee")
        self.swap_sub("Không cần zoom mãi: 1 công thức đảm bảo cho mọi ε > 0", color=GOLD)
        proof_box = RoundedRectangle(
            width=8.0, height=1.50, corner_radius=0.18,
            fill_color=CARD_BG, fill_opacity=0.95,
            stroke_color=OK_C, stroke_width=2.0,
        )
        l1 = Text("|x² − 4| = |x − 2| · |x + 2|", font=FONT, font_size=23, color=WHITE)
        l2 = Text("Giữ |x − 2| < 1  ⇒  |x + 2| < 5", font=FONT, font_size=22, color=DEL_C)
        l3 = Text("Chọn  δ = min(1, ε / 5)  ⇒  mọi f(x) chui gọn vào ε ✔", font=FONT, font_size=22, color=OK_C)
        p_txt = VGroup(l1, l2, l3).arrange(DOWN, buff=0.14).move_to(proof_box.get_center())
        self.swap_card(VGroup(proof_box, p_txt))
        self.play(dl.animate.set_value(0.06 / 5.0), run_time=2.2, rate_func=smooth)
        self.end_seg(0.75)

        # ==================================================================
        # 4. Vì sao có điều kiện 0 < |x - a| (bỏ qua đúng điểm x = a)?
        # ==================================================================
        self.start_seg("s10_punctured_hole")
        self.swap_sub("Zoom Out: khoét lỗ tại x = 2 và đẩy riêng f(2) lên 6", color=WARN_C)
        self.play(
            z.animate.set_value(1.0),
            eps.animate.set_value(0.8),
            dl.animate.set_value(best_delta(0.8)),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.play(hole_mode.animate.set_value(1.0), run_time=1.8, rate_func=rate_functions.ease_in_out_cubic)
        c8 = make_pill("Chấm lẻ loi f(2) = 6 nằm tít ngoài vùng ε vàng dù xung quanh đẹp", WARN_C)
        self.swap_card(c8)
        self.play(z.animate.set_value(0.65), run_time=2.0, rate_func=rate_functions.ease_in_out_cubic)
        self.end_seg(0.65)

        self.start_seg("s11_why_gt_zero")
        self.swap_sub("Điều kiện 0 < |x − 2| loại bỏ đúng x = 2, chỉ xét lân cận", color=HOLE_C)
        self.play(puncture.animate.set_value(1.0), run_time=1.6, rate_func=smooth)
        c9 = make_pill("0 < |x − 2| < δ: bỏ qua x = 2, mọi điểm lân cận vẫn chui vào ε ✔", HOLE_C)
        self.swap_card(c9)
        probe_u.set_value(-0.85)
        probe_on.set_value(1.0)
        self.play(probe_u.animate.set_value(0.85), run_time=3.6, rate_func=rate_functions.ease_in_out_sine)
        probe_on.set_value(0.0)
        self.end_seg(0.75)

        # ==================================================================
        # 5. Khi nào KHÔNG làm được? (Hàm bước nhảy + Zoom In ×12)
        # ==================================================================
        self.start_seg("s12_jump_fail")
        self.swap_sub("Zoom Out: hàm bước nhảy tại x = 2 (trái → 4, phải → 5)", color=WARN_C)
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
        c10 = make_pill("Bóp ε = 0,5 quanh 4: nhánh phải nhảy lên 5, thoát hẳn khỏi vùng ε", WARN_C)
        self.swap_card(c10)
        self.end_seg(0.65)

        self.start_seg("s13_jump_zoom")
        self.swap_sub("Zoom ×12: bóp khoảng δ đỏ nhỏ mãi, nhánh phải vẫn nằm ngoài!", color=WARN_C)
        self.play(
            z.animate.set_value(0.25),
            dl.animate.set_value(0.10),
            run_time=2.6,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        self.play(
            z.animate.set_value(1.0 / 12.0),
            dl.animate.set_value(0.028),
            run_time=2.8,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        c11 = make_pill("Không khoảng δ đỏ nào giữ trọn được hàm số ⇒ không có giới hạn", WARN_C)
        self.swap_card(c11)
        self.end_seg(0.75)

        # ==================================================================
        # 6. Đọc trọn vẹn định nghĩa khớp màu 1-1
        # ==================================================================
        self.start_seg("s14_read_formula")
        self.swap_sub("Đọc trọn vẹn định nghĩa ε–δ bằng trực giác vừa thấy", color=GOLD)
        self.play(
            z.animate.set_value(1.0),
            jump_h.animate.set_value(0.0),
            eps.animate.set_value(1.0),
            dl.animate.set_value(best_delta(1.0)),
            puncture.animate.set_value(1.0),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )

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
        self.swap_card(VGroup(f_box, f_rows))

        self.play(Indicate(row1[0], color=EPS_C, scale_factor=1.12), run_time=1.0)
        self.play(Indicate(row1[1], color=DEL_C, scale_factor=1.12), run_time=1.0)
        self.play(Indicate(row2[0], color=HOLE_C, scale_factor=1.14), Indicate(row2[1], color=DEL_C, scale_factor=1.08), run_time=1.2)
        self.play(Indicate(row2[3], color=OK_C, scale_factor=1.12), run_time=1.2)
        self.end_seg(0.75)

        self.start_seg("s15_outro")
        self.swap_sub("Bóp ε nhỏ đến đâu → luôn có δ đỏ giữ mọi f(x) chui vào trong", color=OK_C)
        self.play(
            z.animate.set_value(0.50),
            eps.animate.set_value(0.50),
            dl.animate.set_value(best_delta(0.50)),
            run_time=2.4,
            rate_func=rate_functions.ease_in_out_cubic,
        )
        probe_u.set_value(-0.88)
        probe_on.set_value(1.0)
        self.play(probe_u.animate.set_value(0.88), run_time=3.2, rate_func=rate_functions.ease_in_out_sine)
        probe_on.set_value(0.0)
        self.end_seg(1.0)

        # ── Kiểm tra tuyệt đối 0 ms đè tiếng & lưu cues ──────────────────
        for i in range(len(self._cues) - 1):
            id_a, st_a, dur_a = self._cues[i]
            id_b, st_b, _ = self._cues[i + 1]
            gap = st_b - (st_a + dur_a)
            assert gap >= 0.35, f"AUDIO OVERLAP {id_a}->{id_b}: gap={gap:.2f}s"

        CUES_OUT_PATH.write_text(
            json.dumps({"total_sec": round(float(self.renderer.time), 3), "cues": self._cues}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"RENDER DONE: {self.renderer.time:.2f}s, {len(self._cues)} non-overlapping cues", flush=True)
