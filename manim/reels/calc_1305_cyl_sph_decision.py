"""Reel calc-1305-cyl-sph-decision:
Quy tắc 5 giây chọn tọa độ Trụ vs tọa độ Cầu trong tích phân ba, nhân tử Jacobian và ví dụ nón kem.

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
from vo_scripts_calc_1305_cyl_sph_decision import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1305_csp")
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


class CylSphDecision(Scene):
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
        hero = Text("Tọa độ Trụ &\nTọa độ Cầu", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("5 giây chọn đúng hệ tọa độ trong tích phân ba!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("Trụ: dV = r dz dr dθ  •  Cầu: dV = ρ² sin φ dρ dφ dθ", font=FONT, font_size=25, color=EMERALD)
        fitw(h1, 7.1)
        h2 = Text("Chọn đúng hệ ⇒ cận biến thành hằng số siêu đẹp!", font=FONT, font_size=24, color=ROSE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        # s02_signature_rule
        self.start_seg("s02_signature_rule")
        hdr = self.make_header("Quy tắc nhận diện 5 giây", "Nhìn biểu thức mặt biên & hàm f")
        card = self.make_card(h=5.2, y=1.35)
        b2 = left_block([
            ("• Thấy  x² + y²  tách riêng với z:", 27, CYAN),
            ("  (hình trụ, paraboloid z = x² + y²) ⇒ TỌA ĐỘ TRỤ!", 25, EMERALD),
            ("• Thấy bộ ba  x² + y² + z²:", 27, AMBER),
            ("  (mặt cầu, vỏ cầu, nón + cầu) ⇒ TỌA ĐỘ CẦU!", 25, ROSE),
        ], buff=0.38).move_to(card)
        pill = self.make_pill("Đối xứng trục Oz vs Đối xứng tâm O", "Trụ đối xứng theo trục z • Cầu đối xứng quanh gốc O.", stroke=CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(b2), FadeIn(pill), run_time=1.6)
        body = b2
        self.end_seg()

        # s03_cylindrical
        self.start_seg("s03_cylindrical")
        hdr2 = self.make_header("Tọa độ Trụ (r, θ, z)", "Tọa độ cực trên Oxy + giữ nguyên z")
        b3 = left_block([
            ("• x = r cos θ,   y = r sin θ,   z = z", 27, CYAN),
            ("• x² + y² = r²", 27, WHITE),
            ("• Phần tử thể tích:", 25, AMBER),
            ("  dV  =  r · dz dr dθ", 32, EMERALD),
        ], buff=0.38).move_to(card)
        pill2 = self.make_pill("Nhân tử Jacobian = r!", "Hệt như tọa độ cực 2D, chỉ thêm dz ở trong cùng.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b3), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b3, pill2
        self.end_seg()

        # s04_spherical
        self.start_seg("s04_spherical")
        hdr2 = self.make_header("Tọa độ Cầu (ρ, φ, θ)", "3 tham số hình học cần nhớ chuẩn")
        b4 = left_block([
            ("• x = ρ sin φ cos θ,   y = ρ sin φ sin θ", 26, CYAN),
            ("• z = ρ cos φ   •   x² + y² + z² = ρ²", 26, EMERALD),
            ("• Bán kính:  ρ ≥ 0  (đo từ gốc O)", 25, WHITE),
            ("• Góc cực:  0 ≤ φ ≤ π  (từ trục +Oz xuống!)", 25, AMBER),
            ("• Góc xoay:  0 ≤ θ ≤ 2π  (quanh trục Oz)", 25, WHITE),
        ]).move_to(card)
        pill2 = self.make_pill("Chú ý chiếu xuống sàn Oxy!", "Bán kính hình chiếu ngang chính là r = ρ sin φ.", stroke=AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b4), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b4, pill2
        self.end_seg()

        # s05_sph_jacobian
        self.start_seg("s05_sph_jacobian")
        hdr2 = self.make_header("Nhân tử Jacobian Cầu", "Tuyệt đối không được quên!")
        b5 = left_block([
            ("3 cạnh của khối hộp cong vi phân:", 25, WHITE),
            ("• Theo bán kính:  dρ", 26, CYAN),
            ("• Theo kinh tuyến:  ρ dφ", 26, AMBER),
            ("• Theo vĩ tuyến:  (ρ sin φ) dθ", 26, AMBER),
            ("⇒  dV  =  ρ² sin φ · dρ dφ dθ ✓", 31, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Mẹo nhớ không bao giờ nhầm!", "Thể tích phải có thứ nguyên [độ dài]³ ⇒ ρ² dρ.", stroke=ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b5), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b5, pill2
        self.end_seg()

        # s06_icecream_ex
        self.start_seg("s06_icecream_ex")
        hdr2 = self.make_header("Ví dụ chuẩn: Khối nón kem", "Nón z = √(x² + y²) + Cầu bán kính 2")
        b6 = left_block([
            ("Tính thể tích khối E giới hạn bởi:", 25, WHITE),
            ("• Dưới là mặt nón:  z = √(x² + y²)", 27, CYAN),
            ("• Trên là mặt cầu:  x² + y² + z² = 4", 27, AMBER),
            ("Nhận diện: vừa có cầu, vừa có nón ⇒ TỌA ĐỘ CẦU!", 25, EMERALD),
        ], buff=0.38).move_to(card)
        pill2 = self.make_pill("Nếu dùng Descartes hay Trụ?", "Sẽ phải gặp căn bậc hai lồng nhau rất vất vả!", stroke=CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b6), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b6, pill2
        self.end_seg()

        # s07_icecream_bounds
        self.start_seg("s07_icecream_bounds")
        hdr2 = self.make_header("Biến cận thành hằng số!", "Đổi 2 mặt cong sang (ρ, φ, θ)")
        b7 = left_block([
            ("• Mặt cầu ρ² = 4  ⇒  0 ≤ ρ ≤ 2", 28, CYAN),
            ("• Mặt nón z = r  ⇔  ρ cos φ = ρ sin φ", 26, WHITE),
            ("  ⇒ tan φ = 1  ⇒  0 ≤ φ ≤ π/4", 28, EMERALD),
            ("• Xoay đủ một vòng:  0 ≤ θ ≤ 2π", 28, AMBER),
        ], buff=0.38).move_to(card)
        pill2 = self.make_pill("Cả 3 cận đều là HẰNG SỐ!", "Tích phân ba biến thành tích 3 tích phân 1 biến!", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b7), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b7, pill2
        self.end_seg()

        # s08_icecream_calc
        self.start_seg("s08_icecream_calc")
        hdr2 = self.make_header("Tính thẳng trong 2 dòng!", "Tách tích 3 tích phân độc lập")
        b8 = left_block([
            ("V = (∫₀^(2π) dθ) · (∫₀² ρ² dρ) · (∫₀^(π/4) sin φ dφ)", 24, CYAN),
            ("  = (2π) · [ρ³/3]₀² · [−cos φ]₀^(π/4)", 26, WHITE),
            ("  = (2π) · (8/3) · (1 − √2/2)", 27, AMBER),
            ("  = (8π / 3) · (2 − √2) ✓", 31, EMERALD),
        ], buff=0.38).move_to(card)
        pill2 = self.make_pill("Quá gọn gàng!", "Thay φ = π/2 ta thu ngay thể tích nửa cầu 16π/3.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b8), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b8, pill2
        self.end_seg()

        # s09_common_traps
        self.start_seg("s09_common_traps")
        hdr2 = self.make_header("2 cái bẫy hay mất điểm", "Kiểm tra trước khi bấm tích phân")
        b9 = left_block([
            ("1. Nhầm góc φ đo từ sàn Oxy (vĩ độ):", 26, ROSE),
            ("   ĐÚNG: φ = 0 là trục +Oz,  φ = π/2 là mặt Oxy!", 24, WHITE),
            ("2. Ép hình trụ x² + y² = a² sang Cầu:", 26, AMBER),
            ("   Ra cận ρ = a / sin φ rất xấu ⇒ dùng TRỤ!", 24, CYAN),
        ], buff=0.38).move_to(card)
        pill2 = self.make_pill("Chọn hệ theo mặt biên!", "Mặt nào viết thành hằng số nhiều hơn thì chọn hệ đó.", stroke=ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b9), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b9, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết Trụ & Cầu", "Bộ nhớ nhanh cho phòng thi")
        b10 = left_block([
            ("1. x² + y² riêng z ⇒ Trụ:  dV = r dz dr dθ", 26, CYAN),
            ("2. x² + y² + z² & nón ⇒ Cầu:  dV = ρ² sin φ dρ dφ dθ", 25, EMERALD),
            ("3. φ luôn đo từ trục +Oz xuống (0 → π)!", 26, AMBER),
        ], buff=0.45).move_to(card)
        self.play(FadeOut(pill), run_time=0.6)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b10), run_time=1.4)
        hdr, body = hdr2, b10
        self.end_seg()

        rem_floor = 183.0 - float(self.renderer.time)
        if rem_floor > 0.1:
            self.wait(rem_floor)
        self._save_cues()
        self.wait(0.8)
