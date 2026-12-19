"""Reel calc-1503-flux-mobius-gauss:
Tích phân mặt loại hai (thông lượng), định hướng mặt, dải Möbius không định hướng được và định luật Gauss.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1503_flux_mobius_gauss import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1503_fmg")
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


class FluxMobiusGauss(Scene):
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
        self._cues.append({"id": seg_id, "start": t, "end": round(t + dur, 3), "vtt": self._vtt_map.get(seg_id, "")})
        self._seg_start = t
        self._seg_dur = dur

    def end_seg(self, pad: float | None = None):
        p = self._auto_pad if pad is None else pad
        rem = (self._seg_dur + p) - (float(self.renderer.time) - self._seg_start)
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
        return VGroup(box, VGroup(m, s).arrange(DOWN, buff=0.14).move_to(box))

    def construct(self):
        self._load_timeline()
        add_bg(self)
        self.add(Text("Giải tích", font=FONT, font_size=20, color=GREY_B, opacity=0.45).to_corner(UR, buff=0.42))

        self.start_seg("s01_hook")
        hero = Text("Thông lượng,\nMöbius & Định luật Gauss", font=TITLE_FONT, font_size=42, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đo dòng chảy xuyên mặt — và bề mặt 1 phía kỳ lạ!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Định hướng mặt & công thức thông lượng F · dS", 24, WHITE),
            ("• Dải Möbius & định luật Gauss q / ε₀", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_orientation")
        hdr = self.make_header("Định hướng bề mặt", "Cần thiết để biết đâu là 'chảy ra'")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Chọn trường pháp tuyến đơn vị n(x, y, z):", 25, WHITE),
            ("• |n| = 1  và biến thiên liên tục trên toàn mặt S.", 24, CYAN),
            ("• Mặt kín (cầu, hộp, xuyến): n hướng RA NGOÀI.", 24, EMERALD),
            ("• Mặt hở: chỉ rõ hướng lên / hướng xuống.", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Mỗi mặt định hướng được có đúng 2 mặt!", "Chọn n hay −n quyết định dấu của thông lượng.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_flux_def", "Thông lượng trường vectơ", "Lưu lượng vuông góc xuyên qua mặt S", [
                ("Ký hiệu:  dS = n dS  (vectơ diện tích)", 25, WHITE),
                ("  Φ  =  ∬_S F · n dS  =  ∬_S F · dS", 29, CYAN),
                ("• F · n > 0: dòng chảy cùng chiều n (+)", 24, EMERALD),
                ("• F · n = 0: dòng trượt song song bề mặt (0)", 24, AMBER),
            ], "Gồm: lưu lượng nước, thông lượng điện & từ!", "Một trong những khái niệm trung tâm nhất của vật lý.", EMERALD),
            ("s04_cancel_norm", "Phép khử căn bậc hai", "Vì sao thông lượng dễ tính hơn tích phân loại một?", [
                ("Thay n = (r_u × r_v) / |r_u × r_v|  và  dS = |r_u × r_v| dudv:", 21, WHITE),
                ("  F · n dS  =  F · (r_u × r_v) du dv !", 28, EMERALD),
                ("• Độ dài |r_u × r_v| ở tử và mẫu triệt tiêu nhau!", 24, CYAN),
                ("• Luôn kiểm tra hướng của r_u × r_v khớp với n!", 23, ROSE),
            ], "Không phải tính căn bậc hai phức tạp!", "Chỉ cần tích vô hướng và tích có hướng cơ bản.", EMERALD),
            ("s05_graph_flux", "Trường hợp đồ thị z = g(x, y)", "Cho trường vectơ F = (P, Q, R)", [
                ("Định hướng hướng LÊN trên (thành phần z > 0):", 24, WHITE),
                ("  r_x × r_y  =  ( −g_x,  −g_y,  1 )", 28, CYAN),
                ("Nhân vô hướng với F = (P, Q, R):", 24, EMERALD),
                ("  Φ  =  ∬_D ( −P g_x − Q g_y + R ) dx dy", 25, AMBER),
            ], "Nhớ kiểm tra chiều: z > 0 là lên, z < 0 là xuống!", "Nếu đề yêu cầu hướng xuống thì nhân toàn bộ với (−1).", CYAN),
            ("s06_flip_sign", "Quy tắc đổi dấu", "Bẫy sai dấu kinh điển trong bài thi", [
                ("Đảo ngược hướng pháp tuyến:   n  →  −n", 26, ROSE),
                ("  ∬_S F · (−n) dS  =  − ∬_S F · n dS", 27, AMBER),
                ("• Thông lượng đổi từ +Φ thành −Φ!", 25, WHITE),
                ("• Luôn gạch chân từ 'hướng ra' hay 'hướng vào'!", 23, CYAN),
            ], "Sai 1 dấu (−) là mất trọn điểm!", "Thử kiểm tra trực giác tại 1 điểm dễ như cực Bắc.", ROSE),
            ("s07_mobius", "Nghịch lý dải Möbius", "Bề mặt không có 'trong' hay 'ngoài'", [
                ("Cách làm: cắt 1 băng giấy, xoắn 180°, dán lại:", 23, WHITE),
                ("• Chỉ có đúng 1 MẶT và 1 BIÊN duy nhất!", 25, ROSE),
                ("• Trượt pháp tuyến n quanh 1 vòng kín:", 24, CYAN),
                ("  n quay về đúng vị trí nhưng đổi thành −n!", 25, AMBER),
            ], "Không thể định nghĩa thông lượng trên Möbius!", "Vì không tồn tại trường pháp tuyến đơn vị liên tục.", ROSE),
            ("s08_gauss_point", "Định luật Gauss (mặt cầu)", "Điện tích điểm q đặt tại gốc tọa độ", [
                ("Điện trường:   E = (q / 4πε₀) · r / |r|³", 25, CYAN),
                ("• Trên mặt cầu bán kính R:  E · n = q / (4πε₀ R²)", 23, WHITE),
                ("• Nhân diện tích mặt cầu  4π R²:", 24, EMERALD),
                ("  Φ_E  =  q / ε₀   (R² triệt tiêu hoàn toàn!)", 26, AMBER),
            ], "Thông lượng độc lập hoàn toàn với bán kính R!", "Mặt cầu to gấp 1000 lần vẫn hứng đúng bằng ấy đường sức.", AMBER),
            ("s09_gauss_any", "Gauss cho mặt kín bất kỳ", "Không cần phải là hình cầu tròn trịa", [
                ("Dù S là hình hộp, elipsoid hay méo mó tùy ý:", 24, WHITE),
                ("• Nếu q nằm TRONG S:   ∯_S E · dS = q / ε₀", 26, EMERALD),
                ("• Nếu q nằm NGOÀI S:   ∯_S E · dS = 0", 26, CYAN),
                ("• Nhiều điện tích: lấy tổng Q_trong / ε₀!", 25, AMBER),
            ], "Nền tảng của phương trình Maxwell số 1!", "Kết nối thẳng sang định lý phân kỳ (Divergence Theorem).", EMERALD),
            ("s10_summary", "Tổng kết thông lượng", "4 điểm chốt", [
                ("• Φ = ∬_S F · n dS = ±∬_D F · (r_u × r_v) dudv.", 23, CYAN),
                ("• Đảo chiều pháp tuyến ⇒ thông lượng đổi dấu.", 24, ROSE),
                ("• Dải Möbius 1 phía ⇒ không định hướng được.", 24, AMBER),
                ("• Định luật Gauss: ∯ E · dS = Q_trong / ε₀.", 25, EMERALD),
            ], "Mảnh ghép cuối trước Đại hợp nhất Stokes!", "Tất cả định lý giải tích sắp gộp về một công thức duy nhất.", EMERALD),
        ]
        for sid, title, sub_s, lines, p_main, p_sub, p_col in slides:
            self.start_seg(sid)
            hdr2 = self.make_header(title, sub_s)
            body2 = left_block(lines, max_w=7.0, buff=0.38).move_to(card)
            pill2 = self.make_pill(p_main, p_sub, p_col)
            self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.45)
            hdr, body, pill = hdr2, body2, pill2
            self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
