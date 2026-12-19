"""Reel calc-0705-cauchy-product-rearrange:
Hội tụ tuyệt đối vs bán hội tụ, định lý sắp xếp lại Riemann và tích Cauchy của hai chuỗi số.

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
from vo_scripts_calc_0705_cauchy_product_rearrange import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0705_chy")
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


class CauchyProductRearrange(Scene):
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
        hero = Text("Sắp xếp chuỗi &\nTích Cauchy", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đổi thứ tự cộng có thể biến ln 2 thành 1.000.000!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        h1 = Text("Khi nào đổi thứ tự & nhân chuỗi được phép?", font=FONT, font_size=26, color=EMERALD)
        fitw(h1, 7.1)
        h2 = Text("Hội tụ tuyệt đối vs Bán hội tụ — ranh giới sinh tử!", font=FONT, font_size=24, color=ROSE)
        fitw(h2, 7.1)
        VGroup(h1, h2).arrange(DOWN, buff=0.22).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.2), FadeIn(sub), FadeIn(hook_card), FadeIn(h1), FadeIn(h2), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, h1, h2)), run_time=0.6)

        # s02_abs_vs_cond
        self.start_seg("s02_abs_vs_cond")
        hdr = self.make_header("Hai đẳng cấp hội tụ", "Cốt lõi của mọi định lý chuỗi")
        card = self.make_card(h=5.2, y=1.35)
        b2 = left_block([
            ("• Hội tụ TUYỆT ĐỐI:", 28, EMERALD),
            ("  Σ |a_n| < ∞   (vd: Σ (−1)ⁿ / n²)", 25, WHITE),
            ("• BÁN hội tụ (hội tụ có điều kiện):", 28, ROSE),
            ("  Σ a_n hội tụ, NHƯNG Σ |a_n| = +∞", 25, WHITE),
            ("  (vd: 1 − 1/2 + 1/3 − 1/4 + ...)", 24, AMBER),
        ]).move_to(card)
        pill = self.make_pill("Kiểm tra trị tuyệt đối trước!", "Bán hội tụ rất mong manh — chỉ nhờ cộng/trừ triệt tiêu.", stroke=CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(b2), FadeIn(pill), run_time=1.6)
        body = b2
        self.end_seg()

        # s03_dirichlet_safe
        self.start_seg("s03_dirichlet_safe")
        hdr2 = self.make_header("Định lý Dirichlet", "An toàn 100% khi hội tụ tuyệt đối")
        b3 = left_block([
            ("Nếu  Σ |a_n| < ∞  và  Σ a_n = S:", 27, CYAN),
            ("Với MỌI hoán vị σ của tập ℕ:", 26, WHITE),
            ("⇒  Σ a_(σ(n))  =  S   (KHÔNG ĐỔI! ✓)", 29, EMERALD),
            ("Tính giao hoán & kết hợp giữ nguyên như tổng hữu hạn.", 24, AMBER),
        ]).move_to(card)
        pill2 = self.make_pill("Giấy thông hành vàng!", "Hội tụ tuyệt đối = miễn nhiễm với mọi cách xáo trộn.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b3), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b3, pill2
        self.end_seg()

        # s04_riemann_paradox
        self.start_seg("s04_riemann_paradox")
        hdr2 = self.make_header("Nghịch lý sắp xếp Riemann", "Bán hội tụ có thể ép về MỌI số L!")
        b4 = left_block([
            ("Với chuỗi bán hội tụ:", 26, WHITE),
            ("• Tổng riêng các số DƯƠNG  =  +∞", 27, EMERALD),
            ("• Tổng riêng các số ÂM     =  −∞", 27, ROSE),
            ("Thuật toán ép về mục tiêu L bất kỳ:", 25, AMBER),
            ("Cộng số dương cho vượt L → trừ số âm cho tụt dưới L!", 24, CYAN),
        ]).move_to(card)
        pill2 = self.make_pill("Kho dự trữ vô tận cả 2 phía!", "Vì thế đổi thứ tự có thể cho ra L = 0, π, 10⁶ hay ±∞.", stroke=ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b4), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b4, pill2
        self.end_seg()

        # s05_ln2_demo
        self.start_seg("s05_ln2_demo")
        hdr2 = self.make_header("Ví dụ sốc với ln 2", "Cùng các số hạng — tổng giảm một nửa!")
        b5 = left_block([
            ("Thứ tự chuẩn (1 dương, 1 âm):", 25, CYAN),
            ("1 − 1/2 + 1/3 − 1/4 + ...  =  ln 2", 28, EMERALD),
            ("Đổi thành (1 dương, 2 âm):", 25, AMBER),
            ("(1 − 1/2) − 1/4 + (1/3 − 1/6) − 1/8 + ...", 24, WHITE),
            ("= 1/2 · (1 − 1/2 + 1/3 − 1/4 + ...)  =  ½ ln 2!", 26, ROSE),
        ]).move_to(card)
        pill2 = self.make_pill("Không hề thêm hay bớt số hạng!", "Chỉ đổi nhịp lấy số dương và âm mà tổng bị chia đôi.", stroke=AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b5), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b5, pill2
        self.end_seg()

        # s06_cauchy_def
        self.start_seg("s06_cauchy_def")
        hdr2 = self.make_header("Tích Cauchy của 2 chuỗi", "Nhóm theo đường chéo i + j = n")
        b6 = left_block([
            ("Cho  A = Σ a_n   và   B = Σ b_n", 27, CYAN),
            ("Tích Cauchy là chuỗi  Σ c_n  với:", 26, WHITE),
            ("c_n  =  a₀b_n + a₁b_(n−1) + ... + a_n b₀", 26, EMERALD),
            ("• c₀ = a₀ b₀", 24, AMBER),
            ("• c₁ = a₀ b₁ + a₁ b₀  •  c₂ = a₀ b₂ + a₁ b₁ + a₂ b₀", 23, AMBER),
        ]).move_to(card)
        pill2 = self.make_pill("Giống hệt nhân đa thức!", "Gom tất cả các tích có cùng tổng chỉ số n.", stroke=CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b6), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b6, pill2
        self.end_seg()

        # s07_mertens_theorem
        self.start_seg("s07_mertens_theorem")
        hdr2 = self.make_header("Định lý Mertens", "Điều kiện đủ đẹp nhất cho tích Cauchy")
        b7 = left_block([
            ("Giả sử:", 25, WHITE),
            ("1. Σ a_n = A   hội tụ TUYỆT ĐỐI", 27, EMERALD),
            ("2. Σ b_n = B   hội tụ (kể cả bán hội tụ!)", 27, CYAN),
            ("Kết luận chắc chắn 100%:", 25, AMBER),
            ("⇒  Σ c_n  hội tụ và có tổng đúng bằng  A · B ✓", 27, EMERALD),
        ]).move_to(card)
        pill2 = self.make_pill("Chỉ cần 1 trong 2 HT tuyệt đối!", "Không đòi hỏi cả hai chuỗi đều phải hội tụ tuyệt đối.", stroke=EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b7), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, b7, pill2
        self.end_seg()

        # s08_cauchy_trap
        self.start_seg("s08_cauchy_trap")
        hdr2 = self.make_header("Bẫy: 2 chuỗi bán hội tụ", "Tích Cauchy có thể PHÂN KỲ!")
        b8 = left_block([
            ("Xét  a_n = b_n = (−1)ⁿ / √(n + 1)   (đều bán HT)", 25, CYAN),
            ("Hệ số tích Cauchy:", 24, WHITE),
            ("|c_n| = Σ (k=0..n)  1 / √((k+1)(n−k+1))", 24, AMBER),
            ("Vì (k+1)(n−k+1) ≤ ((n+2)/2)²:", 24, GREY_B),
            ("⇒ |c_n| ≥ 2(n+1)/(n+2) → 2 ≠ 0 ⇒ PHÂN KỲ! ✗", 25, ROSE),
        ]).move_to(card)
        pill2 = self.make_pill("Điều kiện cần bị phá vỡ!", "c_n không tiến về 0 nên chuỗi tích phân kỳ chắc chắn.", stroke=ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b8), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b8, pill2
        self.end_seg()

        # s09_power_series_safe
        self.start_seg("s09_power_series_safe")
        hdr2 = self.make_header("Ứng dụng vào Chuỗi lũy thừa", "Nhân e^x · sin x thoải mái!")
        b9 = left_block([
            ("Với mọi x nằm trong khoảng (−R, R):", 26, CYAN),
            ("Chuỗi lũy thừa luôn HỘI TỤ TUYỆT ĐỐI!", 27, EMERALD),
            ("⇒ Theo Mertens, ta nhân hai chuỗi như đa thức:", 25, WHITE),
            ("e^x · (1 / (1 − x))  =  Σ (Σ 1/k!) · xⁿ ✓", 26, AMBER),
        ]).move_to(card)
        pill2 = self.make_pill("Nền tảng của hàm giải tích!", "Nhờ HT tuyệt đối, phép nhân chuỗi lũy thừa luôn hợp lệ.", stroke=CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b9), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, b9, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết Sắp xếp & Tích Cauchy", "3 quy tắc vàng không được nhầm")
        b10 = left_block([
            ("1. HT tuyệt đối: đổi thứ tự bất kỳ, tổng giữ nguyên ✓", 25, EMERALD),
            ("2. Bán hội tụ: Riemann ép được tổng về mọi số L!", 25, ROSE),
            ("3. Tích Cauchy = A·B khi ít nhất 1 chuỗi HT tuyệt đối", 25, CYAN),
        ], buff=0.45).move_to(card)
        self.play(FadeOut(pill), run_time=0.6)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, b10), run_time=1.4)
        hdr, body = hdr2, b10
        self.end_seg()

        rem_floor = 183.0 - float(self.renderer.time)
        if rem_floor > 0.1:
            self.wait(rem_floor)
        self._save_cues()
        self.wait(0.8)
