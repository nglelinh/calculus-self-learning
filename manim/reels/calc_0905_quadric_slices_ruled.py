"""Reel calc-0905-quadric-slices-ruled:
Mặt bậc hai qua lát cắt & đếm dấu: Ellipsoid, Paraboloid, Yên ngựa, Hyperboloid 1/2 tầng, Mặt nón & mặt kẻ kép.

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
from vo_scripts_calc_0905_quadric_slices_ruled import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0905_qsr")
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


class QuadricSlicesRuled(Scene):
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
        hero = Text("Mặt bậc hai 3D\n& Mặt kẻ kép", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tháp làm mát cong vút dựng từ thép thẳng!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Nhận dạng 6 mặt bậc hai chỉ bằng lát cắt & dấu", 24, WHITE),
            ("• Vì sao Hyperboloid 1 tầng là mặt kẻ kép?", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_slice_method
        self.start_seg("s02_slice_method")
        hdr = self.make_header("Phương pháp lát cắt (Traces)", "Cắt mặt 3D thành các đường cong 2D quen thuộc")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Lần lượt đặt 1 biến bằng hằng số c:", 25, WHITE),
            ("• z = c  ⇒  xem lát cắt ngang", 25, CYAN),
            ("• x = c  ⇒  xem mặt đứng Oy–Oz", 25, EMERALD),
            ("• y = c  ⇒  xem mặt đứng Ox–Oz", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Không cần học thuộc lòng hình 3D!", "Chỉ cần nhận diện elip, parabol và hypebol ở từng lát cắt.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_complete_square
        self.start_seg("s03_complete_square")
        hdr2 = self.make_header("Bước 1: Bù bình phương", "Đưa mặt bậc hai về tâm chuẩn (x₀, y₀, z₀)")
        body2 = left_block([
            ("Nếu phương trình có hạng bậc nhất (vd: −4x, +2y):", 23, WHITE),
            ("  x² − 4x  =  (x − 2)² − 4", 27, CYAN),
            ("• Gom về các bình phương sạch sẽ.", 25, EMERALD),
            ("• Sau đó chỉ cần đếm số dấu TRỪ!", 26, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dấu (+) và (−) quyết định toàn bộ hình dáng!", "Chuyển hệ trục về tâm mới không làm đổi loại mặt.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_ellipsoid
        self.start_seg("s04_ellipsoid")
        hdr2 = self.make_header("Ellipsoid (0 dấu trừ)", "Khối kín giống quả bóng bầu dục")
        body2 = left_block([
            ("x²/a²  +  y²/b²  +  z²/c²  =  1", 29, EMERALD),
            ("• Cả 3 dấu đều DƯƠNG (+).", 25, WHITE),
            ("• Mọi lát cắt ngang/đứng đều là ELIP.", 25, CYAN),
            ("• Nếu a = b = c  ⇒  mặt cầu bán kính a!", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Mặt bậc hai duy nhất bị chặn (hữu hạn)!", "Tất cả 5 mặt còn lại đều trải dài ra vô cực.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_paraboloids
        self.start_seg("s05_paraboloids")
        hdr2 = self.make_header("Hai mặt Paraboloid (z bậc 1)", "Chảo thu sóng vs Yên ngựa")
        body2 = left_block([
            ("• Paraboloid elliptic (cùng dấu +):", 25, CYAN),
            ("  z = x²/a² + y²/b²   (chảo parabol!)", 26, CYAN),
            ("• Paraboloid hyperbolic (trái dấu −):", 25, ROSE),
            ("  z = x²/a² − y²/b²   (yên ngựa!)", 26, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dấu hiệu: đúng 1 biến bậc nhất!", "Biến bậc nhất chỉ định trục đối xứng của chảo hoặc yên ngựa.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_hyperboloid_1
        self.start_seg("s06_hyperboloid_1")
        hdr2 = self.make_header("Hyperboloid 1 tầng (1 dấu −)", "Hình dáng tháp làm mát liền một khối")
        body2 = left_block([
            ("x²/a²  +  y²/b²  −  z²/c²  =  1", 29, AMBER),
            ("• Lát cắt z = c:  x²/a² + y²/b² = 1 + c²/c₀²", 23, CYAN),
            ("• Luôn là ELIP với mọi c ∈ ℝ ⇒ liền mạch!", 24, EMERALD),
            ("• Vòng eo nhỏ nhất ngay tại z = 0.", 24, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("1 dấu trừ = 1 mảnh liền nhau!", "Rất dễ nhớ: số dấu trừ = số mảnh rời nhau!", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_hyperboloid_2
        self.start_seg("s07_hyperboloid_2")
        hdr2 = self.make_header("Hyperboloid 2 tầng (2 dấu −)", "Tách rời thành hai chiếc bát đối xứng")
        body2 = left_block([
            ("− x²/a²  −  y²/b²  +  z²/c²  =  1", 28, ROSE),
            ("• Đòi hỏi  z²/c² = 1 + x²/a² + y²/b² ≥ 1", 23, CYAN),
            ("⇒ |z| ≥ c  (trống rỗng giữa −c và +c!)", 24, AMBER),
            ("• Gồm 2 nhánh tách rời hoàn toàn.", 24, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("2 dấu trừ = 2 mảnh tách rời!", "Mặt cắt x = 0 và y = 0 là các nhánh hypebol.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_cone
        self.start_seg("s08_cone")
        hdr2 = self.make_header("Mặt nón bậc hai (vế phải = 0)", "Ranh giới giữa 1 tầng và 2 tầng")
        body2 = left_block([
            ("x²/a²  +  y²/b²  −  z²/c²  =  0", 29, CYAN),
            ("• Tại z = 0: thu về đúng 1 điểm (0, 0, 0).", 25, AMBER),
            ("• Với z ≠ 0: các lát cắt là elip phình tuyến tính.", 23, EMERALD),
            ("• Đóng vai trò mặt tiệm cận của cả 1 & 2 tầng!", 23, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đổi vế phải: +1 → 0 → −1!", "Bạn thấy cả 3 mặt biến hình mượt mà quanh mặt nón.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_ruled_surface
        self.start_seg("s09_ruled_surface")
        hdr2 = self.make_header("Bí mật mặt kẻ kép", "Vì sao dựng được mặt cong từ thép thẳng?")
        body2 = left_block([
            ("Xét hyperboloid tròn xoay  x² + y² − z² = 1:", 23, WHITE),
            ("  (x + z)(x − z)  =  (1 + y)(1 − y)", 25, CYAN),
            ("⇒ Chứa 2 họ đường thẳng đan chéo nhau!", 24, EMERALD),
            ("• Kiến trúc: tháp Canton, tháp làm mát điện!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Siêu cứng vững trước gió bão!", "Hai họ thanh thẳng khóa chặt nhau tạo khung giàn tự chịu lực.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Bảng tra nhanh 6 mặt bậc hai", "Nhớ theo số dấu trừ & bậc của biến")
        body2 = left_block([
            ("• 0 dấu − (= 1):    Ellipsoid (hữu hạn)", 25, EMERALD),
            ("• 1 dấu − (= 1):    Hyperboloid 1 tầng (mặt kẻ)", 25, AMBER),
            ("• 2 dấu − (= 1):    Hyperboloid 2 tầng (2 mảnh)", 25, ROSE),
            ("• z bậc 1:          Chảo (+) hoặc Yên ngựa (−)", 25, CYAN),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Vế phải = 0 ⇒ Mặt nón tiệm cận!", "Nắm vững 6 mặt này là đọc mượt mọi bài tích phân bội.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
