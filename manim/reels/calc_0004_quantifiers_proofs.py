"""Reel: Ngôn ngữ chứng minh trong Giải tích — Motion-first (>= 3 phút, 1080x1920)."""
import numpy as np
from manim import *
from topo_studio import (
    make_starfield, gradient_serif, view_caption,
    CYAN, TEAL, LAVENDER, PINK, GOLD, CORAL, MINT, SKY, SERIF, SANS
)
from long_reel_kit import clear_except

# Verified math block (from lesson 00_04)
# Draft backward / write forward: |3x - 6| < eps -> delta = eps / 3
eps_ex = 0.03
delta_ex = eps_ex / 3.0
x_ex = 2.009
assert abs(x_ex - 2.0) < delta_ex
assert abs(3 * x_ex - 6.0) < eps_ex


def pill(text, color=GOLD, y=-5.15, size=24):
    t = Text(text, font=SANS, font_size=size, color=color)
    if t.width > 7.4:
        t.scale_to_fit_width(7.4)
    bg = RoundedRectangle(
        width=max(t.width + 0.65, 3.6), height=0.88, corner_radius=0.22,
        color=color, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2
    )
    return VGroup(bg, t).move_to([0, y, 0])


def act_chip(scene, label, color=GOLD, hold=1.2):
    p = pill(label, color=color, y=3.75, size=25)
    scene.play(FadeIn(p, shift=DOWN * 0.15), run_time=0.6)
    scene.wait(hold)
    return p


class QuantifiersProofs(Scene):
    def construct(self):
        stars = make_starfield(85, seed=4)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · LOGIC CHỨNG MINH", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Ngôn Ngữ Chứng Minh\nTrong Giải Tích", size=48, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # =====================================================================
        # ACT 1 (~37.8s): Quantifier order 2-player game
        # =====================================================================
        act_chip(self, "1 · Trò chơi hai người: thứ tự ∀ và ∃", CYAN, hold=1.2)
        game_t = ValueTracker(0.0)

        def build_act1():
            u = game_t.get_value()
            g = VGroup()
            # Top card: forall x exists y: y > x (YOU WIN)
            c1 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=MINT, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, 1.35, 0])
            g.add(c1)
            g.add(Text("∀x  ∃y : y > x  (Bạn chọn sau ⇒ THẮNG)", font=SANS, font_size=23, color=MINT).move_to([0, 1.92, 0]))
            x_val = int(10 * u) + 5
            g.add(Text(f"Đối thủ ra x = {x_val}   →   Bạn đáp y = {x_val + 1}", font=SANS, font_size=22, color=WHITE).move_to([0, 0.95, 0]))

            # Bottom card: exists y forall x: y > x (YOU LOSE)
            c2 = RoundedRectangle(width=7.4, height=2.1, corner_radius=0.22, color=CORAL, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.4).move_to([0, -1.35, 0])
            g.add(c2)
            g.add(Text("∃y  ∀x : y > x  (Bạn chốt trước ⇒ THUA)", font=SANS, font_size=23, color=CORAL).move_to([0, -0.78, 0]))
            g.add(Text("Bạn chốt y = 100   →   Đối thủ phá x = 101", font=SANS, font_size=22, color=WHITE).move_to([0, -1.75, 0]))
            return g

        dyn1 = always_redraw(build_act1)
        f1 = pill("∀ε > 0  ∃δ > 0 : δ được phép phụ thuộc vào ε", color=GOLD)
        self.play(FadeIn(dyn1), FadeIn(f1), run_time=0.8)
        self.play(game_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn1.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 2 (~37.0s): Negating nested quantifiers on (-1)^n
        # =====================================================================
        act_chip(self, "2 · Phủ định lượng từ: đảo ∀ ↔ ∃ và kết luận", PINK, hold=1.2)
        neg_t = ValueTracker(0.0)

        def build_act2():
            u = neg_t.get_value()
            g = VGroup()
            g.add(Text("Hội tụ:   ∀ε > 0   ∃N   ∀n ≥ N :  |a_n − L| < ε", font=SANS, font_size=21, color=CYAN).move_to([0, 2.05, 0]))
            g.add(Arrow([0, 1.65, 0], [0, 1.05, 0], color=GOLD, stroke_width=3.2, buff=0))
            g.add(Text("Phủ định:  ∃ε > 0   ∀N   ∃n ≥ N :  |a_n − L| ≥ ε", font=SANS, font_size=21, color=PINK).move_to([0, 0.65, 0]))

            # Plot (-1)^n bouncing between -1 and 1
            orig = np.array([-2.8, -2.0, 0.0])
            g.add(Arrow(orig, orig + [5.8, 0, 0], color=WHITE, stroke_width=1.8, buff=0, max_tip_length_to_length_ratio=0.04))
            g.add(DashedLine(orig + [0, 1.2, 0], orig + [5.6, 1.2, 0], color=GOLD, stroke_width=1.8))
            g.add(Text("L = 1", font=SANS, font_size=18, color=GOLD).move_to(orig + [-0.4, 1.2, 0]))
            n_max = int(1 + 10 * u)
            for nn in range(1, n_max + 1):
                val = 1.2 if nn % 2 == 0 else -1.2
                col = CYAN if nn % 2 == 0 else CORAL
                g.add(Dot(orig + [nn * 0.48, val, 0], color=col, radius=0.08))
            return g

        dyn2 = always_redraw(build_act2)
        f2 = pill("a_n = (−1)ⁿ lệch khỏi L = 1 ít nhất ε = 1 với mọi n lẻ", color=PINK)
        self.play(FadeIn(dyn2), FadeIn(f2), run_time=0.8)
        self.play(neg_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(11.8)
        dyn2.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 3 (~37.0s): Contrapositive, Contradiction & Bernoulli Induction
        # =====================================================================
        act_chip(self, "3 · Ba vũ khí: Phản đảo · Phản chứng · Quy nạp", LAVENDER, hold=1.2)
        cards = [
            ("Phản đảo: (P ⇒ Q) ⇔ (¬Q ⇒ ¬P)", "n² chẵn ⇒ n chẵn (vì n lẻ ⇒ n² lẻ)", CYAN, 1.55),
            ("Phản chứng: Giả sử sai để tìm mâu thuẫn", "√2 = p/q tối giản ⇒ cả p, q đều chẵn (vô lý!)", PINK, -0.05),
            ("Quy nạp: Cơ sở P(1) + bước P(n) ⇒ P(n+1)", "Bernoulli: (1 + x)ⁿ ≥ 1 + nx  (x ≥ −1)", MINT, -1.65),
        ]
        f3 = pill("Mỗi kiểu mệnh đề có một chiến lược chứng minh sắc bén", color=LAVENDER)
        self.play(FadeIn(f3), run_time=0.6)
        for h, b, col, y_c in cards:
            box = RoundedRectangle(width=7.4, height=1.35, corner_radius=0.20, color=col, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.2).move_to([0, y_c, 0])
            th = Text(h, font=SANS, font_size=22, color=col).move_to([0, y_c + 0.30, 0])
            tb = Text(b, font=SANS, font_size=19, color=WHITE).move_to([0, y_c - 0.25, 0])
            self.play(FadeIn(box), FadeIn(th), FadeIn(tb), run_time=1.0)
            self.wait(8.5)
        self.wait(5.5)
        clear_except(self, keep)

        # =====================================================================
        # ACT 4 (~37.0s): Draft-backward / Write-forward on |3x - 6| < eps
        # =====================================================================
        act_chip(self, "4 · Bí mật ε–δ: nháp đi ngược, viết đi xuôi", MINT, hold=1.2)
        step4 = ValueTracker(0.0)

        def build_act4():
            u = step4.get_value()
            g = VGroup()
            # Visual mapping x in [1.98, 2.02] -> y = 3x in [5.94, 6.06]
            g.add(Text("Nháp (ngược): |3x − 6| = 3|x − 2| < ε  ⇒  chọn δ = ε/3", font=SANS, font_size=21, color=GOLD).move_to([0, 2.1, 0]))
            g.add(Text("Ví dụ: ε = 0.03  ⇒  δ = 0.01", font=SANS, font_size=22, color=CYAN).move_to([0, 1.35, 0]))

            # Input bar around x=2, Output bar around y=6
            g.add(Line([-2.5, 0.2, 0], [2.5, 0.2, 0], color=TEAL, stroke_width=2.2))
            g.add(Rectangle(width=2.0, height=0.45, color=CYAN, fill_color=CYAN, fill_opacity=0.28).move_to([0, 0.2, 0]))
            g.add(Text("x ∈ (1.99, 2.01)", font=SANS, font_size=19, color=CYAN).move_to([0, -0.35, 0]))

            g.add(Line([-2.5, -1.4, 0], [2.5, -1.4, 0], color=TEAL, stroke_width=2.2))
            g.add(Rectangle(width=3.6, height=0.45, color=MINT, fill_color=MINT, fill_opacity=0.28).move_to([0, -1.4, 0]))
            g.add(Text("3x ∈ (5.97, 6.03)", font=SANS, font_size=19, color=MINT).move_to([0, -1.95, 0]))

            px = 0.9 * u
            g.add(Dot([px, 0.2, 0], color=GOLD, radius=0.10))
            g.add(Dot([px * 1.5, -1.4, 0], color=GOLD, radius=0.10))
            g.add(Arrow([px, -0.05, 0], [px * 1.5, -1.15, 0], color=GOLD, stroke_width=2.8, buff=0))
            if u > 0.7:
                g.add(Text("x = 2.009  ⇒  |3x−6| = 0.027 < 0.03 ✓", font=SANS, font_size=21, color=MINT).move_to([0, -2.75, 0]))
            return g

        dyn4 = always_redraw(build_act4)
        f4 = pill("Đừng thuộc lòng công thức δ — hãy biến đổi từ |f(x) − L| < ε", color=MINT)
        self.play(FadeIn(dyn4), FadeIn(f4), run_time=0.8)
        self.play(step4.animate.set_value(1.0), run_time=22.0, rate_func=smooth)
        self.wait(11.8)
        dyn4.clear_updaters()
        clear_except(self, keep)

        # =====================================================================
        # ACT 5 (~33.0s): Summary Takeaway
        # =====================================================================
        act_chip(self, "5 · Chuẩn bị sẵn sàng cho giới hạn ε–δ", GOLD, hold=1.2)
        s1 = RoundedRectangle(width=7.4, height=2.2, corner_radius=0.25, color=CYAN, fill_color="#09151f", fill_opacity=0.92, stroke_width=2.5).move_to([0, 0.9, 0])
        st1 = Text("Đọc được thứ tự ∀ và ∃ = đọc được mọi định nghĩa Giải tích", font=SANS, font_size=22, color=CYAN).move_to([0, 1.25, 0])
        st1b = Text("Nháp ngược từ đích ε, trình bày xuôi từ δ", font=SANS, font_size=21, color=WHITE).move_to([0, 0.55, 0])
        f5 = pill("Logic chặt chẽ biến trực giác thành chứng minh bất khả xâm phạm", color=GOLD)
        self.play(FadeIn(s1), FadeIn(st1), FadeIn(st1b), FadeIn(f5), run_time=1.0)
        self.wait(29.6)
