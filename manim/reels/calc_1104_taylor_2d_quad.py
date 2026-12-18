"""Reel calc-1104-taylor-2d-quad:
Công thức Taylor nhiều biến — xấp xỉ bậc 1, bậc 2 dạng Hessian và liên hệ cực trị.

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
from vo_scripts_calc_1104_taylor_2d_quad import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1104_t2d")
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


class Taylor2DQuad(Scene):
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
        hero = Text("Taylor\nnhiều biến", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Từ mặt phẳng tiếp xúc đến độ cong Hessian!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("f(a + h) ≈ f(a) + ∇f(a)ᵀh + ½ hᵀH(a)h", font=FONT, font_size=26, color=EMERALD)
        h2 = Text("Hiểu 1 dòng này = nắm trọn cực trị & tối ưu!", font=FONT, font_size=24, color=WHITE)
        fitw(h1, 7.1)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.26).move_to(hook_card)
        self.play(FadeIn(hero, shift=UP * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        card = self.make_card()

        # s02_recall_1d
        self.start_seg("s02_recall_1d")
        hdr2 = self.make_header("Nhớ lại Taylor 1 biến", "Bộ khung giữ nguyên khi lên nhiều chiều")
        b2 = left_block([
            ("f(a + h)  ≈  f(a)  +  f′(a) · h  +  ½ f″(a) · h²", 25, CYAN),
            ("• f(a): độ cao tại điểm gốc", 25, WHITE),
            ("• f′(a)·h: độ nghiêng bậc 1", 25, AMBER),
            ("• ½ f″(a)·h²: độ cong bậc 2", 25, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(card)
        p2 = self.make_pill("Lên n biến chỉ đổi sang vectơ!", "f′ → ∇f  •  f″ → ma trận Hessian H.", CYAN)
        self.play(FadeIn(hdr2), FadeIn(card), FadeIn(b2), FadeIn(p2), run_time=1.6)
        self.end_seg()

        # s03_taylor_2d_order1
        self.start_seg("s03_taylor_2d_order1")
        hdr3 = self.make_header("Xấp xỉ bậc 1 (2 biến)", "Mặt phẳng tiếp xúc nghiêng")
        b3 = left_block([
            ("f(a + h)  ≈  f(a)  +  ∇f(a)ᵀ · h", 29, CYAN),
            ("Với h = (Δx, Δy):", 24, GREY_B),
            ("= f(a) + f_x(a)·Δx + f_y(a)·Δy", 27, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        p3 = self.make_pill("Chính là vi phân toàn phần!", "Đúng mặt phẳng tiếp xúc đi qua điểm (a, f(a)).", AMBER)
        self.play(ReplacementTransform(hdr2, hdr3), ReplacementTransform(b2, b3), ReplacementTransform(p2, p3), run_time=1.5)
        self.end_seg()

        # s04_taylor_2d_order2
        self.start_seg("s04_taylor_2d_order2")
        hdr4 = self.make_header("Xấp xỉ bậc 2 (2 biến)", "Thêm độ cong nhờ ma trận Hessian")
        b4 = left_block([
            ("f(a + h) ≈ f(a) + ∇f(a)ᵀh + ½ hᵀ H(a) h", 25, EMERALD),
            ("Trong đó ma trận Hessian 2×2:", 24, GREY_B),
            ("      [  f_xx    f_xy  ]", 27, CYAN),
            ("H  =  [  f_yx    f_yy  ]", 27, CYAN),
        ], max_w=6.8, buff=0.38).move_to(card)
        p4 = self.make_pill("Mô phỏng mặt cong cực sát!", "Biến mọi mặt mượt thành paraboloid / yên ngựa.", EMERALD)
        self.play(ReplacementTransform(hdr3, hdr4), ReplacementTransform(b3, b4), ReplacementTransform(p3, p4), run_time=1.5)
        self.end_seg()

        # s05_expand_xy
        self.start_seg("s05_expand_xy")
        hdr5 = self.make_header("Khai triển dạng toàn phương", "Đừng quên hệ số 2 ở số hạng chéo!")
        b5 = left_block([
            ("hᵀ H h  =", 26, GREY_B),
            ("  f_xx · Δx²  +  2 f_xy · ΔxΔy  +  f_yy · Δy²", 24, AMBER),
            ("Khi nhân với ½ ở phía trước:", 24, GREY_B),
            ("  ½ f_xx Δx²  +  f_xy ΔxΔy  +  ½ f_yy Δy²", 24, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(card)
        p5 = self.make_pill("Chú ý nhân ½ đúng!", "Số hạng chéo sau khi nhân ½ chỉ còn hệ số 1!", ROSE)
        self.play(ReplacementTransform(hdr4, hdr5), ReplacementTransform(b4, b5), ReplacementTransform(p4, p5), run_time=1.5)
        self.end_seg()

        # s06_why_factor2
        self.start_seg("s06_why_factor2")
        hdr6 = self.make_header("Tại sao xuất hiện số 2?", "Nhờ định lý Schwarz (đối xứng)")
        b6 = left_block([
            ("Nhân ma trận đủ 4 phần tử:", 25, WHITE),
            ("f_xx Δx² + f_xy ΔxΔy + f_yx ΔyΔx + f_yy Δy²", 22, CYAN),
            ("Vì f ∈ C² nên f_xy = f_yx (Schwarz):", 25, AMBER),
            ("⇒ f_xy ΔxΔy + f_yx ΔyΔx = 2 f_xy ΔxΔy ✓", 24, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p6 = self.make_pill("Ma trận Hessian đối xứng!", "Nhờ vậy trị riêng đều thực và rất dễ phân tích.", CYAN)
        self.play(ReplacementTransform(hdr5, hdr6), ReplacementTransform(b5, b6), ReplacementTransform(p5, p6), run_time=1.5)
        self.end_seg()

        # s07_example_exp
        self.start_seg("s07_example_exp")
        hdr7 = self.make_header("Ví dụ: f(x, y) = eˣ cos y", "Khai triển bậc 2 tại gốc (0, 0)")
        b7 = left_block([
            ("• f(0, 0) = 1", 25, WHITE),
            ("• f_x(0,0) = 1,   f_y(0,0) = 0", 25, CYAN),
            ("• f_xx(0,0) = 1,  f_xy(0,0) = 0,  f_yy(0,0) = −1", 24, AMBER),
            ("⇒ f(x, y) ≈ 1 + x + ½(x² − y²)  ✓", 27, EMERALD),
        ], max_w=6.8, buff=0.40).move_to(card)
        p7 = self.make_pill("Gần (0, 0) tính siêu nhanh!", "Hoàn toàn khớp với eˣ ≈ 1+x+x²/2 nhân cos y ≈ 1−y²/2.", EMERALD)
        self.play(ReplacementTransform(hdr6, hdr7), ReplacementTransform(b6, b7), ReplacementTransform(p6, p7), run_time=1.5)
        self.end_seg()

        # s08_saddle_seen
        self.start_seg("s08_saddle_seen")
        hdr8 = self.make_header("Nhìn bậc 2 thấy hình dáng", "Dạng ½(x² − y²) quanh gốc")
        b8 = left_block([
            ("• Dọc trục x (y = 0):  + ½ x²  (cong LÊN ∪)", 25, EMERALD),
            ("• Dọc trục y (x = 0):  − ½ y²  (cong XUỐNG ∩)", 25, ROSE),
            ("⇒ Phần bậc 2 tạo hình CHIẾC YÊN NGỰA!", 26, AMBER),
        ], max_w=6.8, buff=0.48).move_to(card)
        p8 = self.make_pill("Trực giác giải tích 3D!", "Chỉ cần nhìn dấu trước x² và y² để đọc địa hình.", AMBER)
        self.play(ReplacementTransform(hdr7, hdr8), ReplacementTransform(b7, b8), ReplacementTransform(p7, p8), run_time=1.4)
        self.end_seg()

        # s09_extrema_link
        self.start_seg("s09_extrema_link")
        hdr9 = self.make_header("Cội nguồn kiểm tra cực trị", "Khi đứng tại điểm dừng ∇f(a) = 0")
        b9 = left_block([
            ("f(a + h) − f(a)  ≈  0  +  ½ hᵀ H(a) h", 27, CYAN),
            ("• H xác định dương ⇒ đáy bát (CỰC TIỂU)", 25, EMERALD),
            ("• H xác định âm    ⇒ đỉnh vòm (CỰC ĐẠI)", 25, ROSE),
            ("• H bất định       ⇒ điểm YÊN NGỰA!", 25, AMBER),
        ], max_w=6.8, buff=0.40).move_to(card)
        p9 = self.make_pill("Mọi định lý khớp vào nhau!", "Taylor bậc 2 là cầu nối giữa vi phân và tối ưu hóa.", CYAN)
        self.play(ReplacementTransform(hdr8, hdr9), ReplacementTransform(b8, b9), ReplacementTransform(p8, p9), run_time=1.4)
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        self.play(FadeOut(VGroup(p9)), run_time=0.6)
        hdr10 = self.make_header("Tổng kết Taylor nhiều biến", "Đẹp • Gọn • Nền tảng của Tối ưu")
        b10 = left_block([
            ("• Bậc 1: ∇f(a)ᵀh (mặt phẳng tiếp xúc)", 26, CYAN),
            ("• Bậc 2: ½ hᵀH(a)h (nhớ 2 f_xy do Schwarz!)", 25, AMBER),
            ("• Tại ∇f = 0, dấu của Hessian chốt cực trị!", 26, EMERALD),
        ], max_w=6.8, buff=0.48).move_to(card)
        self.play(ReplacementTransform(hdr9, hdr10), ReplacementTransform(b9, b10), run_time=1.4)
        self.end_seg(pad=self._auto_pad + 0.5)
        if float(self.renderer.time) < 183.0:
            self.wait(183.0 - float(self.renderer.time))

        self._save_cues()
        self.wait(1.0)
