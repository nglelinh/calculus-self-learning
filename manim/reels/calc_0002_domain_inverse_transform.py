"""Reel calc-0002-domain-inverse-transform:
Miền xác định, hàm hợp, hàm ngược (kiểm tra đường ngang, đối xứng y=x) và biến đổi đồ thị a f(bx+c)+d.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0002_domain_inverse_transform import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0002_dit")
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


class DomainInverseTransform(Scene):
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
        hero = Text("Hàm số, Hàm ngược\n& Biến đổi đồ thị", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tại sao f(x − 3) lại dịch PHẢI chứ không phải trái?", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Miền xác định, hàm hợp & kiểm tra hàm ngược", 24, WHITE),
            ("• Quy tắc y = a · f(bx + c) + d siêu dễ nhớ", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_domain_range")
        hdr = self.make_header("3 rào chắn miền xác định", "Kiểm tra trước khi làm mọi bài toán hàm số")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Phân thức   P / Q   ⇒   Q(x) ≠ 0", 26, CYAN),
            ("• Căn bậc chẵn √g     ⇒   g(x) ≥ 0", 26, EMERALD),
            ("• Logarit   ln(h)     ⇒   h(x) > 0", 26, AMBER),
            ("• Tập giá trị R(f): mọi đầu ra y = f(x) đạt tới.", 23, WHITE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Miền xác định = giao tất cả điều kiện!", "Lưu ý riêng: ln(x) cần > 0 (không nhận bằng 0!).", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_vertical_test", "Kiểm tra đường thẳng đứng", "Đường cong nào thực sự là hàm số?", [
                ("• Kẻ mọi đường thẳng đứng  x = x₀:", 25, WHITE),
                ("  Cắt ≤ 1 điểm   ⇒   LÀ hàm số y = f(x) ✓", 25, EMERALD),
                ("  Cắt ≥ 2 điểm   ⇒   KHÔNG phải hàm số ✗", 25, ROSE),
                ("• Ví dụ: đường tròn x² + y² = 1 không là hàm.", 23, CYAN),
            ], "Mỗi đầu vào x chỉ có đúng 1 đầu ra y!", "Mũ 2 trên y thường tách thành hai nhánh ±√.", EMERALD),
            ("s04_composition", "Hàm hợp (f ∘ g)(x)", "Dây chuyền xử lý dữ liệu 2 công đoạn", [
                ("Định nghĩa:   (f ∘ g)(x)  =  f( g(x) )", 29, CYAN),
                ("• Bước 1: đưa x qua g trước → nhận u = g(x).", 24, WHITE),
                ("• Bước 2: đưa u qua f → nhận f(u).", 24, WHITE),
                ("• Thứ tự quan trọng:  f ∘ g  ≠  g ∘ f !", 25, ROSE),
            ], "Miền XĐ của f(g(x)) cần cả hai tầng!", "x ∈ D(g)  VÀ  g(x) ∈ D(f).", ROSE),
            ("s05_inverse_horiz", "Kiểm tra đường ngang", "Điều kiện để hàm số có hàm ngược f⁻¹", [
                ("• Kẻ mọi đường nằm ngang  y = y₀:", 25, WHITE),
                ("  Cắt ≤ 1 điểm  ⇔  đơn ánh  ⇔  có f⁻¹ ✓", 25, EMERALD),
                ("• y = x² trên ℝ: trượt bài test (f(−2) = f(2)).", 23, ROSE),
                ("• Thu hẹp miền về [0, ∞): có f⁻¹(y) = √y ✓", 23, CYAN),
            ], "Hàm tăng ngặt hoặc giảm ngặt luôn có f⁻¹!", "Vì không bao giờ quay lại cùng một giá trị y lần hai.", EMERALD),
            ("s06_inverse_mirror", "Đối xứng qua đường y = x", "Bức tranh hình học của hàm ngược", [
                ("• Quan hệ định nghĩa:", 25, WHITE),
                ("  y = f(x)   ⇔   x = f⁻¹(y)", 28, CYAN),
                ("• Đổi vai trò (a, b) ↔ (b, a) trên mặt phẳng.", 24, EMERALD),
                ("• Ví dụ kinh điển:  y = eˣ  ↔  y = ln x !", 26, AMBER),
            ], "Cảnh giác ký hiệu: f⁻¹(x) ≠ 1 / f(x)!", "f⁻¹ là hàm ngược, còn nghịch đảo viết [f(x)]⁻¹.", AMBER),
            ("s07_shift_inside", "Biến đổi trong ruột f", "Luôn NGƯỢC với trực giác ban đầu!", [
                ("• f(x − c)   (c > 0) : dịch sang PHẢI c đơn vị", 25, CYAN),
                ("• f(x + c)   (c > 0) : dịch sang TRÁI c đơn vị", 25, EMERALD),
                ("• f(b x)     (b > 1) : CO ngang theo hệ số 1/b", 25, AMBER),
                ("• f(−x)              : lật qua trục tung Oy", 25, ROSE),
            ], "Mẹo nhớ: đặt biểu thức trong ngoặc = 0!", "x − 3 = 0 ⇒ x = +3 (tức dịch sang phải 3 đơn vị!).", CYAN),
            ("s08_shift_outside", "Biến đổi bên ngoài f", "Hoàn toàn THUẬN theo trực giác!", [
                ("• f(x) + d   (d > 0) : nâng LÊN d đơn vị", 25, EMERALD),
                ("• f(x) − d   (d > 0) : hạ XUỐNG d đơn vị", 25, CYAN),
                ("• a · f(x)   (a > 1) : GIÃN dọc gấp a lần", 25, AMBER),
                ("• −f(x)              : lật qua trục hoành Ox", 25, ROSE),
            ], "Tác động trực tiếp lên giá trị y!", "Tất cả tọa độ y nhân a rồi cộng thêm d.", EMERALD),
            ("s09_order_transform", "Thứ tự chuẩn: a·f(bx + c) + d", "Tránh sai khi có cả dịch và co giãn", [
                ("Viết lại:  bx + c = b · ( x + c/b )", 26, CYAN),
                ("1) Dịch ngang  −c/b  (hoặc dịch trước −c rồi co 1/b)", 22, WHITE),
                ("2) Co/giãn ngang theo  1 / |b|  (b < 0: lật Oy)", 23, WHITE),
                ("3) Co/giãn dọc theo  |a|  rồi dịch dọc lên  d", 23, EMERALD),
            ], "Kiểm tra nhanh bằng 1 điểm neo!", "Thay điểm đặc biệt (đỉnh parabol, gốc sin) vào thử lại.", AMBER),
            ("s10_summary", "Tổng kết hàm số & đồ thị", "4 quy tắc dùng cả khóa học", [
                ("• Miền XĐ: mẫu ≠ 0, căn ≥ 0, ruột ln > 0.", 24, CYAN),
                ("• Đường đứng: kiểm hàm • Đường ngang: kiểm f⁻¹.", 23, EMERALD),
                ("• Đồ thị f và f⁻¹ đối xứng qua y = x.", 24, AMBER),
                ("• Trong ngoặc: ngược dấu • Ngoài: thuận dấu!", 24, ROSE),
            ], "Vẽ nhanh mọi hàm số không cần bảng giá trị!", "Hiểu phép biến đổi giúp nhìn thấu cực trị và giới hạn.", EMERALD),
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
