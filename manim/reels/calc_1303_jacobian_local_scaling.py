"""Reel calc-1303-jacobian-local-scaling:
Đổi biến và Jacobian: Vì sao luôn phải nhân thêm hệ số co giãn diện tích?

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
from vo_scripts_calc_1303_jacobian_local_scaling import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1303_jac")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math checks
# Linear matrix [[2, 1], [0.5, 1.5]] => det = 2*1.5 - 0.5 = 2.5
assert abs((2.0 * 1.5 - 1.0 * 0.5) - 2.5) < 1e-12
# Polar Jacobian: r cos^2 + r sin^2 = r
assert abs(3.0 * (math.cos(0.7)**2 + math.sin(0.7)**2) - 3.0) < 1e-12
# u=x+y, v=y-x => x=(u-v)/2, y=(u+v)/2 => J = 1/4 - (-1/4) = 1/2 (or -1/2 depending on order)
assert abs(0.5 * 0.5 - (-0.5) * 0.5 - 0.5) < 1e-12


class JacobianLocalScaling(Scene):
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

    def end_seg(self, pad: float = 4.1):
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
        h_title = Text("Đổi biến &\nĐịnh thức Jacobi", font=TITLE_FONT, font_size=54, color=WHITE, line_spacing=1.15)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.85, 0])
        h_sub = Text("Hệ số co giãn diện tích khi bẻ cong lưới tọa độ", font=FONT, font_size=25, color=AMBER)
        h_sub.move_to([0, 2.05, 0])

        q_box = RoundedRectangle(corner_radius=0.24, width=7.2, height=2.2, fill_color=CARD_BG, fill_opacity=0.92, stroke_color=CYAN, stroke_width=2.4).move_to([0, -0.55, 0])
        q1 = Text("dx dy  ≠  dr dθ", font=FONT, font_size=34, color=ROSE).move_to([0, -0.10, 0])
        q2 = Text("dx dy  =  r · dr dθ", font=FONT, font_size=34, color=EMERALD).move_to([0, -0.95, 0])

        self.play(FadeIn(h_title, shift=UP * 0.25), FadeIn(h_sub, shift=UP * 0.15), run_time=1.0)
        self.play(FadeIn(q_box), Write(q1), run_time=1.2)
        self.play(Write(q2), run_time=1.2)
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(h_title, h_sub, q_box, q1, q2)), run_time=0.55)

        CY_ST = 1.45
        stage = RoundedRectangle(
            corner_radius=0.22, width=7.45, height=5.85,
            fill_color="#090e1c", fill_opacity=0.94, stroke_color="#3b4d7a", stroke_width=2.2,
        ).move_to([0, CY_ST, 0])

        # ── ACT 1: UNIT SQUARE -> PARALLELOGRAM ───────────────────────────
        OX, OY = -1.65, 0.20
        sq_pts = [
            np.array([OX, OY, 0]),
            np.array([OX + 1.5, OY, 0]),
            np.array([OX + 1.5, OY + 1.5, 0]),
            np.array([OX, OY + 1.5, 0]),
        ]
        # Matrix A = [[1.8, 0.9], [0.4, 1.4]] => det = 2.16
        def mat_map(p):
            u, v = p[0] - OX, p[1] - OY
            return np.array([OX + 1.55 * u + 0.72 * v, OY + 0.35 * u + 1.25 * v, 0])

        unit_sq = Polygon(*sq_pts, fill_color=CYAN, fill_opacity=0.45, stroke_color=CYAN, stroke_width=3.2)
        para_sh = Polygon(*[mat_map(p) for p in sq_pts], fill_color=EMERALD, fill_opacity=0.45, stroke_color=EMERALD, stroke_width=3.2)
        lbl_sq = Text("S = 1", font=FONT, font_size=28, color=WHITE).move_to(unit_sq.get_center())
        lbl_pa = Text("S = |det A|", font=FONT, font_size=26, color=WHITE).move_to(para_sh.get_center())

        self.start_seg("s02_linear_map")
        hdr = self.make_header("Phép biến đổi tuyến tính", "Ô vuông đơn vị → Hình bình hành")
        card = self.make_card("Hai cạnh biến thành hai véctơ cột", "Diện tích bị kéo giãn đều khắp mặt phẳng", CYAN)
        self.play(FadeIn(hdr), FadeIn(stage), FadeIn(unit_sq), FadeIn(lbl_sq), FadeIn(card), run_time=1.2)
        self.play(Transform(unit_sq, para_sh), Transform(lbl_sq, lbl_pa), run_time=2.6, rate_func=smooth)
        self.end_seg(pad=4.0)

        self.start_seg("s03_det_area")
        card2 = self.make_card("Diện tích mới = |det(A)| · diện tích cũ", "det = 3 ⇒ gấp 3 lần  |  det = 0 ⇒ ép bẹp phẳng", EMERALD)
        self.play(ReplacementTransform(card, card2), Indicate(unit_sq, color=AMBER, scale_factor=1.04), run_time=1.4)
        card = card2
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(unit_sq, lbl_sq)), run_time=0.45)

        # ── ACT 2: NONLINEAR CURVED GRID CELL ─────────────────────────────
        self.start_seg("s04_nonlinear_grid")
        hdr2 = self.make_header("Phép đổi biến cong tổng quát", "Phóng to một ô cong → hình bình hành")
        card3 = self.make_card("Cạnh cong duỗi thẳng cục bộ", "Sinh bởi hai đạo hàm riêng ∂(x,y)/∂u, ∂(x,y)/∂v", AMBER)
        # Draw a small warped curvilinear grid inside stage
        grid_w = VGroup()
        for u in np.linspace(0.8, 2.8, 6):
            pts = [np.array([-2.2 + 1.5 * u + 0.15 * v * v, CY_ST - 1.65 + 0.9 * v + 0.18 * math.sin(u), 0]) for v in np.linspace(0.0, 2.6, 30)]
            grid_w.add(VMobject(stroke_color=CYAN, stroke_width=2.0).set_points_as_corners(pts))
        for v in np.linspace(0.0, 2.6, 6):
            pts = [np.array([-2.2 + 1.5 * u + 0.15 * v * v, CY_ST - 1.65 + 0.9 * v + 0.18 * math.sin(u), 0]) for u in np.linspace(0.8, 2.8, 30)]
            grid_w.add(VMobject(stroke_color=VIOLET, stroke_width=2.0).set_points_as_corners(pts))
        grid_w.move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(card, card3), Create(grid_w), run_time=1.8)
        hdr, card = hdr2, card3
        self.end_seg(pad=4.0)

        self.start_seg("s05_jacobian_def")
        card4 = self.make_card("dA ≈ |J(u, v)| · du dv", "Lấy trị tuyệt đối để diện tích luôn dương", EMERALD)
        j_box = RoundedRectangle(corner_radius=0.18, width=6.6, height=1.55, fill_color="#0f172a", fill_opacity=0.95, stroke_color=EMERALD, stroke_width=2.4).move_to([0, CY_ST, 0])
        j_eq = Text("|J| = |∂x/∂u · ∂y/∂v − ∂x/∂v · ∂y/∂u|", font=FONT, font_size=26, color=EMERALD)
        fitw(j_eq, 6.2)
        j_eq.move_to(j_box.get_center())
        self.play(ReplacementTransform(card, card4), grid_w.animate.set_opacity(0.28), FadeIn(j_box), Write(j_eq), run_time=1.4)
        card = card4
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(grid_w, j_box, j_eq)), run_time=0.45)

        # ── ACT 3: POLAR COORDINATES ──────────────────────────────────────
        self.start_seg("s06_polar_setup")
        hdr3 = self.make_header("Tọa độ cực: x = r cos θ, y = r sin θ", "Tính ma trận Jacobian 2×2")
        card5 = self.make_card("Cột 1: (cos θ, sin θ)", "Cột 2: (−r sin θ, r cos θ)", CYAN)
        p_mat = Text("J = [  cos θ    −r·sin θ  ]\n    [  sin θ     r·cos θ  ]", font=FONT, font_size=28, color=CYAN, line_spacing=1.4).move_to([0, CY_ST + 0.35, 0])
        self.play(ReplacementTransform(hdr, hdr3), ReplacementTransform(card, card5), FadeIn(p_mat), run_time=1.4)
        hdr, card = hdr3, card5
        self.end_seg(pad=4.0)

        self.start_seg("s07_polar_det")
        p_det = Text("det(J) = r·cos²θ + r·sin²θ = r", font=FONT, font_size=30, color=EMERALD).move_to([0, CY_ST - 0.85, 0])
        card6 = self.make_card("dx dy  =  r · dr dθ", "Càng xa gốc, ô lưới cực càng phình rộng theo r!", EMERALD)
        self.play(ReplacementTransform(card, card6), Write(p_det), run_time=1.3)
        card = card6
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(p_mat, p_det)), run_time=0.4)

        # Visual comparison of r=1 cell vs r=3 cell
        self.start_seg("s08_polar_rings")
        CX_P, CY_P = -2.2, 0.25
        c_dot = Dot([CX_P, CY_P, 0], radius=0.08, color=WHITE)
        th1, th2 = 0.22, 0.72
        sec1 = AnnularSector(inner_radius=1.0, outer_radius=1.6, angle=th2 - th1, start_angle=th1, arc_center=[CX_P, CY_P, 0], fill_color=CYAN, fill_opacity=0.62, stroke_color=WHITE, stroke_width=2.0)
        sec3 = AnnularSector(inner_radius=3.0, outer_radius=3.6, angle=th2 - th1, start_angle=th1, arc_center=[CX_P, CY_P, 0], fill_color=AMBER, fill_opacity=0.62, stroke_color=WHITE, stroke_width=2.0)
        l_r1 = Text("r = 1", font=FONT, font_size=23, color=CYAN).move_to(sec1.get_center() + DOWN * 0.45)
        l_r3 = Text("r = 3 (to gấp 3×!)", font=FONT, font_size=23, color=AMBER).move_to(sec3.get_center() + UP * 0.68)
        ray_a = Line([CX_P, CY_P, 0], [CX_P + 4.1 * math.cos(th1), CY_P + 4.1 * math.sin(th1), 0], stroke_color="#64748b", stroke_width=1.8)
        ray_b = Line([CX_P, CY_P, 0], [CX_P + 4.1 * math.cos(th2), CY_P + 4.1 * math.sin(th2), 0], stroke_color="#64748b", stroke_width=1.8)
        card7 = self.make_card("Cùng (Δr, Δθ): ô ở r = 3 lớn gấp 3× ô ở r = 1", "Nhân thêm r để bù đúng độ phình diện tích!", AMBER)
        self.play(ReplacementTransform(card, card7), FadeIn(c_dot), Create(ray_a), Create(ray_b), FadeIn(sec1), FadeIn(sec3), FadeIn(l_r1), FadeIn(l_r3), run_time=1.6)
        card = card7
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(c_dot, ray_a, ray_b, sec1, sec3, l_r1, l_r3)), run_time=0.45)

        # ── ACT 4: LINEAR EXAMPLE u=x+y, v=y-x ────────────────────────────
        self.start_seg("s09_linear_example")
        hdr4 = self.make_header("Ví dụ: u = x + y,  v = y − x", "Giải ngược và tính định thức Jacobi")
        card8 = self.make_card("|J| = |−1/2| = 1/2", "Diện tích miền mới co lại còn đúng một nửa", VIOLET)
        lin_txt = Text("x = (u − v) / 2\ny = (u + v) / 2\n\nJ = −1/2   ⇒   |J| = 1/2", font=FONT, font_size=30, color=VIOLET, line_spacing=1.35).move_to([0, CY_ST, 0])
        self.play(ReplacementTransform(hdr, hdr4), ReplacementTransform(card, card8), FadeIn(lin_txt), run_time=1.4)
        hdr, card = hdr4, card8
        self.end_seg(pad=4.0)

        self.start_seg("s10_change_formula")
        form_txt = Text("∬_D f(x, y) dx dy\n\n=  ∬_G f(x(u,v), y(u,v)) · |J(u,v)| du dv", font=FONT, font_size=26, color=EMERALD, line_spacing=1.35)
        fitw(form_txt, 6.8)
        form_txt.move_to([0, CY_ST, 0])
        card9 = self.make_card("Đừng bao giờ quên nhân |J(u, v)|!", "Bảo toàn chính xác diện tích khi đổi tọa độ", EMERALD)
        self.play(ReplacementTransform(lin_txt, form_txt), ReplacementTransform(card, card9), run_time=1.3)
        card = card9
        self.end_seg(pad=4.0)

        self.play(FadeOut(VGroup(stage, form_txt, card)), run_time=0.5)

        # ── SUMMARY ───────────────────────────────────────────────────────
        self.start_seg("s11_summary")
        sum_hdr = self.make_header("Tổng kết Đổi biến & Jacobian", "Hệ số phóng đại diện tích cục bộ")
        self.play(ReplacementTransform(hdr, sum_hdr), run_time=0.5)
        sbox = RoundedRectangle(corner_radius=0.24, width=7.5, height=3.0, fill_color=CARD_BG, fill_opacity=0.94, stroke_color=EMERALD, stroke_width=2.6).move_to([0, 1.35, 0])
        st1 = Text("dA  =  |J(u, v)| · du dv", font=FONT, font_size=34, color=EMERALD).move_to([0, 1.95, 0])
        st2 = Text("Tọa độ cực: dx dy = r · dr dθ", font=FONT, font_size=27, color=CYAN).move_to([0, 0.85, 0])
        self.play(FadeIn(sbox), Write(st1), FadeIn(st2), run_time=1.5)
        self.end_seg(pad=4.2)

        cur_t = float(self.renderer.time)
        if cur_t < 184.0:
            self.wait(184.0 - cur_t)

        self._save_cues()
