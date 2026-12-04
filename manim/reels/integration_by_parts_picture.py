"""Reel integration-by-parts-picture (chương 5, bài 05_02): ∫u dv + ∫v du = hiệu hai hình chữ nhật uv.

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching integration_by_parts_picture.py IntegrationByPartsPicture
Đường cong (u, v) = (x, eˣ), x ∈ [a, b]. Miền dưới đường cong (theo u) là ∫v du = eᵇ − eᵃ, miền bên trái (theo v) là
∫u dv = ∫x eˣ dx = (b − 1)eᵇ − (a − 1)eᵃ; tổng = b·eᵇ − a·eᵃ. Ví dụ a = 0, b = 1: ∫₀¹ x eˣ dx = e − (e − 1) = 1.
Lời dẫn và mốc giây: vo_scripts_integration_by_parts_picture.py.
"""
from common import *
from fx_glow import glow_dot, spectral, flash
from reel_bg import add_bg, TITLE_FONT

O = np.array([-3.1, -3.3, 0.0])
US, VS = 5.9, 1.6
VDU_C, UDV_C, CUR_C = spectral(0.45), spectral(0.98), WHITE
E = np.e


def P(u, v):
    return O + np.array([u * US, v * VS, 0.0])


def vdu(a, b):
    return np.exp(b) - np.exp(a)


def udv(a, b):
    return (b - 1) * np.exp(b) - (a - 1) * np.exp(a)


# kiểm tra số liệu
for a, b in ((0.3, 1.0), (0.0, 1.0), (0.2, 0.7)):
    xs = np.linspace(a, b, 20001)
    num_udv = np.trapezoid(xs * np.exp(xs), xs)
    num_vdu = np.trapezoid(np.exp(xs), xs)
    assert abs(num_udv - udv(a, b)) < 1e-7 and abs(num_vdu - vdu(a, b)) < 1e-7
    assert abs(udv(a, b) + vdu(a, b) - (b * np.exp(b) - a * np.exp(a))) < 1e-12
assert abs(udv(0, 1) - 1) < 1e-12 and abs(vdu(0, 1) - (E - 1)) < 1e-12
# câu đố: ∫₁ᵉ ln x dx = 1 (u = ln x, v = x: hình chữ nhật e·1 − 1·0, trừ ∫₀¹ eᵘ du = e − 1)


class IntegrationByPartsPicture(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Tích phân từng phần bằng hình", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.3).move_to([0, 6.45, 0])
        self.capt = para("∫u dv = uv − ∫v du trông khô khan.\nThật ra nó là một bức tranh diện tích", size=27, y=5.45, w=8.2)
        self.add(title, self.capt)
        self.beat("hook")

        axes = VGroup(Line(P(-0.03, 0), P(1.12, 0), color=DIM, stroke_width=1.5), Line(P(0, -0.08), P(0, 3.05), color=DIM, stroke_width=1.5),
                      Text("u", font=FONT, font_size=26, color=DIM).move_to(P(1.12, 0) + DOWN * 0.3),
                      Text("v", font=FONT, font_size=26, color=DIM).move_to(P(0, 3.05) + LEFT * 0.3))
        self.play(FadeIn(axes), run_time=0.6)
        a, b = ValueTracker(0.3), ValueTracker(0.3)
        pen_c = always_redraw(lambda: ParametricFunction(lambda x: P(x, np.exp(x)), t_range=[a.get_value(), max(b.get_value(), a.get_value() + 1e-3)],
                                                         color=CUR_C, stroke_width=3.2))
        pen = always_redraw(lambda: glow_dot(P(b.get_value(), np.exp(b.get_value())), color=GOLD, radius=0.05))
        self.add(pen_c, pen)
        self.play(b.animate.set_value(1.0), run_time=3.0, rate_func=smooth)
        self.swap("Một đường cong trong mặt phẳng (u, v),\nđi từ (u₁, v₁) tới (u₂, v₂)", color=WHITE)
        ends = always_redraw(lambda: VGroup(
            Text("(u₁, v₁)", font=FONT, font_size=22, color=DIM).move_to(P(a.get_value(), np.exp(a.get_value())) + RIGHT * 0.75 + DOWN * 0.1),
            Text("(u₂, v₂)", font=FONT, font_size=22, color=GOLD).move_to(P(b.get_value(), np.exp(b.get_value())) + RIGHT * 0.15 + UP * 0.35)))
        self.add(ends)
        self.wait(3.0)

        # ---------- ∫v du ----------
        self.beat("vdu")
        self.swap("Miền dưới đường cong, quét theo u:\ndiện tích ∫v du", color=VDU_C)
        sweep = ValueTracker(0.0)

        def blue():
            a_, b_ = a.get_value(), b.get_value()
            hi = a_ + (b_ - a_) * sweep.get_value()
            if hi - a_ < 1e-3:
                return VGroup()
            xs = np.linspace(a_, hi, 80)
            return Polygon(P(a_, 0), *[P(x, np.exp(x)) for x in xs], P(hi, 0), stroke_width=0, fill_color=VDU_C, fill_opacity=0.45)
        bl = always_redraw(blue)
        self.add(bl)
        self.play(sweep.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.wait(2.5)

        # ---------- ∫u dv ----------
        self.beat("udv")
        self.swap("Miền bên trái đường cong, quét theo v:\ndiện tích ∫u dv", color=UDV_C)
        sweep2 = ValueTracker(0.0)

        def red():
            a_, b_ = a.get_value(), b.get_value()
            hi = a_ + (b_ - a_) * sweep2.get_value()
            if hi - a_ < 1e-3:
                return VGroup()
            xs = np.linspace(a_, hi, 80)
            return Polygon(P(0, np.exp(a_)), *[P(x, np.exp(x)) for x in xs], P(0, np.exp(hi)), stroke_width=0, fill_color=UDV_C, fill_opacity=0.45)
        rd = always_redraw(red)
        self.add(rd)
        self.play(sweep2.animate.set_value(1.0), run_time=4.0, rate_func=linear)
        self.wait(2.5)

        # ---------- hai hình chữ nhật ----------
        self.beat("rects")
        self.swap("Hai miền ghép lại: hình chữ nhật lớn u₂v₂\nbỏ đi góc nhỏ u₁v₁", color=GOLD)
        big = always_redraw(lambda: Rectangle(width=b.get_value() * US, height=np.exp(b.get_value()) * VS, stroke_color=GOLD, stroke_width=3)
                            .move_to(O, aligned_edge=DL))
        small = always_redraw(lambda: Rectangle(width=max(a.get_value() * US, 1e-3), height=np.exp(a.get_value()) * VS, stroke_color=DIM,
                                                stroke_width=3, fill_color="#0e0e10", fill_opacity=0.0).move_to(O, aligned_edge=DL))
        self.play(Create(big), run_time=1.2)
        self.play(Create(small), run_time=1.0)
        self.play(flash(P(b.get_value(), np.exp(b.get_value())), color=GOLD), run_time=0.9)

        def nums():
            a_, b_ = a.get_value(), b.get_value()
            return VGroup(*[Text(s, font=FONT, font_size=25, color=c) for s, c in [
                (f"∫v du = {vdu(a_, b_):.3f}", VDU_C),
                (f"∫u dv = {udv(a_, b_):.3f}", UDV_C),
                (f"tổng = {vdu(a_, b_) + udv(a_, b_):.3f}", WHITE),
                (f"u₂v₂ − u₁v₁ = {b_ * np.exp(b_):.3f} − {a_ * np.exp(a_):.3f} = {b_ * np.exp(b_) - a_ * np.exp(a_):.3f}", GOLD)]]
            ).arrange(DOWN, buff=0.2, aligned_edge=LEFT).move_to([0.2, 2.75, 0])
        nm = always_redraw(nums)
        self.play(FadeIn(nm), run_time=0.6)
        self.wait(4.0)
        self.swap("∫u dv + ∫v du = u₂v₂ − u₁v₁\nchuyển vế là công thức tích phân từng phần", color=GOLD)
        self.wait(4.0)

        # ---------- kéo đầu mút ----------
        self.beat("endpoint")
        self.swap("Kéo hai đầu mút đi đâu, đẳng thức\nvẫn đúng: hai số cuối luôn bằng nhau", color=WHITE)
        self.play(b.animate.set_value(0.75), run_time=3.0)
        self.play(a.animate.set_value(0.1), run_time=3.0)
        self.play(b.animate.set_value(1.05), a.animate.set_value(0.45), run_time=4.0)
        self.wait(1.5)

        # ---------- ví dụ ----------
        self.beat("example")
        self.swap("Ví dụ ∫₀¹ x eˣ dx: đặt u = x, v = eˣ.\nĐúng là đường cong này, từ x = 0 tới 1", color=UDV_C)
        self.play(a.animate.set_value(0.0), b.animate.set_value(1.0), run_time=3.0)
        self.wait(2.0)
        self.swap("Góc nhỏ u₁v₁ = 0 · 1 = 0. Miền xanh dễ tính:\n∫₀¹ eˣ dx = e − 1", color=VDU_C)
        self.play(flash(P(0.5, 0.8), color=VDU_C, r_max=1.0), run_time=0.9)
        self.wait(3.0)
        self.swap("Hình chữ nhật lớn 1 · e = e. Vậy miền đỏ:\n∫₀¹ x eˣ dx = e − (e − 1) = 1", color=UDV_C)
        self.play(flash(P(0.3, 2.0), color=UDV_C, r_max=1.0), run_time=0.9)
        self.wait(4.0)

        # ---------- vì sao: quy tắc tích ----------
        self.beat("why")
        self.swap("Vì sao? Hình chữ nhật uv lớn thêm một chút:\nthêm dải u·dv bên trên và v·du bên phải", color=GOLD)
        db = 0.12
        bb = 1.0
        stripU = Rectangle(width=bb * US, height=(np.exp(bb + db) - np.exp(bb)) * VS, stroke_width=0, fill_color=UDV_C, fill_opacity=0.8).move_to(P(0, np.exp(bb)), aligned_edge=DL)
        stripV = Rectangle(width=db * US, height=np.exp(bb) * VS, stroke_width=0, fill_color=VDU_C, fill_opacity=0.8).move_to(P(bb, 0), aligned_edge=DL)
        corner = Rectangle(width=db * US, height=(np.exp(bb + db) - np.exp(bb)) * VS, stroke_width=0, fill_color=WHITE, fill_opacity=0.6).move_to(P(bb, np.exp(bb)), aligned_edge=DL)
        self.play(FadeIn(stripU), FadeIn(stripV), run_time=1.0)
        self.play(FadeIn(corner), run_time=0.6)
        self.wait(2.5)
        self.swap("d(uv) = u dv + v du (góc trắng nhỏ không đáng kể).\nCộng dồn dọc đường cong là ra công thức", color=GOLD)
        self.wait(4.5)
        self.play(FadeOut(VGroup(stripU, stripV, corner)), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        for m in (pen_c, pen, ends, bl, rd, big, small, nm):
            m.clear_updaters()
        self.play(FadeOut(nm), FadeOut(ends), FadeOut(pen), run_time=0.5)
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(s, font=FONT, font_size=28, color=c) for s, c in [
            ("∫u dv + ∫v du = u₂v₂ − u₁v₁", GOLD),
            ("⇒  ∫u dv = [uv] − ∫v du", WHITE),
            ("miền đỏ + miền xanh = hiệu hai hình chữ nhật", UDV_C),
            ("chọn u, v sao cho miền xanh dễ tính", VDU_C)]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, 2.8, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(10.0)
        self.beat("puzzle")
        self.swap("Đố bạn: vẽ bức tranh này cho ∫₁ᵉ ln x dx\n(u = ln x, v = x). Kết quả bằng bao nhiêu?", color=GOLD)
        self.wait(10.0)
        self.beat("end")
