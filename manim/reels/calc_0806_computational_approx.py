"""Reel 08_06: Xấp xỉ trong tính toán & sai số dấu phẩy động."""
import math
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except


def pill(text, color=GOLD, y=-5.15, size=22):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=23)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


def fit_lbl(lbl, max_w=6.3):
    if lbl.width > max_w:
        lbl.scale_to_fit_width(max_w)
    return lbl


class ComputationalApprox(Scene):
    def construct(self):
        stars = make_starfield(85, seed=806)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · GIẢI TÍCH SỐ", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Xấp Xỉ Tính Toán\n& Dấu Phẩy Động", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Catastrophic cancellation & IEEE 754 precision
        act_chip(self, "1 · Triệt tiêu thảm họa khi trừ 2 số gần bằng nhau", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("Chuẩn IEEE 754 (64-bit float)", "1 bit dấu + 11 bit mũ + 52 bit định trị  (ε_mach ≈ 2.22×10⁻¹⁶)", CYAN),
            ("Công thức ngây thơ:  √(x² + 1) − x  tại x = 10⁸", "Hai số trùng nhau 16 chữ số đầu ⇒ trừ ra sai số 100%!", CORAL),
            ("Nhân liên hợp cứu nguy:  1 / (√(x² + 1) + x)", "Không còn phép trừ ⇒ chính xác đủ cả 16 chữ số!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Tránh trừ hai số xấp xỉ nhau bằng biến đổi đại số hoặc chuỗi Taylor!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Truncation vs Roundoff U-curve for numerical derivative
        act_chip(self, "2 · Đạo hàm số: Cuộc đối đầu giữa Chặt cụt O(h) và Làm tròn O(ε/h)", TEAL, hold=1.2)
        h_t = ValueTracker(-1.0)  # log10(h) from -1 down to -15

        def build_act2():
            lh = h_t.get_value()
            g = VGroup()
            orig = np.array([0.0, -1.0, 0.0])
            # x-axis: log10(h) from -16 to 0; y-axis: log10(err) from -10 to 0
            g.add(Arrow(orig - [3.1, 0, 0], orig + [3.1, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(Arrow(orig - [0, 1.4, 0], orig + [0, 2.4, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))

            def map_pt(log_h, log_e):
                px = -2.8 + ((log_h + 16.0) / 16.0) * 5.6
                py = -1.1 + ((np.clip(log_e, -10.0, 0.0) + 10.0) / 10.0) * 3.2
                return orig + [px, py, 0]

            lhs = np.linspace(-15.5, -0.5, 80)
            pts_trunc = [map_pt(x, x) for x in lhs]
            pts_round = [map_pt(x, -16.0 - x) for x in lhs]
            pts_tot = [map_pt(x, math.log10(10 ** x + 10 ** (-16.0 - x))) for x in lhs]

            g.add(VMobject(color=CYAN, stroke_width=2.0).set_points_smoothly(pts_trunc))
            g.add(VMobject(color=CORAL, stroke_width=2.0).set_points_smoothly(pts_round))
            g.add(VMobject(color=GOLD, stroke_width=3.6).set_points_smoothly(pts_tot))

            cur_err = math.log10(10 ** lh + 10 ** (-16.0 - lh))
            dot = Dot(map_pt(lh, cur_err), radius=0.11, color=PINK)
            g.add(dot)
            lbl = fit_lbl(Text(f"h = 10^{lh:.1f}  |  Đáy tối ưu tại h* ≈ √ε ≈ 10⁻⁸!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("h quá lớn ⇒ sai số chặt cụt; h quá nhỏ ⇒ sai số làm tròn bùng nổ!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(h_t.animate.set_value(-15.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Horner's method for polynomials
        act_chip(self, "3 · Sơ đồ Horner: Giảm phép nhân từ O(n²) xuống O(n)", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Cách ngây thơ:  a₀ + a₁x + a₂x² + a₃x³ + a₄x⁴", "Tốn 1 + 2 + 3 + 4 = 10 phép nhân (bậc n tốn n(n+1)/2)", CORAL),
            ("Sơ đồ Horner:  a₀ + x(a₁ + x(a₂ + x(a₃ + x·a₄)))", "Chỉ tốn đúng 4 phép nhân = bậc n, vừa nhanh vừa chính xác!", MINT),
            ("Vòng lặp chuẩn công nghiệp", "p = a_n;  với k từ n−1 về 0:  p = p * x + a_k", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Sơ đồ Horner là tiêu chuẩn vàng để tính mọi đa thức Taylor trên CPU/GPU!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Range reduction for e^x and sin x
        act_chip(self, "4 · Thu gọn miền (Range Reduction) trước khi dùng Taylor", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Đừng bao giờ thay x = 100 vào chuỗi Taylor!", "Số hạng 100⁵⁰/50! khổng lồ gây tràn số & triệt tiêu dấu!", CORAL),
            ("Tính eˣ bằng tách mũ:  x = k·ln 2 + r  (|r| ≤ 0.35)", "eˣ = 2ᵏ · eʳ  ⇒  chuỗi Taylor cho eʳ hội tụ sau chỉ 7 số hạng!", CYAN),
            ("Tính sin x bằng chia tuần hoàn:  x = k·(π/2) + r", "Rút r về [−π/4, π/4] rồi mới tính đa thức minimax/Taylor!", TEAL),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Range Reduction + Taylor + Horner = bộ ba tính hàm thư viện chuẩn!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications in AI, Physics, Finance
        act_chip(self, "5 · Ứng dụng: AI mixed-precision FP16 & mô phỏng vật lý", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Huấn luyện AI (FP16 / BF16)", "Gradient quá nhỏ dễ mất trắng (underflow) nếu không loss-scaling!", CYAN),
            ("Đồ họa 3D & Game Engine", "Fast inverse square root & xấp xỉ sin/cos chạy hàng tỷ lần/giây.", TEAL),
            ("Mô phỏng quỹ đạo & Tài chính", "Sai số tích lũy qua hàng triệu bước cần tích phân bảo toàn năng lượng!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Hiểu sai số số học biến công thức toán học thành phần mềm tin cậy!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
