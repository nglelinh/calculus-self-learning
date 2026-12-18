"""Reel calc-1401-div-curl-jacobian:
Divergence, Curl và ma trận đạo hàm M: Một bảng 2×2 đọc vị trường vectơ.

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import numpy as np
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1401_div_curl_jacobian import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1401_jac")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"


def make_field(fn, color=CYAN, span=2.0, step=0.8, scale=0.32) -> VGroup:
    arrows = VGroup()
    xs = np.arange(-span, span + 1e-6, step)
    for x in xs:
        for y in xs:
            vx, vy = fn(x, y)
            mag = math.hypot(vx, vy)
            if mag < 1e-6:
                continue
            dx = (vx / mag) * min(mag * scale, 0.58)
            dy = (vy / mag) * min(mag * scale, 0.58)
            s = np.array([x, y + 1.45, 0.0])
            arrows.add(Arrow(s, s + np.array([dx, dy, 0.0]), buff=0, color=color,
                             stroke_width=3.2, max_tip_length_to_length_ratio=0.30))
    return arrows


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class DivCurlJacobian(Scene):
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
        h_title = Text("Div, Curl &\nMa trận M (2×2)", font=TITLE_FONT, font_size=48, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Một bảng 2×2 đọc vị toàn bộ trường vectơ!", font=FONT, font_size=26, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.4, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("div F = Pₓ + Qᵧ = tr(M)", font=FONT, font_size=30, color=EMERALD)
        h_f2 = Text("curl F = Qₓ − Pᵧ", font=FONT, font_size=30, color=CYAN)
        fitw(h_f1, 6.8)
        fitw(h_f2, 6.8)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_jacobian_m ----
        self.start_seg("s02_jacobian_m")
        header = self.make_header("Ma trận đạo hàm M", "Xếp 4 đạo hàm riêng của F = (P, Q)")
        m_txt = VGroup(
            Text("M  =  [  Pₓ    Pᵧ  ]", font=FONT, font_size=34, color=CYAN),
            Text("        [  Qₓ    Qᵧ  ]", font=FONT, font_size=34, color=AMBER),
            Text("Đo cách trường kéo giãn & xoay ô vuông nhỏ!", font=FONT, font_size=25, color=WHITE),
        ).arrange(DOWN, buff=0.44).move_to([0, 1.5, 0])
        for row in m_txt:
            fitw(row, 7.0)
        badge = self.make_badge("Hàng 1: ∇P   |   Hàng 2: ∇Q", "Tất cả thông tin cục bộ nằm gọn trong 4 con số!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(m_txt), FadeIn(badge), run_time=1.6)
        self.end_seg(pad=6.0)

        # ---- s03_trace_curl ----
        self.start_seg("s03_trace_curl")
        hdr2 = self.make_header("Đọc vị chéo chính & chéo phụ", "Hai chỉ số quan trọng nhất của dòng chảy")
        tc_txt = left_block([
            ("•  Đường chéo chính:  div F = Pₓ + Qᵧ = tr(M)", 27, EMERALD),
            ("   → Đo tốc độ nở (+) hay co (−) diện tích", 23, WHITE),
            ("•  Chênh chéo phụ:    curl F = Qₓ − Pᵧ", 27, CYAN),
            ("   → Đo tốc độ xoay ngược kim đồng hồ", 23, WHITE),
        ], max_w=7.1, buff=0.38).move_to([0, 1.5, 0])
        b2 = self.make_badge("div = tr(M)  |  curl = Qₓ − Pᵧ", "Chỉ cần nhìn 2 đường chéo của M!", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(m_txt), FadeIn(tc_txt), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_source_ex ----
        self.start_seg("s04_source_ex")
        hdr3 = self.make_header("Trường nguồn: F = (x, y)", "M = [1  0 ; 0  1]")
        f_src = make_field(lambda x, y: (x, y), color=EMERALD)
        b3 = self.make_badge("div = 1 + 1 = +2  |  curl = 0", "Tỏa đều ra mọi hướng, không hề xoay!", EMERALD)
        self.play(ReplacementTransform(header, hdr3), FadeOut(tc_txt), FadeIn(f_src), ReplacementTransform(badge, b3), run_time=1.6)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_swirl_ex ----
        self.start_seg("s05_swirl_ex")
        hdr4 = self.make_header("Trường xoáy: F = (−y, x)", "M = [0  −1 ; 1  0]")
        f_swirl = make_field(lambda x, y: (-y, x), color=CYAN)
        b4 = self.make_badge("div = 0  |  curl = 1 − (−1) = +2", "Bảo toàn diện tích tuyệt đối, xoay mạnh!", CYAN)
        self.play(ReplacementTransform(header, hdr4), FadeOut(f_src), FadeIn(f_swirl), ReplacementTransform(badge, b4), run_time=1.6)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_saddle_ex ----
        self.start_seg("s06_saddle_ex")
        hdr5 = self.make_header("Trường yên ngựa: F = (x, −y)", "M = [1  0 ; 0  −1]")
        f_sad = make_field(lambda x, y: (x, -y), color=AMBER)
        b5 = self.make_badge("div = 1 − 1 = 0  |  curl = 0", "Chỉ kéo dãn ngang và ép dọc — không nở, không xoáy!", AMBER)
        self.play(ReplacementTransform(header, hdr5), FadeOut(f_swirl), FadeIn(f_sad), ReplacementTransform(badge, b5), run_time=1.6)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_spiral_ex ----
        self.start_seg("s07_spiral_ex")
        hdr6 = self.make_header("Trường xoắn ốc: F = (x−y, x+y)", "M = [1  −1 ; 1  1]")
        f_spi = make_field(lambda x, y: (x - y, x + y), color=VIOLET)
        b6 = self.make_badge("div = +2  |  curl = +2", "Kết hợp nguồn + xoáy: vừa tỏa ra vừa quay tròn!", VIOLET)
        self.play(ReplacementTransform(header, hdr6), FadeOut(f_sad), FadeIn(f_spi), ReplacementTransform(badge, b6), run_time=1.6)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_decomp_idea ----
        self.start_seg("s08_decomp_idea")
        hdr7 = self.make_header("Tách đối xứng & phản đối xứng", "Bí mật đại số tuyến tính sau div và curl")
        dec_txt = VGroup(
            Text("M  =  ½(M + Mᵀ)   +   ½(M − Mᵀ)", font=FONT, font_size=30, color=WHITE),
            Text("•  Phần đối xứng: kiểm soát nở (div) & kéo dãn", font=FONT, font_size=26, color=EMERALD),
            Text("•  Phần phản đối xứng: kiểm soát quay (curl)", font=FONT, font_size=26, color=CYAN),
        ).arrange(DOWN, buff=0.46).move_to([0, 1.5, 0])
        for row in dec_txt:
            fitw(row, 7.1)
        b7 = self.make_badge("Mọi dòng chảy = nở + biến dạng + quay", "Cấu trúc cực đẹp nối liền Đại số & Giải tích!", CYAN)
        self.play(ReplacementTransform(header, hdr7), FadeOut(f_spi), FadeIn(dec_txt), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_sign_table ----
        self.start_seg("s09_sign_table")
        hdr8 = self.make_header("Ghi nhớ dấu cực nhanh", "Nhìn dấu là đoán ngay hình ảnh dòng chảy")
        sign_txt = left_block([
            ("•  div > 0 : nguồn đẩy ra   |   div < 0 : giếng hút vào", 25, EMERALD),
            ("•  curl > 0 : quay ngược kim đồng hồ", 26, CYAN),
            ("•  curl < 0 : quay cùng chiều kim đồng hồ", 26, ROSE),
        ], max_w=7.1, buff=0.50).move_to([0, 1.5, 0])
        b8 = self.make_badge("div = 0: không nén | curl = 0: không xoáy", "Hai tính chất cốt lõi trong vật lý chất lưu & điện từ!", AMBER)
        self.play(ReplacementTransform(header, hdr8), FadeOut(dec_txt), FadeIn(sign_txt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(sign_txt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Div & Curl", "Một ma trận 2×2 mở khóa mọi trường vectơ")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("•  Lập ma trận M = [ Pₓ  Pᵧ ; Qₓ  Qᵧ ]", 28, WHITE),
            ("•  div F = tr(M) = Pₓ + Qᵧ", 28, EMERALD),
            ("•  curl F = Qₓ − Pᵧ", 28, CYAN),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
