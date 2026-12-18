"""Reel calc-1306-multiple-integral-prob-phys:
Bảng quy đổi vàng giữa Cơ học (M, trọng tâm, mô men quán tính I) và Xác suất (p(x,y), kỳ vọng E, phương sai Var).

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1306_multiple_integral_prob_phys import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1306_mpp")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class MultipleIntegralProbPhys(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        total_speech = sum(float(self._durs.get(sid, 10.0)) for sid, _, _ in SEGMENTS)
        self._auto_pad = max(6.5, (182.5 - total_speech) / max(1, len(SEGMENTS)))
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

    def end_seg(self, pad: float | None = None):
        p = self._auto_pad if pad is None else pad
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + p) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=40, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.25, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.next_to(t, DOWN, buff=0.22)
        return VGroup(t, s)

    def make_card(self, w: float = 7.7, h: float = 5.4, y: float = 1.4, stroke: str = "#334155"):
        return RoundedRectangle(
            corner_radius=0.24, width=w, height=h,
            fill_color=CARD_BG, fill_opacity=0.82,
            stroke_color=stroke, stroke_width=2.2,
        ).move_to([0, y, 0])

    def make_pill(self, main_str: str, sub_str: str, stroke: str = CYAN, y: float = -3.45):
        box = RoundedRectangle(
            corner_radius=0.20, width=7.7, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=stroke, stroke_width=2.4,
        ).move_to([0, y, 0])
        m = Text(main_str, font=FONT, font_size=27, color=stroke)
        fitw(m, 7.1)
        s = Text(sub_str, font=FONT, font_size=21, color=WHITE)
        fitw(s, 7.1)
        grp = VGroup(m, s).arrange(DOWN, buff=0.14).move_to(box)
        return VGroup(box, grp)

    def construct(self):
        self._load_timeline()
        add_bg(self)
        wm = Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42)
        self.add(wm)

        # s01_hook
        self.start_seg("s01_hook")
        hero = Text("Ứng dụng tích phân bội:\nCơ học ↔ Xác suất", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Một bộ công thức — hai thế giới song song!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Khối lượng, trọng tâm & mô men quán tính", 24, WHITE),
            ("• Mật độ đồng thời, kỳ vọng & phương sai", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_density_mass
        self.start_seg("s02_density_mass")
        hdr = self.make_header("Mật độ & Khối lượng", "Cộng dồn từng mảnh vi phân không đồng chất")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Bản phẳng 2D có mật độ ρ(x, y):", 25, CYAN),
            ("  M  =  ∬_D ρ(x, y) dA", 29, EMERALD),
            ("• Vật thể 3D có mật độ khối ρ(x, y, z):", 25, AMBER),
            ("  M  =  ∭_E ρ(x, y, z) dV", 29, EMERALD),
            ("• Nếu đồng chất (ρ = const) ⇒ M = ρ · (diện tích / thể tích)", 22, GREY_A),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Vi phân khối lượng dm!", "dm = ρ dA (2D) hoặc dm = ρ dV (3D).", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_center_of_mass
        self.start_seg("s03_center_of_mass")
        hdr2 = self.make_header("Tọa độ trọng tâm (x̄, ȳ)", "Trung bình có trọng số theo mật độ ρ")
        body2 = left_block([
            ("Mô men tĩnh quanh các trục:", 25, WHITE),
            ("• M_y = ∬_D x · ρ(x, y) dA   ⇒   x̄ = M_y / M", 24, CYAN),
            ("• M_x = ∬_D y · ρ(x, y) dA   ⇒   ȳ = M_x / M", 24, AMBER),
            ("Chú ý không nhầm chỉ số!", 25, ROSE),
            ("• Khoảng cách tới trục Oy là x (nên M_y chứa x!)", 23, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Tận dụng đối xứng ngay!", "Miền & mật độ đối xứng qua Oy ⇒ x̄ = 0, khỏi tính tích phân!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_moment_inertia
        self.start_seg("s04_moment_inertia")
        hdr2 = self.make_header("Mô men quán tính I", "Đo mức độ 'lười' quay quanh một trục")
        body2 = left_block([
            ("Quy tắc vàng:  I = ∬ (khoảng cách đến trục)² · ρ dA", 23, AMBER),
            ("• Quanh trục Ox:  I_x = ∬_D y² · ρ(x, y) dA", 25, CYAN),
            ("• Quanh trục Oy:  I_y = ∬_D x² · ρ(x, y) dA", 25, CYAN),
            ("• Quanh trục Oz (qua gốc O):", 25, EMERALD),
            ("  I_z = ∬_D (x² + y²) · ρ(x, y) dA = I_x + I_y", 25, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Trục nào có r² lớn hơn thì khó quay hơn!", "Nhớ định lý trục vuông góc 2D: I_z = I_x + I_y.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_disc_example
        self.start_seg("s05_disc_example")
        hdr2 = self.make_header("Ví dụ: Đĩa tròn đồng chất", "Tọa độ cực biến tích phân thành 1 dòng")
        body2 = left_block([
            ("Đĩa bán kính R, mật độ ρ = const,  M = ρπR²:", 24, WHITE),
            ("I_z = ∫₀^{2π} dθ · ∫₀^R r² · ρ · r dr", 26, CYAN),
            ("    = 2πρ · [ r⁴ / 4 ]₀^R  =  ½ πρR⁴", 26, AMBER),
            ("Thay  M = ρπR²:", 25, WHITE),
            ("I_z  =  ½ M R²   ✓", 32, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("So với vành tròn rỗng bán kính R:", "Vành tròn có I_z = MR² (nặng gấp đôi độ khó quay vì khối lượng ở mép!).", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_joint_pdf
        self.start_seg("s06_joint_pdf")
        hdr2 = self.make_header("Sang Xác suất: Hàm mật độ đồng thời", "p(x, y) chính là mật độ khối lượng với M = 1!")
        body2 = left_block([
            ("Hai tiên đề của mật độ đồng thời p(x, y):", 25, WHITE),
            ("1. Không âm:   p(x, y) ≥ 0   mọi (x, y) ∈ ℝ²", 25, CYAN),
            ("2. Điều kiện chuẩn hóa (tổng khối lượng = 1):", 24, AMBER),
            ("   ∬_{ℝ²} p(x, y) dx dy  =  1", 29, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cùng một toán học!", "Mọi bài tìm hằng số c của p(x, y) chỉ là giải phương trình ∬ p = 1.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_prob_region
        self.start_seg("s07_prob_region")
        hdr2 = self.make_header("Tính xác suất trên miền D", "Chính là 'khối lượng' nằm bên trong D")
        body2 = left_block([
            ("Xác suất cặp ngẫu nhiên (X, Y) rơi vào vùng D:", 24, WHITE),
            ("P((X, Y) ∈ D)  =  ∬_D p(x, y) dx dy", 27, CYAN),
            ("• Hình học: thể tích dưới mặt z = p(x, y) trên sàn D", 23, AMBER),
            ("• Xác suất tại 1 điểm lẻ hay 1 đường cong bằng 0!", 23, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Mẹo vẽ miền D trước khi đặt cận!", "Giao miền D với miền khác 0 của p(x, y) để tránh lấy cận thừa.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_expectation_marginal
        self.start_seg("s08_expectation_marginal")
        hdr2 = self.make_header("Mật độ biên & Kỳ vọng", "Trọng tâm trong thế giới xác suất")
        body2 = left_block([
            ("• Mật độ biên (chiếu dồn khối lượng lên 1 trục):", 24, WHITE),
            ("  p_X(x) = ∫_{−∞}^∞ p(x, y) dy", 26, CYAN),
            ("• Kỳ vọng = Trọng tâm (vì M = 1!):", 24, AMBER),
            ("  E[X] = ∬ x · p(x, y) dx dy   (= x̄)", 25, EMERALD),
            ("  E[Y] = ∬ y · p(x, y) dx dy   (= ȳ)", 25, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Hai biến độc lập khi nào?", "Khi p(x, y) = p_X(x) · p_Y(y) trên miền hình chữ nhật!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_variance_inertia
        self.start_seg("s09_variance_inertia")
        hdr2 = self.make_header("Phương sai = Mô men quán tính!", "Đo độ phân tán quanh trục trọng tâm")
        body2 = left_block([
            ("Phương sai của biến ngẫu nhiên X:", 25, WHITE),
            ("Var(X) = ∬ (x − E[X])² · p(x, y) dx dy", 25, CYAN),
            ("• (x − E[X])² = bình phương khoảng cách tới trục x = E[X]!", 22, AMBER),
            ("• Công thức tính nhanh:", 24, WHITE),
            ("  Var(X) = E[X²] − (E[X])²   (như định lý trục song song!)", 23, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Vật lý & Xác suất là một!", "Quán tính lớn = khó quay • Phương sai lớn = dữ liệu trải rộng!", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Bảng quy đổi vàng", "Học 1 lần — làm chủ cả Cơ học lẫn Xác suất")
        body2 = left_block([
            ("• Mật độ ρ(x, y)      ↔   Mật độ XS p(x, y)", 25, WHITE),
            ("• Tổng khối lượng M   ↔   Chuẩn hóa ∬ p = 1", 25, CYAN),
            ("• Trọng tâm (x̄, ȳ)   ↔   Kỳ vọng (E[X], E[Y])", 25, EMERALD),
            ("• Mô men quán tính I  ↔   Phương sai Var(X)", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bản chất thống nhất của tích phân bội!", "Một công cụ giải tích, kết nối trực tiếp nhiều ngành khoa học.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
