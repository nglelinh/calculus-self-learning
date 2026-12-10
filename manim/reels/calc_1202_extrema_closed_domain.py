"""Reel 12_02: Giá trị lớn nhất, nhỏ nhất trên miền đóng bị chặn."""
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


class ExtremaClosedDomain(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1202)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · TỐI ƯU HÓA", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("GTLN & GTNN Trên\nMiền Đóng Bị Chặn", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): Hottest point on a metal disk can be on the boundary!
        act_chip(self, "1 · Điểm nóng nhất trên đĩa kim loại thường nằm ngay trên BIÊN!", CYAN, hold=1.2)
        ang_t = ValueTracker(0.0)

        def build_act1():
            av = ang_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            r = 1.9
            g.add(Circle(radius=r, color=CYAN, fill_color=TEAL, fill_opacity=0.16, stroke_width=3.2).move_to(c))
            # Interior stationary point
            g.add(Dot(c + [-0.4, 0.3, 0], radius=0.10, color=LAVENDER))
            g.add(Text("∇T = 0", font=SANS, font_size=19, color=LAVENDER).move_to(c + [-0.4, 0.65, 0]))
            # Moving boundary probe
            bp = c + [r * math.cos(av), r * math.sin(av), 0]
            g.add(Dot(bp, radius=0.13, color=CORAL))
            g.add(Text("Biên ∂D", font=SANS, font_size=19, color=CORAL).move_to(bp + [0.55 * math.cos(av), 0.45 * math.sin(av), 0]))
            lbl = fit_lbl(Text("Đừng chỉ tìm ∇f = 0 bên trong — cực trị toàn cục rất hay nằm ở biên!", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis1 = always_redraw(build_act1)
        f1 = pill("Trên miền có biên ∂D, hàm tăng dần tới mép thì ∇f ≠ 0 tại điểm cao nhất!", CYAN)
        self.play(FadeIn(vis1), FadeIn(f1), run_time=1.0)
        self.play(ang_t.animate.set_value(2 * math.pi), run_time=22.0, rate_func=linear)
        self.wait(8.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Weierstrass Extreme Value Theorem
        act_chip(self, "2 · Định lý Weierstrass: Điều kiện Đóng + Bị chặn (Compact)", TEAL, hold=1.2)
        cards2 = VGroup()
        specs2 = [
            ("1. Hàm f(x, y) liên tục trên miền D", "Không có lỗ thủng hay tiệm cận đứng bùng ra vô cực.", CYAN),
            ("2. Miền D phải ĐÓNG (chứa cả đường biên ∂D)", "Nếu bỏ biên, hàm như f(x)=x trên (0, 1) không có Max/Min!", CORAL),
            ("3. Miền D phải BỊ CHẶN (nằm gọn trong 1 hình tròn)", "Đủ 3 điều kiện ⇒ CHẮC CHẮN tồn tại cả GTLN & GTNN!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs2):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards2.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f2 = pill("Hàm liên tục trên tập Compact (Đóng & Bị chặn) luôn đạt Max và Min!", TEAL)
        self.play(FadeIn(f2), run_time=0.8)
        for c in cards2:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 3 (~34s): 3-step golden procedure
        act_chip(self, "3 · Quy trình 3 bước vàng tìm Max / Min tuyệt đối", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Bước 1: Quét LÒNG miền D", "Giải ∇f = 0 (và điểm không khả vi) lấy các điểm nằm hẳn trong D.", CYAN),
            ("Bước 2: Quét BIÊN ∂D", "Tham số hóa từng cạnh/đoạn biên về hàm 1 biến, tìm cực trị & lấy luôn ĐỈNH góc!", PINK),
            ("Bước 3: Đấu giá trị ứng viên", "Tính f tại tất cả ứng viên ở Bước 1 & 2: lớn nhất là Max, nhỏ nhất là Min!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Không cần xét ma trận Hessian ở Bước 3 — chỉ cần so sánh trực tiếp giá trị f!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Visual example on rectangle [0, 3] x [0, 2]
        act_chip(self, "4 · Ví dụ: f(x, y) = x² − 2xy + 2y trên hình chữ nhật [0, 3] × [0, 2]", PINK, hold=1.2)
        step_t = ValueTracker(0.0)

        def build_act4():
            sv = step_t.get_value()
            g = VGroup()
            orig = np.array([-1.8, -1.8, 0.0])
            sc = 1.25
            rect = Polygon(orig, orig + [3 * sc, 0, 0], orig + [3 * sc, 2 * sc, 0], orig + [0, 2 * sc, 0], color=TEAL, fill_color=TEAL, fill_opacity=0.14, stroke_width=3.0)
            g.add(rect)
            # Stationary point (1, 1) -> f = 1
            p_in = orig + [1 * sc, 1 * sc, 0]
            g.add(Dot(p_in, radius=0.11, color=LAVENDER))
            g.add(Text("(1,1): f=1", font=SANS, font_size=18, color=LAVENDER).move_to(p_in + [0, 0.32, 0]))
            # Corners
            corners = [(0, 0, 0), (3, 0, 9), (3, 2, 1), (0, 2, 4)]
            for x, y, val in corners:
                pt = orig + [x * sc, y * sc, 0]
                col = GOLD if val == 9 else (MINT if val == 0 else CYAN)
                g.add(Dot(pt, radius=0.12 if val in (0, 9) else 0.09, color=col))
                g.add(Text(f"f={val}", font=SANS, font_size=18, color=col).move_to(pt + [0.35 if x > 0 else -0.35, 0.28 if y > 0 else -0.28, 0]))
            # Moving highlight dot along bottom edge
            px = min(3.0, sv * 3.0)
            g.add(Dot(orig + [px * sc, 0, 0], radius=0.10, color=PINK))
            lbl = fit_lbl(Text("Max = 9 tại đỉnh (3, 0)  |  Min = 0 tại (0, 0) (đều nằm trên biên!)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis4 = always_redraw(build_act4)
        f4 = pill("Điểm dừng (1, 1) cho f = 1 (yên ngựa); GTLN và GTNN nằm ở các đỉnh!", PINK)
        self.play(FadeIn(vis4), FadeIn(f4), run_time=1.0)
        self.play(step_t.animate.set_value(1.0), run_time=20.0, rate_func=linear)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Open-top box, Budget allocation, Engineering)
        act_chip(self, "5 · Ứng dụng: Hộp tối ưu vật liệu & Phân bổ ngân sách", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Tối ưu thể tích hộp không nắp", "Trên miền mở x, y > 0, kiểm tra rìa biên để chắc cực trị là toàn cục!", CYAN),
            ("Phân bổ danh mục đầu tư", "Giới hạn tỷ trọng w_i ≥ 0, ∑ w_i = 1 tạo miền đơn hình đóng bị chặn!", TEAL),
            ("Thiết kế cơ khí & Nhiệt học", "Tìm ứng suất lớn nhất trên chi tiết máy luôn kiểm tra cả mép biên!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Luôn kiểm tra đủ: Lòng miền (∇f = 0) + Đường biên + Các đỉnh góc!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
