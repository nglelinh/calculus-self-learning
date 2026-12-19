"""Reel calc-0901-vectors-dot-cross-triple:
Tích vô hướng, hình chiếu, tích có hướng (quy tắc bàn tay phải), mômen lực và tích hỗn tạp (thể tích hộp).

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
from vo_scripts_calc_0901_vectors_dot_cross_triple import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0901_vdc")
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


class VectorsDotCrossTriple(Scene):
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
        hero = Text("Bộ ba phép tích\nvectơ trong ℝ³", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Góc, diện tích & thể tích chỉ từ 3 công thức!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Tích vô hướng (u·v), có hướng (u×v)", 24, WHITE),
            ("• Tích hỗn tạp |(u×v)·w| & mẹo chọn nhanh", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_dot_product
        self.start_seg("s02_dot_product")
        hdr = self.make_header("Tích vô hướng (u · v)", "Đo mức độ cùng hướng giữa hai vectơ")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("u · v  =  u₁v₁ + u₂v₂ + u₃v₃  =  |u| |v| cos θ", 24, CYAN),
            ("• u · v > 0  ⇒  góc nhọn (cùng phía)", 25, EMERALD),
            ("• u · v = 0  ⇒  vuông góc (θ = 90°)", 25, AMBER),
            ("• u · v < 0  ⇒  góc tù (ngược phía)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Kết quả là một SỐ THỰC vô hướng!", "Kiểm tra nhanh tính vuông góc mà không cần bấm lượng giác.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_projection
        self.start_seg("s03_projection")
        hdr2 = self.make_header("Hình chiếu & Công cơ học", "Ứng dụng trực tiếp nhất của tích vô hướng")
        body2 = left_block([
            ("• Hình chiếu vô hướng của v lên u:", 24, WHITE),
            ("  comp_u(v)  =  ( u · v ) / |u|", 27, CYAN),
            ("• Hình chiếu vectơ:", 24, WHITE),
            ("  proj_u(v)  =  [ ( u · v ) / |u|² ] · u", 26, EMERALD),
            ("• Công cơ học:  W  =  F · d", 26, AMBER),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Chỉ phần lực dọc hướng đi mới sinh công!", "Thành phần vuông góc không đóng góp vào W.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_cross_product
        self.start_seg("s04_cross_product")
        hdr2 = self.make_header("Tích có hướng (u × v)", "Chỉ tồn tại riêng trong không gian ℝ³")
        body2 = left_block([
            ("Kết quả là một VECTƠ mới vuông góc cả u lẫn v:", 23, WHITE),
            ("• (u × v) · u = 0    và    (u × v) · v = 0", 25, CYAN),
            ("• Chiều: quy tắc bàn tay phải (u → v → u×v)", 24, AMBER),
            ("• Độ lớn:   | u × v |  =  |u| |v| sin θ", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cách nhanh nhất tìm vectơ pháp tuyến!", "Hai vectơ không cùng phương là dựng được ngay pháp tuyến mặt phẳng.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_anticommute
        self.start_seg("s05_anticommute")
        hdr2 = self.make_header("Phản giao hoán & Diện tích", "Đổi thứ tự nhân sẽ đảo ngược dấu")
        body2 = left_block([
            ("• Đổi chỗ:   v × u  =  − ( u × v ) !", 27, ROSE),
            ("• Diện tích hình bình hành dựng trên u, v:", 24, WHITE),
            ("  S_hbh  =  | u × v |", 29, EMERALD),
            ("• Diện tích tam giác:   S_Δ = ½ | u × v |", 26, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đặc biệt: u × u = 0!", "Hai vectơ cùng phương ⇔ u × v = 0 (hình bình hành xẹp về 0).", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_torque
        self.start_seg("s06_torque")
        hdr2 = self.make_header("Mômen lực trên cờ lê", "Tích có hướng trong cơ học")
        body2 = left_block([
            ("Vectơ cánh tay đòn r, lực tác dụng F:", 25, WHITE),
            ("  τ  =  r × F", 31, CYAN),
            ("  |τ|  =  |r| · |F| · sin θ", 28, EMERALD),
            ("• Kéo vuông góc (θ = 90°): sin 90° = 1 (cực đại ✓)", 23, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cán cờ lê càng dài, vặn càng nhẹ!", "Kéo dọc theo thân cờ lê (θ = 0°) cho mômen = 0.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_triple_product
        self.start_seg("s07_triple_product")
        hdr2 = self.make_header("Tích hỗn tạp (u × v) · w", "Liên kết trực tiếp với định thức 3×3")
        body2 = left_block([
            ("Kết hợp tích có hướng và tích vô hướng:", 25, WHITE),
            ("V_hộp  =  | ( u × v ) · w |  =  | det([u, v, w]) |", 24, EMERALD),
            ("• Diện tích đáy:  | u × v |", 25, CYAN),
            ("• Chiều cao:      | w | · |cos φ|", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Diện tích đáy × Chiều cao = Thể tích!", "Thể tích tứ diện = (1/6) · |(u × v) · w|.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_coplanarity
        self.start_seg("s08_coplanarity")
        hdr2 = self.make_header("Kiểm tra đồng phẳng", "Khi nào 3 vectơ nằm chung 1 mặt phẳng?")
        body2 = left_block([
            ("Nếu u, v, w cùng nằm trong một mặt phẳng:", 24, WHITE),
            ("• Khối hộp bị ép dẹt ⇒ V = 0!", 26, AMBER),
            ("  ( u × v ) · w  =  0", 30, ROSE),
            ("• Tương đương kiểm tra 4 điểm A, B, C, D đồng phẳng.", 22, CYAN),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Chính là định thức = 0 trong Đại số tuyến tính!", "Ba vectơ phụ thuộc tuyến tính khi và chỉ khi đồng phẳng.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_choose_tool
        self.start_seg("s09_choose_tool")
        hdr2 = self.make_header("Bảng chọn công cụ nhanh", "Nhìn câu hỏi → chọn đúng phép tích")
        body2 = left_block([
            ("• Góc, vuông góc, hình chiếu  →  u · v", 25, CYAN),
            ("• Pháp tuyến, diện tích, mômen  →  u × v", 25, EMERALD),
            ("• Thể tích hộp, đồng phẳng  →  (u × v) · w", 25, AMBER),
        ], max_w=7.0, buff=0.52).move_to(card)
        pill2 = self.make_pill("Kiểm tra kiểu dữ liệu đầu ra!", "u·v → số thực | u×v → vectơ 3D | (u×v)·w → số thực.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt hình học ℝ³", "Góc • Diện tích • Thể tích")
        body2 = left_block([
            ("• u · v = |u||v| cos θ  (vô hướng, góc)", 25, CYAN),
            ("• |u × v| = |u||v| sin θ  (vectơ, diện tích)", 25, EMERALD),
            ("• |(u × v) · w| = |det|  (vô hướng, thể tích)", 25, AMBER),
        ], max_w=7.0, buff=0.50).move_to(card)
        pill2 = self.make_pill("Nền móng của mọi bài toán 3D!", "Đường thẳng, mặt phẳng và tích phân bội đều bắt đầu từ đây.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
