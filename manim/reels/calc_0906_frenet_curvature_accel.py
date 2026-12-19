"""Reel calc-0906-frenet-curvature-accel:
Khung Frenet (T, N), độ cong κ, đường tròn mật tiếp, phân tách gia tốc a = v'T + κv²N & đường xoắn ốc 3D.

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
from vo_scripts_calc_0906_frenet_curvature_accel import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0906_fca")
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


class FrenetCurvatureAccel(Scene):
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
        hero = Text("Độ cong, Khung Frenet\n& Tách gia tốc", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Phóng nhanh gấp đôi, lực văng ngang gấp 4!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Khung trượt T, N & bán kính cong R = 1/κ", 24, WHITE),
            ("• Tách gia tốc: chân ga (a_T) & tay lái (a_N)", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_vel_speed_accel
        self.start_seg("s02_vel_speed_accel")
        hdr = self.make_header("Chuyển động trong ℝ³", "Vị trí → Vận tốc → Gia tốc")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Cho quỹ đạo  r(t) = (x(t), y(t), z(t)):", 25, WHITE),
            ("• Vận tốc:  v(t) = r'(t)", 26, CYAN),
            ("• Tốc độ:   v = |r'(t)|  (vô hướng ≥ 0)", 26, EMERALD),
            ("• Gia tốc:  a(t) = r''(t)  (đổi lớn & đổi hướng!)", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Gia tốc ≠ đạo hàm của tốc độ!", "Chạy tốc độ không đổi nhưng bẻ cua vẫn có gia tốc lớn!", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_frenet_tn
        self.start_seg("s03_frenet_tn")
        hdr2 = self.make_header("Khung động Frenet (T, N)", "Góc nhìn từ ghế tài xế đang ôm cua")
        body2 = left_block([
            ("Hai vectơ đơn vị trực giao trượt theo hạt:", 24, WHITE),
            ("• Tiếp tuyến:   T(t) = r'(t) / |r'(t)|   (phía trước)", 24, CYAN),
            ("• Pháp tuyến:   N(t) = T'(t) / |T'(t)|   (tâm cua!)", 24, EMERALD),
            ("• Luôn thỏa:    |T| = |N| = 1   và   T · N = 0", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("T chỉ hướng đi, N chỉ hướng bẻ lái!", "Vì |T| = 1 nên đạo hàm T' luôn vuông góc với T.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_curvature_def
        self.start_seg("s04_curvature_def")
        hdr2 = self.make_header("Độ cong κ (Curvature)", "Đo tốc độ quay của vectơ hướng đi T")
        body2 = left_block([
            ("Định nghĩa qua tham số độ dài cung s:", 25, WHITE),
            ("  κ  =  | dT / ds |  =  | T'(t) | / | r'(t) |", 26, CYAN),
            ("• Đường thẳng:  κ = 0  (không bẻ hướng)", 25, WHITE),
            ("• Đường tròn bán kính R:  κ = 1 / R !", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đường tròn mật tiếp có R = 1/κ!", "R càng nhỏ ⇒ khúc cua càng gắt ⇒ κ càng lớn.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_cross_formula
        self.start_seg("s05_cross_formula")
        hdr2 = self.make_header("Công thức tính độ cong nhanh", "Không cần đổi sang tham số s!")
        body2 = left_block([
            ("Dùng trực tiếp tham số thời gian t gốc:", 25, WHITE),
            ("  κ(t)  =  | r'(t) × r''(t) |  /  | r'(t) |³", 28, EMERALD),
            ("• Với đồ thị phẳng  y = f(x):", 25, CYAN),
            ("  κ(x)  =  | f''(x) | / ( 1 + f'(x)² )^{3/2}", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Áp dụng được ngay cho mọi đường 2D & 3D!", "Đừng quên lũy thừa mũ 3 ở mẫu số!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_accel_split
        self.start_seg("s06_accel_split")
        hdr2 = self.make_header("Phân tách gia tốc: Chân ga & Tay lái", "Chiếu a lên khung trực giao T, N")
        body2 = left_block([
            ("  a  =  a_T · T   +   a_N · N", 30, WHITE),
            ("• Tiếp tuyến (chân ga/phanh):   a_T = v'(t)", 25, CYAN),
            ("• Pháp tuyến (bẻ lái):          a_N = κ · v²", 26, ROSE),
            ("• Công thức nhanh: a_T = (v·a)/|v|, a_N = |v×a|/|v|", 21, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("a_N luôn ≥ 0 (luôn kéo về tâm cua)!", "Tổng độ lớn tuân theo Pitago: |a|² = a_T² + a_N².", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_no_binormal
        self.start_seg("s07_no_binormal")
        hdr2 = self.make_header("Mặt phẳng mật tiếp (T, N)", "Trục pháp tuyến phụ B = T × N")
        body2 = left_block([
            ("Bộ ba trực chuẩn Frenet–Serret:  (T, N, B)", 24, WHITE),
            ("• B = T × N  vuông góc cả T lẫn N.", 25, CYAN),
            ("• Vì  a = a_T T + a_N N  nên:", 25, EMERALD),
            ("  a · B  ≡  0   (không có gia tốc theo B!)", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Mọi lực đều nằm trong mặt phẳng cua!", "Đó là mặt phẳng xấp xỉ đường cong tốt nhất tại điểm đang xét.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_helix_example
        self.start_seg("s08_helix_example")
        hdr2 = self.make_header("Ví dụ: Đường xoắn ốc 3D", "r(t) = (a cos t, a sin t, b t)")
        body2 = left_block([
            ("• Tốc độ không đổi:  |r'(t)| = √(a² + b²)", 25, CYAN),
            ("• Gia tốc tiếp tuyến:  a_T = 0 !", 26, EMERALD),
            ("• Độ cong (hằng số):", 25, WHITE),
            ("  κ  =  a / ( a² + b² )", 29, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Kéo giãn bước xoắn b càng cao:", "Đường lò xo càng duỗi thẳng nên độ cong κ càng giảm!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_road_design
        self.start_seg("s09_road_design")
        hdr2 = self.make_header("Thiết kế đường cao tốc & Tàu lượn", "Sức mạnh của bình phương vận tốc v²")
        body2 = left_block([
            ("Lực ép ngang vào lốp xe tỷ lệ với  a_N = v² / R:", 24, WHITE),
            ("• Vào cua cùng bán kính R:", 25, CYAN),
            ("  Tốc độ tăng ×2  ⇒  lực văng ngang tăng ×4!", 25, ROSE),
            ("• Dùng đường cong chuyển tiếp (clothoid) để tăng κ dần.", 22, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Lý do phải giảm tốc trước khúc cua!", "Nghiêng mặt đường giúp trọng lực bù bớt lực ly tâm.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết chuyển động 3D", "4 công thức vàng Frenet")
        body2 = left_block([
            ("• Khung trượt: T = r'/|r'|,  N = T'/|T'|  (T ⊥ N).", 24, CYAN),
            ("• Độ cong: κ = |r' × r''| / |r'|³  (tròn: 1/R).", 24, EMERALD),
            ("• Gia tốc: a = v' · T  +  κ v² · N.", 25, AMBER),
            ("• Trục phụ B = T × N: luôn có a · B = 0.", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hiểu sâu cơ học từ giải tích vectơ!", "Từ đường xoắn ốc đến quỹ đạo vệ tinh đều dùng chung công thức.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
