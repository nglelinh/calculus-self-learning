"""Reel calc-1205-shadow-price-kkt:
Nhiều ràng buộc Lagrange, điều kiện LICQ, định lý Bao (giá bóng λ = df*/dc), 4 điều kiện KKT và ứng dụng SVM.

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
from vo_scripts_calc_1205_shadow_price_kkt import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1205_kkt")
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


class ShadowPriceKKT(Scene):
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
        hero = Text("Giá bóng λ &\nĐiều kiện KKT", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Nhân tử Lagrange λ KHÔNG phải biến phụ vô nghĩa!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Định lý Bao: λ đo giá trị biên của ràng buộc", 24, WHITE),
            ("• 4 điều kiện KKT & ứng dụng vào SVM học máy", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_multi_constraints
        self.start_seg("s02_multi_constraints")
        hdr = self.make_header("Lagrange nhiều ràng buộc", "m phương trình đẳng thức g₁(x) = … = g_m(x) = 0")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Hàm Lagrange tổng quát:", 25, WHITE),
            ("L(x, λ)  =  f(x) − Σ (i = 1..m) λ_i · g_i(x)", 25, CYAN),
            ("• Điều kiện cần bậc một:", 25, AMBER),
            ("  ∇f(x*)  =  λ₁∇g₁(x*) + … + λ_m∇g_m(x*)", 25, EMERALD),
            ("  g_i(x*) = 0   với mọi i = 1, …, m", 24, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill = self.make_pill("Không gian pháp tuyến!", "Tại điểm tối ưu, ∇f phải nằm trọn trong không gian sinh bởi {∇g_i}.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_licq_condition
        self.start_seg("s03_licq_condition")
        hdr2 = self.make_header("Điều kiện chính quy (LICQ)", "Khi nào hệ Lagrange hoạt động trơn tru?")
        body2 = left_block([
            ("Linear Independence Constraint Qualification:", 22, AMBER),
            ("• Các vectơ gradient  ∇g₁(x*), …, ∇g_m(x*)", 25, CYAN),
            ("  phải ĐỘC LẬP TUYẾN TÍNH với nhau!", 25, EMERALD),
            ("• Hình học: các mặt ràng buộc cắt nhau gọn gàng,", 23, WHITE),
            ("  không bị tiếp xúc trùng phương hay suy biến thành mũi nhọn.", 22, GREY_A),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill2 = self.make_pill("Coi chừng suy biến!", "Nếu các mặt g_i tiếp xúc tại đỉnh nhọn, có thể KHÔNG tồn tại λ hữu hạn.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_shadow_price
        self.start_seg("s04_shadow_price")
        hdr2 = self.make_header("Ý nghĩa của λ: Giá bóng", "Định lý Bao (Envelope Theorem)")
        body2 = left_block([
            ("Xét bài toán phụ thuộc mức ràng buộc c:", 24, WHITE),
            ("Tối ưu f(x)   với điều kiện   g(x) = c", 26, CYAN),
            ("Gọi  f*(c)  là giá trị tối ưu thu được. Khi đó:", 24, WHITE),
            ("d f*(c) / dc   =   λ*(c)", 32, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tên gọi: Shadow Price (Giá bóng)!", "Đo độ nhạy của hàm mục tiêu khi nới lỏng ràng buộc thêm 1 đơn vị.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_budget_example
        self.start_seg("s05_budget_example")
        hdr2 = self.make_header("Ước lượng nhanh Δf* ≈ λ* · Δc", "Không cần giải lại toàn bộ bài toán!")
        body2 = left_block([
            ("Bài toán tối đa hóa hữu dụng với ngân sách c:", 24, WHITE),
            ("• Giả sử đã giải được nhân tử  λ* = 2.0", 26, AMBER),
            ("• Nếu tăng ngân sách thêm  Δc = 100:", 25, CYAN),
            ("  Δf*  ≈  λ* · Δc  =  2.0 × 100  =  +200  ✓", 26, EMERALD),
            ("• Nếu λ* = 0 ⇒ thêm ngân sách KHÔNG giúp ích gì!", 23, GREY_A),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Quyết định đầu tư cực nhanh!", "Biết λ* giúp biết nên bỏ tiền nới lỏng ràng buộc nào trước.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_kkt_intro
        self.start_seg("s06_kkt_intro")
        hdr2 = self.make_header("Nâng cấp lên Bất đẳng thức", "Điều kiện Karush–Kuhn–Tucker (KKT)")
        body2 = left_block([
            ("Bài toán tối ưu thực tế thường có dạng:", 25, WHITE),
            ("min f(x)   sao cho   g_i(x) ≤ 0   (i = 1..m)", 26, CYAN),
            ("• Ràng buộc có thể 'chạm biên' (g_i = 0)", 24, EMERALD),
            ("• Hoặc 'lỏng lẻo' (g_i < 0 — nằm hẳn bên trong)", 24, GREY_A),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tổng quát hóa hoàn hảo của Lagrange!", "Vừa xử lý được cực trị trong miền, vừa bắt được cực trị trên biên.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_kkt_four
        self.start_seg("s07_kkt_four")
        hdr2 = self.make_header("4 điều kiện KKT chuẩn mực", "Cho bài toán min f(x) với g_i(x) ≤ 0")
        body2 = left_block([
            ("1. Dừng gradient:   ∇f(x*) + Σ λ_i ∇g_i(x*) = 0", 24, WHITE),
            ("2. Khả thi gốc:     g_i(x*) ≤ 0   (mọi i)", 24, CYAN),
            ("3. Khả thi đối ngẫu: λ_i ≥ 0      (mọi i)", 24, AMBER),
            ("4. Độ lệch bù:      λ_i · g_i(x*) = 0   (mọi i)", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nhớ đúng quy ước dấu!", "min f với g_i ≤ 0 ⇒ dấu + trong L = f + Σλ_i g_i và λ_i ≥ 0.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_complementary_slack
        self.start_seg("s08_complementary_slack")
        hdr2 = self.make_header("Ý nghĩa Độ lệch bù", "λ_i · g_i(x*) = 0  chia đôi 2 khả năng")
        body2 = left_block([
            ("• Trường hợp 1: g_i(x*) < 0  (chưa chạm biên)", 25, GREY_A),
            ("  ⇒ Ràng buộc không cản trở ⇒ bắt buộc  λ_i = 0!", 24, CYAN),
            ("• Trường hợp 2: λ_i > 0  (ràng buộc có giá)", 25, EMERALD),
            ("  ⇒ Ràng buộc đang khóa chặt ⇒ bắt buộc  g_i(x*) = 0!", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tài nguyên còn thừa thì giá = 0!", "Ngân sách chưa tiêu hết thì thêm 1 đồng không tạo thêm lợi ích.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_svm_app
        self.start_seg("s09_svm_app")
        hdr2 = self.make_header("Ứng dụng: SVM trong Học máy", "Vì sao gọi là Support Vectors?")
        body2 = left_block([
            ("Bài toán tối đa lề phân loại có dạng KKT:", 24, WHITE),
            ("• Đa số điểm dữ liệu nằm xa biên (g_i < 0):", 24, GREY_A),
            ("  ⇒ λ_i = 0  (bị loại bỏ, không ảnh hưởng siêu phẳng!)", 23, CYAN),
            ("• Vài điểm nằm ĐÚNG trên lề (g_i = 0):", 24, EMERALD),
            ("  ⇒ λ_i > 0  (chính là các Support Vectors!)", 24, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Nghiệm cực kỳ thưa (Sparse)!", "Chỉ cần giữ lại vài vectơ hỗ trợ thay vì hàng triệu điểm dữ liệu.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt Lagrange & KKT", "Trụ cột của tối ưu hóa hiện đại")
        body2 = left_block([
            ("• Nhiều ràng buộc:  ∇f = Σ λ_i ∇g_i  (cần LICQ)", 24, WHITE),
            ("• Định lý Bao:      λ* = d f*(c) / dc  (giá bóng)", 24, AMBER),
            ("• Điều kiện KKT:    dừng • g_i ≤ 0 • λ_i ≥ 0 • λ_i g_i = 0", 23, CYAN),
            ("• Độ lệch bù:       nền tảng của SVM & quy hoạch lồi", 24, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Hiểu sâu bản chất tối ưu!", "Mỗi nhân tử λ mang trực tiếp ý nghĩa kinh tế & hình học.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
