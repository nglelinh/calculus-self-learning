"""Reel 09_05: Mặt bậc hai 3D và phương pháp lát cắt."""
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


class QuadricSurfaces(Scene):
    def construct(self):
        stars = make_starfield(85, seed=905)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · MẶT BẬC HAI", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Mặt Bậc Hai 3D\n& Lát Cắt CT Scan", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Ellipsoid CT-scan horizontal slices z = c
        act_chip(self, "1 · Lát cắt CT Scan: Cắt Ellipsoid bằng mặt phẳng z = c", CYAN, hold=1.2)
        z_t = ValueTracker(-0.95)

        def build_act1():
            zv = z_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            # Wireframe ellipsoid outline + faint ellipses
            g.add(Ellipse(width=5.2, height=3.6, color=TEAL, stroke_width=2.0).move_to(c))
            for zz in [-0.7, -0.35, 0.0, 0.35, 0.7]:
                rad = math.sqrt(max(0.0, 1.0 - zz * zz))
                g.add(Ellipse(width=5.2 * rad, height=1.35 * rad, color=TEAL, stroke_width=1.0).move_to(c + [0, zz * 1.8, 0]))
            # Active moving slice
            rad = math.sqrt(max(0.02, 1.0 - zv * zv))
            sl = Ellipse(width=5.2 * rad, height=1.35 * rad, color=PINK, fill_color=PINK, fill_opacity=0.25, stroke_width=3.6).move_to(c + [0, zv * 1.8, 0])
            g.add(sl)
            lbl = fit_lbl(Text(f"Lát cắt z = {zv:+.2f}  |  Bán kính lát cắt r = √(1 − z²) = {rad:.2f}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Ellipsoid x²/a² + y²/b² + z²/c² = 1: mọi lát cắt đều là hình Ellipse!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(z_t.animate.set_value(0.95), run_time=22.0, rate_func=smooth)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Elliptic Paraboloid vs Saddle (Hyperbolic Paraboloid)
        act_chip(self, "2 · Chảo Paraboloid (cùng dấu) vs Yên Ngựa (trái dấu)", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("Paraboloid Elliptic:  z = x² + y²", "Cắt ngang z = c > 0 ⇒ Đường tròn / Ellipse\nCắt dọc y = 0 ⇒ Parabol hướng lên (chảo thu sóng!)", CYAN),
            ("Paraboloid Hyperbolic (Yên ngựa):  z = y² − x²", "Cắt ngang z = c ≠ 0 ⇒ Hyperbol\nCắt dọc: parabol úp (trục x) & parabol ngửa (trục y)!", PINK),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=2.15, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.2)).move_to([0, 0.7 - idx * 2.55, 0]))
        f2 = pill("Đổi dấu một bình phương biến đáy chảo cực tiểu thành điểm yên ngựa!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(10.0)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Hyperboloid 1 sheet vs 2 sheets
        act_chip(self, "3 · Hyperboloid 1 tầng (liên thông) vs 2 tầng (tách đôi)", LAVENDER, hold=1.2)
        k_t = ValueTracker(-1.2)

        def build_act3():
            kv = k_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            # Draw profile x(z) = +/- sqrt(z^2 + kv) or sqrt(z^2 - |kv|)
            zs = np.linspace(-1.6, 1.6, 80)
            # If kv < 0: 1-sheet x^2 - z^2 = |kv| -> r = sqrt(z^2 + |kv|)
            # Transition through cone kv = 0 -> 2-sheet kv > 0: z^2 - x^2 = kv
            if kv <= 0:
                a2 = abs(kv)
                pts_r = [c + [math.sqrt(z * z + a2) * 1.0, z * 1.15, 0] for z in zs]
                pts_l = [c + [-math.sqrt(z * z + a2) * 1.0, z * 1.15, 0] for z in zs]
                g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly(pts_r))
                g.add(VMobject(color=CYAN, stroke_width=3.4).set_points_smoothly(pts_l))
                g.add(Ellipse(width=2.0 * math.sqrt(a2 + 0.01), height=0.45, color=GOLD, stroke_width=2.2).move_to(c))
                mode = "1 tầng (eo thắt liên thông)" if kv < -0.05 else "Mặt nón chuyển tiếp (k = 0)"
            else:
                zs_top = np.linspace(math.sqrt(kv), 1.65, 45)
                zs_bot = np.linspace(-1.65, -math.sqrt(kv), 45)
                for zarr in [zs_top, zs_bot]:
                    pts = [c + [-math.sqrt(max(0, z * z - kv)) * 1.0, z * 1.15, 0] for z in reversed(zarr)] + [c + [math.sqrt(max(0, z * z - kv)) * 1.0, z * 1.15, 0] for z in zarr]
                    g.add(VMobject(color=PINK, stroke_width=3.4).set_points_smoothly(pts))
                mode = "2 tầng (tách làm 2 chỏm)"
            lbl = fit_lbl(Text(f"Tham số k = {kv:+.2f}  |  {mode}", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis3 = always_redraw(build_act3)
        f3 = pill("x² + y² − z² = 1 (1 tầng) qua mặt nón (0) sang z² − x² − y² = 1 (2 tầng)!", LAVENDER)
        self.play(FadeIn(vis3), FadeIn(f3), run_time=1.0)
        self.play(k_t.animate.set_value(1.0), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Ruled surface (straight lines on hyperboloid!)
        act_chip(self, "4 · Bất ngờ: Mặt cong Hyperboloid 1 tầng được dệt từ ĐƯỜNG THẲNG!", PINK, hold=1.2)
        n_lines = ValueTracker(2.0)

        def build_act4():
            nl = int(round(n_lines.get_value()))
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            r_top, r_bot = 1.9, 1.9
            h = 1.65
            twist = 1.15
            for i in range(nl):
                ang = (2 * math.pi * i) / 18.0
                p1 = c + [r_bot * math.cos(ang), -h + 0.25 * math.sin(ang), 0]
                p2 = c + [r_top * math.cos(ang + twist), h + 0.25 * math.sin(ang + twist), 0]
                g.add(Line(p1, p2, color=CYAN if i % 2 == 0 else GOLD, stroke_width=2.4))
            g.add(Ellipse(width=2 * r_top, height=0.5, color=TEAL, stroke_width=1.8).move_to(c + [0, h, 0]))
            g.add(Ellipse(width=2 * r_bot, height=0.5, color=TEAL, stroke_width=1.8).move_to(c + [0, -h, 0]))
            lbl = fit_lbl(Text(f"{nl} thanh thẳng nghiêng đan chéo ⇒ tạo eo cong Hyperboloid!", font=SANS, font_size=21, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Mặt kẻ (Ruled Surface): xây tháp cong siêu bền chỉ bằng thép thẳng!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(n_lines.animate.set_value(18.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Parabolic dish, Cooling tower, Architecture)
        act_chip(self, "5 · Ứng dụng: Chảo vệ tinh, Tháp làm mát và Kiến trúc", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Chảo Parabol & Kính thiên văn", "Mọi tia song song trục đều phản xạ hội tụ đúng về một tiêu điểm!", CYAN),
            ("Tháp làm mát nhà máy điện", "Hình hyperboloid 1 tầng chịu gió tốt nhất mà vẫn đan bằng thanh thẳng.", TEAL),
            ("Mái vòm Yên ngựa (Saddle Roof)", "Nhẹ, chịu lực căng-nén cân bằng trong kiến trúc sân vận động hiện đại!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Chỉ bằng dấu của các hệ số bậc hai, ta phân loại trọn mọi mặt 3D!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
