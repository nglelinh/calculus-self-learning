"""Reel calc-0004-quantifiers-proof-toolkit:
Ngôn ngữ chứng minh giải tích: lượng từ ∀/∃, phủ định, trực tiếp, phản đảo, phản chứng, quy nạp & phản ví dụ.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_0004_quantifiers_proof_toolkit import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0004_qpt")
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


class QuantifiersProofToolkit(Scene):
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
        hero = Text("Ngôn ngữ chứng minh\ntrong Giải tích", font=TITLE_FONT, font_size=42, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Đọc vị ký hiệu ∀, ∃ và 4 kỹ thuật chứng minh cốt lõi!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Thứ tự lượng từ ∀/∃ & quy tắc phủ định", 24, WHITE),
            ("• Phản đảo, phản chứng, quy nạp & phản ví dụ", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_quantifiers")
        hdr = self.make_header("Lượng từ ∀ và ∃", "Thứ tự quyết định hoàn toàn ý nghĩa!")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• ∀ : 'với mọi'   •   ∃ : 'tồn tại ít nhất một'", 24, CYAN),
            ("• ∀x ∈ ℝ, ∃y ∈ ℝ :  y > x   (ĐÚNG!)", 25, EMERALD),
            ("• ∃y ∈ ℝ, ∀x ∈ ℝ :  y > x   (SAI!)", 25, ROSE),
            ("⇒  ∀x ∃y  KHÁC HOÀN TOÀN  ∃y ∀x !", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Trong ε–δ: δ ĐƯỢC PHÉP phụ thuộc vào ε!", "Vì ∃δ đứng SAU ∀ε nên mỗi ε có thể chọn δ riêng.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_negation", "Quy tắc phủ định mệnh đề", "Lật công tắc từng lượng từ một", [
                ("• ¬(∀x P(x))  ⇔  ∃x (¬P(x))", 27, CYAN),
                ("• ¬(∃x P(x))  ⇔  ∀x (¬P(x))", 27, EMERALD),
                ("Ví dụ phủ định định nghĩa giới hạn:", 24, WHITE),
                ("  ∃ε > 0, ∀δ > 0, ∃x : 0<|x−a|<δ & |f−L|≥ε", 20, ROSE),
            ], "Đừng quên phủ định mệnh đề P ở cuối!", "Thường dùng để chứng minh một giới hạn KHÔNG tồn tại.", ROSE),
            ("s04_direct_proof", "Chứng minh trực tiếp (P ⇒ Q)", "Nháp ngược, viết xuôi!", [
                ("• Bắt đầu từ giả thiết P đúng.", 25, WHITE),
                ("• Chuỗi suy luận logic hợp lệ:", 24, CYAN),
                ("    P  ⇒  P₁  ⇒  P₂  ⇒  …  ⇒  Q", 28, EMERALD),
                ("• Mẹo ε–δ: giải ngược |f−L| < ε để tìm δ trước!", 23, AMBER),
            ], "Không được lấy điều cần chứng minh làm giả thiết!", "Viết lại từ δ đã chọn để chứng minh xuôi ra |f−L| < ε.", EMERALD),
            ("s05_contrapositive", "Chứng minh phản đảo", "Khi đi ngược dễ hơn đi xuôi", [
                ("Đẳng thức logic tuyệt đối:", 25, WHITE),
                ("   ( P  ⇒  Q )   ⇔   ( ¬Q  ⇒  ¬P )", 28, CYAN),
                ("Ví dụ: 'n² chẵn ⇒ n chẵn'", 25, EMERALD),
                ("  Phản đảo: 'n lẻ ⇒ n² = (2k+1)² lẻ' (1 dòng!)", 22, AMBER),
            ], "Luôn thử phản đảo khi thấy điều kiện chẵn/lẻ!", "Khác hẳn mệnh đề đảo Q ⇒ P (không tương đương!).", CYAN),
            ("s06_contradiction", "Chứng minh phản chứng", "Đẩy giả thiết sai vào ngõ cụt mâu thuẫn", [
                ("Cấu trúc 3 bước kinh điển:", 25, WHITE),
                ("1) Giả sử điều cần chứng minh là SAI (¬P).", 24, ROSE),
                ("2) Suy luận hợp lệ dẫn tới mâu thuẫn (R ∧ ¬R).", 23, CYAN),
                ("3) Kết luận: giả sử sai ⇒ P BẮT BUỘC đúng!", 24, EMERALD),
            ], "Vũ khí chứng minh tính DUY NHẤT & VÔ TỶ!", "Ví dụ: tính duy nhất của giới hạn, vô số số nguyên tố.", EMERALD),
            ("s07_sqrt2_demo", "Kinh điển: √2 là số vô tỷ", "Chứng minh gọn trong 4 dòng", [
                ("• Giả sử √2 = p / q  (phân số tối giản).", 24, WHITE),
                ("• Bình phương: p² = 2q² ⇒ p² chẵn ⇒ p = 2k.", 24, CYAN),
                ("• Thay lại: 4k² = 2q² ⇒ q² = 2k² ⇒ q chẵn!", 24, AMBER),
                ("• Cả p và q cùng chia hết 2 ⇒ MÂU THUẪN! ✓", 24, ROSE),
            ], "Tuyệt tác phản chứng hơn 2.500 năm tuổi!", "Suy luận thuần túy mà không cần máy tính hay xấp xỉ số.", AMBER),
            ("s08_induction", "Quy nạp toán học (∀n ∈ ℕ)", "Hiệu ứng quân cờ Domino vô hạn", [
                ("1) Bước cơ sở: kiểm tra P(1) đúng.", 25, CYAN),
                ("2) Giả thiết quy nạp: giả sử P(k) đúng.", 25, WHITE),
                ("3) Bước quy nạp: chứng minh P(k + 1) đúng.", 25, EMERALD),
                ("⇒ Đổ hết vô hạn quân domino với mọi n ≥ 1!", 24, AMBER),
            ], "Thiếu bước cơ sở = domino không bao giờ đổ!", "Không bao giờ được bỏ qua việc kiểm tra n = 1 (hoặc n₀).", CYAN),
            ("s09_counterexample", "Sức mạnh của 1 phản ví dụ", "Bác bỏ khẳng định 'mọi' chỉ trong 1 giây", [
                ("• Muốn chứng minh '∀x P(x)': phải đúng MỌI x.", 24, WHITE),
                ("• Muốn bác bỏ '∀x P(x)': chỉ cần 1 x₀ sai!", 24, ROSE),
                ("Ví dụ: 'Liên tục ⇒ Khả vi' là SAI!", 25, AMBER),
                ("  Phản ví dụ:  f(x) = |x|  tại  x = 0.", 26, EMERALD),
            ], "Học giải tích giỏi = thuộc bộ phản ví dụ chuẩn!", "Ví dụ: sin(1/x), |x|, hàm Dirichlet, chuỗi điều hòa.", ROSE),
            ("s10_summary", "Tổng kết bộ công cụ logic", "6 kỹ thuật dùng suốt sự nghiệp toán", [
                ("• Thứ tự ∀/∃  &  lật công tắc khi phủ định.", 24, CYAN),
                ("• Trực tiếp (nháp ngược, viết xuôi).", 25, EMERALD),
                ("• Phản đảo (¬Q ⇒ ¬P)  &  Phản chứng.", 25, AMBER),
                ("• Quy nạp Domino  &  1 Phản ví dụ duy nhất.", 24, ROSE),
            ], "Sẵn sàng chinh phục giới hạn & ε–δ!", "Tư duy logic rõ ràng giúp mọi định lý trở nên hiển nhiên.", EMERALD),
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
