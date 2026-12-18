"""Reel calc-0605-surplus-poiseuille:
Thặng dư tiêu dùng/sản xuất, giá trị hiện tại dòng tiền liên tục, định luật Poiseuille (R⁴) và cung lượng tim.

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
from vo_scripts_calc_0605_surplus_poiseuille import SEGMENTS

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9.0
config.frame_height = 16.0
config.frame_rate = 24

WORK_DIR = Path("/tmp/vo_calc_0605_ecp")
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


class SurplusPoiseuille(Scene):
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
        hero = Text("Kinh tế, Tài chính\n& Định luật Poiseuille", font=TITLE_FONT, font_size=44, color=WHITE, line_spacing=1.2)
        fitw(hero, 7.8)
        hero.move_to([0, 3.8, 0])
        sub = Text("Mạch hẹp 10% làm lưu lượng máu tụt gần 35%!", font=FONT, font_size=25, color=AMBER)
        fitw(sub, 7.6)
        sub.next_to(hero, DOWN, buff=0.45)
        hook_card = self.make_card(w=7.7, h=2.1, y=0.2, stroke=CYAN)
        ht = left_block([
            ("• Thặng dư tiêu dùng, sản xuất & giá trị hiện tại", 24, WHITE),
            ("• Hồ sơ parabol & lũy thừa bậc 4 của Poiseuille", 24, CYAN),
        ], max_w=7.0, buff=0.28).move_to(hook_card)
        self.play(FadeIn(hero, shift=DOWN * 0.25), FadeIn(sub, shift=UP * 0.2), FadeIn(hook_card), FadeIn(ht), run_time=1.8)
        self.end_seg()
        self.play(FadeOut(VGroup(hero, sub, hook_card, ht)), run_time=0.6)

        # s02_consumer_surplus
        self.start_seg("s02_consumer_surplus")
        hdr = self.make_header("Thặng dư tiêu dùng (CS)", "Phần lợi người mua được hưởng dưới đường cầu")
        card = self.make_card(h=5.2, y=1.35)
        body = left_block([
            ("Tại điểm cân bằng thị trường (Q*, P*):", 25, WHITE),
            ("• Người mua sẵn sàng trả D(q) ≥ P*", 24, CYAN),
            ("• Lợi ích cộng dồn của mọi người mua:", 24, AMBER),
            ("  CS  =  ∫₀^{Q*} [ D(q) − P* ] dq", 29, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill = self.make_pill("Diện tích tam giác cong phía trên P*!", "Càng nhiều người mua đánh giá cao sản phẩm, CS càng lớn.", CYAN)
        self.play(FadeIn(hdr), FadeIn(card), FadeIn(body), FadeIn(pill), run_time=1.6)
        self.end_seg()

        # s03_producer_surplus
        self.start_seg("s03_producer_surplus")
        hdr2 = self.make_header("Thặng dư sản xuất (PS)", "Cực đại hóa tổng phúc lợi tại cân bằng")
        body2 = left_block([
            ("• Người bán sẵn sàng cung ứng ở mức giá S(q) ≤ P*", 24, WHITE),
            ("• Thặng dư sản xuất:", 25, CYAN),
            ("  PS  =  ∫₀^{Q*} [ P* − S(q) ] dq", 29, AMBER),
            ("• Tổng phúc lợi xã hội:", 25, EMERALD),
            ("  CS + PS = ∫₀^{Q*} [ D(q) − S(q) ] dq", 27, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Điểm cân bằng: D(Q*) = S(Q*)!", "Mọi sự lệch khỏi Q* đều sinh ra tổn thất vô ích (deadweight loss).", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s04_present_value
        self.start_seg("s04_present_value")
        hdr2 = self.make_header("Dòng tiền liên tục (PV)", "Chiết khấu lãi suất kép liên tục e^{−rt}")
        body2 = left_block([
            ("1 đồng thu được sau t năm có giá trị hiện tại e^{−rt}", 23, WHITE),
            ("• Dòng thu nhập f(t) chảy suốt [0, T] (lãi suất r):", 23, CYAN),
            ("  PV  =  ∫₀ᵀ f(t) · e^{−rt} dt", 30, EMERALD),
            ("• Giá trị tương lai sau T năm:", 24, AMBER),
            ("  FV  =  e^{rT} · PV  =  ∫₀ᵀ f(t) · e^{r(T−t)} dt", 25, AMBER),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Nếu f(t) = f₀ và T → ∞:", "PV = f₀ / r (công thức định giá cổ tức / trái phiếu vĩnh cửu!).", AMBER)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s05_poiseuille_setup
        self.start_seg("s05_poiseuille_setup")
        hdr2 = self.make_header("Dòng chảy tầng trong ống mạch", "Hồ sơ vận tốc parabol v(r)")
        body2 = left_block([
            ("Ống trụ bán kính R, dài L, chênh áp ΔP, độ nhớt η:", 23, WHITE),
            ("v(r)  =  (ΔP / 4ηL) · (R² − r²)", 28, CYAN),
            ("• Tại tâm ống (r = 0): vận tốc CỰC ĐẠI!", 24, EMERALD),
            ("• Sát thành ống (r = R): v(R) = 0 (bám dính ma sát)", 24, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Vì sao phải dùng tích phân?", "Mỗi lớp chất lỏng cách tâm đoạn r chảy với một tốc độ khác nhau!", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s06_ring_slice
        self.start_seg("s06_ring_slice")
        hdr2 = self.make_header("Cắt vòng đồng tâm", "Tích phân lưu lượng qua mặt cắt tròn")
        body2 = left_block([
            ("Xét vòng mỏng bán kính r, bề dày dr:", 25, WHITE),
            ("• Diện tích vòng:  dA = 2πr dr", 27, AMBER),
            ("• Lưu lượng qua vòng:  dQ = v(r) · 2πr dr", 26, CYAN),
            ("• Tổng lưu lượng máu qua ống:", 24, WHITE),
            ("  Q = (πΔP / 2ηL) · ∫₀ᴿ (R²r − r³) dr", 26, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Đúng nguyên tắc cắt lát!", "Chia mặt cắt thành các vòng đồng tốc rồi cộng dồn từ 0 đến R.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s07_poiseuille_law
        self.start_seg("s07_poiseuille_law")
        hdr2 = self.make_header("Định luật Poiseuille", "Sức mạnh kinh ngạc của lũy thừa bậc 4")
        body2 = left_block([
            ("∫₀ᴿ (R²r − r³) dr = [ ½R²r² − ¼r⁴ ]₀ᴿ = ¼ R⁴", 24, CYAN),
            ("Nhân với hằng số phía trước:", 25, WHITE),
            ("Q  =  ( π · ΔP · R⁴ ) / ( 8 · η · L )", 30, EMERALD),
            ("• Lưu lượng tỷ lệ thuận với  R⁴ !", 27, ROSE),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Nhạy cảm khủng khiếp với bán kính R!", "Chỉ cần thay đổi nhỏ về đường kính mạch, lưu lượng biến động cực lớn.", ROSE)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.5)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s08_plaque_math
        self.start_seg("s08_plaque_math")
        hdr2 = self.make_header("Hệ quả y học đáng sợ", "Khi mảng xơ vữa làm hẹp lòng động mạch")
        body2 = left_block([
            ("• Hẹp 10%  (R → 0.9 R):", 25, AMBER),
            ("  Q_mới = 0.9⁴ · Q ≈ 0.656 Q  ⇒  TỤT 34.4%!", 25, ROSE),
            ("• Hẹp 50%  (R → 0.5 R):", 25, AMBER),
            ("  Q_mới = 0.5⁴ · Q = Q / 16   ⇒  GIẢM 16 LẦN!", 25, ROSE),
            ("• Tim phải tăng chênh áp ΔP gấp nhiều lần để bù!", 23, WHITE),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Giải tích cứu sống con người!", "Định luật R⁴ giải thích vì sao hẹp mạch nhẹ đã gây cao huyết áp nặng.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s09_cardiac_output
        self.start_seg("s09_cardiac_output")
        hdr2 = self.make_header("Đo cung lượng tim", "Phương pháp pha loãng thuốc nhuộm")
        body2 = left_block([
            ("Tiêm lượng chất chỉ thị M (mg) vào tĩnh mạch:", 24, WHITE),
            ("• Đo nồng độ c(t) theo thời gian t ∈ [0, T]", 24, CYAN),
            ("• Lượng thuốc đi qua:  M = F · ∫₀ᵀ c(t) dt", 25, AMBER),
            ("⇒ Lưu lượng máu qua tim:", 24, WHITE),
            ("   F  =  M / ∫₀ᵀ c(t) dt", 30, EMERALD),
        ], max_w=7.0, buff=0.32).move_to(card)
        pill2 = self.make_pill("Ứng dụng trực tiếp của tổng Riemann!", "Trên máy theo dõi bệnh viện, diện tích được tính gần đúng bằng quy tắc Simpson.", CYAN)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        hdr, body, pill = hdr2, body2, pill2
        self.end_seg()

        # s10_summary
        self.start_seg("s10_summary")
        hdr2 = self.make_header("Tóm tắt ứng dụng liên ngành", "Một công cụ — ba lĩnh vực lớn")
        body2 = left_block([
            ("• Kinh tế:    CS = ∫[D − P*],   PS = ∫[P* − S]", 25, CYAN),
            ("• Tài chính:  PV = ∫₀ᵀ f(t) e^{−rt} dt", 25, AMBER),
            ("• Sinh học:   Q = πΔPR⁴ / (8ηL)  (tỷ lệ R⁴)", 25, ROSE),
            ("• Y khoa:     F = M / ∫₀ᵀ c(t) dt", 25, EMERALD),
        ], max_w=7.0, buff=0.38).move_to(card)
        pill2 = self.make_pill("Tư duy cộng dồn vi phân!", "Mọi quá trình tích lũy liên tục đều viết thành tích phân.", EMERALD)
        self.play(ReplacementTransform(hdr, hdr2), ReplacementTransform(body, body2), ReplacementTransform(pill, pill2), run_time=1.4)
        self.end_seg()

        rem = 183.0 - float(self.renderer.time)
        if rem > 0.1:
            self.wait(rem)
        self._save_cues()
