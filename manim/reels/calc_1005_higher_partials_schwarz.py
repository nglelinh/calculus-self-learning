"""Reel 10_05: Đạo hàm riêng cấp cao và định lý Schwarz."""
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


class HigherPartialsSchwarz(Scene):
    def construct(self):
        stars = make_starfield(85, seed=1005)
        self.add(stars)
        badge = view_caption("GIẢI TÍCH · ĐẠO HÀM CẤP CAO", color=GOLD, size=20, y=6.75, w=8.0)
        title = gradient_serif("Đạo Hàm Riêng Cấp Cao\n& Định Lý Schwarz", size=46, colors=(CYAN, LAVENDER, PINK), y=5.55)
        keep = [stars, badge, title]
        self.play(FadeIn(badge), FadeIn(title, shift=UP * 0.2), run_time=1.2)
        self.wait(3.0)

        # ACT 1 (~34s): 4 second-order partials & Hessian matrix
        act_chip(self, "1 · Bốn đạo hàm riêng cấp 2 và Ma trận Hessian", CYAN, hold=1.2)
        cards1 = VGroup()
        specs1 = [
            ("f_xx = ∂/∂x (∂f/∂x)   &   f_yy = ∂/∂y (∂f/∂y)", "Đo độ cong thuần theo từng trục Ox và Oy.", CYAN),
            ("Đạo hàm hỗn hợp:  f_xy = (f_x)_y   vs   f_yx = (f_y)_x", "Lấy theo x trước rồi y  vs  lấy theo y trước rồi x!", PINK),
            ("Ma trận Hessian:  H = [ f_xx   f_xy ;  f_yx   f_yy ]", "Thứ tự có đổi kết quả không? Gần như luôn đối xứng f_xy = f_yx!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs1):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards1.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f1 = pill("Hàm 2 biến có 4 đạo hàm cấp 2; hàm n biến có n² đạo hàm cấp 2!", CYAN)
        self.play(FadeIn(f1), run_time=0.8)
        for c in cards1:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 2 (~34s): Mixed difference on a tiny rectangle [x, x+h] x [y, y+k]
        act_chip(self, "2 · Trực giác: Sai phân kép trên hình chữ nhật nhỏ h × k", TEAL, hold=1.2)
        sz_t = ValueTracker(2.6)

        def build_act2():
            sv = sz_t.get_value()
            g = VGroup()
            c = np.array([0.0, -0.9, 0.0])
            rect = Rectangle(width=sv, height=sv * 0.78, color=CYAN, fill_color=CYAN, fill_opacity=0.15, stroke_width=3.2).move_to(c)
            g.add(rect)
            corners = [
                (c + [-sv/2, -sv*0.39, 0], "+", MINT),
                (c + [sv/2, -sv*0.39, 0], "−", CORAL),
                (c + [sv/2, sv*0.39, 0], "+", MINT),
                (c + [-sv/2, sv*0.39, 0], "−", CORAL),
            ]
            for pt, sgn, col in corners:
                g.add(Dot(pt, radius=0.10, color=col))
                g.add(Text(sgn, font=SANS, font_size=24, color=col).move_to(pt + [0, 0.30, 0]))
            lbl = fit_lbl(Text("Δ/(hk) = [f(x+h,y+k) − f(x+h,y) − f(x,y+k) + f(x,y)] / (hk)", font=SANS, font_size=20, color=GOLD).move_to([0, 2.45, 0]))
            g.add(lbl)
            return g

        vis2 = always_redraw(build_act2)
        f2 = pill("Biểu thức 4 góc hoàn toàn ĐỐI XỨNG giữa h và k ⇒ f_xy = f_yx!", TEAL)
        self.play(FadeIn(vis2), FadeIn(f2), run_time=1.0)
        self.play(sz_t.animate.set_value(0.9), run_time=20.0, rate_func=smooth)
        self.wait(10.0)
        clear_except(self, keep)

        # ACT 3 (~34s): Schwarz theorem & Peano counterexample
        act_chip(self, "3 · Định lý Schwarz & Phản ví dụ Peano khi thiếu tính liên tục", LAVENDER, hold=1.2)
        cards3 = VGroup()
        specs3 = [
            ("Định lý Schwarz (Clairaut)", "Nếu f_xy và f_yx liên tục quanh (a, b) ⇒ f_xy(a, b) = f_yx(a, b)!", CYAN),
            ("Phản ví dụ kinh điển của Peano", "f(x, y) = xy(x² − y²)/(x² + y²)  (và f(0,0) = 0)", CORAL),
            ("Tại gốc (0, 0) bất đối xứng!", "f_xy(0, 0) = +1   nhưng   f_yx(0, 0) = −1  (vì f_xy gián đoạn tại gốc!)", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(specs3):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards3.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f3 = pill("Liên tục của đạo hàm hỗn hợp là chìa khóa cho phép đổi thứ tự lấy đạo hàm!", LAVENDER)
        self.play(FadeIn(f3), run_time=0.8)
        for c in cards3:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 4 (~34s): Classical PDEs (Laplace, Heat, Wave)
        act_chip(self, "4 · Các phương trình đạo hàm riêng (PDE) cổ điển của Vật lý", PINK, hold=1.2)
        cards4 = VGroup()
        specs4 = [
            ("Phương trình Laplace:  u_xx + u_yy = 0", "Trạng thái cân bằng nhiệt, điện thế tĩnh & dòng chảy không xoáy.", CYAN),
            ("Phương trình Truyền nhiệt:  ∂u/∂t = α ∂²u/∂x²", "Nhiệt độ lan tỏa từ nơi nóng sang nơi lạnh theo độ cong u_xx!", CORAL),
            ("Phương trình Sóng:  ∂²u/∂t² = c² ∂²u/∂x²", "Dao động dây đàn, sóng âm & sóng điện từ truyền đi với tốc độ c!", MINT),
        ]
        for idx, (h, sub, col) in enumerate(specs4):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=22, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            cards4.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f4 = pill("Đạo hàm riêng cấp 2 mô tả độ cong không gian & gia tốc theo thời gian!", PINK)
        self.play(FadeIn(f4), run_time=0.8)
        for c in cards4:
            self.play(FadeIn(c, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(12.0)
        clear_except(self, keep)

        # ACT 5 (~34s): Applications (Hessian symmetry, Conservative fields)
        act_chip(self, "5 · Ứng dụng: Đối xứng Hessian & Trường vectơ bảo toàn", GOLD, hold=1.2)
        apps = VGroup()
        app_specs = [
            ("Ma trận Hessian luôn đối xứng", "H = Hᵀ ⇒ mọi giá trị riêng đều thực, phân loại ngay cực trị & yên ngựa!", CYAN),
            ("Kiểm tra trường bảo toàn P dx + Q dy", "Nếu có hàm thế f thì P = f_x, Q = f_y ⇒ bắt buộc ∂Q/∂x = ∂P/∂y!", TEAL),
            ("Tiết kiệm 50% tính toán trong Mô phỏng", "Chỉ cần tính nửa tam giác trên của ma trận Hessian nhiều biến!", GOLD),
        ]
        for idx, (h, sub, col) in enumerate(app_specs):
            box = RoundedRectangle(width=7.1, height=1.55, corner_radius=0.22, color=col, fill_color="#0a1622", fill_opacity=0.92, stroke_width=2.4)
            t1 = fit_lbl(Text(h, font=SANS, font_size=23, color=col), max_w=6.5)
            t2 = fit_lbl(Text(sub, font=SANS, font_size=20, color=WHITE), max_w=6.5)
            apps.add(VGroup(box, VGroup(t1, t2).arrange(DOWN, buff=0.16)).move_to([0, 1.35 - idx * 1.85, 0]))
        f5 = pill("Định lý Schwarz là nền tảng của Giải tích vectơ và Tối ưu hóa bậc hai!", GOLD)
        self.play(FadeIn(f5), run_time=0.8)
        for a in apps:
            self.play(FadeIn(a, shift=UP * 0.2), run_time=1.0)
            self.wait(6.0)
        self.wait(18.0)
