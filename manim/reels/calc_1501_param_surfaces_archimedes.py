"""Reel calc-1501-param-surfaces-archimedes:
Mặt tham số, phần tử diện tích |r_u × r_v|, mặt cầu, mặt xuyến, paraboloid và định lý đới cầu Archimedes.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1501_param_surfaces_archimedes import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1501_psa")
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


class ParamSurfacesArchimedes(Scene):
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
        hero = Text("Mặt tham số &\nĐịnh lý đới cầu", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Hai lát cầu cùng chiều cao luôn cùng diện tích!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Phần tử diện tích mặt cong |r_u × r_v| du dv", 24, WHITE),
            ("• Mặt cầu, mặt xuyến, paraboloid & Archimedes", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_param_def")
        hdr = self.make_header("Mặt tham số r(u, v)", "Uốn một miền phẳng thành bề mặt 3D")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Ánh xạ từ miền tham số D ⊂ ℝ² vào ℝ³:", 25, WHITE),
            ("  r(u, v) = ( x(u, v), y(u, v), z(u, v) )", 26, CYAN),
            ("• Đường u = const, v = const tạo lưới tọa độ", 24, EMERALD),
            ("• Diễn tả dễ dàng mặt kín như cầu & xuyến!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("1 tham số = đường • 2 tham số = mặt!", "Hai đạo hàm riêng r_u và r_v căng mặt phẳng tiếp xúc.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_cross_element", "Phần tử diện tích dS", "Ô chữ nhật nhỏ uốn thành hình bình hành", [
                ("Hai cạnh vi phân trên mặt cong:", 25, WHITE),
                ("  r_u du   và   r_v dv", 28, CYAN),
                ("Diện tích mảnh bề mặt vi phân:", 24, EMERALD),
                ("  dS  =  | r_u × r_v | du dv", 30, AMBER),
            ], "Tổng diện tích: S = ∬_D |r_u × r_v| du dv!", "Vectơ n = r_u × r_v đồng thời vuông góc với mặt.", EMERALD),
            ("s04_graph_special", "Trường hợp đồ thị z = f(x, y)", "Chọn luôn tham số u = x, v = y", [
                ("Đạo hàm riêng theo x và y:", 25, WHITE),
                ("  r_x = (1, 0, f_x),   r_y = (0, 1, f_y)", 25, CYAN),
                ("Tích có hướng:   r_x × r_y = (−f_x, −f_y, 1)", 24, EMERALD),
                ("  ⇒  dS = √( 1 + f_x² + f_y² ) dx dy", 27, AMBER),
            ], "Độ dốc ∇f càng lớn ⇒ diện tích càng giãn!", "Cân bằng đúng với công thức độ dài cung √(1 + f'²).", CYAN),
            ("s05_sphere_param", "Mặt cầu bán kính R", "Tham số hóa theo góc cực φ và góc phương vị θ", [
                ("r(φ, θ) = (R sin φ cos θ, R sin φ sin θ, R cos φ)", 21, CYAN),
                ("• φ ∈ [0, π] (vĩ độ từ Bắc cực xuống Nam)", 24, WHITE),
                ("• θ ∈ [0, 2π] (kinh độ quay quanh trục z)", 24, WHITE),
                ("  | r_φ × r_θ |  =  R² sin φ", 30, EMERALD),
            ], "Gần hai cực sin φ → 0 nên lưới co lại!", "Tích phân toàn mặt: S = ∫₀^(2π) ∫₀^π R² sin φ dφ dθ = 4πR².", EMERALD),
            ("s06_archimedes_hat", "Định lý đới cầu Archimedes", "Hình trụ ngoại tiếp có cùng diện tích!", [
                ("Đặt z = R cos φ  ⇒  dz = −R sin φ dφ", 26, CYAN),
                ("• Trên mặt cầu:   dS_cầu = R² sin φ dφ dθ", 25, WHITE),
                ("• Rút gọn:        dS_cầu = R |dz| dθ = dS_trụ!", 25, EMERALD),
                ("⇒ Đới cầu cao h:   S = 2π R h !", 30, AMBER),
            ], "Không phụ thuộc vị trí lát cắt!", "Mọi lát cam cùng bề dày đều có diện tích vỏ bằng nhau.", AMBER),
            ("s07_torus_param", "Mặt xuyến (Torus)", "Quay đường tròn bán kính r quanh trục z", [
                ("Bán kính lớn R, bán kính ống r (R > r):", 24, WHITE),
                ("• dS = r (R + r cos v) du dv", 28, CYAN),
                ("• u, v ∈ [0, 2π]", 25, EMERALD),
                ("  ⇒  S = (2πr) · (2πR) = 4π² R r", 29, AMBER),
            ], "Khớp tuyệt đối định lý Pappus!", "Diện tích = chu vi vòng cắt (2πr) × quãng đường tâm (2πR).", CYAN),
            ("s08_paraboloid", "Mặt chảo Paraboloid", "Tính diện tích bằng tọa độ cực", [
                ("Mặt z = x² + y²  trên đĩa  x² + y² ≤ a²:", 25, WHITE),
                ("• √(1 + f_x² + f_y²) = √(1 + 4x² + 4y²)", 24, CYAN),
                ("• Đổi cực:  S = ∫₀^(2π) ∫₀^a √(1 + 4r²) r dr dθ", 23, EMERALD),
                ("⇒  S = (π/6) [ (1 + 4a²)^(3/2) − 1 ]", 26, AMBER),
            ], "Phép đặt u = 1 + 4r² giải gọn tích phân!", "Hạng tử r dr trong tọa độ cực khớp sẵn với du = 8r dr.", EMERALD),
            ("s09_area_trap", "Cảnh giác bẫy hệ số giãn", "Vì sao không thể bỏ qua |r_u × r_v|?", [
                ("• Hai vùng phẳng D có cùng diện tích...", 25, WHITE),
                ("• Nhưng vùng bề mặt nghiêng dốc hơn:", 24, ROSE),
                ("  có |r_u × r_v| lớn gấp bội lần!", 25, AMBER),
                ("• Ví dụ mái nhà dốc 60° rộng gấp đôi mặt bằng.", 23, CYAN),
            ], "Không có hệ số Jacobian mặt = sai kết quả!", "Luôn kiểm tra dấu và độ dài |r_u × r_v| ≥ 0.", ROSE),
            ("s10_summary", "Tổng kết diện tích mặt", "4 công thức cần nhớ", [
                ("• Tổng quát:  S = ∬_D |r_u × r_v| du dv.", 25, CYAN),
                ("• Đồ thị:     dS = √(1 + f_x² + f_y²) dx dy.", 25, EMERALD),
                ("• Đới cầu:    S = 2π R h  (Archimedes).", 25, AMBER),
                ("• Mặt xuyến:  S = 4π² R r.", 25, ROSE),
            ], "Sẵn sàng cho tích phân mặt loại một & hai!", "Hiểu rõ dS giúp tính khối lượng, nhiệt độ và thông lượng.", EMERALD),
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
