"""Reel calc-1103-implicit-jacobian-thermo:
Hàm ẩn F(x,y)=0, tiếp tuyến đứng F_y=0, MRS kinh tế, hệ thức vòng nhiệt động = −1 và Jacobian.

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
from vo_scripts_calc_1103_implicit_jacobian_thermo import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1103_ijt")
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


class ImplicitJacobianThermo(Scene):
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
        hero = Text("Định lý hàm ẩn,\nMRS & Nhiệt động học", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Không rút được y(x) vẫn tính gọn y'!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Công thức y' = −F_x / F_y & ranh giới F_y = 0", 24, WHITE),
            ("• Vì sao tích vòng nhiệt động lại bằng −1?", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_ift_formula
        self.start_seg("s02_ift_formula")
        hdr = self.make_header("Công thức đạo hàm hàm ẩn", "Rút trực tiếp từ quy tắc chuỗi")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Cho đường cong ẩn:   F(x, y(x)) = 0", 26, WHITE),
            ("• Lấy đạo hàm theo x hai vế:", 24, CYAN),
            ("  F_x  +  F_y · y'  =  0", 28, AMBER),
            ("⇒   y'  =  − F_x / F_y    (với F_y ≠ 0)", 28, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Dấu trừ là linh hồn của hàm ẩn!", "Đường cong y(x) luôn vuông góc với vectơ gradient (F_x, F_y).", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_vertical_tangent
        self.start_seg("s03_vertical_tangent")
        hdr2 = self.make_header("Khi nào định lý đổ vỡ?", "Cảnh báo tiếp tuyến dựng đứng F_y = 0")
        body2 = left_block([
            ("Xét đường tròn đơn vị:  x² + y² − 1 = 0", 25, WHITE),
            ("• F_x = 2x,   F_y = 2y", 26, CYAN),
            ("• y' = −x / y", 28, EMERALD),
            ("• Tại (±1, 0):  F_y = 0 ⇒ y' = ∞ (tiếp tuyến đứng!)", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không thể viết y như hàm đơn trị quanh (±1, 0)!", "Cùng một giá trị x gần 1 có cả nhánh trên (+) lẫn nhánh dưới (−).", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_3var_case
        self.start_seg("s04_3var_case")
        hdr2 = self.make_header("Mở rộng lên 3 biến", "Mặt cong F(x, y, z) = 0")
        body2 = left_block([
            ("Giả sử F_z ≠ 0 quanh điểm đang xét:", 25, WHITE),
            ("• ∂z / ∂x  =  − F_x / F_z", 29, CYAN),
            ("• ∂z / ∂y  =  − F_y / F_z", 29, EMERALD),
            ("Mặt phẳng tiếp xúc vẫn là: F_x·dx + F_y·dy + F_z·dz = 0", 21, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cực kỳ gọn và đối xứng!", "Muốn tính ∂z/∂x, chỉ giữ y cố định và áp dụng đúng công thức 2 biến.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_econ_mrs
        self.start_seg("s05_econ_mrs")
        hdr2 = self.make_header("Kinh tế học: Tỷ lệ thay thế biên", "Đường bàng quan U(x, y) = U₀")
        body2 = left_block([
            ("Đặt F(x, y) = U(x, y) − U₀ = 0:", 25, WHITE),
            ("• Độ dốc đường bàng quan:  dy/dx = − U_x / U_y", 24, CYAN),
            ("• Tỷ lệ thay thế biên (MRS):", 24, AMBER),
            ("  MRS  =  − dy/dx  =  MU_x / MU_y", 28, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Ý nghĩa thực tế của MRS!", "Số đơn vị hàng y bạn sẵn sàng đánh đổi để có thêm 1 đơn vị hàng x.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_thermo_cycle
        self.start_seg("s06_thermo_cycle")
        hdr2 = self.make_header("Hệ thức vòng nhiệt động học", "Nghịch lý dấu trừ nổi tiếng của vật lý")
        body2 = left_block([
            ("Phương trình trạng thái:  F(P, V, T) = 0", 25, WHITE),
            ("Tích 3 đạo hàm riêng vòng quanh nhau:", 24, CYAN),
            ("(∂P/∂V)_T · (∂V/∂T)_P · (∂T/∂P)_V  =  −1 !", 24, ROSE),
            ("Cẩn thận: kết quả là −1, KHÔNG phải +1!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bí mật làm đau đầu sinh viên vật lý!", "Đừng tưởng phân số rút gọn hết là ra +1.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_why_minus_one
        self.start_seg("s07_why_minus_one")
        hdr2 = self.make_header("Chứng minh trong 1 dòng!", "3 dấu trừ nhân lại bằng −1")
        body2 = left_block([
            ("Thay từng đạo hàm ẩn vào tích:", 25, WHITE),
            ("• (∂P/∂V)_T = − F_V / F_P", 26, CYAN),
            ("• (∂V/∂T)_P = − F_T / F_V", 26, AMBER),
            ("• (∂T/∂P)_V = − F_P / F_T", 26, EMERALD),
            ("⇒ Tích = (−1)³ · 1  =  −1 ! ✓", 28, ROSE),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Kiểm chứng ngay bằng khí lý tưởng PV = nRT!", "(−nRT/V²) · (nR/P) · (V/nR) = −nRT/(PV) = −1!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_jacobian_system
        self.start_seg("s08_jacobian_system")
        hdr2 = self.make_header("Hệ hàm ẩn & Ma trận Jacobian", "Khi có nhiều phương trình cùng lúc")
        body2 = left_block([
            ("Cho hệ:  F(x, y, u, v) = 0,   G(x, y, u, v) = 0", 23, WHITE),
            ("Điều kiện khả nghịch thay cho F_y ≠ 0:", 24, CYAN),
            ("det  ∂(F, G) / ∂(u, v)  ≠  0", 29, EMERALD),
            ("⇒ Tồn tại duy nhất hàm trơn u(x,y), v(x,y)!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Liên kết trực tiếp với Đại số tuyến tính!", "Định thức Jacobian khác 0 chính là điều kiện giải được hệ tuyến tính vi phân.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_practical_tip
        self.start_seg("s09_practical_tip")
        hdr2 = self.make_header("Mẹo thực hành không sai dấu", "Cách làm an toàn nhất khi thi")
        body2 = left_block([
            ("Nếu sợ quên dấu trừ trong y' = −F_x / F_y:", 24, WHITE),
            ("1. Lấy vi phân toàn phần:  dF = 0", 26, CYAN),
            ("2. Viết rõ:  F_x dx + F_y dy = 0", 26, AMBER),
            ("3. Chuyển vế chia thẳng ⇒ dy/dx = −F_x / F_y! ✓", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không bao giờ phải học vẹt dấu trừ!", "Từ vi phân toàn phần suy ra tức thì trong 2 giây.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết hàm ẩn", "4 ý cốt lõi cần mang theo")
        body2 = left_block([
            ("• 2 biến: y' = −F_x / F_y  (cần F_y ≠ 0).", 25, CYAN),
            ("• Kinh tế: MRS = MU_x / MU_y.", 25, EMERALD),
            ("• Nhiệt động: hệ thức vòng 3 biến = −1.", 25, ROSE),
            ("• Hệ phương trình: cần det(Jacobian) ≠ 0.", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Một định lý nối toán học, kinh tế & vật lý!", "Đều xuất phát từ dF = 0.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
