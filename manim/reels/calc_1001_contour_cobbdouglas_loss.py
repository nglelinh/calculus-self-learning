"""Reel calc-1001-contour-cobbdouglas-loss:
Miền xác định ℝ², đọc bản đồ đường đồng mức, mặt yên ngựa, Cobb–Douglas và hàm mất mát AI.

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
from vo_scripts_calc_1001_contour_cobbdouglas_loss import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1001_ccl")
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


class ContourCobbDouglasLoss(Scene):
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
        hero = Text("Đường đồng mức,\nCobb–Douglas & AI", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đọc bản đồ 2D để thấy cả địa hình 3D!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Đọc độ dốc, đỉnh, đáy & yên ngựa trên bản đồ", 24, WHITE),
            ("• Ứng dụng vào hàm sản xuất & hàm mất mát ML", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_domain_2d
        self.start_seg("s02_domain_2d")
        hdr = self.make_header("Miền xác định trên ℝ²", "3 điều kiện bắt buộc trước khi khảo sát")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với hàm hai biến z = f(x, y):", 25, WHITE),
            ("• Biểu thức trong  ln(u):   u > 0   (nét đứt)", 24, CYAN),
            ("• Biểu thức trong  √u:      u ≥ 0   (nét liền)", 24, EMERALD),
            ("• Biểu thức ở mẫu số:      v ≠ 0   (bỏ đường)", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Miền xác định là một VÙNG trên mặt phẳng!", "Nét liền = lấy biên • Nét đứt = không lấy biên.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_level_curves
        self.start_seg("s03_level_curves")
        hdr2 = self.make_header("Đường đồng mức (Level Curves)", "Cắt mặt cong 3D bằng mặt phẳng ngang")
        body2 = left_block([
            ("Đặt  z = c  (hằng số), chiếu xuống mặt phẳng Oxy:", 24, WHITE),
            ("C_c  =  { (x, y) ∈ D :  f(x, y) = c }", 27, EMERALD),
            ("• Ví dụ:  z = x² + y²  ⇒  đường tròn r = √c", 24, CYAN),
            ("• Hai đường mức khác giá trị c KHÔNG BAO GIỜ cắt nhau!", 22, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Đúng như bản đồ địa hình quân sự!", "Mỗi đường cong là tập tất cả các điểm cùng độ cao c.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_read_slope
        self.start_seg("s04_read_slope")
        hdr2 = self.make_header("Mẹo đọc địa hình siêu nhanh", "Nhìn khoảng cách giữa các đường mức liên tiếp")
        body2 = left_block([
            ("Khi độ cao c tăng đều (Δc = const):", 25, WHITE),
            ("• Đường mức SÁT nhau  ⇒  dốc ĐỨNG (|∇f| lớn)", 24, ROSE),
            ("• Đường mức THƯA nhau ⇒  thoai thoải (|∇f| nhỏ)", 24, CYAN),
            ("• Vòng kín đồng tâm   ⇒  đỉnh núi hoặc đáy hõm", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hướng dốc nhất luôn VUÔNG GÓC đường mức!", "Chính là hướng của vectơ gradient ∇f.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_saddle_shape
        self.start_seg("s05_saddle_shape")
        hdr2 = self.make_header("Nhận diện điểm yên ngựa", "Đường mức của z = x² − y²")
        body2 = left_block([
            ("• Với c > 0:  hypebol mở dọc trục x", 25, CYAN),
            ("• Với c < 0:  hypebol mở dọc trục y", 25, ROSE),
            ("• Với c = 0:  x² − y² = 0  ⇒  y = +x  và  y = −x", 24, AMBER),
            ("⇒ Hai đường thẳng chéo nhau hình chữ X tại (0, 0)!", 23, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dấu hiệu đặc trưng của yên ngựa!", "Đường mức tự cắt tại điểm tới hạn khi c = 0.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_level_surfaces
        self.start_seg("s06_level_surfaces")
        hdr2 = self.make_header("Mặt đồng mức (3 biến)", "Khi không thể vẽ đồ thị 4 chiều")
        body2 = left_block([
            ("Với hàm w = f(x, y, z) trong không gian ℝ³:", 24, WHITE),
            ("S_c  =  { (x, y, z) :  f(x, y, z) = c }", 27, CYAN),
            ("• Ví dụ:  f = x² + y² + z²  ⇒  mặt cầu đồng tâm", 24, EMERALD),
            ("• Vật lý:  mặt đẳng nhiệt, mặt đẳng thế điện!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nâng cấp tự nhiên từ 2D lên 3D!", "Đường cong mức (2 biến) → Mặt cong mức (3 biến).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_cobb_douglas
        self.start_seg("s07_cobb_douglas")
        hdr2 = self.make_header("Hàm sản xuất Cobb–Douglas", "Đường đồng mức trong kinh tế học")
        body2 = left_block([
            ("Sản lượng theo lao động (L) và vốn (K):", 24, WHITE),
            ("Q(L, K)  =  A · L^α · K^β   (A, α, β > 0)", 27, EMERALD),
            ("• Đường đồng mức  Q(L, K) = Q₀", 25, CYAN),
            ("⇒ Gọi là đường ĐẲNG LƯỢNG (Isoquant)!", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Cân bằng giữa máy móc và nhân công!", "Mọi điểm trên cùng đường cong đều cho ra sản lượng Q₀.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_returns_to_scale
        self.start_seg("s08_returns_to_scale")
        hdr2 = self.make_header("Hiệu suất theo quy mô", "Nhân cả L và K lên t lần")
        body2 = left_block([
            ("Q(tL, tK)  =  t^{α+β} · Q(L, K)", 28, CYAN),
            ("• α + β = 1:  hiệu suất KHÔNG ĐỔI", 25, WHITE),
            ("• α + β > 1:  hiệu suất TĂNG theo quy mô", 25, EMERALD),
            ("• α + β < 1:  hiệu suất GIẢM theo quy mô", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Quy luật nằm trọn trong tổng số mũ!", "Thí dụ tăng gấp đôi nguồn lực mà tổng α+β > 1 thì sản lượng hơn gấp đôi.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_loss_landscape
        self.start_seg("s09_loss_landscape")
        hdr2 = self.make_header("Bề mặt hàm mất mát AI", "Vì sao chuẩn hóa dữ liệu giúp train nhanh?")
        body2 = left_block([
            ("• Chưa chuẩn hóa: đường mức elip RẤT DẸT", 24, ROSE),
            ("  ⇒ Gradient descent dao động zic-zắc chậm chạp!", 23, ROSE),
            ("• Đã chuẩn hóa: đường mức gần TRÒN đều", 24, EMERALD),
            ("  ⇒ Mũi tên −∇L trỏ thẳng về đáy tối ưu! ✓", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Feature scaling = làm tròn đường đồng mức!", "Trực giác hình học đứng sau mọi mô hình học sâu hiện đại.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết bài học", "Nhìn 3D & tối ưu qua bản đồ 2D")
        body2 = left_block([
            ("1. Kiểm tra miền xác định: ln > 0, căn ≥ 0, mẫu ≠ 0.", 24, CYAN),
            ("2. Đường mức sát = dốc, vòng kín = đỉnh/đáy.", 24, EMERALD),
            ("3. Yên ngựa cho đường mức chữ X tại c = 0.", 24, ROSE),
            ("4. Ứng dụng: đẳng lượng kinh tế & hàm mất mát AI.", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nền tảng của toàn bộ giải tích đa biến!", "Mọi khái niệm đạo hàm riêng đều bắt đầu từ bản đồ này.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
