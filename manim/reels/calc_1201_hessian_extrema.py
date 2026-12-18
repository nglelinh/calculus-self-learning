"""Reel calc-1201-hessian-extrema:
Cực trị hàm hai biến: Phân loại bằng biệt thức Hessian D.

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
from vo_scripts_calc_1201_hessian_extrema import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1201_hes")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification for f(x,y) = x³ + y³ − 3xy
def hess_d(x: float, y: float) -> float:
    fxx, fyy, fxy = 6 * x, 6 * y, -3
    return fxx * fyy - fxy * fxy

assert hess_d(0, 0) == -9
assert hess_d(1, 1) == 27


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class HessianExtrema(Scene):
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

    def end_seg(self, pad: float = 6.2):
        elapsed = float(self.renderer.time) - self._seg_start
        rem = (self._seg_dur + pad) - elapsed
        if rem > 0.05:
            self.wait(rem)

    def _save_cues(self):
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        CUES_OUT_PATH.write_text(json.dumps(self._cues, indent=2, ensure_ascii=False), encoding="utf-8")

    def make_header(self, title_str: str, sub_str: str):
        t = Text(title_str, font=TITLE_FONT, font_size=38, color=WHITE)
        fitw(t, 7.6)
        t.move_to([0, 6.45, 0])
        s = Text(sub_str, font=FONT, font_size=24, color=AMBER)
        fitw(s, 7.8)
        s.move_to([0, 5.75, 0])
        return VGroup(t, s)

    def make_badge(self, line1: str, line2: str, color=CYAN):
        box = RoundedRectangle(
            corner_radius=0.22, width=7.9, height=1.55,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=color, stroke_width=2.5,
        ).move_to([0, -3.55, 0])
        t1 = Text(line1, font=FONT, font_size=27, color=color)
        fitw(t1, 7.3)
        t2 = Text(line2, font=FONT, font_size=21, color=WHITE)
        fitw(t2, 7.3)
        grp = VGroup(t1, t2).arrange(DOWN, buff=0.14).move_to(box.get_center())
        grp.set_z_index(30)
        return VGroup(box, grp)

    def construct(self):
        add_bg(self)
        self._load_timeline()

        wm = Text("Giải tích", font=FONT, font_size=20, color=WHITE).set_opacity(0.35)
        wm.move_to([3.55, 7.45, 0])
        self.add(wm)

        panel = RoundedRectangle(
            corner_radius=0.26, width=7.9, height=5.8,
            fill_color="#0b1020", fill_opacity=0.82,
            stroke_color="#2a3554", stroke_width=2.0,
        ).move_to([0, 1.45, 0])

        # ---- s01_hook ----
        self.start_seg("s01_hook")
        h_title = Text("Cực trị 2 biến &\nTiêu chuẩn Hessian", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Đáy bát, đỉnh vòm hay điểm yên ngựa?", font=FONT, font_size=26, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("D = fₓₓ · fᵧᵧ − (fₓᵧ)²", font=FONT, font_size=34, color=CYAN)
        h_f2 = Text("Phân loại mọi điểm dừng trên mặt cong 3D!", font=FONT, font_size=24, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_crit_point ----
        self.start_seg("s02_crit_point")
        header = self.make_header("Bước 1: Tìm điểm dừng", "Mặt phẳng tiếp xúc nằm ngang hoàn toàn")
        cp = VGroup(
            Text("∇f(x, y)  =  (0, 0)", font=FONT, font_size=34, color=CYAN),
            Text("⇔   fₓ(x, y) = 0   và   fᵧ(x, y) = 0", font=FONT, font_size=30, color=AMBER),
            Text("Ứng viên cho cực đại, cực tiểu hoặc yên ngựa!", font=FONT, font_size=24, color=WHITE),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in cp:
            fitw(row, 7.1)
        badge = self.make_badge("Cả 2 độ dốc phải bằng 0", "Chỉ cần 1 trục còn nghiêng thì quả bóng sẽ lăn tiếp!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(cp), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_hessian_d ----
        self.start_seg("s03_hessian_d")
        hdr2 = self.make_header("Bước 2: Biệt thức Hessian D", "Định thức của ma trận đạo hàm cấp 2")
        hd = VGroup(
            Text("H  =  [  fₓₓ    fₓᵧ  ]", font=FONT, font_size=32, color=CYAN),
            Text("        [  fₓᵧ    fᵧᵧ  ]", font=FONT, font_size=32, color=CYAN),
            Text("D  =  det(H)  =  fₓₓ · fᵧᵧ  −  (fₓᵧ)²", font=FONT, font_size=30, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in hd:
            fitw(row, 7.1)
        b2 = self.make_badge("Tích độ cong trừ bình phương vặn chéo", "Chính là thước đo bản chất hình học tại điểm dừng.", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(cp), FadeIn(hd), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_three_cases ----
        self.start_seg("s04_three_cases")
        hdr3 = self.make_header("Bảng phân loại 4 trường hợp", "Nhìn D trước, rồi mới nhìn dấu fₓₓ")
        tb = left_block([
            ("•  D > 0  và  fₓₓ > 0  ⇒  CỰC TIỂU (đáy bát)", 26, EMERALD),
            ("•  D > 0  và  fₓₓ < 0  ⇒  CỰC ĐẠI (đỉnh vòm)", 26, CYAN),
            ("•  D < 0               ⇒  YÊN NGỰA", 26, ROSE),
            ("•  D = 0               ⇒  Chưa kết luận được!", 26, AMBER),
        ], max_w=7.1, buff=0.40).move_to([0, 1.5, 0])
        b3 = self.make_badge("D > 0: cùng chiều cong", "D < 0: hai hướng cong ngược nhau ⇒ yên ngựa!", AMBER)
        self.play(ReplacementTransform(header, hdr3), FadeOut(hd), FadeIn(tb), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_mixed_why ----
        self.start_seg("s05_mixed_why")
        hdr4 = self.make_header("Vì sao có số hạng −(fₓᵧ)²?", "Cái bẫy của sự vặn chéo theo đường 45°")
        mw = left_block([
            ("•  Trục x cong lên (fₓₓ > 0)", 28, EMERALD),
            ("•  Trục y cong lên (fᵧᵧ > 0)", 28, EMERALD),
            ("•  Nhưng nếu (fₓᵧ)² > fₓₓfᵧᵧ ⇒ D < 0!", 27, ROSE),
            ("⇒  Hướng chéo vẫn sụp thành YÊN NGỰA!", 27, AMBER),
        ], max_w=7.1, buff=0.40).move_to([0, 1.5, 0])
        b4 = self.make_badge("Chỉ kiểm tra fₓₓ, fᵧᵧ là CHƯA ĐỦ!", "Đạo hàm hỗn hợp fₓᵧ bắt được độ vặn chéo.", ROSE)
        self.play(ReplacementTransform(header, hdr4), FadeOut(tb), FadeIn(mw), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_example_fn ----
        self.start_seg("s06_example_fn")
        hdr5 = self.make_header("Ví dụ: f(x, y) = x³ + y³ − 3xy", "Giải hệ phương trình điểm dừng")
        ex_f = VGroup(
            Text("fₓ = 3x² − 3y = 0   ⇒   y = x²", font=FONT, font_size=30, color=CYAN),
            Text("fᵧ = 3y² − 3x = 0   ⇒   x = y²", font=FONT, font_size=30, color=VIOLET),
            Text("⇒  x⁴ − x = 0   ⇒   x(x³ − 1) = 0", font=FONT, font_size=30, color=AMBER),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in ex_f:
            fitw(row, 7.1)
        b5 = self.make_badge("Hai nghiệm thực: x = 0 và x = 1", "Tương ứng hai điểm dừng (0, 0) và (1, 1)!", CYAN)
        self.play(ReplacementTransform(header, hdr5), FadeOut(mw), FadeIn(ex_f), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_two_pts ----
        self.start_seg("s07_two_pts")
        hdr6 = self.make_header("Tính đạo hàm cấp hai", "Chuẩn bị sẵn 3 biểu thức cho Hessian")
        d2 = left_block([
            ("•  fₓₓ(x, y)  =  6x", 31, CYAN),
            ("•  fᵧᵧ(x, y)  =  6y", 31, VIOLET),
            ("•  fₓᵧ(x, y)  =  −3   (hằng số!)", 31, AMBER),
            ("⇒  D(x, y)  =  36xy − 9", 32, EMERALD),
        ], max_w=7.0, buff=0.42).move_to([0, 1.5, 0])
        b6 = self.make_badge("Thay lần lượt (0, 0) và (1, 1)", "Xem hai điểm dừng này có bản chất trái ngược nhau!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(ex_f), FadeIn(d2), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_pt_origin ----
        self.start_seg("s08_pt_origin")
        hdr7 = self.make_header("Điểm dừng 1: (0, 0)", "Hai hướng cong ngược chiều nhau")
        p0 = VGroup(
            Text("fₓₓ = 0   •   fᵧᵧ = 0   •   fₓᵧ = −3", font=FONT, font_size=28, color=WHITE),
            Text("D(0, 0)  =  0·0 − (−3)²  =  −9  <  0", font=FONT, font_size=31, color=ROSE),
            Text("⇒  ĐIỂM YÊN NGỰA!", font=FONT, font_size=36, color=ROSE),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in p0:
            fitw(row, 7.1)
        b7 = self.make_badge("Kết luận tại (0, 0): Yên ngựa", "D < 0 không cần xét thêm dấu fₓₓ!", ROSE)
        self.play(ReplacementTransform(header, hdr7), FadeOut(d2), FadeIn(p0), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_pt_one ----
        self.start_seg("s09_pt_one")
        hdr8 = self.make_header("Điểm dừng 2: (1, 1)", "Mặt cong ôm lên đều quanh đáy")
        p1 = VGroup(
            Text("fₓₓ = 6   •   fᵧᵧ = 6   •   fₓᵧ = −3", font=FONT, font_size=28, color=WHITE),
            Text("D(1, 1)  =  6·6 − (−3)²  =  27  >  0", font=FONT, font_size=31, color=EMERALD),
            Text("Vì fₓₓ = 6 > 0  ⇒  CỰC TIỂU (f = −1)!", font=FONT, font_size=29, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in p1:
            fitw(row, 7.1)
        b8 = self.make_badge("Kết luận tại (1, 1): Cực tiểu!", "Giá trị cực tiểu địa phương: f(1, 1) = 1 + 1 − 3 = −1.", EMERALD)
        self.play(ReplacementTransform(header, hdr8), FadeOut(p0), FadeIn(p1), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(p1), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Hessian", "Phân loại cực trị hàm hai biến")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("1. Giải ∇f = (0, 0) tìm điểm dừng", 27, WHITE),
            ("2. Tính D = fₓₓ fᵧᵧ − (fₓᵧ)²", 27, CYAN),
            ("3. D>0: cực trị  |  D<0: yên ngựa  |  D=0: xét thêm", 24, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
