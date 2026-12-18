"""Reel calc-0801-power-series-radius:
Chuỗi lũy thừa: Bán kính hội tụ R và bí mật tại hai đầu mút.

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
from vo_scripts_calc_0801_power_series_radius import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0801_pwr")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class PowerSeriesRadius(Scene):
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
        h_title = Text("Chuỗi lũy thừa &\nBán kính hội tụ", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Ranh giới giữa vùng hội tụ và vùng phân kỳ!", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("∑ aₙ (x − x₀)ⁿ", font=FONT, font_size=34, color=CYAN)
        h_f2 = Text("Hội tụ khi |x − x₀| < R  •  Phân kỳ khi |x − x₀| > R", font=FONT, font_size=22, color=EMERALD)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_form ----
        self.start_seg("s02_form")
        header = self.make_header("Dạng chuẩn tâm x₀", "Khoảng hội tụ luôn đối xứng quanh x₀")
        axis = Line([-3.2, 1.1, 0], [3.2, 1.1, 0], color="#64748b", stroke_width=3)
        conv_seg = Line([-1.8, 1.1, 0], [1.8, 1.1, 0], color=EMERALD, stroke_width=9)
        d_c = Dot([0, 1.1, 0], radius=0.11, color=AMBER)
        d_l = Dot([-1.8, 1.1, 0], radius=0.10, color=CYAN)
        d_r = Dot([1.8, 1.1, 0], radius=0.10, color=CYAN)
        lc = Text("x₀", font=FONT, font_size=25, color=AMBER).next_to(d_c, DOWN, buff=0.22)
        ll = Text("x₀ − R", font=FONT, font_size=23, color=CYAN).next_to(d_l, DOWN, buff=0.22)
        lr = Text("x₀ + R", font=FONT, font_size=23, color=CYAN).next_to(d_r, DOWN, buff=0.22)
        l_form = Text("∑ aₙ (x − x₀)ⁿ", font=FONT, font_size=34, color=WHITE).move_to([0, 2.75, 0])
        form_grp = VGroup(l_form, axis, conv_seg, d_c, d_l, d_r, lc, ll, lr)
        badge = self.make_badge("Tâm x₀ nằm chính giữa!", "Khoảng cách từ x₀ đến hai biên đều đúng bằng R.", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(form_grp), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_three_cases ----
        self.start_seg("s03_three_cases")
        hdr2 = self.make_header("3 kịch bản duy nhất của R", "Không bao giờ có vùng hội tụ lộn xộn")
        c3 = left_block([
            ("•  R = 0 :  chỉ hội tụ tại điểm x = x₀", 27, ROSE),
            ("•  0 < R < ∞ :  hội tụ trong (x₀−R, x₀+R)", 27, EMERALD),
            ("•  R = ∞ :  hội tụ trên cả trục số ℝ", 27, CYAN),
        ], max_w=7.1, buff=0.50).move_to([0, 1.5, 0])
        b2 = self.make_badge("R hoàn toàn quyết định bên trong!", "Riêng hai điểm biên cần kiểm tra thủ công.", AMBER)
        self.play(ReplacementTransform(header, hdr2), FadeOut(form_grp), FadeIn(c3), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_ratio_formula ----
        self.start_seg("s04_ratio_formula")
        hdr3 = self.make_header("Công thức tìm nhanh R", "Tiêu chuẩn tỉ số D'Alembert")
        rf = VGroup(
            Text("L  =  lim_{n→∞} | aₙ₊₁ / aₙ |", font=FONT, font_size=32, color=CYAN),
            Text("R  =  1 / L  =  lim_{n→∞} | aₙ / aₙ₊₁ |", font=FONT, font_size=31, color=EMERALD),
            Text("Quy ước:  L = 0 ⇒ R = ∞   |   L = ∞ ⇒ R = 0", font=FONT, font_size=24, color=AMBER),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in rf:
            fitw(row, 7.1)
        b3 = self.make_badge("R = nghịch đảo của L!", "Càng nhỏ hệ số aₙ, chuỗi càng dễ hội tụ rộng hơn.", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(c3), FadeIn(rf), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_ex_finite ----
        self.start_seg("s05_ex_finite")
        hdr4 = self.make_header("Ví dụ: ∑ xⁿ / n", "Tâm x₀ = 0, tìm bán kính R")
        ex = VGroup(
            Text("aₙ = 1/n   •   aₙ₊₁ = 1/(n + 1)", font=FONT, font_size=28, color=WHITE),
            Text("R = lim_{n→∞} (n + 1) / n  =  1", font=FONT, font_size=32, color=CYAN),
            Text("⇒ Hội tụ trên (−1, 1)  |  Phân kỳ khi |x| > 1", font=FONT, font_size=26, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in ex:
            fitw(row, 7.1)
        b4 = self.make_badge("Đã khóa được bên trong (−1, 1)!", "Giờ chỉ còn 2 dấu hỏi: x = −1 và x = 1?", CYAN)
        self.play(ReplacementTransform(header, hdr4), FadeOut(rf), FadeIn(ex), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_endpoints_mystery ----
        self.start_seg("s06_endpoints_mystery")
        hdr5 = self.make_header("Bí mật tại hai đầu mút", "Vì sao bắt buộc kiểm tra riêng?")
        m_txt = VGroup(
            Text("Khi |x − x₀| = R:", font=FONT, font_size=30, color=AMBER),
            Text("Tỉ số luôn cho  lim |uₙ₊₁ / uₙ| = 1", font=FONT, font_size=30, color=ROSE),
            Text("⇒ Tiêu chuẩn tỉ số HOÀN TOÀN BÓ TAY!", font=FONT, font_size=28, color=WHITE),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in m_txt:
            fitw(row, 7.1)
        b5 = self.make_badge("Thay trực tiếp từng đầu mút!", "Đưa về bài toán chuỗi số thông thường để xét.", ROSE)
        self.play(ReplacementTransform(header, hdr5), FadeOut(ex), FadeIn(m_txt), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_check_ends ----
        self.start_seg("s07_check_ends")
        hdr6 = self.make_header("Kiểm tra 2 biên của ∑ xⁿ / n", "Hai đầu mút cho hai số phận ngược nhau!")
        end_txt = left_block([
            ("•  x = 1 :   ∑ 1/n   (chuỗi điều hòa)", 27, ROSE),
            ("   ⇒ PHÂN KỲ!   (không lấy ngoặc vuông)", 25, ROSE),
            ("•  x = −1 :  ∑ (−1)ⁿ / n   (chuỗi đan dấu)", 27, EMERALD),
            ("   ⇒ HỘI TỤ theo Leibniz!   (lấy ngoặc vuông)", 25, EMERALD),
        ], max_w=7.1, buff=0.38).move_to([0, 1.5, 0])
        b6 = self.make_badge("x = −1 lấy  [   |   x = 1 bỏ  )", "Đừng bao giờ mặc định hai biên giống hệt nhau!", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(m_txt), FadeIn(end_txt), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_half_open ----
        self.start_seg("s08_half_open")
        hdr7 = self.make_header("Miền hội tụ cuối cùng", "Nửa khoảng [−1, 1)")
        ax2 = Line([-3.2, 1.45, 0], [3.2, 1.45, 0], color="#64748b", stroke_width=3)
        seg2 = Line([-1.8, 1.45, 0], [1.8, 1.45, 0], color=EMERALD, stroke_width=9)
        dl2 = Dot([-1.8, 1.45, 0], radius=0.14, color=EMERALD)
        dr2 = Circle(radius=0.14, color=ROSE, stroke_width=3.5, fill_color="#0b1020", fill_opacity=1.0).move_to([1.8, 1.45, 0])
        tl2 = Text("−1 (HỘI TỤ)", font=FONT, font_size=23, color=EMERALD).next_to(dl2, DOWN, buff=0.25)
        tr2 = Text("1 (PHÂN KỲ)", font=FONT, font_size=23, color=ROSE).next_to(dr2, DOWN, buff=0.25)
        g_int = VGroup(ax2, seg2, dl2, dr2, tl2, tr2)
        b7 = self.make_badge("Miền hội tụ:  [−1, 1)", "Chấm đặc = hội tụ  •  Chấm rỗng = phân kỳ!", EMERALD)
        self.play(ReplacementTransform(header, hdr7), FadeOut(end_txt), FadeIn(g_int), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_r_inf_ex ----
        self.start_seg("s09_r_inf_ex")
        hdr8 = self.make_header("Siêu chuỗi: R = ∞", "Giai thừa n! áp đảo mọi lũy thừa xⁿ")
        e_txt = VGroup(
            Text("eˣ  =  ∑ xⁿ / n!  =  1 + x + x²/2! + …", font=FONT, font_size=28, color=CYAN),
            Text("R  =  lim_{n→∞} (n + 1)! / n!  =  lim (n + 1)  =  ∞", font=FONT, font_size=27, color=AMBER),
            Text("⇒ Hội tụ tuyệt đối với MỌI x ∈ ℝ!", font=FONT, font_size=29, color=EMERALD),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in e_txt:
            fitw(row, 7.1)
        b8 = self.make_badge("R = ∞: miễn kiểm tra biên!", "Mọi hàm eˣ, sin x, cos x đều sống trên cả ℝ!", CYAN)
        self.play(ReplacementTransform(header, hdr8), FadeOut(g_int), FadeIn(e_txt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(e_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Chuỗi lũy thừa", "Ba bước chốt chính xác miền hội tụ")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("1. Tìm bán kính:  R = lim |aₙ / aₙ₊₁|", 27, CYAN),
            ("2. Khoảng mở đối xứng:  (x₀ − R, x₀ + R)", 26, AMBER),
            ("3. Thay RIÊNG 2 biên để chốt [ ] hay ( )!", 26, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
