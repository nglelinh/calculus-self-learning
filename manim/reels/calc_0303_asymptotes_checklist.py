"""Reel calc-0303-asymptotes-checklist:
Quy trình 6 bước khảo sát hàm số, phân biệt 3 loại tiệm cận, ví dụ (x²+1)/(x-1) và 2 bẫy kinh điển.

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
from vo_scripts_calc_0303_asymptotes_checklist import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0303_asy")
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


class AsymptotesChecklist(Scene):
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
        hero = Text("Khảo sát hàm số &\n3 loại Tiệm cận", font=TITLE_FONT, font_size=46, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Sót một tiệm cận — sai lệch toàn bộ đồ thị!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Khung 6 bước chuẩn không bỏ sót đặc trưng", 24, WHITE),
            ("• Phân biệt tiệm cận đứng vs lỗ hổng 0/0", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_domain_sym
        self.start_seg("s02_domain_sym")
        hdr = self.make_header("Bước 1: Tập xác định & Đối xứng", "Đọc cấu trúc hàm trước khi tính đạo hàm")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("• Tìm miền D (mẫu ≠ 0, biểu thức trong căn ≥ 0)", 24, CYAN),
            ("• Hàm chẵn: f(−x) = f(x)", 26, EMERALD),
            ("  ⇒ Đồ thị đối xứng qua trục Oy", 22, GREY_A),
            ("• Hàm lẻ: f(−x) = −f(x)", 26, AMBER),
            ("  ⇒ Đồ thị đối xứng qua gốc tọa độ O", 22, GREY_A),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill = self.make_pill("Tiết kiệm 50% công sức!", "Chỉ cần khảo sát nhánh x ≥ 0 rồi lấy đối xứng.", EMERALD)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_vert_asym
        self.start_seg("s03_vert_asym")
        hdr2 = self.make_header("Bước 2: Săn Tiệm cận đứng", "Coi chừng bẫy lỗ hổng dạng 0/0!")
        body2 = left_block([
            ("Tại điểm x₀ làm mẫu bằng 0:", 25, WHITE),
            ("• Nếu tử ≠ 0 ⇒ lim f(x) = ±∞", 25, CYAN),
            ("  ⇒ x = x₀ là TIỆM CẬN ĐỨNG ✓", 25, EMERALD),
            ("• Nếu dạng 0/0 và rút gọn được (x − x₀):", 25, ROSE),
            ("  ⇒ Chỉ là LỖ HỔNG (gián đoạn khử được) ✗", 24, ROSE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Kiểm tra cả hai phía x₀⁻ và x₀⁺!", "Dấu ±∞ quyết định nhánh đồ thị vọt lên hay cắm xuống.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_horiz_slant
        self.start_seg("s04_horiz_slant")
        hdr2 = self.make_header("Bước 3: Tiệm cận ngang & Xiên", "Hành vi đường cong khi x → ±∞")
        body2 = left_block([
            ("• Tiệm cận ngang (TCN): y = L", 26, CYAN),
            ("  khi lim (x → ±∞) f(x) = L hữu hạn", 23, GREY_A),
            ("• Tiệm cận xiên (TCX): y = ax + b", 26, AMBER),
            ("  a = lim f(x)/x,   b = lim [f(x) − ax]", 24, WHITE),
            ("• Hàm hữu tỷ bậc tử = bậc mẫu + 1:", 24, EMERALD),
            ("  ⇒ Chia đa thức: f(x) = ax + b + R(x)/Q(x)", 23, EMERALD),
        ], max_w=7.0, buff=0.26).move_to(card)
        pill2 = self.make_pill("Không bao giờ vừa có TCN vừa có TCX cùng 1 phía!", "Hoặc tiến về hằng số L, hoặc bám sát đường thẳng nghiêng.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_four_shapes
        self.start_seg("s05_four_shapes")
        hdr2 = self.make_header("Bước 4: Ghép dấu f' và f''", "4 dáng cung cong cơ bản mọi đồ thị")
        body2 = left_block([
            ("• f' > 0,  f'' > 0  ⇒  Tăng & Lồi (cong lên ↗)", 25, EMERALD),
            ("• f' > 0,  f'' < 0  ⇒  Tăng & Lõm (vòng xuống ↗)", 25, CYAN),
            ("• f' < 0,  f'' > 0  ⇒  Giảm & Lồi (võng xuống ↘)", 25, AMBER),
            ("• f' < 0,  f'' < 0  ⇒  Giảm & Lõm (cắm xuống ↘)", 25, ROSE),
            ("Đổi dấu f' → Cực trị • Đổi dấu f'' → Điểm uốn", 23, WHITE),
        ], max_w=7.0, buff=0.34).move_to(card)
        pill2 = self.make_pill("4 miếng ghép hoàn chỉnh!", "Mọi đường cong trơn đều ghép từ đúng 4 dáng này.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_example_setup
        self.start_seg("s06_example_setup")
        hdr2 = self.make_header("Ví dụ: f(x) = (x² + 1) / (x − 1)", "Chia đa thức mở khóa mọi tiệm cận")
        body2 = left_block([
            ("• Tập xác định: D = ℝ \\ {1}", 25, WHITE),
            ("• Chia đa thức gọn gàng:", 25, AMBER),
            ("  f(x) = x + 1 + 2 / (x − 1)", 30, CYAN),
            ("• Tiệm cận đứng: x = 1 (vì tử = 2 ≠ 0)", 25, ROSE),
            ("• Tiệm cận xiên: y = x + 1 (phần dư → 0)", 25, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Viết gọn 1 dòng — lộ 2 tiệm cận!", "Giao điểm 2 tiệm cận I(1, 2) chính là tâm đối xứng!", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_example_deriv
        self.start_seg("s07_example_deriv")
        hdr2 = self.make_header("Đạo hàm cấp 1 từ dạng đã chia", "Nhanh hơn gấp 3 lần quy tắc thương!")
        body2 = left_block([
            ("Từ  f(x) = x + 1 + 2(x − 1)⁻¹:", 25, GREY_A),
            ("f'(x) = 1 − 2 / (x − 1)²", 30, CYAN),
            ("Giải  f'(x) = 0  ⇔  (x − 1)² = 2:", 26, AMBER),
            ("• x₁ = 1 − √2 ≈ −0.41", 26, EMERALD),
            ("• x₂ = 1 + √2 ≈  2.41", 26, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Dấu f'(x) theo (x − 1)² − 2:", "Dương ngoài (x₁, x₂), âm trong (x₁, 1) và (1, x₂).", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_example_concav
        self.start_seg("s08_example_concav")
        hdr2 = self.make_header("Độ lồi lõm & Cực trị", "Phân loại dứt khoát bằng f''(x)")
        body2 = left_block([
            ("f''(x) = 4 / (x − 1)³", 30, AMBER),
            ("• Nhánh x < 1:  f'' < 0 (LÕM)", 25, ROSE),
            ("  ⇒ Cực đại tại x = 1 − √2,  y = 2 − 2√2", 24, WHITE),
            ("• Nhánh x > 1:  f'' > 0 (LỒI)", 25, EMERALD),
            ("  ⇒ Cực tiểu tại x = 1 + √2,  y = 2 + 2√2", 24, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Không có điểm uốn!", "f'' đổi dấu qua x = 1 nhưng x = 1 không thuộc tập xác định.", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_traps
        self.start_seg("s09_traps")
        hdr2 = self.make_header("2 cái bẫy kinh điển", "Rất nhiều bạn mất điểm oan ở đây!")
        body2 = left_block([
            ("1. Bỏ sót TCN phía −∞ khi có căn bậc hai:", 25, ROSE),
            ("   f(x) = x / √(x² + 1)  ⇒  y = +1 (+∞) & y = −1 (−∞)", 22, WHITE),
            ("2. Nghĩ đồ thị KHÔNG ĐƯỢC cắt tiệm cận:", 25, AMBER),
            ("   SAI! Chỉ cấm cắt TCĐ (ngoài TXĐ).", 23, CYAN),
            ("   Đồ thị vẫn có thể cắt TCN/TCX ở vùng hữu hạn!", 23, EMERALD),
        ], max_w=7.0, buff=0.30).move_to(card)
        pill2 = self.make_pill("Ví dụ cắt TCN vô số lần!", "y = sin(x)/x cắt đường y = 0 mãi mãi nhưng vẫn tiến về 0.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt quy trình chuẩn", "Nắm chắc 4 trụ cột — vẽ đúng mọi đồ thị")
        body2 = left_block([
            ("1. Tập xác định D & Đối xứng chẵn/lẻ", 25, WHITE),
            ("2. Tiệm cận đứng (tránh 0/0), ngang & xiên", 25, CYAN),
            ("3. Dấu f' (đơn điệu, cực trị) & f'' (lồi/lõm, uốn)", 25, EMERALD),
            ("4. Phác họa 2 nhánh bám sát tiệm cận", 25, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Bảng biến thiên là bản đồ!", "Đọc đủ 4 mục là không bao giờ vẽ lệch dáng.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
