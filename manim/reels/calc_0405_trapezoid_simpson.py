"""Reel calc-0405-trapezoid-simpson:
Xấp xỉ tích phân: Từ hình thang đến quy tắc Simpson.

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
from vo_scripts_calc_0405_trapezoid_simpson import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0405_sim")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math verification for ∫₀² x² dx with n = 2, h = 1
assert abs((1.0 / 2.0) * (0.0 + 2 * 1.0 + 4.0) - 3.0) < 1e-12
assert abs((1.0 / 3.0) * (0.0 + 4 * 1.0 + 4.0) - 8.0 / 3.0) < 1e-12


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class TrapezoidSimpson(Scene):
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
        h_title = Text("Hình thang &\nSimpson", font=TITLE_FONT, font_size=50, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Xấp xỉ tích phân khi không tìm được nguyên hàm!", font=FONT, font_size=24, color=AMBER)
        fitw(h_sub, 7.7)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("Hình thang:  1 − 2 − 2 − … − 1   |   O(1/n²)", font=FONT, font_size=25, color=AMBER)
        h_f2 = Text("Simpson:     1 − 4 − 2 − … − 1   |   O(1/n⁴)", font=FONT, font_size=25, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_ladder ----
        self.start_seg("s02_ladder")
        header = self.make_header("3 bậc xấp xỉ tích phân", "Đường cong khớp càng sát, sai số càng bé")
        lad = left_block([
            ("•  Bậc 0 — Riemann: các đoạn nằm ngang", 27, WHITE),
            ("•  Bậc 1 — Hình thang: nối dây cung thẳng", 27, AMBER),
            ("•  Bậc 2 — Simpson: nối cung parabol mượt!", 27, EMERALD),
        ], max_w=7.1, buff=0.50).move_to([0, 1.5, 0])
        badge = self.make_badge("Càng cao bậc, càng sát đường cong!", "Từ O(1/n) → O(1/n²) → O(1/n⁴)!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(lad), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_trap_formula ----
        self.start_seg("s03_trap_formula")
        hdr2 = self.make_header("Quy tắc Hình thang", "Dãy hệ số vàng: 1 − 2 − 2 − … − 2 − 1")
        tf = VGroup(
            Text("h  =  (b − a) / n", font=FONT, font_size=29, color=CYAN),
            Text("Tₙ  =  (h / 2) [ y₀ + 2y₁ + 2y₂ + … + 2yₙ₋₁ + yₙ ]", font=FONT, font_size=26, color=AMBER),
            Text("Mỗi điểm giữa được cộng đúng 2 lần!", font=FONT, font_size=25, color=WHITE),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in tf:
            fitw(row, 7.1)
        b2 = self.make_badge("Tổng các hình thang nhỏ", "Nối trực tiếp 2 điểm đầu mút bằng đoạn thẳng.", AMBER)
        self.play(ReplacementTransform(header, hdr2), FadeOut(lad), FadeIn(tf), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_trap_ex ----
        self.start_seg("s04_trap_ex")
        hdr3 = self.make_header("Ví dụ ∫₀² x² dx (n = 2)", "Hình thang với 3 điểm: (0,0), (1,1), (2,4)")
        ax = Axes(
            x_range=[0, 2.2, 1], y_range=[0, 4.5, 2],
            x_length=6.0, y_length=3.7,
            axis_config={"color": "#94a3b8", "stroke_width": 2.2, "include_tip": False},
        ).move_to([0, 1.45, 0])
        c_x2 = ax.plot(lambda x: x * x, x_range=[0, 2], color=CYAN, stroke_width=4)
        trap1 = Polygon(ax.c2p(0, 0), ax.c2p(1, 0), ax.c2p(1, 1), color=AMBER, fill_color=AMBER, fill_opacity=0.28, stroke_width=3)
        trap2 = Polygon(ax.c2p(1, 0), ax.c2p(2, 0), ax.c2p(2, 4), ax.c2p(1, 1), color=AMBER, fill_color=AMBER, fill_opacity=0.28, stroke_width=3)
        g_tr = VGroup(ax, trap1, trap2, c_x2)
        b3 = self.make_badge("T₂ = (1/2)[0 + 2(1) + 4] = 3,00", "Đáp số đúng là 8/3 ≈ 2,667 (lệch +0,333!)", AMBER)
        self.play(ReplacementTransform(header, hdr3), FadeOut(tf), Create(ax), FadeIn(trap1), FadeIn(trap2), Create(c_x2), ReplacementTransform(badge, b3), run_time=1.6)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_trap_error ----
        self.start_seg("s05_trap_error")
        hdr4 = self.make_header("Sai số của Hình thang", "Hàm lõm lên ⇒ dây cung luôn nhô trên")
        b4 = self.make_badge("Sai số cỡ O(1/n²)", "Tăng n lên 10 lần ⇒ sai số giảm 100 lần!", CYAN)
        self.play(ReplacementTransform(header, hdr4), ReplacementTransform(badge, b4), run_time=1.2)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_simpson_formula ----
        self.start_seg("s06_simpson_formula")
        hdr5 = self.make_header("Quy tắc Simpson (n chẵn)", "Dãy hệ số vàng: 1 − 4 − 2 − 4 − … − 4 − 1")
        sf = VGroup(
            Text("Ghép từng cặp 2 đoạn → 1 cung parabol", font=FONT, font_size=26, color=WHITE),
            Text("Sₙ = (h / 3) [ y₀ + 4y₁ + 2y₂ + 4y₃ + … + yₙ ]", font=FONT, font_size=26, color=EMERALD),
            Text("Bắt buộc số đoạn n phải CHẴN!", font=FONT, font_size=26, color=AMBER),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in sf:
            fitw(row, 7.1)
        b5 = self.make_badge("h/3 và hệ số 1-4-2-4-…-1", "Dễ nhớ nhất trong mọi công thức tích phân số!", EMERALD)
        self.play(ReplacementTransform(header, hdr5), FadeOut(g_tr), FadeIn(sf), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_simpson_ex ----
        self.start_seg("s07_simpson_ex")
        hdr6 = self.make_header("Cùng 3 điểm với Simpson!", "Tự động khớp khít đường parabol y = x²")
        s_ex = VGroup(
            Text("y₀ = 0   •   y₁ = 1   •   y₂ = 4   (h = 1)", font=FONT, font_size=28, color=WHITE),
            Text("S₂  =  (1 / 3) [ 0 + 4(1) + 4 ]", font=FONT, font_size=31, color=CYAN),
            Text("=  8 / 3  ≈  2,667   ✓", font=FONT, font_size=38, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in s_ex:
            fitw(row, 7.1)
        b6 = self.make_badge("Sai số ĐÚNG BẰNG 0!", "Bởi vì bản thân f(x) = x² đã là một parabol!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(sf), FadeIn(s_ex), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_simpson_bonus ----
        self.start_seg("s08_simpson_bonus")
        hdr7 = self.make_header("Phép màu đối xứng", "Đúng tuyệt đối với mọi đa thức bậc ≤ 3!")
        bon = left_block([
            ("•  Xây dựng bằng parabol bậc 2", 28, CYAN),
            ("•  Số hạng bậc 3 tự triệt tiêu do đối xứng!", 27, AMBER),
            ("⇒  Chính xác tuyệt đối cho mọi hàm bậc ≤ 3!", 27, EMERALD),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        b7 = self.make_badge("Sai số Simpson chỉ cỡ O(1/n⁴)!", "Giảm nhanh hơn Hình thang cả một bậc lũy thừa!", EMERALD)
        self.play(ReplacementTransform(header, hdr7), FadeOut(s_ex), FadeIn(bon), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_power_compare ----
        self.start_seg("s09_power_compare")
        hdr8 = self.make_header("Nếu tăng n lên 10 lần", "So sánh sức mạnh hội tụ thực tế")
        cmp = left_block([
            ("•  Riemann trái/phải:  sai số giảm  10×", 28, WHITE),
            ("•  Hình thang (Tₙ):    sai số giảm  100×", 28, AMBER),
            ("•  Simpson (Sₙ):       sai số giảm  10 000×!", 28, EMERALD),
        ], max_w=7.1, buff=0.50).move_to([0, 1.5, 0])
        b8 = self.make_badge("Cùng công sức, chính xác gấp 100 lần!", "Đó là lý do Simpson là tiêu chuẩn vàng trong kỹ thuật.", CYAN)
        self.play(ReplacementTransform(header, hdr8), FadeOut(bon), FadeIn(cmp), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(cmp), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Hình thang & Simpson", "Hai công thức vàng cho tích phân số")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("•  Hình thang: (h/2)[1,2,…,2,1]  |  O(1/n²)", 25, AMBER),
            ("•  Simpson:    (h/3)[1,4,2,…,1]  |  O(1/n⁴)", 25, EMERALD),
            ("•  Lưu ý: Simpson bắt buộc n CHẴN!", 26, CYAN),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
