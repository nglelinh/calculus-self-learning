"""Reel calc-1002-polar-squeeze-limits:
Vô số đường tiến về (0,0) trên ℝ², bẫy đường thẳng y = kx, đường cong parabol x = y², tọa độ cực & nguyên lý kẹp.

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
from vo_scripts_calc_1002_polar_squeeze_limits import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1002_psl")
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


class PolarSqueezeLimits(Scene):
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
        hero = Text("Giới hạn hàm 2 biến\n& Vũ khí tọa độ cực", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Thử MỌI đường thẳng vẫn có thể bị lừa!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Phá bẫy parabol x = y² khi y = kx thất bại", 24, WHITE),
            ("• Chứng minh chuẩn bằng tọa độ cực + định lý kẹp", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_many_paths
        self.start_seg("s02_many_paths")
        hdr = self.make_header("Khác biệt giữa ℝ¹ và ℝ²", "Từ 2 hướng sang vô số đường cong")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Trên trục số ℝ¹:", 25, WHITE),
            ("  Chỉ cần lim trái = lim phải = L ✓", 24, CYAN),
            ("• Trên mặt phẳng ℝ²:", 25, WHITE),
            ("  Có VÔ SỐ đường về (0, 0): thẳng, parabol, xoắn ốc…", 23, AMBER),
            ("⇒ MỌI con đường đều phải cho cùng 1 giới hạn L!", 23, EMERALD),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill = self.make_pill("Thử 100 đường đúng vẫn CHƯA chứng minh được!", "Chỉ cần 1 đường sai là giới hạn sụp đổ ngay lập tức.", ROSE)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_eps_delta_2d
        self.start_seg("s03_eps_delta_2d")
        hdr2 = self.make_header("Định nghĩa ε–δ trên ℝ²", "Khoảng mở biến thành hình tròn bán kính δ")
        body2 = left_block([
            ("lim_{(x,y)→(a,b)} f(x, y) = L  nghĩa là:", 24, WHITE),
            ("∀ ε > 0,  ∃ δ > 0  sao cho:", 26, CYAN),
            ("0 < √((x−a)² + (y−b)²) < δ", 26, AMBER),
            ("⇒   | f(x, y) − L | < ε", 28, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tất cả các hướng được gom trong hình tròn δ!", "Chỉ cần r = √((x−a)²+(y−b)²) nhỏ hơn δ là lọt vào ống ε.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_line_test
        self.start_seg("s04_line_test")
        hdr2 = self.make_header("Bác bỏ bằng đường thẳng", "Kiểm tra nhanh dọc theo y = kx")
        body2 = left_block([
            ("Xét:  f(x, y) = xy / (x² + y²)", 27, CYAN),
            ("• Thay y = kx (x ≠ 0):", 25, WHITE),
            ("  f(x, kx) = kx² / (x²(1 + k²)) = k / (1 + k²)", 24, AMBER),
            ("• k = 0 → 0  |  k = 1 → 1/2  (KHÁC NHAU!)", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Phụ thuộc độ dốc k ⇒ KHÔNG tồn tại!", "Cách nhanh nhất để loại trừ những bài rõ ràng không có giới hạn.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_parabola_trap
        self.start_seg("s05_parabola_trap")
        hdr2 = self.make_header("Cạm bẫy đường thẳng!", "Thử mọi y = kx đều ra 0 nhưng vẫn SAI")
        body2 = left_block([
            ("Xét:  f(x, y) = xy² / (x² + y⁴)", 27, CYAN),
            ("• Thử MỌI đường thẳng y = kx:", 25, WHITE),
            ("  f(x, kx) = k²x³ / (x² + k⁴x⁴)", 24, AMBER),
            ("           = k²x / (1 + k⁴x²)  →  0 !", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nhìn như giới hạn = 0, nhưng khoan!", "Ta mới chỉ kiểm tra đường thẳng — chưa kiểm tra đường cong!", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_parabola_reveal
        self.start_seg("s06_parabola_reveal")
        hdr2 = self.make_header("Lật mặt bằng parabol!", "Cân bằng bậc ở mẫu số bằng x = y²")
        body2 = left_block([
            ("Trong mẫu  x² + y⁴,  chọn  x = y²  để hai hạng cùng bậc:", 22, WHITE),
            ("f(y², y) = (y² · y²) / (y⁴ + y⁴)", 26, CYAN),
            ("         = y⁴ / (2y⁴)  =  1/2  ≠  0 !", 28, ROSE),
            ("⇒ Giới hạn tại (0, 0) KHÔNG TỒN TẠI!", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Mẹo vàng: cân bằng bậc hai số hạng ở mẫu!", "Nếu mẫu có x^a + y^b, hãy thử ngay x = y^{b/a}.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_polar_weapon
        self.start_seg("s07_polar_weapon")
        hdr2 = self.make_header("Vũ khí tọa độ cực", "Gom mọi đường về một biến duy nhất r → 0")
        body2 = left_block([
            ("Đặt:", 25, WHITE),
            ("  x = r · cos(θ),    y = r · sin(θ)", 27, CYAN),
            ("  x² + y² = r²", 27, EMERALD),
            ("• (x, y) → (0, 0)   ⇔   r → 0⁺  (với mọi θ!)", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không bỏ sót bất kỳ đường cong nào!", "Tọa độ cực bao trọn cả đường thẳng, parabol và xoắn ốc.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_uniform_bound
        self.start_seg("s08_uniform_bound")
        hdr2 = self.make_header("Nguyên lý kẹp đều theo θ", "Điều kiện bắt buộc khi dùng tọa độ cực")
        body2 = left_block([
            ("Phải tìm được hàm  g(r)  KHÔNG CHỨA θ sao cho:", 23, WHITE),
            ("| f(r cos θ, r sin θ) − L |  ≤  g(r)", 26, CYAN),
            ("và   lim_{r → 0⁺} g(r) = 0", 27, EMERALD),
            ("⇒ Kết luận:  lim_{(x,y)→(0,0)} f(x, y) = L ! ✓", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Chặn đều mọi góc θ cùng lúc!", "Nếu θ còn ở mẫu số (như sin²θ/(sin²θ+cos⁴θ)) thì không chặn được!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_continuity_check
        self.start_seg("s09_continuity_check")
        hdr2 = self.make_header("Ví dụ mẫu hoàn hảo", "Chứng minh lim x³/(x²+y²) = 0")
        body2 = left_block([
            ("Đổi sang tọa độ cực:", 25, WHITE),
            ("| x³ / (x² + y²) | = | r³ cos³θ / r² |", 26, CYAN),
            ("                   = r · |cos³θ|  ≤  r", 26, EMERALD),
            ("Vì  |cos θ| ≤ 1  và  r → 0  ⇒  giới hạn = 0! ✓", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bậc tử (3) > Bậc mẫu (2) ⇒ thường bằng 0!", "Gán thêm f(0,0) = 0 thì hàm liên tục tại gốc.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Quy trình giải nhanh giới hạn ℝ²", "Hai hướng đi rõ ràng, không sập bẫy")
        body2 = left_block([
            ("• Muốn BÁC BỎ: thử y = kx, sau đó cân bậc x = y^{b/a}.", 23, ROSE),
            ("• Muốn CHỨNG MINH: đổi tọa độ cực (r, θ).", 24, CYAN),
            ("• Dùng |sin θ|, |cos θ| ≤ 1 để chặn g(r) độc lập θ.", 23, EMERALD),
            ("• Khi g(r) → 0 ⇒ giới hạn tồn tại duy nhất!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tự tin xử lý mọi giới hạn 2 biến!", "Không bao giờ tin mù quáng vào phép thử đường thẳng.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
