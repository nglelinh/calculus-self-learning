"""Reel calc-0503-heaviside-cover-up:
Phân tích phân thức hữu tỉ và mẹo che tay Heaviside siêu tốc.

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
from vo_scripts_calc_0503_heaviside_cover_up import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0503_hvs")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification: (5x - 3) / ((x - 1)(x + 3)) == 0.5/(x-1) + 4.5/(x+3)
for xv in (0.0, 2.0, -2.0, 5.0):
    lhs = (5 * xv - 3) / ((xv - 1) * (xv + 3))
    rhs = 0.5 / (xv - 1) + 4.5 / (xv + 3)
    assert abs(lhs - rhs) < 1e-9


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class HeavisideCoverUp(Scene):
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

    def end_seg(self, pad: float = 6.5):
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
        hero = Text("Mẹo che tay\nHeaviside", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tách phân thức hữu tỉ trong đúng 5 giây!", font=FONT, font_size=26, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("(5x − 3) / [(x − 1)(x + 3)]", font=FONT, font_size=29, color=CYAN)
        fitw(h1, 7.1)
        h2 = Text("=  A / (x − 1)  +  B / (x + 3)", font=FONT, font_size=29, color=EMERALD)
        fitw(h2, 7.1)
        htxt = VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        intro = VGroup(hero, sub, hook_card, htxt)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(htxt), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(intro), run_time=0.6)

        # s02_step0_deg
        self.start_seg("s02_step0_deg")
        hdr = self.make_header("Bước 0: So sánh bậc", "Điều kiện tiên quyết trước khi tách")
        card = self.make_card(w=7.7, h=5.4, y=1.35)
        body = left_block([
            ("• Nếu  deg(tử) ≥ deg(mẫu):", 28, ROSE),
            ("  ⇒  PHẢI chia đa thức trước!", 27, AMBER),
            ("• Sau khi chia, phần dư luôn có:", 26, WHITE),
            ("  deg(tử)  <  deg(mẫu)  ✓", 28, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        pill = self.make_pill("Đừng nhảy bước!", "Áp dụng Heaviside trực tiếp trên phân thức chưa chia sẽ sai.", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_cover_idea
        self.start_seg("s03_cover_idea")
        hdr2 = self.make_header("Nguyên lý che tay", "Với mọi nghiệm đơn ở mẫu số")
        b2 = left_block([
            ("1. Muốn tìm hệ số trên nhân tử  (x − r)", 26, CYAN),
            ("2. CHE đúng (x − r) ở mẫu phân thức gốc", 26, AMBER),
            ("3. Thay  x = r  vào toàn bộ phần còn lại!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p2 = self.make_pill("Khỏi giải hệ phương trình!", "Nhanh hơn gấp 5 lần và cực ít sai dấu.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b2), ReplacementTransform(pill, p2), run_time=1.5)
        self.end_seg()

        # s04_find_a
        self.start_seg("s04_find_a")
        hdr3 = self.make_header("Tìm hệ số A (x = 1)", "Che nhân tử (x − 1) ở mẫu")
        b3 = VGroup(
            Text("(5x − 3) / [ ████ · (x + 3) ]", font=FONT, font_size=28, color=AMBER),
            Text("Thay x = 1:   (5·1 − 3) / (1 + 3)", font=FONT, font_size=27, color=WHITE),
            Text("⇒   A  =  2 / 4  =  1/2  ✓", font=FONT, font_size=32, color=EMERALD),
        ).arrange(DOWN, buff=0.45).move_to(card)
        for m in b3:
            fitw(m, 6.9)
        p3 = self.make_pill("Chốt A = 1/2 trong 2 giây!", "Không cần nháp, không cần biến đổi rườm rà.", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s05_find_b
        self.start_seg("s05_find_b")
        hdr4 = self.make_header("Tìm hệ số B (x = −3)", "Che nhân tử (x + 3) ở mẫu")
        b4 = VGroup(
            Text("(5x − 3) / [ (x − 1) · ████ ]", font=FONT, font_size=28, color=AMBER),
            Text("Thay x = −3:   (−15 − 3) / (−3 − 1)", font=FONT, font_size=27, color=WHITE),
            Text("⇒   B  =  (−18) / (−4)  =  9/2  ✓", font=FONT, font_size=31, color=CYAN),
        ).arrange(DOWN, buff=0.45).move_to(card)
        for m in b4:
            fitw(m, 6.9)
        p4 = self.make_pill("Chốt B = 9/2!", "Âm chia âm ra dương — cực kỳ gọn gàng.", CYAN)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s06_integrate
        self.start_seg("s06_integrate")
        hdr5 = self.make_header("Lấy tích phân 1 dòng", "Mỗi phân thức đơn → một logarit")
        b5 = VGroup(
            Text("∫ [ (1/2)/(x − 1) + (9/2)/(x + 3) ] dx", font=FONT, font_size=27, color=WHITE),
            Text("=  ½ ln|x − 1|  +  (9/2) ln|x + 3|  +  C", font=FONT, font_size=27, color=EMERALD),
        ).arrange(DOWN, buff=0.52).move_to(card)
        for m in b5:
            fitw(m, 6.9)
        p5 = self.make_pill("Hoàn tất ngay lập tức!", "Đừng quên dấu giá trị tuyệt đối trong ln|·|.", EMERALD)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s07_repeat_warn
        self.start_seg("s07_repeat_warn")
        hdr6 = self.make_header("Lưu ý 1: Nghiệm bội", "Ghi đủ mọi lũy thừa từ 1 đến k")
        b6 = left_block([
            ("• Với mẫu có  (x − 1)²:", 27, WHITE),
            ("  A / (x − 1)  +  B / (x − 1)²", 29, VIOLET),
            ("• Che tay tìm thẳng được hệ số B cao nhất!", 24, EMERALD),
        ], max_w=6.8, buff=0.46).move_to(card)
        p6 = self.make_pill("Còn hệ số A?", "Thay thêm 1 giá trị x đơn giản (như x = 0) để chốt.", VIOLET)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s08_quad_warn
        self.start_seg("s08_quad_warn")
        hdr7 = self.make_header("Lưu ý 2: Bậc hai vô nghiệm", "Như (x² + 1) không tách được nữa")
        b7 = left_block([
            ("• Tử số phải là bậc nhất:  (Ax + B) / (x² + 1)", 25, AMBER),
            ("• Ax / (x² + 1)  →  (A/2) ln(x² + 1)", 26, CYAN),
            ("• B / (x² + 1)   →  B · arctan x", 26, EMERALD),
        ], max_w=6.8, buff=0.44).move_to(card)
        p7 = self.make_pill("Đủ 2 mảnh quen thuộc!", "Một phần logarit và một phần arctan.", AMBER)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.4)
        self.end_seg()

        # s09_check_tip
        self.start_seg("s09_check_tip")
        hdr8 = self.make_header("Kiểm chứng trong 3 giây", "Thay thử x = 0 vào cả 2 vế")
        b8 = VGroup(
            Text("Vế trái (x = 0):  (−3) / [(−1)(3)]  =  1", font=FONT, font_size=26, color=CYAN),
            Text("Vế phải (x = 0):  (½)/(−1) + (9/2)/3  =  1", font=FONT, font_size=26, color=EMERALD),
            Text("1  =  1   ⇒   KHỚP ĐÚNG TUYỆT ĐỐI  ✓", font=FONT, font_size=27, color=AMBER),
        ).arrange(DOWN, buff=0.44).move_to(card)
        for m in b8:
            fitw(m, 6.9)
        p8 = self.make_pill("Thói quen vàng!", "Chống nhầm dấu gần như tuyệt đối.", EMERALD)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr_end = self.make_header("Tổng kết Heaviside", "Nhanh, sạch và kiểm chứng được ngay")
        self.play(FadeOut(VGroup(card, b8, p8)), run_time=0.6)
        sum_box = RoundedRectangle(
            corner_radius=0.24, width=7.7, height=3.8,
            fill_color=CARD_BG, fill_opacity=0.88,
            stroke_color=EMERALD, stroke_width=2.5,
        ).move_to([0, 1.5, 0])
        sum_txt = left_block([
            ("1. Chia đa thức nếu deg(tử) ≥ deg(mẫu)", 25, ROSE),
            ("2. Che tay tìm thẳng mọi nghiệm đơn", 25, CYAN),
            ("3. Đúng dạng cho nghiệm bội & (x² + 1)", 25, AMBER),
        ], max_w=6.9, buff=0.42).move_to(sum_box)
        self.play(ReplacementTransform(hdr8, hdr_end), FadeIn(sum_box), FadeIn(sum_txt), run_time=1.4)
        self.end_seg(pad=4.0)

        target_total = 184.0
        rem = target_total - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
