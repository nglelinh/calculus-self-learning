"""Reel calc-1506-stokes-forms-maxwell:
Đại hợp nhất giải tích: Newton–Leibniz, Green, Stokes, Gauss dưới dạng ∫_{∂Ω} ω = ∫_Ω dω, d² = 0 và Maxwell.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1506_stokes_forms_maxwell import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1506_sfm")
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


class StokesFormsMaxwell(Scene):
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
        hero = Text("Một công thức cho\nmọi định lý giải tích", font=TITLE_FONT, font_size=42, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Newton–Leibniz, Green, Stokes & Gauss là một!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Định lý tổng quát ∫_{∂Ω} ω = ∫_Ω dω", 24, WHITE),
            ("• Đẳng thức d² = 0 & 4 phương trình Maxwell", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_master_eq")
        hdr = self.make_header("Công thức tổng quát Stokes", "Viên ngọc tối thượng của giải tích hiện đại")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với mọi đa tạp định hướng Ω có biên ∂Ω:", 25, WHITE),
            ("   ∫_{∂Ω} ω   =   ∫_Ω dω", 34, EMERALD),
            ("• ω : dạng vi phân bậc k", 24, CYAN),
            ("• dω : đạo hàm ngoài bậc k + 1", 24, AMBER),
        ], max_w=7.0, buff=0.40).move_to(card)
        pill = self.make_pill("Thông tin trên biên = Tổng biến thiên bên trong!", "Một dòng duy nhất đúng trong MỌI số chiều n!", EMERALD)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_ftc_1d", "Bậc 0 → 1: Newton–Leibniz", "Miền Ω là đoạn thẳng [a, b]", [
                ("• Biên ∂[a, b] = { +b, −a }  (hai đầu mút)", 24, CYAN),
                ("• ω = f(x)  ⇒  dω = f'(x) dx", 26, EMERALD),
                ("Công thức tổng quát rút gọn thành:", 24, WHITE),
                ("   f(b) − f(a)  =  ∫_a^b f'(x) dx", 30, AMBER),
            ], "Gốc rễ của toàn bộ giải tích!", "Đổi tích phân của đạo hàm thành hiệu hai đầu mút.", CYAN),
            ("s04_ftc_line", "Đường cong C trong ℝ² / ℝ³", "Định lý cơ bản cho tích phân đường", [
                ("• Biên ∂C = { +B, −A }  (điểm cuối trừ đầu)", 24, CYAN),
                ("• ω = φ  ⇒  dω = ∇φ · dr", 26, EMERALD),
                ("Công thức:", 24, WHITE),
                ("   φ(B) − φ(A)  =  ∫_C ∇φ · dr", 30, AMBER),
            ], "Trường thế bảo toàn: không phụ thuộc đường đi!", "Trên mọi đường cong kín C: ∮_C ∇φ · dr = 0.", EMERALD),
            ("s05_green", "Bậc 1 → 2: Định lý Green", "Miền phẳng D với đường biên kín C", [
                ("• ω = P dx + Q dy", 27, CYAN),
                ("• dω = ( ∂Q/∂x − ∂P/∂y ) dx ∧ dy", 25, EMERALD),
                ("Công thức:", 24, WHITE),
                ("   ∮_C (P dx + Q dy) = ∬_D (Q_x − P_y) dA", 25, AMBER),
            ], "Cộng các vòng xoáy siêu nhỏ = lưu lượng quanh biên!", "Các cạnh bên trong đều triệt tiêu lẫn nhau từng cặp.", CYAN),
            ("s06_stokes_3d", "Mặt cong S: Định lý Stokes", "Đưa Green lên không gian 3 chiều", [
                ("• ω = F · dr   (1-dạng dọc đường biên C = ∂S)", 24, CYAN),
                ("• dω = ( ∇ × F ) · dS   (2-dạng độ xoáy trên S)", 23, EMERALD),
                ("Công thức:", 24, WHITE),
                ("   ∮_C F · dr  =  ∬_S (∇ × F) · dS", 27, AMBER),
            ], "Chỉ phụ thuộc đường biên C, không phụ thuộc mặt S!", "Hai mặt cùng chung đường biên cho cùng thông lượng xoáy.", EMERALD),
            ("s07_gauss_div", "Bậc 2 → 3: Định lý Gauss", "Khối thể tích V với mặt kín S = ∂V", [
                ("• ω = F · dS   (2-dạng thông lượng qua mặt kín)", 23, CYAN),
                ("• dω = ( ∇ · F ) dV   (3-dạng phân kỳ trong V)", 23, EMERALD),
                ("Công thức:", 24, WHITE),
                ("   ∯_S F · dS  =  ∭_V (∇ · F) dV", 28, AMBER),
            ], "Thông lượng thoát ra = Tổng nguồn phát bên trong!", "Nền tảng của cơ học chất lưu, nhiệt học & điện từ.", AMBER),
            ("s08_d_squared", "Đẳng thức vàng: d² = 0", "Đối ngẫu với nguyên lý 'biên của biên là rỗng' ∂² = ∅", [
                ("• Trong giải tích vectơ ℝ³:", 25, WHITE),
                ("   ∇ × (∇φ)  ≡  0    (curl của gradient = 0)", 25, CYAN),
                ("   ∇ · (∇ × F)  ≡  0  (div của curl = 0)", 25, EMERALD),
                ("• Chuỗi chính xác:  f' → ∇ → ∇× → ∇· → 0", 24, AMBER),
            ], "d² = 0 là trái tim của tôpô đối đồng điều de Rham!", "Mặt cầu không có biên (∂S = ∅) nên tích phân xoáy bằng 0.", ROSE),
            ("s09_maxwell", "4 Phương trình Maxwell", "Toàn bộ ánh sáng & điện từ trường", [
                ("• Gauss điện:  ∯ E·dS = Q/ε₀  ⇔  ∇·E = ρ/ε₀", 23, CYAN),
                ("• Gauss từ:    ∯ B·dS = 0     ⇔  ∇·B = 0", 23, EMERALD),
                ("• Faraday:     ∮ E·dr = −dΦ_B/dt ⇔ ∇×E = −∂B/∂t", 21, AMBER),
                ("• Ampère:      ∮ B·dr = μ₀I + …  ⇔ ∇×B = …", 22, ROSE),
            ], "Stokes & Gauss dịch giữa cục bộ và toàn cục!", "Đỉnh cao kết hợp giải tích vectơ và vật lý hiện đại.", CYAN),
            ("s10_summary", "Đại hợp nhất Giải tích", "Bức tranh hoàn chỉnh từ 1D đến 3D", [
                ("• 1D: f(b) − f(a) = ∫ f' dx", 25, CYAN),
                ("• 2D: ∮ F·dr = ∬ (∇×F)_z dA   (Green)", 24, EMERALD),
                ("• Mặt: ∮ F·dr = ∬ (∇×F)·dS   (Stokes)", 24, AMBER),
                ("• 3D: ∯ F·dS = ∭ (∇·F) dV    (Gauss)", 24, ROSE),
            ], "Tất cả đều là một:  ∫_{∂Ω} ω = ∫_Ω dω !", "Vẻ đẹp tối giản và sâu sắc nhất của toán học.", EMERALD),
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
