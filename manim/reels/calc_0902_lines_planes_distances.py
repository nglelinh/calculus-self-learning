"""Reel calc-0902-lines-planes-distances:
Đường thẳng tham số, mặt phẳng qua pháp tuyến, giao tuyến, khoảng cách điểm-mặt, 2 đường chéo nhau & ray tracing.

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
from vo_scripts_calc_0902_lines_planes_distances import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0902_lpd")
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


class LinesPlanesDistances(Scene):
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
        hero = Text("Đường thẳng, Mặt phẳng\n& Khoảng cách 3D", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Mọi khoảng cách đều rút về một phép chiếu!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Giao tuyến, góc & khoảng cách 2 đường chéo nhau", 24, WHITE),
            ("• Ứng dụng ray-tracing trong đồ họa 3D", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_line_param
        self.start_seg("s02_line_param")
        hdr = self.make_header("Phương trình đường thẳng", "Một điểm đi qua + một vectơ chỉ phương")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Đi qua r₀ = (x₀, y₀, z₀),  chỉ phương v = (a, b, c):", 22, WHITE),
            ("  r(t)  =  r₀  +  t · v     (t ∈ ℝ)", 28, CYAN),
            ("• x = x₀ + a·t", 25, EMERALD),
            ("• y = y₀ + b·t,   z = z₀ + c·t", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("t đóng vai trò thời gian!", "v là vận tốc chuyển động đều dọc theo đường thẳng.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_plane_normal
        self.start_seg("s03_plane_normal")
        hdr2 = self.make_header("Phương trình mặt phẳng", "Một điểm đi qua + một vectơ pháp tuyến")
        body2 = left_block([
            ("Đi qua P₀,  pháp tuyến n = (A, B, C) ⊥ mặt phẳng:", 22, WHITE),
            ("  n · ( r − r₀ )  =  0", 29, EMERALD),
            ("Khai triển tổng quát:", 25, WHITE),
            ("  Ax + By + Cz + D  =  0", 29, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đọc ngay pháp tuyến từ hệ số!", "Trước x, y, z chính là tọa độ (A, B, C) của vectơ pháp tuyến n.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_intersect_planes
        self.start_seg("s04_intersect_planes")
        hdr2 = self.make_header("Giao tuyến hai mặt phẳng", "Chỉ phương vuông góc cả hai pháp tuyến")
        body2 = left_block([
            ("Cho hai mặt phẳng có pháp tuyến n₁ và n₂:", 24, WHITE),
            ("• Giao tuyến nằm trong mặt 1 ⇒ ⊥ n₁", 25, CYAN),
            ("• Giao tuyến nằm trong mặt 2 ⇒ ⊥ n₂", 25, AMBER),
            ("⇒ Chỉ phương:   v  =  n₁ × n₂ !", 28, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nếu n₁ × n₂ = 0:", "Hai mặt phẳng song song hoặc trùng nhau (không có giao tuyến).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_plane_angle
        self.start_seg("s05_plane_angle")
        hdr2 = self.make_header("Góc giữa hai mặt phẳng", "Chính là góc nhọn giữa hai pháp tuyến")
        body2 = left_block([
            ("Hai mặt phẳng có pháp tuyến n₁, n₂:", 25, WHITE),
            ("cos φ  =  | n₁ · n₂ |  /  ( |n₁| · |n₂| )", 27, CYAN),
            ("• Lấy trị tuyệt đối để luôn ra góc nhọn φ ∈ [0°, 90°].", 22, AMBER),
            ("• Vuông góc  ⇔  n₁ · n₂ = 0", 26, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cẩn thận góc giữa đường và mặt!", "Khi đó phải dùng sin φ = |v · n| / (|v| |n|).", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_point_plane_dist
        self.start_seg("s06_point_plane_dist")
        hdr2 = self.make_header("Khoảng cách điểm đến mặt", "Hình chiếu của P₀M lên pháp tuyến n")
        body2 = left_block([
            ("d(M, P)  =  | (M − P₀) · n | / |n|", 26, CYAN),
            ("Viết theo tọa độ M(x₀, y₀, z₀):", 24, WHITE),
            ("  d = | Ax₀ + By₀ + Cz₀ + D | / √(A² + B² + C²)", 22, EMERALD),
            ("• Tử số là giá trị phương trình mặt phẳng tại M!", 22, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không bao giờ phải dựng chân đường vuông góc!", "Chỉ 1 phép thay số trực tiếp là ra ngay khoảng cách.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_skew_lines
        self.start_seg("s07_skew_lines")
        hdr2 = self.make_header("Hai đường thẳng chéo nhau", "Chỉ tồn tại trong không gian ≥ 3 chiều")
        body2 = left_block([
            ("Đường 1 qua P₁, chỉ phương v₁", 25, CYAN),
            ("Đường 2 qua P₂, chỉ phương v₂", 25, AMBER),
            ("• Không song song và không cắt nhau!", 25, ROSE),
            ("• Pháp tuyến chung duy nhất:  n = v₁ × v₂", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dựng 2 mặt phẳng song song chứa 2 đường!", "Khoảng cách hai đường = khoảng cách hai mặt phẳng đó.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_skew_distance
        self.start_seg("s08_skew_distance")
        hdr2 = self.make_header("Công thức khoảng cách chéo nhau", "Đỉnh cao của phép chiếu hỗn tạp")
        body2 = left_block([
            ("Chiếu vectơ nối P₁P₂ lên pháp tuyến chung v₁ × v₂:", 22, WHITE),
            ("  d  =  | (P₂ − P₁) · (v₁ × v₂) |  /  | v₁ × v₂ |", 22, EMERALD),
            ("• Nếu tử số = 0 ⇒ hai đường đồng phẳng!", 24, AMBER),
            ("• Vì v₁ ∦ v₂ ⇒ hai đường CẮT NHAU! ✓", 24, CYAN),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Thể tích hộp chia diện tích đáy = chiều cao!", "Đúng một công thức giải quyết gọn cả bài toán khó.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_ray_tracing
        self.start_seg("s09_ray_tracing")
        hdr2 = self.make_header("Ứng dụng: Ray-Tracing 3D", "Tìm điểm tia sáng chạm bề mặt vật thể")
        body2 = left_block([
            ("Tia sáng:  r(t) = r₀ + t · v   (t > 0)", 25, CYAN),
            ("Thay vào mặt phẳng  n · (r − P₀) = 0:", 24, WHITE),
            ("  t  =  [ n · (P₀ − r₀) ]  /  ( n · v )", 26, EMERALD),
            ("• n · v = 0: tia song song mặt phẳng.", 24, ROSE),
            ("• t < 0: mặt phẳng nằm sau camera (bỏ!).", 24, AMBER),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Mỗi khung hình game tính hàng tỷ lần!", "Tất cả đều là phương trình đường thẳng gặp mặt phẳng.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết hình học 3D", "4 chìa khóa không bao giờ quên")
        body2 = left_block([
            ("• Đường thẳng:  r(t) = r₀ + t · v", 25, CYAN),
            ("• Mặt phẳng:    n · (r − r₀) = 0", 25, EMERALD),
            ("• Giao tuyến:   v = n₁ × n₂", 25, AMBER),
            ("• Chéo nhau:    d = |(P₂−P₁)·(v₁×v₂)| / |v₁×v₂|", 22, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tư duy vectơ đánh bại hình học cổ điển!", "Mọi bài toán đều trở nên đại số, rõ ràng và dễ code.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
