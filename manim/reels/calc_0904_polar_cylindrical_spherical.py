"""Reel calc-0904-polar-cylindrical-spherical:
Vì sao phải nhân r, r và ρ² sin φ khi đổi sang tọa độ cực, trụ, cầu?

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0904_polar_cylindrical_spherical import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0904_pcs")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification
assert abs(2.0 * (math.pi / 2.0) - math.pi) < 1e-12
assert abs((1.0 / 3.0) * 2.0 * (2.0 * math.pi) - (4.0 / 3.0) * math.pi) < 1e-12


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class PolarCylindricalSpherical(Scene):
    def _load_timeline(self):
        self._durs = json.loads(TIMELINE_PATH.read_text(encoding="utf-8")) if TIMELINE_PATH.exists() else {}
        self._vtt_map = {sid: vtt for sid, _, vtt in SEGMENTS}
        self._cues = []
        self._seg_start = 0.0
        self._seg_dur = 0.0

    def start_seg(self, seg_id: str):
        t = round(float(self.renderer.time), 3)
        dur = float(self._durs.get(seg_id, 11.0))
        self._cues.append({
            "id": seg_id,
            "start": t,
            "end": round(t + dur, 3),
            "vtt": self._vtt_map.get(seg_id, ""),
        })
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float = 6.2):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=38, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_badge(self, line1: str, line2: str, color=CYAN):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.9, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=color, stroke_width=2.5,
        ).move_to([0, -3.55, 0])
        t1 = Text(line1, font=FONT, font_size=27, color=color)
        fitw(t1, 7.3)
        t2 = Text(line2, font=FONT, font_size=21, color=WHITE)
        fitw(t2, 7.3)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to(box.get_center())
        grp.set_z_index(30)
        return VGroup(box, grp)

    def construct(self):
        add_bg(self)
        self._load_timeline()

        wm = Text("Giải tích", font=FONT, font_size=20, color=WHITE).set_opacity(0.35)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        panel = RoundedRectangle(
            corner_radius=0.26, width=7.9, height=5.8,
            fill_color="#0b1020", fill_opacity=0.82,
            stroke_color="#2a3554", stroke_width=2.0,
        ).move_to([0, 1.45, 0])

        # ---- s01_hook ----
        self.start_seg("s01_hook")
        h_title = Text("Tọa độ Cực,\nTrụ & Cầu", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Vì sao phải nhân r và ρ² sin φ?", font=FONT, font_size=26, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.5, height=2.3,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("dA = r dr dθ    •    dV = r dr dθ dz", font=FONT, font_size=27, color=CYAN)
        h_f2 = Text("dV = ρ² sin φ dρ dφ dθ", font=FONT, font_size=29, color=EMERALD)
        fitw(h_f1, 6.9)
        fitw(h_f2, 6.9)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.28).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_polar_box ----
        self.start_seg("s02_polar_box")
        header = self.make_header("Tọa độ cực (r, θ)", "Hai cạnh của ô cong: dr và r dθ")
        origin = np.array([-1.6, 0.15, 0])
        r1, r2 = 2.0, 2.95
        a1, a2 = 0.38, 0.92
        arc_in = Arc(radius=r1, start_angle=a1, angle=a2 - a1, arc_center=origin, color=CYAN, stroke_width=3)
        arc_out = Arc(radius=r2, start_angle=a1, angle=a2 - a1, arc_center=origin, color=AMBER, stroke_width=4)
        sector = AnnularSector(inner_radius=r1, outer_radius=r2, angle=a2 - a1, start_angle=a1, arc_center=origin, color=CYAN, fill_opacity=0.28, stroke_width=2.5)
        ray1 = Line(origin, origin + r2 * np.array([math.cos(a1), math.sin(a1), 0]), color="#64748b", stroke_width=2.2)
        ray2 = Line(origin, origin + r2 * np.array([math.cos(a2), math.sin(a2), 0]), color="#64748b", stroke_width=2.2)
        l_dr = Text("dr", font=FONT, font_size=26, color=EMERALD).move_to(origin + 2.5 * np.array([math.cos(a1 - 0.12), math.sin(a1 - 0.12), 0]))
        l_rdt = Text("r dθ", font=FONT, font_size=26, color=AMBER).move_to(origin + 3.35 * np.array([math.cos((a1 + a2) / 2), math.sin((a1 + a2) / 2), 0]))
        polar_grp = VGroup(ray1, ray2, sector, arc_in, arc_out, l_dr, l_rdt)
        badge = self.make_badge("dA = dr × (r dθ) = r dr dθ", "Càng xa gốc O (r lớn), cung r dθ càng rộng!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), Create(ray1), Create(ray2), FadeIn(sector),
                  Create(arc_in), Create(arc_out), FadeIn(l_dr), FadeIn(l_rdt), FadeIn(badge), run_time=1.8)
        self.end_seg(pad=5.8)

        # ---- s03_polar_area ----
        self.start_seg("s03_polar_area")
        hdr2 = self.make_header("Ví dụ: r = 2 cos θ", "Hình tròn đường kính 2 nằm lệch phải")
        p_txt = VGroup(
            Text("θ ∈ [−π/2, π/2]   ⇒   r = 2 cos θ", font=FONT, font_size=27, color=CYAN),
            Text("A = ∫ ½ r² dθ = ½ ∫ (2 cos θ)² dθ", font=FONT, font_size=27, color=WHITE),
            Text("= 2 ∫ cos² θ dθ = 2 · (π/2) = π", font=FONT, font_size=29, color=EMERALD),
            Text("Khớp chuẩn hình tròn bán kính 1:  π·1² = π!", font=FONT, font_size=24, color=AMBER),
        ).arrange(DOWN, buff=0.40).move_to([0, 1.5, 0])
        for row in p_txt:
            fitw(row, 7.1)
        b2 = self.make_badge("Kết quả: A = π", "Công thức cực biến miền tròn lệch thành tích phân gọn!", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(polar_grp), FadeIn(p_txt), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_cyl_setup ----
        self.start_seg("s04_cyl_setup")
        hdr3 = self.make_header("Tọa độ trụ (r, θ, z)", "Mặt phẳng cực đùn thẳng theo trục z")
        cyl_txt = left_block([
            ("•  Đáy vẫn là ô cực:   dA = r dr dθ", 28, CYAN),
            ("•  Chiều cao thẳng đứng:   dz", 28, AMBER),
            ("•  Nhân 3 cạnh lại:   dV = r dr dθ dz", 29, EMERALD),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b3 = self.make_badge("Trụ = Cực + z", "Hệ số Jacobian vẫn giữ nguyên chữ r!", CYAN)
        self.play(ReplacementTransform(header, hdr3), FadeOut(p_txt), FadeIn(cyl_txt), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_cyl_when ----
        self.start_seg("s05_cyl_when")
        hdr4 = self.make_header("Khi nào chọn tọa độ trụ?", "Đối xứng quay quanh trục đứng Oz")
        when_txt = left_block([
            ("•  Hình trụ tròn:   x² + y² = R²  →  r = R", 26, CYAN),
            ("•  Mặt paraboloid:  z = x² + y²  →  z = r²", 26, AMBER),
            ("•  Hình nón:        z = √(x²+y²) →  z = r", 26, EMERALD),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b4 = self.make_badge("Mẹo: x² + y² = r²", "Tách gọn thành biến bán kính r!", AMBER)
        self.play(ReplacementTransform(header, hdr4), FadeOut(cyl_txt), FadeIn(when_txt), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_sph_setup ----
        self.start_seg("s06_sph_setup")
        hdr5 = self.make_header("Tọa độ cầu (ρ, φ, θ)", "Định vị mọi điểm bằng khoảng cách và 2 góc")
        sph_txt = left_block([
            ("•  ρ ≥ 0 : khoảng cách từ gốc O", 28, CYAN),
            ("•  φ ∈ [0, π] : góc cực tính từ trục +Oz", 28, AMBER),
            ("•  θ ∈ [0, 2π] : góc vòng trên mặt Oxy", 28, VIOLET),
        ], max_w=7.0, buff=0.46).move_to([0, 1.5, 0])
        b5 = self.make_badge("x² + y² + z² = ρ²", "Bán kính vòng ngang:  r = ρ sin φ!", VIOLET)
        self.play(ReplacementTransform(header, hdr5), FadeOut(when_txt), FadeIn(sph_txt), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_sph_edges ----
        self.start_seg("s07_sph_edges")
        hdr6 = self.make_header("3 cạnh vuông góc của hộp cầu", "Đo độ dài thật bằng hình học")
        edge_txt = left_block([
            ("1. Cạnh xuyên tâm:     dρ", 29, CYAN),
            ("2. Cạnh kinh tuyến:    ρ dφ", 29, AMBER),
            ("3. Cạnh vĩ tuyến:      (ρ sin φ) dθ", 29, VIOLET),
            ("⇒  dV = ρ² sin φ dρ dφ dθ", 31, EMERALD),
        ], max_w=7.0, buff=0.40).move_to([0, 1.5, 0])
        b6 = self.make_badge("ρ × ρ sin φ = ρ² sin φ", "Vĩ tuyến có bán kính ρ sin φ nên co về 0 ở 2 cực!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(sph_txt), FadeIn(edge_txt), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_sph_volume ----
        self.start_seg("s08_sph_volume")
        hdr7 = self.make_header("Kiểm chứng thể tích hình cầu", "Ba tích phân một biến độc lập")
        vol_txt = VGroup(
            Text("V = (∫₀ᴿ ρ² dρ) · (∫₀ᵖⁱ sin φ dφ) · (∫₀²ᵖⁱ dθ)", font=FONT, font_size=26, color=CYAN),
            Text("=  (R³ / 3)  ·  2  ·  2π", font=FONT, font_size=31, color=AMBER),
            Text("=  (4/3) π R³  ✓", font=FONT, font_size=38, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in vol_txt:
            fitw(row, 7.1)
        b7 = self.make_badge("Khớp công thức cổ điển!", "V = (4/3)πR³ xuất hiện trực tiếp từ ρ² sin φ!", EMERALD)
        self.play(ReplacementTransform(header, hdr7), FadeOut(edge_txt), FadeIn(vol_txt), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_pick_coord ----
        self.start_seg("s09_pick_coord")
        hdr8 = self.make_header("Chọn hệ tọa độ trong 3 giây", "Nhìn ngay dạng đối xứng của bài toán")
        pick_txt = left_block([
            ("•  2D, x² + y²  →  Cực  (r dr dθ)", 28, CYAN),
            ("•  3D, x² + y²  →  Trụ  (r dr dθ dz)", 28, AMBER),
            ("•  3D, x² + y² + z² → Cầu (ρ² sin φ dρ dφ dθ)", 26, EMERALD),
        ], max_w=7.1, buff=0.50).move_to([0, 1.5, 0])
        b8 = self.make_badge("Đúng hệ tọa độ = giảm 80% công tính!", "Biến miền cong thành hình hộp chữ nhật phẳng!", CYAN)
        self.play(ReplacementTransform(header, hdr8), FadeOut(vol_txt), FadeIn(pick_txt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(pick_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Cực, Trụ, Cầu", "Nhân độ dài thật các cạnh vuông góc")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("•  Cực:   dA = r dr dθ", 29, CYAN),
            ("•  Trụ:   dV = r dr dθ dz", 29, AMBER),
            ("•  Cầu:   dV = ρ² sin φ dρ dφ dθ", 28, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
