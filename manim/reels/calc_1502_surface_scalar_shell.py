"""Reel calc-1502-surface-scalar-shell:
Tích phân mặt loại một, đối xứng, khối lượng/trọng tâm/mômen quán tính vỏ cầu và nhiệt độ trung bình.
"""
from __future__ import annotations

import json
from pathlib import Path
from manim import *

from common import FONT, fitw
from reel_bg import add_bg, TITLE_FONT
from vo_scripts_calc_1502_surface_scalar_shell import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_1502_sss")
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


class SurfaceScalarShell(Scene):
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
        hero = Text("Tích phân mặt\nloại một (Vô hướng)", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Cân một vỏ mỏng cong & đo nhiệt độ mặt cầu!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hcard = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Cộng dồn mật độ f(x, y, z) trên mặt cong S", 24, WHITE),
            ("• Đối xứng, trọng tâm & mômen quán tính vỏ", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hcard)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hcard), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hcard, ht)), run_time=0.6)

        self.start_seg("s02_def")
        hdr = self.make_header("Định nghĩa tích phân mặt", "Nhân giá trị hàm với diện tích mảnh dS")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Với mặt S tham số hóa bởi r(u, v), (u, v) ∈ D:", 24, WHITE),
            ("  ∬_S f(x, y, z) dS", 30, CYAN),
            ("  =  ∬_D f(r(u, v)) · | r_u × r_v | du dv", 25, EMERALD),
            ("• Khi f ≡ 1 ⇒ đúng bằng diện tích mặt S!", 24, AMBER),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Tổng quát hóa trực tiếp tích phân đường!", "Đường cong nhân ds = |r'|dt • Mặt cong nhân dS = |r_u×r_v|dudv.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        slides = [
            ("s03_independence", "Bất biến với định hướng", "Không cần chọn mặt trong hay mặt ngoài", [
                ("Vì ta lấy ĐỘ DÀI  | r_u × r_v | ≥ 0:", 25, EMERALD),
                ("• Đổi thứ tự (u, v) → (v, u): dấu không đổi!", 24, WHITE),
                ("• Áp dụng được cả cho dải Möbius 1 phía!", 24, CYAN),
                ("• Đúng bản chất vật lý: khối lượng luôn ≥ 0.", 24, AMBER),
            ], "Khác hẳn tích phân thông lượng loại hai!", "Thông lượng có dấu (+) hoặc (−) tùy chọn chiều pháp tuyến.", EMERALD),
            ("s04_symmetry", "Tuyệt chiêu đối xứng", "Cắt giảm 90% công tính toán tay", [
                ("Ví dụ: mặt cầu S tâm tại gốc tọa độ O:", 25, WHITE),
                ("• ∬_S z dS  =  0   (hàm lẻ theo z!)", 26, EMERALD),
                ("• ∬_S x³ dS =  0   (hàm lẻ theo x!)", 26, CYAN),
                ("• ∬_S x² dS = ∬_S y² dS = ∬_S z² dS = (1/3) ∬_S R² dS", 21, AMBER),
            ], "Tính chất đối xứng mặt cầu siêu mạnh!", "Cộng x² + y² + z² = R² ⇒ mỗi số hạng bằng (4/3)πR⁴!", AMBER),
            ("s05_shell_mass", "Khối lượng vỏ mỏng", "Mật độ khối lượng mặt ρ(x, y, z)", [
                ("Đơn vị của ρ: kg / m² (khối lượng trên diện tích)", 23, WHITE),
                ("  M  =  ∬_S ρ(x, y, z) dS", 30, CYAN),
                ("Ví dụ vỏ cầu bán kính R, ρ = ρ₀ cos²φ:", 24, EMERALD),
                ("  M  =  ρ₀ R² · 2π · ∫₀^π cos²φ sin φ dφ = (4/3)π ρ₀ R²", 20, AMBER),
            ], "Vật lý thực tế: bình áp suất, mái vòm, vỏ vệ tinh!", "Mọi tấm mỏng có mật độ biến thiên đều tính theo cách này.", CYAN),
            ("s06_centroid", "Trọng tâm vỏ mỏng", "Trung bình có trọng số theo mật độ ρ", [
                ("Tọa độ trọng tâm của bề mặt S:", 25, WHITE),
                ("  x̄ = (1/M) ∬_S x ρ dS", 26, CYAN),
                ("  ȳ = (1/M) ∬_S y ρ dS", 26, EMERALD),
                ("  z̄ = (1/M) ∬_S z ρ dS", 26, AMBER),
            ], "Vỏ bán cầu đều bán kính R: z̄ = R/2!", "Chính xác nằm giữa đáy và đỉnh — khác quả đặc (3R/8).", EMERALD),
            ("s07_inertia_shell", "Mômen quán tính vỏ cầu", "Tính quanh trục z đi qua tâm", [
                ("Khoảng cách bình phương tới trục z:  x² + y²", 24, WHITE),
                ("  I_z = ∬_S (x² + y²) ρ dS", 28, CYAN),
                ("Dùng đối xứng:  ∬(x²+y²) dS = (2/3) ∬ R² dS", 24, EMERALD),
                ("  ⇒  I_z  =  (2/3) M R²", 32, AMBER),
            ], "Hệ số 2/3 xuất hiện chỉ trong 2 dòng!", "Nhờ đối xứng x² + y² + z² = R² không cần tính tích phân khó.", AMBER),
            ("s08_avg_temp", "Nhiệt độ trung bình mặt cầu", "Chia tổng tích phân cho diện tích S(S)", [
                ("Định nghĩa giá trị trung bình trên mặt S:", 25, WHITE),
                ("  T_TB  =  (1 / S(S)) · ∬_S T(x, y, z) dS", 26, CYAN),
                ("Nếu T = T₀ cos²φ (nóng ở 2 cực, lạnh xích đạo):", 23, EMERALD),
                ("  T_TB = (4/3 π T₀ R²) / (4π R²) = T₀ / 3 !", 25, AMBER),
            ], "Nhớ chia cho diện tích mặt S = 4πR²!", "Thể hiện trực quan khí hậu trung bình toàn hành tinh.", CYAN),
            ("s09_vs_volume", "So sánh: Vỏ rỗng vs Đặc", "Cùng khối lượng M, cùng bán kính R", [
                ("• Quả cầu đặc (tích phân thể tích):", 25, CYAN),
                ("    I_z  =  (2/5) M R²   (= 0.40 M R²)", 27, WHITE),
                ("• Vỏ cầu rỗng (tích phân mặt):", 25, ROSE),
                ("    I_z  =  (2/3) M R²   (≈ 0.67 M R²)", 27, AMBER),
            ], "Vỏ rỗng khó quay hơn 67%!", "Khối lượng tập trung càng xa trục quay ⇒ quán tính càng lớn.", ROSE),
            ("s10_summary", "Tổng kết loại một", "4 ý cốt lõi", [
                ("• Công thức: ∬_S f dS = ∬_D f |r_u × r_v| dudv.", 24, CYAN),
                ("• Không phụ thuộc hướng pháp tuyến mặt.", 25, EMERALD),
                ("• Săn đối xứng trước khi khai triển tham số.", 25, AMBER),
                ("• Ứng dụng: khối lượng, trọng tâm, I_z, f_TB.", 25, ROSE),
            ], "Tiếp theo: tích phân mặt có hướng (Thông lượng)!", "Khi đại lượng là trường vectơ chảy xuyên qua bề mặt.", EMERALD),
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
