"""Reel cross-product-right-hand (chương 9, bài 09_01): tích có hướng, diện tích hình bình hành, vectơ vuông góc, quy tắc bàn tay phải.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching cross_product_right_hand.py CrossProductRightHand
u = (2, 0, 0), v = (1, 2, 0): u × v = (0, 0, 4), |u × v| = 4 = diện tích hình bình hành. Đổi thứ tự: v × u = −u × v.
Góc giữa u và v thay đổi: |u × v| = |u||v|·sin θ — lớn nhất khi vuông góc, bằng 0 khi song song.
Phép chiếu phối cảnh trực giao viết tay (như gradient-steepest-ascent). Lời dẫn: vo_scripts_cross_product_right_hand.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

U_C, V_C, N_C = spectral(0.15), spectral(0.6), GOLD
S3 = 0.95
C3 = np.array([0.0, 0.3, 0.0])
U0 = np.array([2.0, 0.0, 0.0])
V0 = np.array([1.0, 2.0, 0.0])

assert np.allclose(np.cross(U0, V0), [0, 0, 4])


def vn(v, k=2):
    return f"{v:.{k}f}".replace("-", "−").replace(".", ",")


def vec_str(v):
    return "(" + ", ".join(vn(float(np.round(x)) + 0.0, 0) for x in v) + ")"


class CrossProductRightHand(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=28, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Tích có hướng và bàn tay phải", font=TITLE_FONT, font_size=40, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("Hai vectơ trong không gian.\nTích có hướng của chúng là gì?", size=28, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        az, el = ValueTracker(-1.05), ValueTracker(0.42)

        def pr(p):
            a, e_ = az.get_value(), el.get_value()
            x, y, z = p
            X = x * np.cos(a) - y * np.sin(a)
            Y = x * np.sin(a) + y * np.cos(a)
            return C3 + S3 * np.array([X, Y * np.sin(e_) + z * np.cos(e_), 0.0])

        # trục toạ độ
        def axes():
            g = VGroup()
            for vec, lab, col in ((np.array([3.2, 0, 0]), "x", DIM), (np.array([0, 3.2, 0]), "y", DIM), (np.array([0, 0, 3.0]), "z", DIM)):
                g.add(Line(pr(-vec * 0.35), pr(vec), color=col, stroke_width=1.6))
                g.add(Text(lab, font=FONT, font_size=22, color=col).move_to(pr(vec * 1.12)))
            return g

        axes_m = always_redraw(axes)
        self.play(Create(axes_m), run_time=1.0)
        self.wait(1.5)

        # vectơ u, v
        theta = ValueTracker(0.0)   # góc quay của v quanh trục z so với vị trí gốc
        lift = ValueTracker(0.0)    # nhấc v ra khỏi mặt phẳng xy

        def v_now():
            th = theta.get_value()
            c, s = np.cos(th), np.sin(th)
            Rz = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
            return Rz @ V0 + np.array([0.0, 0.0, lift.get_value()])

        def arrow3(p, q, color, width=6):
            a, b = pr(p), pr(q)
            if np.linalg.norm(b - a) < 1e-3:
                return VGroup()
            return Arrow(a, b, buff=0, color=color, stroke_width=width, tip_length=0.22, max_tip_length_to_length_ratio=0.35)

        u_arr = always_redraw(lambda: arrow3(np.zeros(3), U0, U_C, 7))
        v_arr = always_redraw(lambda: arrow3(np.zeros(3), v_now(), V_C, 7))
        u_lab = always_redraw(lambda: Text("u", font=FONT, font_size=30, color=U_C).move_to(pr(U0 * 1.12) + DOWN * 0.15))
        v_lab = always_redraw(lambda: Text("v", font=FONT, font_size=30, color=V_C).move_to(pr(v_now() * 1.12) + UP * 0.15))
        self.beat("vectors")
        tmp_u = arrow3(np.zeros(3), U0, U_C, 7)
        self.play(GrowArrow(tmp_u), run_time=1.0)
        self.remove(tmp_u)
        self.add(u_arr)
        tmp_v = arrow3(np.zeros(3), v_now(), V_C, 7)
        self.play(GrowArrow(tmp_v), run_time=1.0)
        self.remove(tmp_v)
        self.add(v_arr, u_lab, v_lab)
        self.swap("u = (2, 0, 0),  v = (1, 2, 0)\nHai vectơ cùng nằm trong mặt phẳng xy", color=WHITE)
        self.wait(3.0)

        # hình bình hành
        self.beat("parallelogram")

        def para_area():
            v = v_now()
            pts = [pr(np.zeros(3)), pr(U0), pr(U0 + v), pr(v)]
            return Polygon(*pts, stroke_width=0, fill_color=spectral(0.85), fill_opacity=0.28)

        area = always_redraw(para_area)
        self.play(FadeIn(area), run_time=1.0)
        self.swap("u và v dựng nên một hình bình hành.\nDiện tích của nó = |u| · |v| · sin θ", color=spectral(0.85))
        self.wait(4.0)

        # vectơ pháp tuyến
        self.beat("normal")

        def n_now():
            return np.cross(U0, v_now())

        n_arr = always_redraw(lambda: arrow3(np.zeros(3), n_now() / 1.6, N_C, 7))
        n_lab = always_redraw(lambda: Text("u × v", font=FONT, font_size=28, color=N_C).move_to(pr(n_now() / 1.6) + UP * 0.35 + RIGHT * 0.3)
                              if np.linalg.norm(n_now()) > 0.05 else VGroup())
        tmp_n = arrow3(np.zeros(3), n_now() / 1.6, N_C, 7)
        self.play(GrowArrow(tmp_n), run_time=1.2)
        self.remove(tmp_n)
        self.add(n_arr, n_lab)
        self.swap("Tích có hướng u × v là một vectơ vuông góc\nvới cả u và v, độ dài bằng diện tích hình bình hành", color=N_C)
        info = always_redraw(lambda: VGroup(
            Text("u × v = " + vec_str(np.round(n_now(), 2)), font=FONT, font_size=27, color=N_C),
            Text("|u × v| = " + vn(np.linalg.norm(n_now())) + "  =  diện tích", font=FONT, font_size=27, color=spectral(0.85)),
        ).arrange(DOWN, buff=0.2).move_to([0, -3.6, 0]))
        self.play(FadeIn(info), az.animate.set_value(-0.6), run_time=3.0)
        self.wait(3.0)
        self.play(az.animate.set_value(-1.3), run_time=3.0)
        self.wait(1.0)

        # ---------- bàn tay phải ----------
        self.beat("right_hand")
        self.swap("Quy tắc bàn tay phải: các ngón tay cuộn\ntừ u sang v, ngón cái chỉ hướng u × v", color=GOLD)
        # cung quay từ hướng u sang hướng v trong mặt phẳng xy
        def curl_arc():
            v = v_now()
            a_u = np.arctan2(U0[1], U0[0])
            a_v = np.arctan2(v[1], v[0])
            d = (a_v - a_u + PI) % TAU - PI
            ts = np.linspace(0, 1, 40)
            r = 1.3
            pts = [pr(np.array([r * np.cos(a_u + d * t), r * np.sin(a_u + d * t), 0.0])) for t in ts]
            m = VMobject().set_points_smoothly(pts).set_stroke(GOLD, 4)
            tip_dir = pts[-1] - pts[-3]
            L = np.linalg.norm(tip_dir)
            if L > 1e-6:
                tip_dir = tip_dir / L
                perp = np.array([-tip_dir[1], tip_dir[0], 0.0])
                tip = Polygon(pts[-1] + tip_dir * 0.22, pts[-1] - tip_dir * 0.06 + perp * 0.11,
                              pts[-1] - tip_dir * 0.06 - perp * 0.11, stroke_width=0, fill_color=GOLD, fill_opacity=1)
                return VGroup(m, tip)
            return m

        arc = always_redraw(curl_arc)
        self.play(Create(arc), run_time=1.5)
        self.wait(4.0)

        # ---------- đổi thứ tự ----------
        self.beat("swap_order")
        self.swap("Đổi thứ tự: v × u = − u × v.\nVectơ quay ngược xuống dưới", color=WHITE)
        flip = ValueTracker(1.0)

        def n_signed():
            return flip.get_value() * np.cross(U0, v_now())

        n_arr.clear_updaters()
        n_lab.clear_updaters()
        n_arr2 = always_redraw(lambda: arrow3(np.zeros(3), n_signed() / 1.6, N_C if flip.get_value() > 0 else spectral(0.95), 7))
        n_lab2 = always_redraw(lambda: Text("u × v" if flip.get_value() > 0 else "v × u", font=FONT, font_size=28,
                                            color=N_C if flip.get_value() > 0 else spectral(0.95)).move_to(
            pr(n_signed() / 1.6) + (UP if flip.get_value() > 0 else DOWN) * 0.35 + RIGHT * 0.3))
        self.remove(n_arr, n_lab)
        self.add(n_arr2, n_lab2)
        self.play(flip.animate.set_value(-1.0), run_time=2.0)
        self.wait(3.5)
        self.play(flip.animate.set_value(1.0), run_time=1.5)

        # ---------- thay đổi góc ----------
        self.beat("angle")
        self.swap("Xoay v để đổi góc θ giữa u và v.\nDiện tích = |u||v| sin θ thay đổi theo", color=WHITE)
        self.play(theta.animate.set_value(PI / 2 - np.arctan2(V0[1], V0[0])), run_time=4.0)   # v vuông góc u
        self.swap("θ = 90°: sin θ = 1, diện tích lớn nhất\n|u × v| = |u| · |v| = 2 · √5 ≈ 4,47", color=GOLD)
        self.wait(4.0)
        self.play(theta.animate.set_value(PI - np.arctan2(V0[1], V0[0])), run_time=4.0)       # v song song ngược u
        self.swap("v song song với u: sin θ = 0,\nhình bình hành dẹt lại, u × v = 0", color=spectral(0.95))
        self.wait(4.0)
        self.swap("Quay v về vị trí ban đầu: góc θ trở lại như cũ,\nhình bình hành mở ra, u × v dựng đứng trở lại", color=WHITE)
        self.play(theta.animate.set_value(0.0), run_time=4.0)
        self.wait(1.5)

        # ---------- quay trọn vòng: đồ thị theo sin ----------
        self.beat("full_turn")
        self.swap("Quay v trọn một vòng quanh trục z.\nThành phần z của u × v = |u||v| sin θ: dương, âm, đổi chiều", color=WHITE)
        GO, GW, GK = np.array([-3.6, -6.3, 0.0]), 7.0, 0.27
        th0 = np.arctan2(V0[1], V0[0])

        def turn_graph():
            t = theta.get_value()
            g = VGroup(Line(GO, GO + RIGHT * GW, color=DIM, stroke_width=2),
                       Line(GO + DOWN * 1.3, GO + UP * 1.3, color=DIM, stroke_width=2),
                       Text("góc quay", font=FONT, font_size=20, color=DIM).move_to(GO + RIGHT * (GW - 0.5) + DOWN * 0.3))
            ts = np.linspace(0, max(t, 1e-3), 80)
            pts = [GO + np.array([GW * u / TAU, GK * 2 * np.sqrt(5) * np.sin(th0 + u), 0]) for u in ts]
            g.add(VMobject().set_points_as_corners(pts).set_stroke(N_C, 4))
            g.add(glow_dot(color=N_C, radius=0.05, halo=0.2).move_to(pts[-1]))
            return g

        tg = always_redraw(turn_graph)
        self.add(tg)
        self.play(theta.animate.set_value(TAU), run_time=11.0, rate_func=linear)
        theta.set_value(0.0)
        self.swap("Khi v vượt qua u, góc θ (tính từ u sang v) qua 180°:\nsin θ âm, u × v chỉ xuống dưới", color=spectral(0.95))
        self.wait(3.5)
        tg.clear_updaters()
        self.play(FadeOut(tg), run_time=0.5)

        # ---------- nhấc v ra khỏi mặt phẳng ----------
        self.beat("lift")
        self.swap("Nhấc v ra khỏi mặt phẳng xy: u × v nghiêng theo,\nnhưng luôn vuông góc với cả u và v", color=WHITE)
        dots_ = always_redraw(lambda: Text(
            f"(u × v) · u = {vn(float(np.dot(np.cross(U0, v_now()), U0)) + 0.0)}     (u × v) · v = {vn(float(np.dot(np.cross(U0, v_now()), v_now())) + 0.0)}",
            font=FONT, font_size=25, color=WHITE).move_to([0, -4.7, 0]))
        self.add(dots_)
        self.play(lift.animate.set_value(1.6), az.animate.set_value(-0.7), run_time=4.0)
        self.wait(2.0)
        self.play(lift.animate.set_value(-1.2), run_time=4.0)
        self.wait(1.5)
        self.play(lift.animate.set_value(0.0), az.animate.set_value(-1.05), run_time=2.5)
        dots_.clear_updaters()
        self.play(FadeOut(dots_), run_time=0.4)

        # ---------- tích hỗn hợp: thể tích hộp ----------
        self.beat("triple")
        self.swap("Thêm vectơ w: hộp dựng bởi u, v, w có\nthể tích = |(u × v) · w| = diện tích đáy × chiều cao", color=spectral(0.4))
        wx = ValueTracker(0.0)
        W_C = spectral(0.4)

        def w_now():
            return np.array([wx.get_value(), 0.5, 2.0])

        def box():
            u, v, w = U0, v_now(), w_now()
            O = np.zeros(3)
            corners = [O, u, v, w, u + v, u + w, v + w, u + v + w]
            edges = [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (2, 4), (2, 6), (3, 5), (3, 6), (4, 7), (5, 7), (6, 7)]
            g = VGroup(*[Line(pr(corners[a]), pr(corners[b]), color=W_C, stroke_width=2).set_stroke(opacity=0.8) for a, b in edges])
            g.add(Polygon(pr(w), pr(u + w), pr(u + v + w), pr(v + w), stroke_width=0, fill_color=W_C, fill_opacity=0.15))
            g.add(arrow3(O, w, W_C, 6))
            g.add(Text("w", font=FONT, font_size=28, color=W_C).move_to(pr(w * 1.1) + LEFT * 0.25))
            return g

        bx = always_redraw(box)
        vol = always_redraw(lambda: Text(
            f"w = ({vn(wx.get_value(), 1)}; 0,5; 2)    (u × v) · w = 4 · 2 = {vn(float(np.dot(np.cross(U0, v_now()), w_now())), 0)}",
            font=FONT, font_size=25, color=W_C).move_to([0, -4.7, 0]))
        self.play(FadeIn(bx), FadeIn(vol), run_time=1.0)
        self.wait(2.0)
        self.swap("Nghiêng w qua lại: chiều cao (theo hướng u × v)\nkhông đổi nên thể tích luôn bằng 8", color=GOLD)
        self.play(wx.animate.set_value(1.5), run_time=3.0)
        self.play(wx.animate.set_value(-1.2), run_time=3.5)
        self.play(wx.animate.set_value(0.0), run_time=2.0)
        self.wait(1.5)

        # ---------- bỏ hình 3D ----------
        snap = []
        for m in (u_arr, v_arr, u_lab, v_lab, area, n_arr2, n_lab2, arc, info, axes_m, bx, vol):
            c = m.copy()
            c.clear_updaters()
            self.remove(m)
            self.add(c)
            snap.append(c)
        fade_vis = ValueTracker(1.0)
        for c in snap:
            c.add_updater(lambda m, c=c: m.set_opacity(fade_vis.get_value()))
        self.play(fade_vis.animate.set_value(0.0), run_time=0.8)
        self.remove(*snap)

        # ---------- công thức thành phần ----------
        self.beat("formula")
        self.swap("Công thức theo thành phần", color=WHITE)
        fm = VGroup(
            Text("u × v = (u₂v₃ − u₃v₂,  u₃v₁ − u₁v₃,  u₁v₂ − u₂v₁)", font=FONT, font_size=29, color=N_C),
            Text("u = (2, 0, 0), v = (1, 2, 0):  (0 − 0, 0 − 0, 4 − 0) = (0, 0, 4)", font=FONT, font_size=27, color=WHITE),
            Text("u = (1, 2, 3), v = (4, 5, 6):", font=FONT, font_size=28, color=WHITE),
            Text("u × v = (12 − 15,  12 − 6,  5 − 8) = (−3, 6, −3)", font=FONT, font_size=29, color=GOLD),
            Text("kiểm tra: (−3, 6, −3) · (1, 2, 3) = −3 + 12 − 9 = 0", font=FONT, font_size=27, color=spectral(0.85)),
            Text("(−3, 6, −3) · (4, 5, 6) = −12 + 30 − 18 = 0", font=FONT, font_size=27, color=spectral(0.85)),
        ).arrange(DOWN, buff=0.45).move_to([0, 0.8, 0])
        for m in fm:
            fitw(m, 8.3)
        for k, m in enumerate(fm):
            self.play(FadeIn(m, shift=UP * 0.15), run_time=0.6)
            self.wait(2.0 if k != 3 else 2.8)
        self.wait(1.5)
        self.play(FadeOut(fm), run_time=0.6)

        # ---------- mômen lực ----------
        self.beat("torque")
        self.swap("Ứng dụng: vặn cờ lê. Mômen lực τ = r × F,\n|τ| = |r| · |F| · sin φ", color=spectral(0.6))
        PV, PE = np.array([-2.6, 1.6, 0.0]), np.array([1.4, 1.6, 0.0])
        rod = VGroup(Line(PV, PE, color=GREY_B, stroke_width=14), Circle(radius=0.35, color=GREY_B, stroke_width=8).move_to(PV),
                     Text("r = 0,3 m", font=FONT, font_size=24, color=GREY_B).move_to((PV + PE) / 2 + DOWN * 0.45))
        phi = ValueTracker(PI / 2)

        def force():
            a = phi.get_value()
            d = np.array([np.cos(a), np.sin(a), 0.0])
            return VGroup(Arrow(PE, PE + 1.8 * d, buff=0, color=spectral(0.15), stroke_width=7, tip_length=0.25),
                          Text("F = 50 N", font=FONT, font_size=24, color=spectral(0.15)).move_to(PE + 2.2 * d + RIGHT * 0.3))

        def tq():
            t = 0.3 * 50 * np.sin(phi.get_value())
            return VGroup(
                Text(f"φ = {int(round(np.degrees(phi.get_value())))}°    |τ| = 0,3 · 50 · sin φ = {vn(t, 1)} N·m", font=FONT, font_size=26, color=GOLD).move_to([0, -1.6, 0]),
                Rectangle(width=max(0.02, 7.0 * t / 15), height=0.35, stroke_width=0, fill_color=GOLD, fill_opacity=0.7).move_to([-3.5 + 3.5 * t / 15, -2.5, 0]),
            )

        fo, tql = always_redraw(force), always_redraw(tq)
        dotsym = VGroup(Circle(radius=0.16, color=N_C, stroke_width=3), Dot(radius=0.05, color=N_C)).move_to(PV + UP * 0.8)
        dlab = Text("τ hướng ra khỏi màn hình", font=FONT, font_size=22, color=N_C).next_to(dotsym, UP, buff=0.15)
        dlab.shift(RIGHT * max(0.0, -4.2 - dlab.get_left()[0]))
        self.play(FadeIn(rod), FadeIn(fo), FadeIn(tql), FadeIn(dotsym), FadeIn(dlab), run_time=0.8)
        self.wait(2.0)
        self.play(phi.animate.set_value(PI / 6), run_time=3.0)
        self.wait(1.0)
        self.play(phi.animate.set_value(0.02), run_time=2.5)
        self.swap("Kéo dọc theo cán (φ = 0) thì không vặn được:\nsin φ = 0. Kéo vuông góc thì mạnh nhất", color=GOLD)
        self.play(phi.animate.set_value(PI / 2), run_time=2.5)
        self.wait(2.5)
        fo.clear_updaters()
        tql.clear_updaters()
        self.play(FadeOut(VGroup(rod, fo, tql, dotsym, dlab)), run_time=0.6)

        # ---------- diện tích tam giác ----------
        self.beat("triangle")
        self.swap("Ứng dụng: diện tích tam giác trong không gian\nA(1, 0, 0), B(0, 2, 0), C(0, 0, 3)", color=WHITE)
        tr = VGroup(
            Text("AB = (−1, 2, 0),   AC = (−1, 0, 3)", font=FONT, font_size=29, color=WHITE),
            Text("AB × AC = (6, 3, 2),   |AB × AC| = √49 = 7", font=FONT, font_size=29, color=N_C),
            Text("diện tích tam giác = ½ · 7 = 3,5", font=FONT, font_size=32, color=GOLD),
            Text("(6, 3, 2) còn là pháp tuyến: mặt phẳng ABC là 6x + 3y + 2z = 6", font=FONT, font_size=27, color=spectral(0.6)),
        ).arrange(DOWN, buff=0.55).move_to([0, 1.0, 0])
        for m in tr:
            fitw(m, 8.2)
            self.play(FadeIn(m, shift=UP * 0.15), run_time=0.6)
            self.wait(2.3)
        self.wait(1.5)
        self.play(FadeOut(tr), run_time=0.6)

        # ---------- tóm tắt ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = [
            ("u × v là vectơ vuông góc với cả u và v", N_C),
            ("độ dài |u × v| = |u| · |v| · sin θ = diện tích hình bình hành", spectral(0.85)),
            ("hướng theo quy tắc bàn tay phải", GOLD),
            ("v × u = − u × v  (đổi thứ tự thì đổi chiều)", spectral(0.95)),
            ("u × v = 0 khi u, v song song", DIM),
            ("thể tích hộp = |(u × v) · w|,  mômen lực τ = r × F", spectral(0.4)),
        ]
        sm = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in lines]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        for m in sm:
            fitw(m, 8.2)
        sm.arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        sm.move_to([0, 0.6, 0])
        for m in sm:
            self.play(FadeIn(m, shift=RIGHT * 0.3), run_time=0.6)
            self.wait(1.6)
        self.wait(2.0)

        # ---------- câu đố ----------
        self.beat("puzzle")
        self.play(FadeOut(sm), run_time=0.5)
        self.swap("Đố bạn: u = (1, 0, 0), v = (0, 1, 0).\nTính u × v. Còn v × u?\nHai vectơ này hướng về đâu?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
