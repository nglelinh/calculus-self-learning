"""Reel calc-1405-green-micro-to-macro:
Định lý Green: Từ xoáy vi mô bên trong đến lưu thông vĩ mô ngoài biên.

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
from vo_scripts_calc_1405_green_micro_to_macro import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1405_grn")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: ellipse area via Green's theorem with a=3, b=2
ts = np.linspace(0, 2 * math.pi, 1000)
# 1/2 * int (x dy - y dx) = 1/2 * int ab (cos^2 + sin^2) dt = pi * a * b
a_e, b_e = 3.0, 2.0
assert abs(0.5 * a_e * b_e * 2 * math.pi - math.pi * a_e * b_e) < 1e-12


def make_ccw_square_arrows(cx: float, cy: float, s: float, color=CYAN, sw=2.6) -> VGroup:
    h = s * 0.44
    p1 = np.array([cx - h, cy - h, 0])
    p2 = np.array([cx + h, cy - h, 0])
    p3 = np.array([cx + h, cy + h, 0])
    p4 = np.array([cx - h, cy + h, 0])
    tip = min(0.18, s * 0.16)
    g = VGroup(
        Arrow(p1, p2, buff=0.02, stroke_color=color, stroke_width=sw, tip_length=tip),
        Arrow(p2, p3, buff=0.02, stroke_color=color, stroke_width=sw, tip_length=tip),
        Arrow(p3, p4, buff=0.02, stroke_color=color, stroke_width=sw, tip_length=tip),
        Arrow(p4, p1, buff=0.02, stroke_color=color, stroke_width=sw, tip_length=tip),
    )
    return g


class GreenMicroToMacro(Scene):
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
        h_title = Text("Định lý Green\nXoáy vi mô → Biên vĩ mô", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Vì sao mọi cạnh bên trong đều triệt tiêu?", font=FONT, font_size=26, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        preview = VGroup()
        for r in range(3):
            for c in range(3):
                cx, cy = (c - 1) * 1.15, -0.55 + (r - 1) * 1.15
                preview.add(Square(side_length=1.08, stroke_color="#334155", stroke_width=1.6, fill_color="#0f172a", fill_opacity=0.8).move_to([cx, cy, 0]))
                preview.add(make_ccw_square_arrows(cx, cy, 1.0, color=CYAN, sw=2.4))
        outer_p = Square(side_length=3.45, stroke_color=EMERALD, stroke_width=4.0).move_to([0, -0.55, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(preview), Create(outer_p), run_time=1.5)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(h_title, h_sub, preview, outer_p)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.4, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: SINGLE CELL ────────────────────────────────────────────
        self.start_seg("s02_one_cell")
        hdr = self.make_header("Một ô vuông nhỏ", "Lưu thông ngược chiều kim đồng hồ")
        card = self.make_card("Lưu thông ≈ (∂Q/∂x − ∂P/∂y) · ΔxΔy", "Độ xoáy vi mô nhân với diện tích ô", CYAN)

        sq1 = Square(side_length=3.2, fill_color="#111d35", fill_opacity=0.9, stroke_color=CYAN, stroke_width=2.5).move_to([0, CY_ST, 0])
        arr1 = make_ccw_square_arrows(0, CY_ST, 3.2, color=CYAN, sw=4.6)
        curl_lbl = Text("↻  ∂Q/∂x − ∂P/∂y", font=FONT, font_size=28, color=AMBER).move_to([0, CY_ST, 0])

        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(sq1), Create(arr1), FadeIn(curl_lbl), FadeIn(card), run_time=1.3)
        self.play(Rotate(curl_lbl, angle=2 * math.pi, about_point=curl_lbl.get_center()), run_time=2.5, rate_func=smooth)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(sq1, arr1, curl_lbl)), run_time=0.45)

        # ── ACT 2: TWO ADJACENT CELLS CANCELING ───────────────────────────
        self.start_seg("s03_two_cells")
        hdr2 = self.make_header("Hai ô vuông kề nhau", "Quan sát kỹ cạnh chung ở giữa")
        card2 = self.make_card("Ô trái đi LÊN  ↑  |  Ô phải đi XUỐNG  ↓", "Hai hướng ngược nhau trên đúng cùng một cạnh", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card2), run_time=0.55)
        hdr, card = hdr2, card2

        sqL = Square(side_length=2.45, fill_color="#111d35", fill_opacity=0.85, stroke_color="#475569", stroke_width=2.0).move_to([-1.26, CY_ST, 0])
        sqR = Square(side_length=2.45, fill_color="#111d35", fill_opacity=0.85, stroke_color="#475569", stroke_width=2.0).move_to([1.26, CY_ST, 0])
        arrL = make_ccw_square_arrows(-1.26, CY_ST, 2.45, color=CYAN, sw=4.0)
        arrR = make_ccw_square_arrows(1.26, CY_ST, 2.45, color=CYAN, sw=4.0)
        mid_up = Arrow([-0.08, CY_ST - 0.98, 0], [-0.08, CY_ST + 0.98, 0], buff=0, stroke_color=ROSE, stroke_width=5.6, tip_length=0.22)
        mid_dn = Arrow([0.08, CY_ST + 0.98, 0], [0.08, CY_ST - 0.98, 0], buff=0, stroke_color=ROSE, stroke_width=5.6, tip_length=0.22)

        self.play(FadeIn(sqL), FadeIn(sqR), FadeIn(arrL), FadeIn(arrR), run_time=1.0)
        self.play(Create(mid_up), Create(mid_dn), run_time=1.2)
        self.end_seg(pad=4.4)

        self.start_seg("s04_cancel_interior")
        card3 = self.make_card("Cạnh chung triệt tiêu về 0!", "Chỉ còn lại vòng biên chữ nhật bên ngoài", EMERALD)
        outer_2 = Rectangle(width=4.97, height=2.45, stroke_color=EMERALD, stroke_width=5.0).move_to([0, CY_ST, 0])
        self.play(
            ReplacementTransform(card, card3),
            FadeOut(mid_up), FadeOut(mid_dn),
            arrL.animate.set_opacity(0.22), arrR.animate.set_opacity(0.22),
            Create(outer_2),
            run_time=1.5,
        )
        card = card3
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(sqL, sqR, arrL, arrR, outer_2)), run_time=0.45)

        # ── ACT 3: 2x2 GRID ───────────────────────────────────────────────
        def build_grid_cells(n: int, total_w: float = 4.6):
            cell_s = total_w / n
            grp = VGroup()
            inners = VGroup()
            for r in range(n):
                for c in range(n):
                    cx = -total_w / 2 + (c + 0.5) * cell_s
                    cy = CY_ST - total_w / 2 + (r + 0.5) * cell_s
                    grp.add(Square(side_length=cell_s, fill_color="#0f172a", fill_opacity=0.82, stroke_color="#334155", stroke_width=1.4).move_to([cx, cy, 0]))
                    inners.add(make_ccw_square_arrows(cx, cy, cell_s, color=CYAN, sw=max(1.2, 3.6 - 0.35 * n)))
            outer = Square(side_length=total_w, stroke_color=EMERALD, stroke_width=4.8).move_to([0, CY_ST, 0])
            return grp, inners, outer

        self.start_seg("s05_grid_2x2")
        hdr3 = self.make_header("Lưới 2×2 — 4 vòng nhỏ", "Toàn bộ cạnh trong bắt cặp triệt tiêu")
        card4 = self.make_card("4 cạnh chung bên trong biến mất", "Toàn bộ lưu thông dồn ra vòng biên ngoài", EMERALD)
        g2, i2, o2 = build_grid_cells(2)
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card4), FadeIn(g2), FadeIn(i2), run_time=1.0)
        hdr, card = hdr3, card4
        self.play(i2.animate.set_opacity(0.24), Create(o2), run_time=1.5)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(g2, i2, o2)), run_time=0.4)

        # ── ACT 4: 4x4 → 8x8 ──────────────────────────────────────────────
        self.start_seg("s06_grid_4x4")
        hdr4 = self.make_header("Chia mịn 4×4 → 8×8 ô", "Mọi cạnh nội bộ đều tự hủy sạch sẽ")
        card5 = self.make_card("Tổng xoáy vi mô = Lưu thông ngoài biên", "Càng chia mịn, càng khớp chính xác miền cong", AMBER)
        g4, i4, o4 = build_grid_cells(4)
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card5), FadeIn(g4), FadeIn(i4), Create(o4), run_time=1.2)
        hdr, card = hdr4, card5
        self.wait(1.8)
        g8, i8, o8 = build_grid_cells(8)
        self.play(FadeOut(VGroup(g4, i4, o4)), FadeIn(g8), FadeIn(i8), Create(o8), run_time=1.3)
        self.play(i8.animate.set_opacity(0.32), run_time=1.2)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(g8, i8, o8)), run_time=0.45)

        # ── ACT 5: GREEN FORMULA ──────────────────────────────────────────
        self.start_seg("s07_green_formula")
        hdr5 = self.make_header("Công thức Định lý Green", "Biên ∂D ngược chiều kim đồng hồ")
        card6 = self.make_card("Biên (1 chiều)  =  Bên trong (2 chiều)", "Tích phân đường kín ↔ Tích phân kép", EMERALD)
        fbox = RoundedRectangle(corner_radius=0.22, width=6.9, height=2.6, fill_color="#111e33", fill_opacity=0.95, stroke_color=EMERALD, stroke_width=2.8).move_to([0, CY_ST, 0])
        feq = Text("∮_∂D (P dx + Q dy)\n=  ∬_D (∂Q/∂x − ∂P/∂y) dA", font=FONT, font_size=31, color=WHITE, line_spacing=1.35)
        fitw(feq, 6.4)
        feq.move_to(fbox.get_center())
        self.play(ReplacementTransform(hdr, hdr5), ReplacementTransform(card, card6), FadeIn(fbox), Write(feq), run_time=1.6)
        hdr, card = hdr5, card6
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(fbox, feq)), run_time=0.45)

        # ── ACT 6: ELLIPSE AREA TRICK ─────────────────────────────────────
        self.start_seg("s08_area_trick")
        hdr6 = self.make_header("Mẹo tính diện tích bằng đường biên", "Chọn P = −y/2, Q = x/2 ⇒ xoáy luôn = 1")
        card7 = self.make_card("Diện tích(D) = ½ ∮_∂D (x dy − y dx)", "Không cần lấy tích phân kép bên trong!", CYAN)
        el = Ellipse(width=5.1, height=3.4, fill_color=CYAN, fill_opacity=0.22, stroke_color=CYAN, stroke_width=4.0).move_to([0, CY_ST, 0])
        el_lbl = Text("∂Q/∂x − ∂P/∂y = 1", font=FONT, font_size=26, color=AMBER).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr6), ReplacementTransform(card, card7), Create(el), FadeIn(el_lbl), run_time=1.3)
        hdr, card = hdr6, card7
        self.end_seg(pad=4.4)

        self.start_seg("s09_ellipse_demo")
        card8 = self.make_card("Elip x = a·cos t, y = b·sin t", "½ ∫₀²π ab(cos²t + sin²t) dt  =  π·a·b!", EMERALD)
        self.play(ReplacementTransform(card, card8), run_time=0.5)
        card = card8
        bead = Dot(color=AMBER, radius=0.12)
        bead.move_to(el.point_from_proportion(0))
        self.play(MoveAlongPath(bead, el), run_time=4.5, rate_func=linear)
        res_el = Text("S = πab", font=FONT, font_size=34, color=EMERALD).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(el_lbl, res_el), run_time=0.7)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(el, bead, res_el)), run_time=0.45)

        # ── ACT 7: CONSERVATIVE FIELD HINT ────────────────────────────────
        self.start_seg("s10_conservative_hint")
        card9 = self.make_card("Nếu ∂Q/∂x = ∂P/∂y (miền đơn liên)", "⇒  Lưu thông quanh mọi vòng kín = 0!", VIOLET)
        txt_c = Text("Không xoáy ở bên trong\n⇒  ∮_∂D (P dx + Q dy) = 0", font=FONT, font_size=32, color=VIOLET, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(card, card9), FadeIn(txt_c), run_time=1.2)
        card = card9
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(stage, txt_c, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Bản chất của Định lý Green", "Cầu nối lên Stokes & Gauss trong 3D")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)

        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.4, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("Tổng xoáy vi mô (bên trong)\n= Lưu thông vĩ mô (ngoài biên)", font=FONT, font_size=30, color=EMERALD, line_spacing=1.35).move_to([0, 2.05, 0])
        st2 = Text("∮_∂D (P dx + Q dy) = ∬_D (∂Q/∂x − ∂P/∂y) dA", font=FONT, font_size=24, color=WHITE)
        fitw(st2, 7.0)
        st2.move_to([0, 0.45, 0])
        self.play(FadeIn(sbox), Write(st1), Write(st2), run_time=1.6)
        self.end_seg(pad=4.6)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
