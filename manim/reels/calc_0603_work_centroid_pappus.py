"""Reel calc-0603-work-centroid-pappus:
Tư duy cắt lát vi phân cho công bơm nước, khối lượng không đồng chất, trọng tâm bản phẳng và Định lý Pappus.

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
from vo_scripts_calc_0603_work_centroid_pappus import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0603_wcp")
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


class WorkCentroidPappus(Scene):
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
        hero = Text("Công, Trọng tâm &\nĐịnh lý Pappus", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Khi W = F · d bó tay — tư duy cắt lát ra tay!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Bơm cạn bể nước theo từng lát mỏng dy", 24, WHITE),
            ("• Trọng tâm bản phẳng & công thức Pappus 1 dòng", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_slice_idea
        self.start_seg("s02_slice_idea")
        hdr = self.make_header("Tại sao phải cắt lát?", "Mỗi lớp nước đi một quãng đường khác nhau")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Lực F biến thiên (lò xo, trọng lực theo độ cao)", 24, CYAN),
            ("• Quãng đường nâng thay đổi (bơm nước khỏi bể):", 24, AMBER),
            ("  - Lớp trên cùng: chỉ nâng vài cm", 23, EMERALD),
            ("  - Lớp sát đáy: phải nâng suốt chiều cao H", 23, ROSE),
            ("⇒ Xét lát mỏng bề dày dy có quãng đường như nhau!", 24, WHITE),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill = self.make_pill("Chia nhỏ để đồng nhất!", "Mỗi lát mỏng dùng được dW = dF · h(y), rồi tích phân.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_work_steps
        self.start_seg("s03_work_steps")
        hdr2 = self.make_header("3 bước tính Công bơm nước", "Khung giải chuẩn cho mọi hình dạng bể")
        body2 = left_block([
            ("1. Chọn trục y (gốc ở đáy hoặc miệng bể)", 25, WHITE),
            ("2. Trọng lượng lát nước tại độ cao y:", 25, CYAN),
            ("   dF = ρ · g · A(y) dy", 28, CYAN),
            ("3. Nhân quãng đường nâng h(y) và tích phân:", 25, AMBER),
            ("   W = ∫ₐᵇ ρ · g · A(y) · h(y) dy", 28, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Chú ý đơn vị SI!", "ρ = 1000 kg/m³, g ≈ 9.8 m/s² ⇒ W tính bằng Joule (J).", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_pump_example
        self.start_seg("s04_pump_example")
        hdr2 = self.make_header("Ví dụ: Bơm cạn bể trụ đứng", "Bán kính R, chiều cao H, đầy nước")
        body2 = left_block([
            ("• Đặt y = 0 ở đáy bể, y ∈ [0, H]", 24, WHITE),
            ("• Mặt cắt tròn:  A(y) = πR²  (không đổi)", 25, CYAN),
            ("• Quãng đường nâng lên miệng bể:  h(y) = H − y", 25, AMBER),
            ("• Công bơm toàn bộ bể:", 24, WHITE),
            ("  W = ∫₀ᴴ ρgπR²(H − y) dy = ½ ρgπR²H²", 26, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Bể hình nón hay bán cầu?", "Chỉ cần thay đúng hàm diện tích mặt cắt A(y)!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_pump_insight
        self.start_seg("s05_pump_insight")
        hdr2 = self.make_header("Bí mật của hệ số ½ H", "Phép kiểm tra chéo siêu nhanh bằng Trọng tâm!")
        body2 = left_block([
            ("Tách kết quả bể trụ thành 2 thừa số:", 25, WHITE),
            ("W = (ρg · πR²H)  ×  (H / 2)", 29, CYAN),
            ("• Thừa số 1: Tổng trọng lượng nước P = M·g", 24, EMERALD),
            ("• Thừa số 2: Độ sâu trọng tâm nước d_G = H/2", 24, AMBER),
            ("⇒ W = P · d_G  (đúng cho MỌI hình dạng bể!)", 25, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Kiểm tra đáp án trong 3 giây!", "Nâng toàn bộ khối nước lên đúng độ cao trọng tâm.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_mass_1d
        self.start_seg("s06_mass_1d")
        hdr2 = self.make_header("Khối lượng & Trọng tâm 1D", "Thanh mảnh có mật độ biến thiên ρ(x)")
        body2 = left_block([
            ("• Khối lượng lát nhỏ:  dm = ρ(x) dx", 25, CYAN),
            ("• Tổng khối lượng thanh trên [a, b]:", 24, WHITE),
            ("  M = ∫ₐᵇ ρ(x) dx", 28, EMERALD),
            ("• Tọa độ trọng tâm (điểm cân bằng):", 24, WHITE),
            ("  x̄ = (1 / M) · ∫ₐᵇ x · ρ(x) dx", 28, AMBER),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Trung bình có trọng số!", "Phần nào nặng hơn (ρ lớn) kéo trọng tâm lệch về phía đó.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_centroid_2d
        self.start_seg("s07_centroid_2d")
        hdr2 = self.make_header("Trọng tâm bản phẳng 2D", "Miền đồng chất dưới đường y = f(x) ≥ 0")
        body2 = left_block([
            ("Diện tích miền:  A = ∫ₐᵇ f(x) dx", 26, WHITE),
            ("• Hoành độ trọng tâm:", 24, CYAN),
            ("  x̄ = (1 / A) · ∫ₐᵇ x · f(x) dx", 27, CYAN),
            ("• Tung độ trọng tâm (chú ý hệ số ½!):", 24, AMBER),
            ("  ȳ = (1 / A) · ∫ₐᵇ ½ [f(x)]² dx", 27, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Vì sao có ½ [f(x)]²?", "Trọng tâm dải đứng cao f(x) nằm ở trung điểm ½ f(x)!", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_symmetry
        self.start_seg("s08_symmetry")
        hdr2 = self.make_header("Mẹo đối xứng thần tốc", "Đừng tính tích phân khi đối xứng đã trả lời!")
        body2 = left_block([
            ("Nguyên tắc đối xứng:", 26, AMBER),
            ("• Miền phẳng đồng chất có trục đối xứng Δ", 24, WHITE),
            ("  ⇒ Trọng tâm G chắc chắn nằm trên Δ!", 25, EMERALD),
            ("Ví dụ: Nửa đĩa tròn y = √(R² − x²):", 25, CYAN),
            ("• Đối xứng qua Oy ⇒ x̄ = 0 (khỏi tính!)", 24, WHITE),
            ("• Chỉ cần tính ȳ = 4R / (3π) ≈ 0.424 R", 24, EMERALD),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Chú ý trực giác!", "Trọng tâm có thể nằm NGOÀI miền phẳng (như hình vành khăn).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_pappus
        self.start_seg("s09_pappus")
        hdr2 = self.make_header("Tuyệt chiêu Định lý Pappus", "Tính thể tích hình xuyến trong 1 dòng!")
        body2 = left_block([
            ("Quay miền diện tích A quanh trục ngoài (cách G đoạn d):", 23, WHITE),
            ("V = A · (2π d)", 34, EMERALD),
            ("Áp dụng cho hình xuyến (torus) bán kính R, r:", 24, AMBER),
            ("• Diện tích hình tròn quay:  A = πr²", 25, CYAN),
            ("• Quãng đường trọng tâm tâm đĩa:  2πR", 25, CYAN),
            ("⇒ V = πr² · 2πR = 2π² R r²  ✓", 28, EMERALD),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Không cần tích phân cắt lát!", "Biết 2 đại lượng trong 3 (V, A, d) là suy ra ngay đại lượng còn lại.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt tư duy cắt lát", "Một phương pháp — bốn ứng dụng vật lý")
        body2 = left_block([
            ("• Công bơm nước:  W = ∫ ρg A(y) h(y) dy", 25, CYAN),
            ("• Khối lượng:     M = ∫ ρ(x) dx", 25, WHITE),
            ("• Trọng tâm 2D:   x̄ = (1/A)∫ xf,  ȳ = (1/A)∫ ½f²", 24, AMBER),
            ("• Định lý Pappus: V = A · 2πd", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cắt nhỏ → Nhân trọng số → Tích phân!", "Bản chất thống nhất của mọi bài toán cơ học giải tích.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
