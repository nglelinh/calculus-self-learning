"""Reel calc-1005-schwarz-laplacian-pde:
Ma trận Hessian, định lý Schwarz, phản ví dụ Peano, toán tử Laplace, PDE cổ điển và tách biên ảnh.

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
from vo_scripts_calc_1005_schwarz_laplacian_pde import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1005_slp")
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


class SchwarzLaplacianPDE(Scene):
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
        hero = Text("Định lý Schwarz,\nPeano & Toán tử Laplace", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đổi thứ tự đạo hàm: có lúc bằng, có lúc trái dấu!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Ma trận Hessian & trực giác sai phân kép", 24, WHITE),
            ("• 3 PDE cổ điển & tách biên ảnh bằng Laplace", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_hessian_matrix
        self.start_seg("s02_hessian_matrix")
        hdr = self.make_header("Ma trận Hessian", "4 đạo hàm riêng cấp hai của f(x, y)")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Bảng vuông 2×2 chứa độ cong theo mọi hướng:", 24, WHITE),
            ("        ┌  f_xx   f_xy  ┐", 30, CYAN),
            ("H(f) =  │               │", 30, CYAN),
            ("        └  f_yx   f_yy  ┘", 30, CYAN),
            ("Câu hỏi lớn:  f_xy  có luôn bằng  f_yx ?", 25, AMBER),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill = self.make_pill("Nền tảng của cực trị đa biến & tối ưu bậc 2!", "Ma trận H cũng quyết định điểm yên ngựa, cực đại hay cực tiểu.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_schwarz_theorem
        self.start_seg("s03_schwarz_theorem")
        hdr2 = self.make_header("Định lý Schwarz (Clairaut)", "Điều kiện để ma trận Hessian đối xứng")
        body2 = left_block([
            ("Giả sử trên một lân cận quanh (a, b):", 25, WHITE),
            ("• Các đạo hàm  f_x, f_y, f_xy, f_yx  tồn tại", 24, CYAN),
            ("• Và  f_xy, f_yx  LIÊN TỤC tại (a, b)", 25, AMBER),
            ("⇒   f_xy(a, b)  =  f_yx(a, b)  (H đối xứng ✓)", 27, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Với hàm lớp C², thứ tự không quan trọng!", "Hầu hết hàm sơ cấp ở miền xác định đều thỏa mãn Schwarz.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_intuition
        self.start_seg("s04_intuition")
        hdr2 = self.make_header("Trực giác sai phân kép", "Đo độ xoắn trên hình vuông nhỏ cạnh h")
        body2 = left_block([
            ("Xét 4 góc quanh (a, b): (+,+), (+,−), (−,+), (−,−)", 23, WHITE),
            ("Δ = f(a+h, b+h) − f(a+h, b) − f(a, b+h) + f(a, b)", 22, CYAN),
            ("• Chia cho h²:  Δ / h²  ≈  f_xy(a, b)", 26, AMBER),
            ("• Cũng chính là:  Δ / h²  ≈  f_yx(a, b)!", 26, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Độ xoắn của góc yên ngựa là bất biến!", "Chỉ khi hàm có 'nếp gãy xoắn' lạ tại gốc mới lệch nhau.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_peano_counter
        self.start_seg("s05_peano_counter")
        hdr2 = self.make_header("Phản ví dụ của Peano", "Khi giả thiết liên tục bị phá vỡ")
        body2 = left_block([
            ("Xét hàm hai biến nổi tiếng:", 25, WHITE),
            ("f(x, y) = xy · (x² − y²) / (x² + y²)   khi (x,y) ≠ (0,0)", 22, CYAN),
            ("f(0, 0) = 0", 27, AMBER),
            ("• Dọc hai trục:  f(x, 0) = 0  và  f(0, y) = 0", 24, EMERALD),
            ("• Hàm liên tục và có đủ f_x, f_y tại mọi nơi!", 24, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Nhìn qua tưởng rất trơn tru...", "Nhưng quanh gốc tọa độ, độ xoắn thay đổi rất gắt!", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_peano_result
        self.start_seg("s06_peano_result")
        hdr2 = self.make_header("Trái dấu ngay tại (0, 0)!", "Bằng chứng đanh thép cho điều kiện Schwarz")
        body2 = left_block([
            ("• Trên trục y:  f_x(0, y) = −y   ⇒  f_xy(0, 0) = −1", 25, ROSE),
            ("• Trên trục x:  f_y(x, 0) = +x   ⇒  f_yx(0, 0) = +1", 25, EMERALD),
            ("⇒   f_xy(0, 0) = −1   ≠   +1 = f_yx(0, 0) !", 27, AMBER),
            ("Lý do: f_xy và f_yx KHÔNG liên tục tại (0, 0).", 24, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Định lý toán học cần đúng giả thiết!", "Đổi thứ tự lấy đạo hàm mà quên kiểm tra liên tục sẽ sập bẫy.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_laplacian
        self.start_seg("s07_laplacian")
        hdr2 = self.make_header("Toán tử Laplace (Δf)", "Vết của ma trận Hessian")
        body2 = left_block([
            ("Cộng hai phần tử trên đường chéo chính:", 25, WHITE),
            ("Δf  =  ∇²f  =  f_xx + f_yy  =  tr(H)", 29, EMERALD),
            ("• Δf > 0: điểm thấp hơn trung bình xung quanh", 24, CYAN),
            ("• Δf < 0: điểm cao hơn trung bình xung quanh", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hàm điều hòa (Δf = 0) cân bằng tuyệt đối!", "Màng xà phòng căng trên khung dây chính là nghiệm của Δu = 0.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_classic_pdes
        self.start_seg("s08_classic_pdes")
        hdr2 = self.make_header("Ba PDE trụ cột của vật lý", "Toàn bộ viết bằng đạo hàm cấp hai")
        body2 = left_block([
            ("• Phương trình Laplace (trạng thái cân bằng):", 23, WHITE),
            ("  u_xx + u_yy = 0", 27, EMERALD),
            ("• Phương trình Nhiệt (khuếch tán theo t):", 23, WHITE),
            ("  u_t = α · (u_xx + u_yy)", 27, AMBER),
            ("• Phương trình Sóng (dao động lan truyền):", 23, WHITE),
            ("  u_tt = c² · (u_xx + u_yy)", 27, CYAN),
        ], max_w=7.0, buff=0.22).move_to(card)
        pill2 = self.make_pill("Ngôn ngữ chung của điện từ, nhiệt & âm thanh!", "Tất cả đều khởi nguồn từ đạo hàm riêng cấp hai.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_edge_detection
        self.start_seg("s09_edge_detection")
        hdr2 = self.make_header("Laplace trong xử lý ảnh", "Tách đường biên sắc nét trong 1 tích chập")
        body2 = left_block([
            ("Mặt nạ (kernel) Laplace rời rạc 3×3:", 25, WHITE),
            ("        ┌  0   1   0  ┐", 28, CYAN),
            ("K  =    │  1  −4   1  │", 28, AMBER),
            ("        └  0   1   0  ┘", 28, CYAN),
            ("• Vùng phẳng: 1+1+1+1−4 = 0 (tối đen)", 24, WHITE),
            ("• Đường biên: biến thiên mạnh ⇒ bật sáng! ✓", 24, EMERALD),
        ], max_w=7.0, buff=0.22).move_to(card)
        pill2 = self.make_pill("Đạo hàm rời rạc = phép tích chập ảnh!", "Cùng một toán tử Laplace từ vật lý lý thuyết đến thị giác máy tính.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt kiến thức cốt lõi", "Đạo hàm riêng cấp hai & ứng dụng")
        body2 = left_block([
            ("• Hessian H: gom 4 đạo hàm cấp hai.", 25, CYAN),
            ("• Schwarz: f_xy, f_yx liên tục ⇒ đối xứng.", 25, EMERALD),
            ("• Peano: f_xy(0,0) = −1 ≠ +1 = f_yx(0,0).", 25, ROSE),
            ("• Laplace Δf = f_xx + f_yy: PDE & tách biên ảnh.", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nắm vững điều kiện trước khi hoán đổi!", "Giải tích đa biến kết nối chặt chẽ lý thuyết và công nghệ.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
