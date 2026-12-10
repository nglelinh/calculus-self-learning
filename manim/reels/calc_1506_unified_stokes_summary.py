"""Reel 15_06: Tổng kết: một công thức cho mọi định lý (Stokes tổng quát)."""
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


class UnifiedStokesSummary(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1506)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TỔNG KẾT", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Một Công Thức Duy Nhất\nCho Mọi Định Lý Giải Tích", size=44, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~35s): Interior cancellations leaving only the boundary
        act_chip(self, "1 · Cơ chế chung: Bên trong triệt tiêu, chỉ còn BIÊN ∂Ω", CYAN, hold=1.2)
        grid_t = ValueTracker(0.0)

        def build_act1():
            gv = grid_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.45, 0.0])
            # 2x2 sub-squares showing opposite interior arrows cancelling out
            dx = 1.35
            for ix in [-1, 0]:
                for iy in [-1, 0]:
                    x0 = c[0] + ix * dx
                    y0 = c[1] + iy * dx
                    sq = Square(side_length=dx, color=TEAL, stroke_width=2.0, fill_color=TEAL, fill_opacity=0.10).move_to([x0 + dx / 2, y0 + dx / 2, 0])
                    g.add(sq)
                    # Circular CCW loop inside each cell
                    circ = Arc(radius=0.38, start_angle=0, angle=1.6 * math.pi, color=GOLD if gv > 0.5 else CYAN, stroke_width=3.0).move_to([x0 + dx / 2, y0 + dx / 2, 0])
                    g.add(circ)
            # Outer boundary highlighted as gv -> 1
            outer = Square(side_length=2 * dx, color=PINK, stroke_width=2.0 + 4.0 * gv).move_to(c)
            g.add(outer)
            lbl = fit_lbl(Text("Các cạnh chung bên trong ngược chiều ⇒ TỰ TRIỆT TIÊU!", font=SANS, font_size=22, color=GOLD)).move_to([0, 2.35, 0])
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("∫_{∂Ω} ω = ∫_Ω dω   (Giá trị trên biên = Tổng đạo hàm bên trong)", CYAN)
        self.add(vis1)
        self.play(FadeIn(f1), run_time=0.8)
        self.play(grid_t.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(10.0)
        self.play(grid_t.animate.set_value(0.2), run_time=5.0)
        self.play(grid_t.animate.set_value(1.0), run_time=5.0)
        clear_except(self, keep)

        # ACT 2 (~35s): 5 Big Theorems under one roof
        act_chip(self, "2 · Năm định lý lớn dưới cùng một mái nhà ∫_{∂Ω} ω = ∫_Ω dω", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("1D · Newton–Leibniz & ĐL Cơ bản đường", "∫_a^b f'(x) dx = f(b) − f(a)   |   ∫_C ∇f · dr = f(B) − f(A)", CYAN),
            ("2D · Green & Stokes (xoáy curl)", "∮ F · dr = ∬_D (Q_x − P_y) dA = ∬_S (curl F) · n dS", GOLD),
            ("3D · Gauss / Divergence (nguồn div)", "∬_{∂E} F · n dS = ∭_E (div F) dV", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Mọi định lý đều nối BIÊN ∂Ω ở vế trái với ĐẠO HÀM dω ở vế phải!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(11.0)
        clear_except(self, keep)

        # ACT 3 (~35s): Differential forms & exterior derivative d
        act_chip(self, "3 · Ngôn ngữ dạng vi phân ω và đạo hàm ngoài d", GOLD, hold=1.2)
        step_t = ValueTracker(0.0)

        def build_act3():
            sv = step_t.get_value()
            g = VGroup()
            boxes = [
                ("0-dạng: hàm f", 2.0, CYAN),
                ("1-dạng: P dx + Q dy + R dz", 0.7, TEAL),
                ("2-dạng: A dy∧dz + ...", -0.6, LAVENDER),
                ("3-dạng: g dx∧dy∧dz", -1.9, MINT),
            ]
            hi = int(sv * 3) % 4
            for idx, (txt, y, col) in enumerate(boxes):
                sw = 4.0 if idx == hi else 2.0
                b = RoundedRectangle(width=5.6, height=0.78, corner_radius=0.18, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=sw).move_to([0, y, 0])
                t = fit_lbl(Text(txt, font=SANS, font_size=22, color=col), max_w=5.2).move_to([0, y, 0])
                g.add(b, t)
            # Arrows labeled d = grad, curl, div
            for y_top, lbl, col in [(1.55, "d = ∇ (grad)", GOLD), (0.25, "d = curl", PINK), (-1.05, "d = div", SKY)]:
                g.add(Text(f"↓ {lbl}", font=SANS, font_size=20, color=col).move_to([0, y_top - 0.2, 0]))
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("Đạo hàm ngoài d nâng bậc dạng lên 1:  grad → curl → div", GOLD)
        self.add(vis3)
        self.play(FadeIn(f3), run_time=0.8)
        self.play(step_t.animate.set_value(3.9), run_time=12.0, rate_func=linear)
        self.wait(10.0)
        self.play(step_t.animate.set_value(7.0), run_time=10.0, rate_func=linear)
        clear_except(self, keep)

        # ACT 4 (~35s): d^2 = 0 and ∂∂Ω = ∅
        act_chip(self, "4 · Vẻ đẹp đối ngẫu:  d² = 0  ⇔  ∂(∂Ω) = ∅ (biên của biên rỗng)", LAVENDER, hold=1.2)
        sph_t = ValueTracker(0.0)

        def build_act4():
            sv = sph_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.35, 0.0])
            # Solid ball Ω -> boundary sphere ∂Ω -> empty boundary ∂(∂Ω) = ∅
            r = 1.95
            g.add(Circle(radius=r, color=CYAN, fill_color=CYAN, fill_opacity=0.18 * (1 - 0.6 * sv), stroke_width=3.5).move_to(c))
            g.add(Text("Khối cầu E  ⇒  Biên ∂E là mặt cầu kín", font=SANS, font_size=22, color=CYAN).move_to([0, 2.35, 0]))
            g.add(Text("Mặt cầu kín KHÔNG CÓ BIÊN  ⇒  ∂(∂E) = ∅!", font=SANS, font_size=22, color=GOLD).move_to([0, -0.35, 0]))
            g.add(Text("curl(∇f) = 0   và   div(curl F) = 0   chính là   d² = 0!", font=SANS, font_size=22, color=MINT).move_to([0, -2.95, 0]))
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("∫_Ω d(dω) = ∫_{∂Ω} dω = ∫_{∂∂Ω} ω = 0  (chứng minh 1 dòng!)", LAVENDER)
        self.add(vis4)
        self.play(FadeIn(f4), run_time=0.8)
        self.play(sph_t.animate.set_value(1.0), run_time=12.0, rate_func=smooth)
        self.wait(12.0)
        self.play(sph_t.animate.set_value(0.0), run_time=8.0)
        clear_except(self, keep)

        # ACT 5 (~38s): Maxwell Equations & Electromagnetic Waves (Light!)
        act_chip(self, "5 · Ứng dụng đỉnh cao: Bốn phương trình Maxwell & Ánh sáng", MINT, hold=1.2)
        wave_t = ValueTracker(0.0)

        def build_act5():
            wv = wave_t.get_value()
            g = VGroup()
            c = np.array([0.0, 0.3, 0.0])
            xs = np.linspace(-2.8, 2.8, 120)
            pts_e = [c + [x, 1.05 * math.sin(2.4 * x - wv * 4.0), 0] for x in xs]
            pts_b = [c + [x, 0.55 * math.sin(2.4 * x - wv * 4.0 + 0.35), 0] for x in xs]
            g.add(Line(c + [-2.9, 0, 0], c + [2.9, 0, 0], color=TEAL, stroke_width=2.0))
            g.add(VMobject(color=GOLD, stroke_width=4.0).set_points_smoothly(pts_e))
            g.add(VMobject(color=CYAN, stroke_width=3.2).set_points_smoothly(pts_b))
            lbl1 = fit_lbl(Text("div E = ρ/ε₀   |   div B = 0   (qua Gauss)", font=SANS, font_size=22, color=CYAN)).move_to([0, -1.65, 0])
            lbl2 = fit_lbl(Text("curl E = −∂B/∂t   |   curl B = μ₀J + μ₀ε₀ ∂E/∂t   (qua Stokes)", font=SANS, font_size=21, color=GOLD)).move_to([0, -2.35, 0])
            g.add(lbl1, lbl2)
            return g

        vis5 = always_redraw(build_act5)
        f5 = pill("Gauss + Stokes chuyển Maxwell thành sóng ánh sáng c = 1/√(μ₀ε₀)!", MINT)
        self.add(vis5)
        self.play(FadeIn(f5), run_time=0.8)
        self.play(wave_t.animate.set_value(3.0), run_time=10.0, rate_func=linear)
        self.wait(25.0)
        clear_except(self, keep)
