"""Reel newton-method (chương 3, bài 03_05): phương pháp Newton tìm √2 từ x₀ = 3, so với chia đôi.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching newton_method.py NewtonMethod
f(x) = x² − 2: bút đi lên đồ thị rồi trượt theo tiếp tuyến xuống trục; số chữ số đúng gấp đôi mỗi bước.
Lời dẫn và mốc giây: vo_scripts_newton_method.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

R2 = np.sqrt(2.0)
CURVE_C = spectral(0.05)
TAN_C = spectral(0.62)
NEW_C = spectral(0.4)
BIS_C = spectral(0.85)
ROSE = spectral(1.0)
PCX, PCY, HW, HH = 0.0, 1.8, 3.7, 2.75          # khung đồ thị trên màn hình
V_ALL = (1.65, 1.75, 2.6, 5.0)                  # (tâm x, nửa rộng, tâm y, nửa cao) theo đơn vị toán
V_ZOOM = (1.438, 0.05, 0.06, 0.17)


def f(x):
    return x * x - 2


def newton_seq(x0, n):
    xs = [x0]
    for _ in range(n):
        x = xs[-1]
        xs.append(x - f(x) / (2 * x))
    return xs


XS = newton_seq(3.0, 5)
ERR = [abs(x - R2) for x in XS]


def digits(e):
    return max(0, int(np.floor(-np.log10(e)))) if e > 0 else 15


DIG = [digits(e) for e in ERR]
BIS = []
lo, hi = 1.0, 2.0
for _ in range(10):
    m = (lo + hi) / 2
    if f(m) > 0:
        hi = m
    else:
        lo = m
    BIS.append((lo, hi))
BIS_DIG = [digits(h - l) for l, h in BIS]
# kiểm tra số liệu
assert abs(XS[1] - 11 / 6) < 1e-12 and DIG[:6] == [0, 0, 1, 3, 6, 13], DIG
assert abs(ERR[3] - ERR[2] ** 2 / (2 * XS[2])) < 1e-9
assert BIS[-1] == (1.4140625, 1.4150390625) and BIS_DIG[-1] == 3


def newton_gen(g, dg, x0, n):
    xs = [x0]
    for _ in range(n):
        xs.append(xs[-1] - g(xs[-1]) / dg(xs[-1]))
    return xs


def gc(x):
    return np.cos(x) - x


def dgc(x):
    return -np.sin(x) - 1


def gk(x):
    return x ** 3 - 2 * x + 2


def dgk(x):
    return 3 * x * x - 2


XC = newton_gen(gc, dgc, 1.5, 4)
XK = newton_gen(gk, dgk, 0.0, 4)
XK2 = newton_gen(gk, dgk, -2.0, 4)
assert abs(XC[1] - 0.7844) < 1e-3 and abs(XC[4] - 0.7390851332) < 1e-9
XD = newton_gen(lambda x: x * x, lambda x: 2 * x, 1.0, 4)
assert np.allclose(XD, [1.0, 0.5, 0.25, 0.125, 0.0625])                     # nghiệm kép: chỉ chia đôi
assert XK == [0.0, 1.0, 0.0, 1.0, 0.0]                                   # kẹt vòng 0 → 1 → 0
assert abs(XK2[1] + 1.8) < 1e-12 and abs(XK2[4] + 1.7692923542) < 1e-9 and abs(gk(XK2[4])) < 1e-9
assert abs(XS[2] - 1.4621212) < 1e-6 and abs(2 / XS[2] - 1.3678756) < 1e-6


class NewtonMethod(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Phương pháp Newton: tìm √2", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.capt = para("Máy tính không có nút căn.\nLàm sao tính √2?", size=27, y=5.45, w=8.2)

        q = ValueTracker(0.0)            # 0: toàn cảnh, 1: phóng to quanh √2

        def view():
            a = q.get_value()
            xc = V_ALL[0] + (V_ZOOM[0] - V_ALL[0]) * a
            yc = V_ALL[2] + (V_ZOOM[2] - V_ALL[2]) * a
            wx = V_ALL[1] * (V_ZOOM[1] / V_ALL[1]) ** a
            wy = V_ALL[3] * (V_ZOOM[3] / V_ALL[3]) ** a
            return xc, wx, yc, wy

        def S(x, y):
            xc, wx, yc, wy = view()
            return np.array([PCX + (x - xc) / wx * HW, PCY + (y - yc) / wy * HH, 0.0])

        def clip_seg(a, b):
            # Liang–Barsky: cắt đoạn ab theo khung đồ thị
            x0, y0, x1, y1 = PCX - HW, PCY - HH, PCX + HW, PCY + HH
            d = b - a
            t0, t1 = 0.0, 1.0
            for pp, qq in ((-d[0], a[0] - x0), (d[0], x1 - a[0]), (-d[1], a[1] - y0), (d[1], y1 - a[1])):
                if abs(pp) < 1e-12:
                    if qq < 0:
                        return None
                    continue
                r = qq / pp
                if pp < 0:
                    t0 = max(t0, r)
                else:
                    t1 = min(t1, r)
            if t0 >= t1:
                return None
            return a + d * t0, a + d * t1

        def clip_pt(p):
            return np.array([np.clip(p[0], PCX - HW, PCX + HW), np.clip(p[1], PCY - HH, PCY + HH), 0])

        box = Rectangle(width=2 * HW, height=2 * HH, stroke_color=DIM, stroke_width=1.2).move_to([PCX, PCY, 0]).set_stroke(opacity=0.5)
        drawn = ValueTracker(0.0)

        def curve_m():
            xc, wx, yc, wy = view()
            x_hi = xc - wx + 2 * wx * drawn.get_value()
            xs = np.linspace(xc - wx, x_hi, 300)
            pts = [S(x, f(x)) for x in xs if abs(f(x) - yc) <= wy]
            m = VMobject().set_stroke(CURVE_C, 3.2)
            if len(pts) >= 2:
                m.set_points_as_corners(pts)
            return m
        curve = always_redraw(curve_m)

        def axis_m():
            xc, wx, yc, wy = view()
            g = VGroup()
            if abs(yc) <= wy:
                g.add(Line(S(xc - wx, 0), S(xc + wx, 0), color=DIM, stroke_width=1.6))
                if abs(R2 - xc) < wx:
                    g.add(Text("√2", font=FONT, font_size=22, color=GOLD).move_to(S(R2, 0) + DOWN * 0.28 + LEFT * 0.18))
                if q.get_value() < 0.05:
                    for k in (1, 2, 3):
                        g.add(Text(str(k), font=FONT, font_size=20, color=DIM).move_to(S(k, 0) + DOWN * 0.25))
            zz = V_ALL[1] / view()[1]
            g.add(Text(f"phóng to ×{zz:.0f}", font=FONT, font_size=22, color=DIM).move_to([PCX + HW - 0.85, PCY - HH + 0.25, 0]))
            return g
        axis = always_redraw(axis_m)
        root = always_redraw(lambda: glow_dot(S(R2, 0), color=GOLD, radius=0.03, halo=0.12, peak=0.4))

        # bảng
        cols = [-3.4, -2.75, 2.9]
        hdr = VGroup(Text("n", font=FONT, font_size=24, color=DIM), Text("xₙ", font=FONT, font_size=24, color=NEW_C),
                     Text("chữ số đúng", font=FONT, font_size=24, color=GOLD))
        hdr[0].move_to([cols[0], -1.55, 0])
        hdr[1].move_to([cols[1], -1.55, 0], aligned_edge=LEFT)
        hdr[2].move_to([cols[2], -1.55, 0])
        rows = VGroup()

        def add_row(n):
            x = XS[n]
            s = f"{x:.13f}"
            d = DIG[n]
            # phần chữ số đúng: "1." + d chữ số thập phân đúng (khi d ≥ 1)
            k = 0 if d == 0 else 2 + d
            good = Text(s[:k] if k else " ", font=FONT, font_size=24, color=GOLD)
            bad = Text(s[k:], font=FONT, font_size=24, color=DIM)
            y = -2.0 - 0.4 * n
            num = VGroup(good, bad) if k else VGroup(bad)
            if k:
                bad.next_to(good, RIGHT, buff=0.02)
            num.move_to([cols[1], y, 0], aligned_edge=LEFT)
            r = VGroup(Text(str(n), font=FONT, font_size=24, color=DIM).move_to([cols[0], y, 0]), num,
                       Text(str(d), font=FONT, font_size=24, color=GOLD).move_to([cols[2], y, 0]))
            rows.add(r)
            return r

        # thanh đua chữ số đúng
        BX = -1.6
        PER = 0.4
        lab_n = Text("Newton", font=FONT, font_size=24, color=NEW_C).move_to([-2.75, -4.75, 0])
        lab_b = Text("Chia đôi", font=FONT, font_size=24, color=BIS_C).move_to([-2.75, -5.4, 0])
        nd = ValueTracker(0.0)
        bd = ValueTracker(0.0)

        def bars():
            g = VGroup()
            for v, y, c in ((nd.get_value(), -4.75, NEW_C), (bd.get_value(), -5.4, BIS_C)):
                w = max(v * PER, 0.02)
                g.add(Rectangle(width=w, height=0.32, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([BX + w / 2, y, 0]))
                g.add(Text(f"{v:.0f}", font=FONT, font_size=22, color=c).move_to([BX + w + 0.3, y, 0]))
            return g
        bar = always_redraw(bars)

        # một bước Newton: lên đồ thị, trượt theo tiếp tuyến xuống trục
        def newton_step(n, up_t=2.0, slide_t=2.5):
            x = XS[n]
            x1 = XS[n + 1]
            u = ValueTracker(0.0)          # 0..1: lên, 1..2: trượt

            def pos(v):
                if v <= 1:
                    return S(x, f(x) * smooth_f(v))
                w = smooth_f(v - 1)
                return S(x + (x1 - x) * w, f(x) * (1 - w))

            def smooth_f(a):
                a = min(max(a, 0), 1)
                return a
            pen = glow_dot(color=WHITE, radius=0.05, halo=0.22).add_updater(lambda m: m.move_to(clip_pt(pos(u.get_value()))))
            trail = comet_trail(lambda v: clip_pt(pos(v)), u, color=TAN_C, length=0.35, n=16, width=(5, 0.4))
            vline = always_redraw(lambda: DashedLine(S(x, 0), clip_pt(S(x, f(x) * min(u.get_value(), 1))), dash_length=0.07,
                                                     stroke_width=1.6, color=DIM).set_opacity(0.8))

            def tan_m():
                o = min(max(u.get_value() - 0.85, 0) / 0.3, 1)
                a, b = S(x - (x1 - x) * 0.6, f(x) * 1.6), S(x1 - (x - x1) * 0.25, -f(x) * 0.25)
                c = clip_seg(a, b)
                if c is None:
                    return VMobject()
                return Line(c[0], c[1], color=TAN_C, stroke_width=3).set_opacity(o)
            tl = always_redraw(tan_m)
            self.add(vline, tl, trail, pen)
            self.play(u.animate.set_value(1.0), run_time=up_t, rate_func=linear)
            self.play(u.animate.set_value(2.0), run_time=slide_t, rate_func=linear)
            self.play(flash(S(x1, 0), color=NEW_C, r_max=0.7), FadeIn(add_row(n + 1)), nd.animate.set_value(DIG[n + 1]), run_time=0.9)
            mark = Dot(S(x1, 0), radius=0.045, color=NEW_C)
            vline.clear_updaters(); tl.clear_updaters()
            self.add(mark)
            self.play(FadeOut(VGroup(trail, pen)), vline.animate.set_opacity(0.25), tl.animate.set_stroke(opacity=0.35), run_time=0.5)
            return VGroup(vline, tl, mark)

        # ---------- mở đầu ----------
        self.add(box, axis, curve, root)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(box), run_time=1.2)
        self.beat("hook")
        cpen = glow_dot(color=CURVE_C, radius=0.045, halo=0.2)
        cpen.add_updater(lambda m: m.move_to(clip_pt(S(view()[0] - view()[1] + 2 * view()[1] * drawn.get_value(),
                                                         f(view()[0] - view()[1] + 2 * view()[1] * drawn.get_value())))))
        self.add(cpen)
        self.play(drawn.animate.set_value(1.0), run_time=5.0, rate_func=linear)
        self.remove(cpen)
        self.swap("√2 là chỗ đồ thị y = x² − 2\ncắt trục hoành", color=GOLD)
        self.play(flash(S(R2, 0), color=GOLD, r_max=0.8), run_time=0.9)
        self.wait(3.5)

        # ---------- bước 1, 2 ----------
        self.beat("step1")
        self.swap("Đoán bừa x₀ = 3. Đi lên đồ thị,\nrồi trượt theo tiếp tuyến xuống trục", color=TAN_C)
        self.play(FadeIn(hdr), FadeIn(add_row(0)), FadeIn(VGroup(lab_n, lab_b)), run_time=0.8)
        self.add(bar)
        g1 = newton_step(0, up_t=3.5, slide_t=5.0)
        self.swap("Tiếp tuyến cắt trục tại x₁ = 1.8333…\ngần √2 hơn hẳn", color=NEW_C)
        self.wait(4.0)
        self.beat("step2")
        self.swap("Lặp lại từ x₁", color=TAN_C)
        g2 = newton_step(1, up_t=3.0, slide_t=4.0)
        self.wait(2.5)

        # ---------- phóng to, bước 3 ----------
        self.beat("zoom")
        self.swap("Phóng to quanh √2 để xem bước 3", color=GOLD)
        self.play(FadeOut(VGroup(g1, g2)), run_time=0.5)
        self.play(q.animate.set_value(1.0), run_time=5.0)
        g3 = newton_step(2, up_t=3.0, slide_t=4.0)
        self.swap("Phóng ×35 mà x₃ đã gần như trùng √2", color=NEW_C)
        self.wait(3.5)

        # ---------- bước 4, 5: chỉ còn thấy trong bảng ----------
        self.beat("digits")
        self.swap("Bước 4, 5 quá nhỏ để vẽ. Nhìn bảng:\nsố chữ số đúng gần như gấp đôi", color=GOLD)
        for n in (3, 4):
            self.play(FadeIn(add_row(n + 1)), nd.animate.set_value(DIG[n + 1]), run_time=1.5)
            self.wait(2.5)
        self.play(*[Indicate(r[2], color=GOLD, scale_factor=1.2) for r in rows[2:]], run_time=2.0)
        self.wait(2.5)

        # ---------- chia đôi ----------
        self.beat("bisect")
        self.swap("So với chia đôi: kẹp √2 trong [1, 2]\nrồi mỗi lần bỏ một nửa", color=BIS_C)
        self.play(FadeOut(g3), q.animate.set_value(0.0), run_time=3.0)
        iv = ValueTracker(0.0)

        def interval_m():
            k = iv.get_value()
            i = int(np.floor(k))
            if k < 1:
                l0, h0, l1, h1 = 1.0, 2.0, BIS[0][0], BIS[0][1]
                a = k
            else:
                i = min(i, len(BIS) - 1)
                l0, h0 = BIS[i - 1]
                l1, h1 = BIS[min(i, len(BIS) - 1)]
                a = k - i if i < len(BIS) - 1 or k < len(BIS) else 1.0
                if i >= len(BIS) - 1:
                    l0, h0, a = l1, h1, 0.0
            lo_, hi_ = l0 + (l1 - l0) * a, h0 + (h1 - h0) * a
            p, r_ = S(lo_, 0), S(hi_, 0)
            return VGroup(Line(p, r_, color=BIS_C, stroke_width=7).set_opacity(0.85),
                          Line(p + DOWN * 0.15, p + UP * 0.15, color=BIS_C, stroke_width=3),
                          Line(r_ + DOWN * 0.15, r_ + UP * 0.15, color=BIS_C, stroke_width=3))
        ivm = always_redraw(interval_m)
        self.add(ivm)
        self.wait(1.0)
        for k in range(1, 11):
            self.play(iv.animate.set_value(k), bd.animate.set_value(BIS_DIG[k - 1]), run_time=1.5)
            self.wait(0.5)
        self.swap("10 bước chia đôi: mới 3 chữ số.\nNewton 5 bước: 13 chữ số", color=BIS_C)
        self.play(Indicate(bar, color=GOLD, scale_factor=1.05), run_time=1.5)
        self.wait(3.0)

        # ---------- người Babylon: hình chữ nhật thành hình vuông ----------
        self.beat("babylon")
        self.swap("Với x² − 2: xₙ₊₁ = (xₙ + 2/xₙ) / 2. Người Babylon\nđã dùng nó: trung bình hai cạnh của hình chữ nhật", color=GOLD)
        self.play(FadeOut(VGroup(hdr, rows, bar, lab_n, lab_b, ivm)), run_time=0.8)
        RS, RO = 1.3, np.array([-2.6, -5.7, 0.0])

        def rect(x):
            w, h = x * RS, 2 / x * RS
            r = Rectangle(width=w, height=h, stroke_color=NEW_C, stroke_width=3.5, fill_color=NEW_C, fill_opacity=0.18)
            r.move_to(RO + np.array([w / 2, h / 2, 0]))
            lw = Text(f"x = {x:.4f}", font=FONT, font_size=22, color=NEW_C).next_to(r, DOWN, buff=0.12)
            lh = Text(f"2/x = {2 / x:.4f}", font=FONT, font_size=22, color=BIS_C).next_to(r, RIGHT, buff=0.15)
            return VGroup(r, lw, lh)
        target = DashedVMobject(Square(R2 * RS, stroke_color=GOLD, stroke_width=2).move_to(RO + R2 * RS / 2 * np.array([1, 1, 0])), num_dashes=40)
        area = Text("diện tích luôn = 2", font=FONT, font_size=24, color=WHITE).move_to([1.9, -1.8, 0])
        rc = rect(XS[0])
        self.play(FadeIn(rc), FadeIn(area), Create(target), run_time=1.2)
        self.wait(2.5)
        for n in (1, 2, 3):
            self.play(Transform(rc, rect(XS[n])), run_time=1.8)
            self.wait(1.5)
        self.swap("Cạnh dài quá thì cạnh kia ngắn quá; trung bình\nhai cạnh cho hình gần vuông hơn, cạnh → √2", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(VGroup(rc, target, area)), run_time=0.6)

        # ---------- khung đồ thị nhỏ cho các ví dụ khác ----------
        def mini(g, x_lo, x_hi, yc, wy, col):
            xc, wx = (x_lo + x_hi) / 2, (x_hi - x_lo) / 2

            def B(x, y):
                return np.array([(x - xc) / wx * 3.6, -3.95 + (y - yc) / wy * 2.0, 0.0])
            xs = np.linspace(x_lo, x_hi, 300)
            pts = [B(x, g(x)) for x in xs if abs(g(x) - yc) <= wy]
            fr = VGroup(Line(B(x_lo, 0), B(x_hi, 0), color=DIM, stroke_width=1.6),
                        VMobject().set_points_smoothly(pts).set_stroke(col, 3.2))
            return B, fr

        def step(B, g, x, x1, label):
            v = DashedLine(B(x, 0), B(x, g(x)), dash_length=0.07, stroke_width=1.6, color=DIM)
            tg = Line(B(x, g(x)), B(x1, 0), color=TAN_C, stroke_width=3)
            d = Dot(B(x1, 0), radius=0.05, color=NEW_C)
            lb = Text(label, font=FONT, font_size=24, color=NEW_C).move_to([0, -1.55, 0])
            return v, tg, d, lb

        # ---------- cos x = x ----------
        self.beat("cosx")
        self.swap("Newton giải được cả phương trình không có\ncông thức: cos x = x, tức f(x) = cos x − x", color=CURVE_C)
        B, fr = mini(gc, -0.2, 1.6, -0.15, 1.6, CURVE_C)
        self.play(FadeIn(fr), run_time=0.8)
        lb_old = None
        mk = VGroup()
        for n in range(3):
            v, tg, d, lb = step(B, gc, XC[n], XC[n + 1], f"x{'₀₁₂₃₄'[n + 1]} = {XC[n + 1]:.10f}")
            self.play(Create(v), run_time=0.6)
            self.play(Create(tg), run_time=0.9)
            self.play(FadeIn(d), FadeIn(lb) if lb_old is None else FadeTransform(lb_old, lb), run_time=0.5)
            lb_old = lb
            mk.add(v, tg, d)
            self.wait(1.2)
        self.swap("Từ x₀ = 1.5, ba bước đã được 0.7390851…:\nnghiệm của cos x = x, đúng 7 chữ số thập phân", color=NEW_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(fr, mk, lb_old)), run_time=0.6)

        # ---------- khi Newton thất bại ----------
        self.beat("fail")
        self.swap("Nhưng Newton có thể thất bại: f(x) = x³ − 2x + 2,\nbắt đầu từ x₀ = 0", color=ROSE)
        B, fr = mini(gk, -2.3, 1.7, 0.0, 3.4, ROSE)
        self.play(FadeIn(fr), run_time=0.8)
        mk = VGroup()
        lb_old = None
        for n in range(4):
            v, tg, d, lb = step(B, gk, XK[n], XK[n + 1], f"x{'₀₁₂₃₄'[n + 1]} = {XK[n + 1]:.0f}")
            self.play(Create(v), Create(tg), run_time=0.9 if n < 2 else 0.6)
            self.play(FadeIn(d), FadeIn(lb) if lb_old is None else FadeTransform(lb_old, lb), run_time=0.4)
            lb_old = lb
            mk.add(v, tg, d)
            self.wait(0.6)
        self.swap("Kẹt vòng 0 → 1 → 0 → 1… mãi mãi.\nĐiểm xuất phát rất quan trọng", color=ROSE)
        self.wait(3.0)
        self.play(FadeOut(mk), run_time=0.5)
        self.swap("Bắt đầu từ x₀ = −2 thì hội tụ\nvề nghiệm thật −1.7692923…", color=NEW_C)
        mk = VGroup()
        for n in range(3):
            v, tg, d, lb = step(B, gk, XK2[n], XK2[n + 1], f"x{'₀₁₂₃₄'[n + 1]} = {XK2[n + 1]:.10f}")
            self.play(Create(v), Create(tg), run_time=0.8)
            self.play(FadeIn(d), FadeTransform(lb_old, lb), run_time=0.4)
            lb_old = lb
            mk.add(v, tg, d)
            self.wait(0.8)
        self.wait(3.0)
        self.play(FadeOut(VGroup(fr, mk, lb_old)), run_time=0.6)

        # ---------- nghiệm kép: Newton chậm lại ----------
        self.beat("double")
        self.swap("Nghiệm kép cũng làm Newton chậm: f(x) = x²,\nđồ thị chỉ chạm trục tại 0", color=BIS_C)
        gd2 = lambda x: x * x
        B, fr = mini(gd2, -0.3, 1.2, 0.55, 0.85, BIS_C)
        self.play(FadeIn(fr), run_time=0.8)
        lb_old = None
        mk = VGroup()
        for n in range(4):
            v, tg, d, lb = step(B, gd2, XD[n], XD[n + 1], f"x{'₀₁₂₃₄'[n + 1]} = {XD[n + 1]:.4f}")
            self.play(Create(v), Create(tg), run_time=0.8)
            self.play(FadeIn(d), FadeIn(lb) if lb_old is None else FadeTransform(lb_old, lb), run_time=0.4)
            lb_old = lb
            mk.add(v, tg, d)
            self.wait(0.5)
        self.swap("xₙ₊₁ = xₙ − xₙ²/(2xₙ) = xₙ/2: mỗi bước chỉ giảm\nmột nửa, chậm như chia đôi, vì f′ cũng về 0", color=BIS_C)
        self.wait(4.0)
        self.play(FadeOut(VGroup(fr, mk, lb_old)), run_time=0.6)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=30, color=c) for s, c in [
            ("xₙ₊₁ = xₙ − f(xₙ) / f′(xₙ)", TAN_C),
            ("với f(x) = x² − 2:  xₙ₊₁ = (xₙ + 2/xₙ) / 2", WHITE),
            ("sai số mới ≈ (sai số cũ)² / (2√2)", NEW_C),
            ("chia đôi: mỗi bước sai số chỉ giảm một nửa", BIS_C),
            ("cần điểm xuất phát tốt, nếu không có thể kẹt vòng", ROSE),
            ("nghiệm kép (f′ = 0 tại nghiệm): chỉ còn chia đôi", BIS_C)]]).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -3.2, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(8.0)
        self.beat("puzzle")
        self.swap("Đố bạn: dùng Newton tìm ∛2\nthì công thức lặp là gì?", color=GOLD)
        self.wait(8.0)
        self.beat("end")
