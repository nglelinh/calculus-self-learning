"""Reel calc-1004-multivar-chain-rule:
Quy tắc dây chuyền nhiều biến: Nhân theo nhánh, cộng mọi con đường!

Audio-first (VieNeu-TTS Hải Đăng 48 kHz, 0 ms overlap).
Layout: 9:16 (1080x1920 @ 24fps), safe bottom zone y ∈ [-8.0, -5.0] completely clean.
No LaTeX — Unicode Text only.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1004_multivar_chain_rule import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1004_chn")
TIMELINE_PATH = WORK_DIR / "timeline.json"
CUES_OUT_PATH = WORK_DIR / "cues.json"

CARD_BG = "#101628"
CYAN = "#38bdf8"
AMBER = "#f5c542"
ROSE = "#f43f5e"
EMERALD = "#34d399"
VIOLET = "#c084fc"

# Math check at t = 1.0: 4 t³ sin t + t⁴ cos t
t0 = 1.0
assert abs((4 * t0**3 * math.sin(t0) + t0**4 * math.cos(t0)) - ((2 * (t0**2) * math.sin(t0)) * (2 * t0) + (t0**4) * math.cos(t0))) < 1e-12


def left_block(lines: list[tuple[str, int, str]], max_w: float = 6.9, buff: float = 0.34) -> VGroup:
    items = []
    for text, fsize, col in lines:
        m = Text(text, font=FONT, font_size=fsize, color=col)
        fitw(m, max_w)
        items.append(m)
    return VGroup(*items).arrange(DOWN, aligned_edge=LEFT, buff=buff)


class MultivarChainRule(Scene):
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
        h_title = Text("Quy tắc dây chuyền\nnhiều biến", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.22)
        fitw(h_title, 7.6)
        h_title.move_to([0, 3.6, 0])
        h_sub = Text("Nhân dọc theo nhánh, cộng mọi con đường!", font=FONT, font_size=25, color=AMBER)
        fitw(h_sub, 7.6)
        h_sub.move_to([0, 1.95, 0])
        h_box = RoundedRectangle(
            corner_radius=0.24, width=7.5, height=2.2,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=CYAN, stroke_width=2.6,
        ).move_to([0, -0.35, 0])
        h_f1 = Text("dz/dt = (∂z/∂x)(dx/dt) + (∂z/∂y)(dy/dt)", font=FONT, font_size=26, color=CYAN)
        h_f2 = Text("Gọn hơn nữa:  dz/dt = ∇z · r′(t)", font=FONT, font_size=26, color=EMERALD)
        fitw(h_f1, 6.9)
        fitw(h_f2, 6.9)
        VGroup(h_f1, h_f2).arrange(DOWN, buff=0.26).move_to(h_box.get_center())
        hook_grp = VGroup(h_title, h_sub, h_box, h_f1, h_f2)
        self.play(FadeIn(h_title, shift=UP * 0.2), FadeIn(h_sub), FadeIn(h_box), Write(h_f1), Write(h_f2), run_time=1.8)
        self.end_seg(pad=5.0)
        self.play(FadeOut(hook_grp), run_time=0.55)

        # ---- s02_tree_rule ----
        self.start_seg("s02_tree_rule")
        header = self.make_header("Sơ đồ cây phụ thuộc", "Vẽ cây là không bao giờ sót số hạng")
        n_z = Text("z", font=TITLE_FONT, font_size=40, color=WHITE).move_to([0, 3.3, 0])
        n_x = Text("x", font=TITLE_FONT, font_size=36, color=CYAN).move_to([-2.0, 1.45, 0])
        n_y = Text("y", font=TITLE_FONT, font_size=36, color=VIOLET).move_to([2.0, 1.45, 0])
        n_t = Text("t", font=TITLE_FONT, font_size=40, color=EMERALD).move_to([0, -0.35, 0])
        e_zx = Line([0, 2.95, 0], [-1.85, 1.8, 0], color=CYAN, stroke_width=3.5)
        e_zy = Line([0, 2.95, 0], [1.85, 1.8, 0], color=VIOLET, stroke_width=3.5)
        e_xt = Line([-1.85, 1.1, 0], [0, -0.02, 0], color=CYAN, stroke_width=3.5)
        e_yt = Line([1.85, 1.1, 0], [0, -0.02, 0], color=VIOLET, stroke_width=3.5)
        l_zx = Text("∂z/∂x", font=FONT, font_size=22, color=CYAN).move_to([-1.55, 2.6, 0])
        l_zy = Text("∂z/∂y", font=FONT, font_size=22, color=VIOLET).move_to([1.55, 2.6, 0])
        l_xt = Text("dx/dt", font=FONT, font_size=22, color=CYAN).move_to([-1.55, 0.3, 0])
        l_yt = Text("dy/dt", font=FONT, font_size=22, color=VIOLET).move_to([1.55, 0.3, 0])
        tree_grp = VGroup(e_zx, e_zy, e_xt, e_yt, n_z, n_x, n_y, n_t, l_zx, l_zy, l_xt, l_yt)
        badge = self.make_badge("NHÂN theo nhánh • CỘNG các nhánh", "Có 2 đường từ z xuống t ⇒ cộng đúng 2 tích!", CYAN)
        self.play(FadeIn(header), FadeIn(panel), FadeIn(tree_grp), FadeIn(badge), run_time=1.7)
        self.end_seg(pad=6.0)

        # ---- s03_formula_1t ----
        self.start_seg("s03_formula_1t")
        hdr2 = self.make_header("Công thức một tham số t", "Đạo hàm toàn phần dọc theo đường cong")
        f1 = VGroup(
            Text("dz/dt  =  (∂z/∂x)·(dx/dt)  +  (∂z/∂y)·(dy/dt)", font=FONT, font_size=27, color=EMERALD),
            Text("Nhánh trái:  thay đổi do x gây ra", font=FONT, font_size=25, color=CYAN),
            Text("Nhánh phải:  thay đổi do y gây ra", font=FONT, font_size=25, color=VIOLET),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in f1:
            fitw(row, 7.1)
        b2 = self.make_badge("Hai đóng góp cộng lại!", "Cảm nhận tốc độ đổi của z khi di chuyển theo t.", EMERALD)
        self.play(ReplacementTransform(header, hdr2), FadeOut(tree_grp), FadeIn(f1), ReplacementTransform(badge, b2), run_time=1.5)
        header, badge = hdr2, b2
        self.end_seg(pad=6.0)

        # ---- s04_dot_grad ----
        self.start_seg("s04_dot_grad")
        hdr3 = self.make_header("Góc nhìn vectơ cực đẹp", "Liên hệ trực tiếp với Gradient")
        dg = VGroup(
            Text("∇z  =  ( ∂z/∂x ,  ∂z/∂y )", font=FONT, font_size=30, color=CYAN),
            Text("r′(t)  =  ( dx/dt ,  dy/dt )", font=FONT, font_size=30, color=AMBER),
            Text("⇒  dz/dt  =  ∇z · r′(t)", font=FONT, font_size=36, color=EMERALD),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in dg:
            fitw(row, 7.0)
        b3 = self.make_badge("Tích vô hướng = tốc độ đổi!", "Khi r′(t) ⟂ ∇z, z không đổi (đang đi trên đường mức).", AMBER)
        self.play(ReplacementTransform(header, hdr3), FadeOut(f1), FadeIn(dg), ReplacementTransform(badge, b3), run_time=1.5)
        header, badge = hdr3, b3
        self.end_seg(pad=6.0)

        # ---- s05_ex_setup ----
        self.start_seg("s05_ex_setup")
        hdr4 = self.make_header("Ví dụ cụ thể", "Tính dz/dt bằng cả hai nhánh")
        ex_s = left_block([
            ("•  z(x, y)  =  x² y", 31, WHITE),
            ("•  x(t)  =  t²      ⇒  dx/dt = 2t", 28, CYAN),
            ("•  y(t)  =  sin t   ⇒  dy/dt = cos t", 28, VIOLET),
        ], max_w=7.0, buff=0.48).move_to([0, 1.5, 0])
        b4 = self.make_badge("Bước 1: chuẩn bị 4 đạo hàm", "∂z/∂x = 2xy   •   ∂z/∂y = x²", CYAN)
        self.play(ReplacementTransform(header, hdr4), FadeOut(dg), FadeIn(ex_s), ReplacementTransform(badge, b4), run_time=1.5)
        header, badge = hdr4, b4
        self.end_seg(pad=6.0)

        # ---- s06_ex_branches ----
        self.start_seg("s06_ex_branches")
        hdr5 = self.make_header("Cộng hai nhánh lại", "Thay x = t², y = sin t ở bước cuối")
        br = left_block([
            ("Nhánh x:  (2xy)(2t) = 4 t³ sin t", 29, CYAN),
            ("Nhánh y:  (x²)(cos t) = t⁴ cos t", 29, VIOLET),
            ("⇒  dz/dt = 4 t³ sin t + t⁴ cos t", 30, EMERALD),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        b5 = self.make_badge("Hoàn tất trong 2 dòng!", "Không cần khai triển biểu thức phức tạp trước.", EMERALD)
        self.play(ReplacementTransform(header, hdr5), FadeOut(ex_s), FadeIn(br), ReplacementTransform(badge, b5), run_time=1.5)
        header, badge = hdr5, b5
        self.end_seg(pad=6.0)

        # ---- s07_ex_verify ----
        self.start_seg("s07_ex_verify")
        hdr6 = self.make_header("Kiểm chứng trực tiếp", "Thế x, y vào z rồi đạo hàm theo tích")
        ver = VGroup(
            Text("z(t)  =  (t²)² · sin t  =  t⁴ sin t", font=FONT, font_size=30, color=WHITE),
            Text("dz/dt  =  4 t³ sin t  +  t⁴ cos t", font=FONT, font_size=30, color=EMERALD),
            Text("Trùng khớp 100% với sơ đồ cây!  ✓", font=FONT, font_size=26, color=AMBER),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in ver:
            fitw(row, 7.1)
        b6 = self.make_badge("Khớp tuyệt đối!", "Với hàm phức tạp, sơ đồ cây nhanh hơn rất nhiều.", EMERALD)
        self.play(ReplacementTransform(header, hdr6), FadeOut(br), FadeIn(ver), ReplacementTransform(badge, b6), run_time=1.5)
        header, badge = hdr6, b6
        self.end_seg(pad=6.0)

        # ---- s08_two_params ----
        self.start_seg("s08_two_params")
        hdr7 = self.make_header("Khi có 2 biến (u, v)", "Vẫn đúng quy luật nhân và cộng nhánh")
        tp = VGroup(
            Text("x = x(u, v)   •   y = y(u, v)", font=FONT, font_size=28, color=AMBER),
            Text("∂z/∂u  =  (∂z/∂x)(∂x/∂u)  +  (∂z/∂y)(∂y/∂u)", font=FONT, font_size=25, color=CYAN),
            Text("∂z/∂v  =  (∂z/∂x)(∂x/∂v)  +  (∂z/∂y)(∂y/∂v)", font=FONT, font_size=25, color=VIOLET),
        ).arrange(DOWN, buff=0.48).move_to([0, 1.5, 0])
        for row in tp:
            fitw(row, 7.1)
        b7 = self.make_badge("Dùng ∂ thay cho d!", "Vì z giờ phụ thuộc vào hai biến độc lập u và v.", VIOLET)
        self.play(ReplacementTransform(header, hdr7), FadeOut(ver), FadeIn(tp), ReplacementTransform(badge, b7), run_time=1.5)
        header, badge = hdr7, b7
        self.end_seg(pad=6.0)

        # ---- s09_notation_trap ----
        self.start_seg("s09_notation_trap")
        hdr8 = self.make_header("Phân biệt d và ∂", "Dùng đúng ký hiệu để khỏi nhầm lẫn")
        nt = left_block([
            ("•  d / dt :  chỉ có 1 biến độc lập cuối cùng", 27, EMERALD),
            ("•  ∂ / ∂u :  có ≥ 2 biến độc lập cuối cùng", 27, CYAN),
            ("•  Luôn kiểm tra đủ mọi nhánh dẫn tới biến đó!", 26, AMBER),
        ], max_w=7.1, buff=0.48).move_to([0, 1.5, 0])
        b8 = self.make_badge("Đếm số nhánh = số số hạng!", "Không bao giờ sợ viết thiếu đạo hàm thành phần.", CYAN)
        self.play(ReplacementTransform(header, hdr8), FadeOut(tp), FadeIn(nt), ReplacementTransform(badge, b8), run_time=1.4)
        header, badge = hdr8, b8
        self.end_seg(pad=6.0)

        # ---- s10_summary ----
        self.start_seg("s10_summary")
        self.play(FadeOut(nt), FadeOut(panel), FadeOut(badge), run_time=0.55)
        hdr_s = self.make_header("Tổng kết Dây chuyền nhiều biến", "Sơ đồ cây mở khóa mọi hàm hợp")
        s_card = RoundedRectangle(
            corner_radius=0.26, width=7.6, height=3.5,
            fill_color=CARD_BG, fill_opacity=0.92,
            stroke_color=EMERALD, stroke_width=2.6,
        ).move_to([0, 1.3, 0])
        s_lines = left_block([
            ("1. Vẽ sơ đồ cây phụ thuộc biến", 28, WHITE),
            ("2. Nhân đạo hàm dọc theo từng nhánh", 27, CYAN),
            ("3. Cộng tất cả các nhánh cùng đích!", 27, EMERALD),
        ], max_w=6.8, buff=0.42).move_to(s_card.get_center())
        self.play(ReplacementTransform(header, hdr_s), FadeIn(s_card), FadeIn(s_lines), run_time=1.4)
        self.end_seg(pad=6.0)

        target = 184.0
        rem = target - float(self.renderer.time)
        if rem > 0.05:
            self.wait(rem)
        self._save_cues()
