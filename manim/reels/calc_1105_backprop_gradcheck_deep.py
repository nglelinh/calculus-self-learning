"""Reel calc-1105-backprop-gradcheck-deep:
Đồ thị tính toán, 3 cổng gradient (+, ×, max), quy tắc cộng nhánh, O(1) vs O(N), sigmoid & gradcheck.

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
from vo_scripts_calc_1105_backprop_gradcheck_deep import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1105_bgd")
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


class BackpropGradcheckDeep(Scene):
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
        hero = Text("Lan truyền ngược\n& Quy tắc chuỗi", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Tính gradient hàng tỷ trọng số trong 1 lượt!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• 3 cổng gradient (+, ×, max) & quy tắc cộng nhánh", 24, WHITE),
            ("• Đạo hàm sigmoid, mất gradient & gradcheck", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_comp_graph
        self.start_seg("s02_comp_graph")
        hdr = self.make_header("Đồ thị tính toán", "Bẻ hàm phức tạp thành các nút sơ cấp")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Mọi mạng nơ-ron là chuỗi các phép toán đơn giản:", 24, WHITE),
            ("  x, w  →  [ × ]  →  [ + ]  →  [ σ ]  →  L", 26, CYAN),
            ("• Lượt xuôi (Forward): tính giá trị từ trái → phải", 24, EMERALD),
            ("• Lưu lại giá trị trung gian để dùng khi quay về!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Chia để trị ở mức cực đại!", "Không bao giờ phải viết công thức đạo hàm khổng lồ cho cả mạng.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_local_grad
        self.start_seg("s03_local_grad")
        hdr2 = self.make_header("Quy tắc chuỗi tại 1 nút", "Mỗi nút chỉ cần biết đạo hàm cục bộ của nó")
        body2 = left_block([
            ("Giả sử nút tính z = g(x) nhận gradient từ sau về:", 23, WHITE),
            ("  ∂L / ∂x  =  ( ∂L / ∂z )  ·  ( ∂z / ∂x )", 27, EMERALD),
            ("• ∂L/∂z : gradient thượng nguồn (upstream)", 24, CYAN),
            ("• ∂z/∂x : đạo hàm cục bộ (local)", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Thượng nguồn × Cục bộ = Truyền tiếp!", "Mỗi nút hoàn toàn độc lập — không cần biết phần còn lại của mạng.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_sum_branches
        self.start_seg("s04_sum_branches")
        hdr2 = self.make_header("Quy tắc cộng qua các nhánh", "Khi một biến tham gia nhiều đường đi")
        body2 = left_block([
            ("Nếu x ảnh hưởng đến L qua k nhánh u₁, u₂, …, u_k:", 23, WHITE),
            ("∂L / ∂x  =  ∑ᵢ ( ∂L / ∂uᵢ ) · ( ∂uᵢ / ∂x )", 26, CYAN),
            ("• Lượt xuôi: biến x RẼ NHÁNH", 25, AMBER),
            ("• Lượt ngược: các gradient CỘNG DỒN lại! ✓", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Lỗi phổ biến nhất khi code backprop!", "Phải dùng += (cộng dồn) thay vì = (ghi đè) khi tích lũy gradient.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_gate_intuition
        self.start_seg("s05_gate_intuition")
        hdr2 = self.make_header("3 cổng gradient siêu dễ nhớ", "Đọc vị mọi lượt ngược chỉ trong 3 giây")
        body2 = left_block([
            ("• Cổng cộng (z = x + y): bộ PHÂN PHỐI", 24, EMERALD),
            ("  g_x = g_z,   g_y = g_z", 24, WHITE),
            ("• Cổng nhân (z = x · y): bộ ĐỔI CHỖ", 24, CYAN),
            ("  g_x = y · g_z,   g_y = x · g_z", 24, WHITE),
            ("• Cổng max (ReLU / max): bộ ĐỊNH TUYẾN", 24, AMBER),
            ("  Chuyển hết g_z cho nhánh lớn hơn, nhánh kia = 0!", 22, WHITE),
        ], max_w=7.0, buff=0.22).move_to(card)
        pill2 = self.make_pill("Biết 3 cổng này là tính tay được cả mạng!", "Mọi thư viện PyTorch/JAX đều thực thi đúng 3 quy tắc này.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_reverse_vs_forward
        self.start_seg("s06_reverse_vs_forward")
        hdr2 = self.make_header("Vì sao phải đi NGƯỢC?", "So sánh chi phí với sai phân hữu hạn")
        body2 = left_block([
            ("Mạng có N = 1,000,000 tham số, đầu ra L ∈ ℝ¹:", 23, WHITE),
            ("• Sai phân hữu hạn: cần N + 1 lượt xuôi (O(N))", 24, ROSE),
            ("• Lan truyền ngược: đúng 1 lượt xuôi + 1 ngược (O(1))", 23, EMERALD),
            ("⇒ Nhanh hơn HÀNG TRIỆU LẦN!", 27, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Ít đầu ra + nhiều đầu vào ⇒ Reverse-mode!", "Đó là lý do cả ngành AI hiện đại tồn tại được.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_logistic_neuron
        self.start_seg("s07_logistic_neuron")
        hdr2 = self.make_header("Nơ-ron Logistic (Sigmoid)", "Đạo hàm tự biểu diễn bằng chính nó")
        body2 = left_block([
            ("Hàm sigmoid:   σ(z) = 1 / (1 + e^{−z})", 26, CYAN),
            ("Đạo hàm cực đẹp:", 25, WHITE),
            ("  σ'(z)  =  σ(z) · ( 1 − σ(z) )", 29, EMERALD),
            ("• Lượt ngược dùng lại ngay s = σ(z) đã cache!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Không cần tính lại hàm mũ e^{−z}!", "Một phép trừ và một phép nhân là xong ngay đạo hàm.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_vanishing_grad
        self.start_seg("s08_vanishing_grad")
        hdr2 = self.make_header("Hiện tượng mất gradient", "Mặt trái của hàm kích hoạt sigmoid")
        body2 = left_block([
            ("Vì  s · (1 − s)  đạt cực đại tại s = 0.5:", 25, WHITE),
            ("  max σ'(z)  =  0.5 × 0.5  =  0.25", 28, AMBER),
            ("• Qua 10 lớp mạng sâu liên tiếp:", 25, CYAN),
            ("  0.25¹⁰  ≈  9.5 × 10⁻⁷   (gần như bằng 0!)", 25, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Động lực ra đời của ReLU và ResNet!", "ReLU có đạo hàm = 1 ở miền dương nên không làm tắt gradient.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_gradcheck
        self.start_seg("s09_gradcheck")
        hdr2 = self.make_header("Kiểm tra gradient (Gradcheck)", "Chắc chắn 100% code backprop không sai")
        body2 = left_block([
            ("Tính đạo hàm số bằng sai phân trung tâm (h = 10⁻⁵):", 22, WHITE),
            ("g_num  =  [ L(w + h) − L(w − h) ] / (2h)", 26, CYAN),
            ("Sai số tương đối:", 24, AMBER),
            ("|g_ana − g_num| / max(|g_ana|, |g_num|)  <  10⁻⁷ ✓", 22, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Dùng float64 khi chạy gradcheck!", "Nếu sai lệch > 10⁻⁵ thường do quên cộng nhánh hoặc sai dấu trừ.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tổng kết Backpropagation", "Giải tích là trái tim của AI")
        body2 = left_block([
            ("1. Bẻ hàm thành đồ thị & nhân ngược từng nút.", 24, CYAN),
            ("2. Rẽ nhánh xuôi ⇒ cộng dồn gradient ngược.", 24, EMERALD),
            ("3. O(1) lượt ngược đánh bại O(N) sai phân.", 24, AMBER),
            ("4. Luôn kiểm chứng code bằng gradcheck.", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hiểu sâu bản chất quy tắc chuỗi!", "Từ đạo hàm lớp 12 đến huấn luyện mô hình ngôn ngữ lớn.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
