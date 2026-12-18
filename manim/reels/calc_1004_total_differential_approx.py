"""Reel calc-1004-total-differential-approx:
Khả vi và vi phân toàn phần — mặt phẳng tiếp xúc, ước lượng sai số đo đạc và bẫy đạo hàm riêng.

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
from vo_scripts_calc_1004_total_differential_approx import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1004_dif")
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


class TotalDifferentialApprox(Scene):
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
        hero = Text("Vi phân toàn phần\n& Sai số đo đạc", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Biến sai số nhiều biến thành 1 phép cộng tuyến tính!", font=FONT, font_size=24, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("dz  =  f_x · dx  +  f_y · dy", font=FONT, font_size=32, color=EMERALD)
        h2 = Text("Mặt phẳng tiếp xúc + Phân tích lan truyền sai số!", font=FONT, font_size=24, color=WHITE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_geom_plane
        self.start_seg("s02_geom_plane")
        hdr2 = self.make_header("Ý nghĩa hình học của khả vi", "Phóng to mặt cong → mặt phẳng")
        b2 = left_block([
            ("• 1 biến: phóng to đường cong → TIẾP TUYẾN", 25, CYAN),
            ("• 2 biến: phóng to mặt cong → MẶT PHẲNG TIẾP XÚC", 25, EMERALD),
            ("Phương trình mặt phẳng tiếp xúc tại (x₀, y₀):", 23, GREY_B),
            ("z − z₀ = f_x(x₀, y₀)(x − x₀) + f_y(x₀, y₀)(y − y₀)", 22, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p2 = self.make_pill("Mượt theo MỌI hướng!", "Không bị nhọn, không bị gãy nếp quanh (x₀, y₀).", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_total_diff_formula
        self.start_seg("s03_total_diff_formula")
        hdr3 = self.make_header("Công thức vi phân toàn phần", "Độ lệch trên mặt phẳng tiếp xúc")
        b3 = left_block([
            ("dz  =  (∂f/∂x) · dx  +  (∂f/∂y) · dy", 28, EMERALD),
            ("• dx = Δx,  dy = Δy: bước dịch nhỏ của đầu vào", 24, WHITE),
            ("• Δz: độ thay đổi thật trên mặt cong", 24, CYAN),
            ("• dz: độ thay đổi xấp xỉ trên mặt phẳng", 24, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p3 = self.make_pill("Tổng đóng góp từng biến!", "Mỗi biến đóng góp (độ nhạy) × (độ lệch của nó).", EMERALD)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_linear_approx
        self.start_seg("s04_linear_approx")
        hdr4 = self.make_header("Xấp xỉ tuyến tính", "Tính nhẩm nhanh gần điểm đẹp (x₀, y₀)")
        b4 = left_block([
            ("f(x₀ + Δx, y₀ + Δy)", 27, CYAN),
            ("  ≈  f(x₀, y₀)  +  f_x·Δx  +  f_y·Δy", 27, EMERALD),
            ("Khi Δx, Δy đủ nhỏ:", 24, GREY_B),
            ("Sai số |Δz − dz| tiến về 0 nhanh hơn √(Δx²+Δy²)!", 23, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p4 = self.make_pill("Nền tảng của tối ưu & kỹ thuật!", "Mọi bài toán phi tuyến đều tuyến tính hóa cục bộ.", CYAN)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_cylinder_ex
        self.start_seg("s05_cylinder_ex")
        hdr5 = self.make_header("Ví dụ thực chiến: Hình trụ", "Thể tích V(r, h) = π · r² · h")
        b5 = left_block([
            ("Tính 2 đạo hàm riêng:", 25, GREY_B),
            ("• ∂V / ∂r  =  2π · r · h", 27, CYAN),
            ("• ∂V / ∂h  =  π · r²", 27, AMBER),
            ("⇒ dV  =  2π r h · dr  +  π r² · dh", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p5 = self.make_pill("Sạch sẽ chỉ trong 2 dòng!", "Giờ chia 2 vế cho V để thấy điều kỳ diệu.", EMERALD)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_relative_error
        self.start_seg("s06_relative_error")
        hdr6 = self.make_header("Sai số tương đối siêu đẹp", "Chia cả hai vế cho V = π r² h")
        b6 = left_block([
            ("dV / V  =  (2π r h dr + π r² dh) / (π r² h)", 24, WHITE),
            ("⇒ dV / V  =  2 · (dr / r)  +  (dh / h)", 29, EMERALD),
            ("• Số mũ của r là 2 ⇒ hệ số nhạy = 2!", 25, AMBER),
            ("• Số mũ của h là 1 ⇒ hệ số nhạy = 1!", 25, CYAN),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Mẹo nhớ cho hàm tích lũy thừa!", "Số mũ biến nào lớn hơn thì biến đó nhạy sai số hơn.", AMBER)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_num_check
        self.start_seg("s07_num_check")
        hdr7 = self.make_header("Áp số kiểm chứng", "Đo r và h đều sai số ±1%")
        b7 = left_block([
            ("|dr / r| ≤ 1%    •    |dh / h| ≤ 1%", 26, CYAN),
            ("Chặn sai số tối đa của thể tích:", 25, WHITE),
            ("|dV / V| ≤ 2·|dr/r| + |dh/h|", 27, AMBER),
            ("         ≤ 2(1%) + 1%  =  3%  ✓", 29, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Quyết định kỹ thuật ngay!", "Cần giảm sai số V? Hãy đo bán kính r thật chuẩn trước!", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_partial_trap
        self.start_seg("s08_partial_trap")
        hdr8 = self.make_header("Bẫy lý thuyết kinh điển!", "Có đủ f_x và f_y chưa chắc khả vi")
        b8 = left_block([
            ("f(x, y) = xy / (x² + y²)   (f(0, 0) = 0)", 25, AMBER),
            ("• Trên trục Ox, Oy: f = 0 ⇒ f_x(0,0) = f_y(0,0) = 0", 23, CYAN),
            ("• Dọc đường y = x:  f(x, x) = 1/2 ≠ 0!", 25, ROSE),
            ("⇒ Không liên tục tại (0, 0) ⇒ KHÔNG khả vi!", 25, WHITE),
        ], max_w=6.8, buff=0.38).move_to(card)
        p8 = self.make_pill("2 trục tọa độ không đủ!", "Khả vi đòi hỏi phẳng đều theo MỌI hướng đi vào điểm.", ROSE)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_c1_sufficient
        self.start_seg("s09_c1_sufficient")
        hdr9 = self.make_header("Điều kiện đủ lớp C¹", "Cách kiểm tra khả vi nhanh nhất")
        b9 = left_block([
            ("Nếu trong lân cận điểm (x₀, y₀):", 25, WHITE),
            ("1. Tồn tại cả f_x và f_y", 26, CYAN),
            ("2. Cả f_x và f_y đều LIÊN TỤC tại (x₀, y₀)", 26, AMBER),
            ("⇒ f chắc chắn KHẢ VI tại (x₀, y₀)! ✓", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Mọi hàm sơ cấp mượt đều thuộc C¹!", "Đa thức, sin, cos, eˣ đều khả vi khắp miền xác định.", EMERALD)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Vi phân toàn phần", "Tuyến tính hóa • Ước lượng sai số")
        b10 = left_block([
            ("• Khả vi = mặt phẳng tiếp xúc mượt (C¹ là đủ)", 25, CYAN),
            ("• dz = f_x·dx + f_y·dy  xấp xỉ nhanh Δz", 26, EMERALD),
            ("• Chia cho f để có sai số tương đối df/f!", 25, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
