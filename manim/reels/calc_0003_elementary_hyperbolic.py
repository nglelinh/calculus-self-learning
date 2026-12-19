"""Reel calc-0003-elementary-hyperbolic:
Hệ sinh thái hàm sơ cấp: đa thức, phân thức, mũ/logarit, thứ bậc tăng trưởng, lượng giác ngược, hyperbolic & Euler.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0003_elementary_hyperbolic import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0003_eh")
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


class ElementaryHyperbolic(Scene):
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
        hero = Text("Các hàm sơ cấp\n& Hyperbolic", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("5 họ hàm tưởng xa lạ nhưng đều quanh hàm eˣ!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Thứ bậc tăng trưởng, lượng giác & hàm ngược", 24, WHITE),
            ("• Hàm hyperbolic & cầu nối thần kỳ Euler", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_poly_rational")
        hdr = self.make_header("Đa thức & Phân thức", "Nền móng đại số của hàm sơ cấp")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Đa thức P(x) = aₙxⁿ + … + a₀:", 25, CYAN),
            ("  Xác định, liên tục và khả vi trên toàn ℝ!", 24, WHITE),
            ("• Phân thức R(x) = P(x) / Q(x):", 25, EMERALD),
            ("  Phân thức tối giản: Q=0 ⇒ TC đứng; deg P≤deg Q ⇒ TC ngang.", 21, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Hàm giải tích được xấp xỉ cục bộ bằng đa thức!", "Trên khoảng hội tụ quanh điểm khai triển (chuỗi Taylor).", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_exp_log", "Hàm mũ eˣ & Logarit ln x", "Cặp hàm ngược thống trị khoa học tự nhiên", [
                ("• y = eˣ  (e ≈ 2.71828…): luôn dương, tăng cực nhanh", 23, CYAN),
                ("• y = ln x (x > 0): nén số lớn, tăng cực chậm", 24, EMERALD),
                ("• Đẳng thức cơ bản:", 24, WHITE),
                ("  ln(ab) = ln a + ln b  •  ln(eˣ) = x  •  aˣ = e^(x ln a)", 21, AMBER),
            ], "Chuyển phép nhân thành phép cộng!", "Lý do ln x luôn xuất hiện trong xác suất & entropy.", EMERALD),
            ("s04_growth_hierarchy", "Cuộc đua tốc độ (x → ∞)", "Thứ bậc tăng trưởng bất biến", [
                ("Sắp xếp từ chậm nhất đến nhanh nhất:", 24, WHITE),
                ("   ln x  ≪  xᵏ  ≪  aˣ  ≪  n!  ≪  nⁿ", 29, EMERALD),
                ("  (với mọi k > 0  và  a > 1 cố định)", 24, CYAN),
                ("• Hệ quả: lim_{x→∞} (ln x) / x^0.01 = 0 !", 24, AMBER),
            ], "Nhớ thứ bậc này = nhẩm giới hạn trong 2 giây!", "Không cần dùng L'Hôpital nhiều lần vẫn biết ai thắng.", AMBER),
            ("s05_trig_circle", "Lượng giác & Radian", "Vì sao giải tích cấm dùng đơn vị độ?", [
                ("• Trên đường tròn đơn vị:  cos²θ + sin²θ = 1", 25, CYAN),
                ("• Dùng radian (chu vi cung = R · θ):", 24, WHITE),
                ("   lim_{x→0} (sin x) / x  =  1", 28, EMERALD),
                ("   (sin x)' = cos x  (nếu dùng độ sẽ dư π/180!)", 23, ROSE),
            ], "Radian là ngôn ngữ tự nhiên duy nhất của giải tích!", "Chuyển đổi nhanh: π radian = 180°.", CYAN),
            ("s06_inverse_trig", "Hàm lượng giác ngược", "Thu hẹp miền để vượt kiểm tra đường ngang", [
                ("• y = arcsin x :  x ∈ [−1, 1],   y ∈ [−π/2, π/2]", 23, CYAN),
                ("• y = arccos x :  x ∈ [−1, 1],   y ∈ [0, π]", 23, EMERALD),
                ("• y = arctan x :  x ∈ ℝ,         y ∈ (−π/2, π/2)", 23, AMBER),
                ("• Tiệm cận ngang arctan: y = ±π/2 khi x → ±∞!", 22, ROSE),
            ], "Cảnh giác: arcsin(sin 2π) = 0 ≠ 2π!", "Luôn kiểm tra góc đầu ra nằm trong miền giá trị chuẩn.", ROSE),
            ("s07_hyperbolic_def", "Hàm Hyperbolic (sinh, cosh)", "Chỉ là tổ hợp đơn giản của eˣ và e⁻ˣ", [
                ("• sinh x  =  ( eˣ − e⁻ˣ ) / 2   (hàm LẺ)", 26, CYAN),
                ("• cosh x  =  ( eˣ + e⁻ˣ ) / 2   (hàm CHẴN)", 26, EMERALD),
                ("• tanh x  =  sinh x / cosh x ∈ (−1, 1)", 25, AMBER),
                ("• Ứng dụng: dây cáp treo (catenary) & AI tanh!", 23, WHITE),
            ], "Trên miền đối xứng: f = (f(x)+f(−x))/2 + (f(x)−f(−x))/2!", "Ví dụ trên ℝ: eˣ = cosh x + sinh x (chẵn + lẻ).", EMERALD),
            ("s08_hyperbolic_id", "So sánh: Tròn vs Hypebol", "Khác nhau đúng 1 dấu trừ!", [
                ("• Lượng giác (đường tròn x² + y² = 1):", 24, CYAN),
                ("  cos²x + sin²x = 1   •   (cos x)' = −sin x", 24, WHITE),
                ("• Hyperbolic (hypebol x² − y² = 1):", 24, AMBER),
                ("  cosh²x − sinh²x = 1 •   (cosh x)' = +sinh x", 24, EMERALD),
            ], "Đạo hàm của cosh không có dấu trừ!", "Rất tiện khi giải phương trình vi phân cấp hai.", AMBER),
            ("s09_euler_bridge", "Cầu nối thần kỳ Euler", "Hợp nhất hàm mũ, lượng giác & hyperbolic", [
                ("Công thức đẹp nhất lịch sử toán học:", 24, WHITE),
                ("   e^(ix)  =  cos x  +  i sin x", 31, CYAN),
                ("• Hệ quả trực tiếp:", 24, EMERALD),
                ("  cos x = cosh(ix)   •   sin x = −i sinh(ix)", 25, AMBER),
            ], "Cắm x = π ⇒ e^(iπ) + 1 = 0!", "Gắn kết 5 hằng số vĩ đại: e, i, π, 1, 0.", CYAN),
            ("s10_summary", "Tổng kết họ hàm sơ cấp", "4 trụ cột mang đi suốt khóa học", [
                ("• Đa thức & phân thức (tiệm cận, Taylor).", 24, CYAN),
                ("• Thứ bậc: ln x ≪ xᵏ ≪ aˣ ≪ n!.", 25, EMERALD),
                ("• Radian & miền giá trị arcsin / arccos / arctan.", 23, AMBER),
                ("• Hyperbolic: cosh²x − sinh²x = 1 & Euler.", 24, ROSE),
            ], "Nhìn thấy cả bản đồ hàm sơ cấp!", "Sẵn sàng cho chứng minh toán học & giới hạn.", EMERALD),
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
