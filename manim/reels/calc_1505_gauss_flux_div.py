"""Reel calc-1505-gauss-flux-div:
Định lý Gauss (Divergence): Tổng nguồn bên trong bằng lượng thoát ra ngoài vỏ kín.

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
from vo_scripts_calc_1505_gauss_flux_div import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1505_gau")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check: F = (x, y, z) => div F = 3; sphere radius R => flux = 3 * (4/3 pi R^3) = 4 pi R^3
for R in (1.0, 2.0, 3.0):
    assert abs(3.0 * (4.0 / 3.0 * math.pi * R**3) - 4.0 * math.pi * R**3) < 1e-12


class GaussFluxDiv(Scene):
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

    def end_seg(self, pad: float = 4.7):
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

    def make_source_arrows(self, cx: float, cy: float, r0=0.45, r1=1.45, n=12, col=CYAN) -> VGroup:
        g = VGroup()
        for k in range(n):
            th = 2 * math.pi * k / n
            p0 = np.array([cx + r0 * math.cos(th), cy + r0 * math.sin(th), 0])
            p1 = np.array([cx + r1 * math.cos(th), cy + r1 * math.sin(th), 0])
            g.add(Arrow(p0, p1, buff=0, stroke_color=col, stroke_width=3.2, tip_length=0.18))
        return g

    def construct(self):
        self._load_timeline()
        add_bg(self)

        wm = Text("Giải tích", font=FONT, font_size=18, color=DIM).set_opacity(0.50)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        # ── ACT 0: HOOK ───────────────────────────────────────────────────
        self.start_seg("s01_hook")
        h_title = Text("Định lý Gauss\n(Divergence)", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Tổng nguồn bên trong = Lượng thoát qua vỏ kín", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        p_shell = Circle(radius=1.55, stroke_color=EMERALD, stroke_width=4.0, fill_color=CYAN, fill_opacity=0.12).move_to([0, -0.55, 0])
        p_src = Dot([0, -0.55, 0], radius=0.16, color=AMBER)
        p_arrs = self.make_source_arrows(0, -0.55, r0=0.28, r1=1.95, n=12, col=CYAN)

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(p_shell), FadeIn(p_src), Create(p_arrs), run_time=1.6)
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(h_title, h_sub, p_shell, p_src, p_arrs)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: SINGLE CUBE / CELL ─────────────────────────────────────
        self.start_seg("s02_one_cube")
        hdr = self.make_header("Một khối nhỏ trong không gian", "Thông lượng ròng qua 3 cặp mặt đối diện")
        card = self.make_card("Trước/sau (x), trái/phải (y), trên/dưới (z)", "Cộng lượng chảy ra ròng của từng cặp mặt", CYAN)

        sq_c = Square(side_length=2.7, fill_color="#111d35", fill_opacity=0.9, stroke_color=CYAN, stroke_width=3.0).move_to([0, CY_ST, 0])
        out_arrs = VGroup(
            Arrow([1.35, CY_ST, 0], [2.25, CY_ST, 0], buff=0, stroke_color=EMERALD, stroke_width=4.6),
            Arrow([-1.35, CY_ST, 0], [-2.25, CY_ST, 0], buff=0, stroke_color=EMERALD, stroke_width=4.6),
            Arrow([0, CY_ST + 1.35, 0], [0, CY_ST + 2.25, 0], buff=0, stroke_color=AMBER, stroke_width=4.6),
            Arrow([0, CY_ST - 1.35, 0], [0, CY_ST - 2.25, 0], buff=0, stroke_color=AMBER, stroke_width=4.6),
        )
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(sq_c), Create(out_arrs), FadeIn(card), run_time=1.3)
        self.end_seg(pad=4.4)

        self.start_seg("s03_div_def")
        div_lbl = Text("div F = ∂P/∂x + ∂Q/∂y + ∂R/∂z", font=FONT, font_size=26, color=AMBER)
        fitw(div_lbl, 6.2)
        div_lbl.move_to([0, CY_ST, 0])
        card2 = self.make_card("div F > 0: nguồn phun  |  div F < 0: giếng hút", "Mật độ nguồn ròng tại đúng một điểm", AMBER)
        self.play(ReplacementTransform(card, card2), FadeIn(div_lbl), run_time=1.2)
        card = card2
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(sq_c, out_arrs, div_lbl)), run_time=0.45)

        # ── ACT 2: TWO ADJACENT CUBES CANCELING ───────────────────────────
        self.start_seg("s04_two_cubes")
        hdr2 = self.make_header("Hai khối kề nhau", "Nhìn kỹ mặt chung ở giữa")
        card3 = self.make_card("Ra khỏi khối trái = Vào khối phải", "Hai véc-tơ pháp tuyến chỉ ngược chiều nhau!", ROSE)
        cL = Square(side_length=2.3, fill_color="#111d35", fill_opacity=0.88, stroke_color="#475569", stroke_width=2.2).move_to([-1.2, CY_ST, 0])
        cR = Square(side_length=2.3, fill_color="#111d35", fill_opacity=0.88, stroke_color="#475569", stroke_width=2.2).move_to([1.2, CY_ST, 0])
        nL = Arrow([-0.05, CY_ST + 0.35, 0], [0.65, CY_ST + 0.35, 0], buff=0, stroke_color=ROSE, stroke_width=5.0)
        nR = Arrow([0.05, CY_ST - 0.35, 0], [-0.65, CY_ST - 0.35, 0], buff=0, stroke_color=ROSE, stroke_width=5.0)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card3), FadeIn(cL), FadeIn(cR), Create(nL), Create(nR), run_time=1.4)
        hdr, card = hdr2, card3
        self.end_seg(pad=4.4)

        self.start_seg("s05_cancel_faces")
        outer_2 = Rectangle(width=4.7, height=2.3, stroke_color=EMERALD, stroke_width=5.0).move_to([0, CY_ST, 0])
        card4 = self.make_card("Mọi mặt nội bộ tự hủy về 0!", "Chỉ còn thông lượng qua lớp vỏ kín ∂V bên ngoài", EMERALD)
        self.play(ReplacementTransform(card, card4), FadeOut(nL), FadeOut(nR), Create(outer_2), run_time=1.4)
        card = card4
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(cL, cR, outer_2)), run_time=0.45)

        # ── ACT 3: GAUSS FORMULA ──────────────────────────────────────────
        self.start_seg("s06_gauss_formula")
        hdr3 = self.make_header("Công thức Định lý Gauss", "Pháp tuyến n luôn hướng ra ngoài vỏ kín")
        card5 = self.make_card("Vỏ kín ∂V (2D)  =  Thể tích V (3D)", "Tích phân mặt kín ↔ Tích phân bội ba", EMERALD)
        fbox = RoundedRectangle(corner_radius=0.22, width=6.9, height=2.5, fill_color="#111e33", fill_opacity=0.95, stroke_color=EMERALD, stroke_width=2.8).move_to([0, CY_ST, 0])
        feq = Text("∬_∂V F · n dS  =  ∭_V div(F) dV", font=FONT, font_size=30, color=WHITE)
        fitw(feq, 6.4)
        feq.move_to(fbox.get_center())
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card5), FadeIn(fbox), Write(feq), run_time=1.5)
        hdr, card = hdr3, card5
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(fbox, feq)), run_time=0.45)

        # ── ACT 4: EXAMPLE F = (x, y, z) ──────────────────────────────────
        self.start_seg("s07_example_linear")
        hdr4 = self.make_header("Ví dụ: F = (x, y, z) trên mặt cầu", "Tính thông lượng không cần tham số hóa mặt cầu!")
        card6 = self.make_card("div F = 1 + 1 + 1 = 3", "Mật độ nguồn hoàn toàn đều khắp không gian", CYAN)
        ex1 = Text("F = (x, y, z)\n\ndiv F = ∂x/∂x + ∂y/∂y + ∂z/∂z\n\n= 1 + 1 + 1 = 3", font=FONT, font_size=28, color=CYAN, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card6), FadeIn(ex1), run_time=1.4)
        hdr, card = hdr4, card6
        self.end_seg(pad=4.4)

        self.start_seg("s08_sphere_result")
        ex2 = Text("∬_cầu F · dS  =  ∭_V 3 dV\n\n= 3 · (4/3 πR³)\n\n= 4πR³", font=FONT, font_size=31, color=EMERALD, line_spacing=1.35).move_to([0, CY_ST, 0])
        card7 = self.make_card("Xong trong đúng 1 dòng!", "Thông lượng qua mặt cầu bán kính R = 4πR³", EMERALD)
        self.play(ReplacementTransform(ex1, ex2), ReplacementTransform(card, card7), run_time=1.3)
        card = card7
        self.end_seg(pad=4.4)

        self.start_seg("s09_incompressible")
        ex3 = Text("Chất lỏng không nén được:\n\ndiv F = 0\n\n⇒  ∬_∂V F · dS = 0  (vào = ra)", font=FONT, font_size=29, color=VIOLET, line_spacing=1.35).move_to([0, CY_ST, 0])
        card8 = self.make_card("Không có nguồn/giếng bên trong", "Tổng lượng chảy vào luôn bằng tổng lượng chảy ra", VIOLET)
        self.play(ReplacementTransform(ex2, ex3), ReplacementTransform(card, card8), run_time=1.3)
        card = card8
        self.end_seg(pad=4.4)

        self.play(FadeOut(VGroup(stage, ex3, card)), run_time=0.5)

        # ── ACT 5: UNIFIED BIG PICTURE ────────────────────────────────────
        self.start_seg("s10_big_picture")
        hdr5 = self.make_header("Bức tranh thống nhất của Giải tích", "Một ý tưởng duy nhất ở mọi số chiều")
        self.play(ReplacementTransform(hdr, hdr5), run_time=0.5)
        u_rows = VGroup(
            RoundedRectangle(corner_radius=0.16, width=7.2, height=1.15, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=CYAN, stroke_width=2.2).move_to([0, 3.0, 0]),
            RoundedRectangle(corner_radius=0.16, width=7.2, height=1.15, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=AMBER, stroke_width=2.2).move_to([0, 1.45, 0]),
            RoundedRectangle(corner_radius=0.16, width=7.2, height=1.15, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.2).move_to([0, -0.10, 0]),
        )
        ut1 = Text("1D → 0D:  Định lý cơ bản  (∫ f' = f(b) − f(a))", font=FONT, font_size=23, color=CYAN).move_to(u_rows[0].get_center())
        ut2 = Text("2D → 1D:  Green & Stokes  (∬ curl = ∮ F·dr)", font=FONT, font_size=23, color=AMBER).move_to(u_rows[1].get_center())
        ut3 = Text("3D → 2D:  Gauss  (∭ div F = ∬ F·n dS)", font=FONT, font_size=23, color=EMERALD).move_to(u_rows[2].get_center())
        self.play(LaggedStart(FadeIn(VGroup(u_rows[0], ut1)), FadeIn(VGroup(u_rows[1], ut2)), FadeIn(VGroup(u_rows[2], ut3)), lag_ratio=0.35), run_time=2.0)
        self.end_seg(pad=4.4)

        self.start_seg("s11_summary")
        f_box = RoundedRectangle(corner_radius=0.20, width=7.4, height=1.45, fill_color="#112233", fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.4).move_to([0, -2.55, 0])
        f_txt = Text("Tổng nguồn bên trong  =  Lượng thoát qua vỏ kín", font=FONT, font_size=25, color=EMERALD)
        fitw(f_txt, 6.9)
        f_txt.move_to(f_box.get_center())
        self.play(FadeIn(f_box), Write(f_txt), run_time=1.1)
        self.end_seg(pad=4.8)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
