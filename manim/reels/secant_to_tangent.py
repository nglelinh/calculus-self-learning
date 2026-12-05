"""Reel secant-to-tangent (chương 2, bài 02_01): cát tuyến quay về tiếp tuyến khi h → 0,
song song với đồng hồ tốc độ của một xe chạy theo quãng đường s(t) = 1.5 t² (mét, giây).

    export PATH=~/venvs/manim/bin:$PATH REEL_FONT="Liberation Sans"
    manim -qh --frame_rate 30 --disable_caching secant_to_tangent.py SecantToTangent
Tốc độ trung bình trên [2, 2 + h] là 6 + 1.5h → 6 m/s = s'(2) = 3·2.
Lời dẫn và mốc giây: vo_scripts_secant_to_tangent.py (in "BEAT <tên> <giây>" khi dựng).
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash
from reel_bg import add_bg, TITLE_FONT

T0 = 2.0
GX0, GY0, SX, SY = -3.3, -3.3, 1.7, 0.18      # gốc và tỉ lệ đồ thị s(t): 1 s = 1.7, 1 m = 0.18
RX0, RX1, RY = -3.7, 3.7, 4.15                # đường đi của xe
SPC = np.array([2.6, 2.6, 0])              # tâm đồng hồ tốc độ
SPR = 0.9
VMAX = 12.0
CAR_C = spectral(0.05)
SEC_C = spectral(0.4)
TAN_C = spectral(0.62)
ROSE = spectral(1.0)


SM = {"k": "acc"}          # acc: tăng tốc 1.5t²; brake: phanh 12t − 1.5t²; corner: 6 + 6|t − 2|


def s(t):
    k = SM["k"]
    if k == "acc":
        return 1.5 * t * t
    if k == "brake":
        return 12 * t - 1.5 * t * t
    return 6 + 6 * abs(t - 2)


def ds(t):
    k = SM["k"]
    if k == "acc":
        return 3 * t
    if k == "brake":
        return 12 - 3 * t
    return 6.0 * np.sign(t - 2)


def avg(h):
    return (s(T0 + h) - s(T0)) / h


# kiểm tra số liệu
for h in (2, 1, 0.5, 0.1, 0.01, -1, -0.1):
    assert abs(avg(h) - (6 + 1.5 * h)) < 1e-9
assert abs(s(4) / 4 - 3 * 2) < 1e-12          # câu đố: trung bình trên [0, 4] bằng tốc độ lúc t = 2
SM["k"] = "brake"
assert abs(s(4) - 24) < 1e-12 and abs(ds(4)) < 1e-12 and abs((s(2.001) - s(1.999)) / 0.002 - ds(2)) < 1e-9
SM["k"] = "corner"
assert abs(avg(0.1) - 6) < 1e-9 and abs(avg(-0.1) + 6) < 1e-9 and abs(s(0) - 18) < 1e-12
_q = lambda h_: (1.5 * (2 + h_) ** 2 - 1.5 * 4) / h_
assert [round(_q(h_), 4) for h_ in (1, 0.1, 0.01, 0.001, -0.1)] == [7.5, 6.15, 6.015, 6.0015, 5.85]
assert all(abs((1.5 * (2 + h_) ** 2 - 1.5 * (2 - h_) ** 2) / (2 * h_) - 6) < 1e-12 for h_ in (1, 0.5, 0.1))   # hiệu đối xứng
SM["k"] = "acc"


def G(t, y):
    return np.array([GX0 + t * SX, GY0 + y * SY, 0.0])


def road_pt(dist):
    return np.array([RX0 + (RX1 - RX0) * dist / 24.0, RY, 0.0])


def needle_angle(v):
    return np.radians(210 - 240 * min(max(v, 0), VMAX) / VMAX)


class SecantToTangent(Scene):
    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, new_text, color=WHITE, rt=0.5):
        new = para(new_text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def construct(self):
        add_bg(self)
        title = Text("Từ cát tuyến tới tiếp tuyến", font=TITLE_FONT, font_size=42, color=GOLD)
        fitw(title, 8.2).move_to([0, 6.45, 0])
        self.capt = para("Một xe tăng tốc, đồng hồ chỉ tốc độ từng lúc…", size=27, y=5.45, w=8.2)

        tt = ValueTracker(0.0)                 # thời gian của xe
        h = ValueTracker(2.0)
        sec_on = ValueTracker(0.0)
        tan_on = ValueTracker(0.0)
        speed_src = {"mode": "car"}            # "car": đồng hồ theo xe, "secant": theo độ dốc cát tuyến

        # đường, xe
        road = Line(road_pt(0), road_pt(24), color=DIM, stroke_width=2).set_opacity(0.6)
        rticks = VGroup()
        for d in range(0, 25, 6):
            rticks.add(Line(road_pt(d) + DOWN * 0.08, road_pt(d) + UP * 0.08, color=DIM, stroke_width=1.5))
            rticks.add(Text(f"{d} m", font=FONT, font_size=20, color=DIM).move_to(road_pt(d) + DOWN * 0.3))
        car = glow_dot(road_pt(0), color=CAR_C, radius=0.07, halo=0.26).add_updater(lambda m: m.move_to(road_pt(s(tt.get_value()))))
        car_trail = comet_trail(lambda x: road_pt(s(x)), tt, color=CAR_C, length=0.6, n=16, width=(6, 0.4), t_min=0.0)

        # đồng hồ tốc độ
        dial = Arc(radius=SPR, start_angle=np.radians(-30), angle=np.radians(240), arc_center=SPC, color=DIM, stroke_width=3)
        dticks = VGroup()
        for v in range(0, 13, 3):
            a = needle_angle(v)
            u = np.array([np.cos(a), np.sin(a), 0])
            dticks.add(Line(SPC + u * SPR * 0.86, SPC + u * SPR, color=WHITE, stroke_width=2))
            dticks.add(Text(str(v), font=FONT, font_size=20, color=DIM).move_to(SPC + u * SPR * 1.22))
        unit = Text("m/s", font=FONT, font_size=20, color=DIM).move_to(SPC + DOWN * 0.78)

        def cur_speed():
            if speed_src["mode"] == "secant":
                return avg(h.get_value())
            return ds(tt.get_value())

        def needle_m():
            a = needle_angle(cur_speed())
            u = np.array([np.cos(a), np.sin(a), 0])
            return VGroup(Line(SPC, SPC + u * SPR * 0.8, color=ROSE, stroke_width=4), Dot(SPC, radius=0.05, color=ROSE))
        needle = always_redraw(needle_m)
        spd_num = always_redraw(lambda: Text(f"{cur_speed():.2f}", font=FONT, font_size=26, color=ROSE).move_to(SPC + DOWN * 0.42))

        # đồ thị s(t)
        ax = VGroup(Line(G(0, 0), G(4.15, 0), color=DIM, stroke_width=1.6), Line(G(0, 0), G(0, 25), color=DIM, stroke_width=1.6))
        for k in range(1, 5):
            ax.add(Text(f"{k}", font=FONT, font_size=20, color=DIM).move_to(G(k, 0) + DOWN * 0.25))
        for m in (6, 12, 18, 24):
            ax.add(Text(f"{m}", font=FONT, font_size=20, color=DIM).move_to(G(0, m) + LEFT * 0.3))
            ax.add(DashedLine(G(0, m), G(4.1, m), dash_length=0.06, stroke_width=0.8, color=DIM).set_opacity(0.3))
        ax.add(Text("t (s)", font=FONT, font_size=22, color=DIM).move_to(G(4.1, 0) + UP * 0.25 + RIGHT * 0.1))
        ax.add(Text("s (m)", font=FONT, font_size=22, color=DIM).move_to(G(0, 25) + UP * 0.25 + RIGHT * 0.35))
        graph_lit = always_redraw(lambda: (VMobject().set_points_smoothly([G(x, s(x)) for x in np.linspace(0, max(tt.get_value(), 1e-3), 80)])
                                           .set_stroke(CAR_C, 3.2)))
        gpen = glow_dot(G(0, 0), color=CAR_C, radius=0.045, halo=0.2).add_updater(lambda m: m.move_to(G(tt.get_value(), s(tt.get_value()))))

        def readout():
            lines = [Text(f"t = {tt.get_value():.2f} s", font=FONT, font_size=26, color=CAR_C)]
            if sec_on.get_value() > 0.5:
                hv = h.get_value()
                lines.append(Text(f"h = {hv:+.3f} s", font=FONT, font_size=26, color=SEC_C))
                lines.append(Text(f"trung bình = {avg(hv):.3f} m/s", font=FONT, font_size=26, color=SEC_C))
            if tan_on.get_value() > 0.5:
                lines.append(Text(f"độ dốc tiếp tuyến = {ds(tt.get_value()):.2f}", font=FONT, font_size=26, color=TAN_C))
            g = VGroup(*lines).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            return g.move_to([-3.6 + g.width / 2, 2.6, 0])
        ro = always_redraw(readout)

        # cát tuyến qua (2, s(2)) và (2 + h, s(2 + h)), kéo dài hai phía
        def secant_m():
            if sec_on.get_value() < 0.01:
                return VGroup()
            hv = h.get_value()
            p, q = G(T0, s(T0)), G(T0 + hv, s(T0 + hv))
            d = (q - p) / np.linalg.norm(q - p) * np.sign(hv)
            ln = Line(p - d * 2.0, p + d * (np.linalg.norm(q - p) + 0.6), color=SEC_C, stroke_width=3).set_opacity(sec_on.get_value())
            seg_r = Line(road_pt(s(T0)), road_pt(s(T0 + hv)), color=SEC_C, stroke_width=7).set_opacity(0.8 * sec_on.get_value())
            g1 = glow_dot(p, color=SEC_C, radius=0.04, halo=0.17)
            g2 = glow_dot(q, color=SEC_C, radius=0.04, halo=0.17)
            dash = VGroup(DashedLine(G(T0, s(T0)), G(T0 + hv, s(T0)), dash_length=0.06, stroke_width=1.4, color=SEC_C),
                          DashedLine(G(T0 + hv, s(T0)), q, dash_length=0.06, stroke_width=1.4, color=SEC_C)).set_opacity(0.7 * sec_on.get_value())
            return VGroup(ln, seg_r, dash, g1, g2)
        sec = always_redraw(secant_m)

        def tangent_m():
            o = tan_on.get_value()
            if o < 0.01:
                return VGroup()
            t_ = tt.get_value()
            p = G(t_, s(t_))
            d = np.array([SX, ds(t_) * SY, 0])
            d = d / np.linalg.norm(d)
            return Line(p - d * 1.6, p + d * 1.6, color=TAN_C, stroke_width=3.4).set_opacity(o)
        tan = always_redraw(tangent_m)

        # bảng h → trung bình
        hdr = VGroup(Text("h (s)", font=FONT, font_size=24, color=SEC_C), Text("tốc độ trung bình (m/s)", font=FONT, font_size=24, color=SEC_C))
        cx = [-2.3, 1.2]
        for t_, x in zip(hdr, cx):
            t_.move_to([x, -4.2, 0])
        rows = VGroup()

        def add_row(hv):
            r = VGroup(Text(f"{hv:g}", font=FONT, font_size=24), Text(f"{avg(hv):.3f}", font=FONT, font_size=24))
            k = len(rows)
            y = -4.65 - 0.38 * k
            for t_, x in zip(r, cx):
                t_.move_to([x, y, 0])
            rows.add(r)
            return r

        # ---------- mở đầu: xe chạy, đồng hồ quay ----------
        self.add(road, rticks, dial, dticks, unit, ax)
        self.play(FadeIn(title), FadeIn(self.capt), FadeIn(VGroup(road, rticks, dial, dticks, unit, ax)), run_time=1.2)
        self.add(car_trail, graph_lit, car, gpen, needle, spd_num, ro)
        self.beat("hook")
        self.play(tt.animate.set_value(4.0), run_time=10.0, rate_func=linear)
        self.swap("Đồng hồ chỉ 6 m/s lúc t = 2.\nNhưng “tốc độ tại một lúc” là gì?")
        self.play(tt.animate.set_value(T0), run_time=2.5)
        self.wait(2.0)

        # ---------- tốc độ trung bình = độ dốc cát tuyến ----------
        self.beat("average")
        self.swap("Ta chỉ đo được quãng đường trong một khoảng:\nđi từ t = 2 tới t = 2 + h", color=SEC_C)
        graph_full = VMobject().set_points_smoothly([G(x, s(x)) for x in np.linspace(0, 4, 120)]).set_stroke(CAR_C, 3.2)
        self.add(graph_full)
        self.remove(graph_lit)
        self.add(sec)
        self.play(sec_on.animate.set_value(1.0), run_time=1.5)
        speed_src["mode"] = "secant"
        self.play(flash(G(T0 + 2, s(T0 + 2)), color=SEC_C), run_time=0.8)
        self.wait(4.0)
        self.swap("Trung bình = (24 − 6) / 2 = 9 m/s:\nchính là độ dốc của cát tuyến", color=SEC_C)
        self.play(FadeIn(hdr), FadeIn(add_row(2)), run_time=0.8)
        self.wait(4.5)

        # ---------- h → 0 ----------
        self.beat("shrink")
        self.swap("Thu nhỏ h: cát tuyến quay dần…", color=SEC_C)
        for hv, rt in ((1, 4.0), (0.5, 4.0), (0.1, 4.5), (0.01, 4.5)):
            self.play(h.animate.set_value(hv), run_time=rt, rate_func=smooth)
            self.play(FadeIn(add_row(hv)), run_time=0.5)
            self.wait(1.5)
        self.add(tan)
        self.swap("…về tiếp tuyến. Trung bình tiến tới 6 m/s", color=TAN_C)
        self.play(tan_on.animate.set_value(1.0), run_time=1.5)
        self.play(flash(G(T0, s(T0)), color=TAN_C, r_max=1.0), run_time=0.9)
        self.wait(2.5)

        # ---------- h âm ----------
        self.beat("left")
        self.swap("Lấy h âm (nhìn về quá khứ): cũng tiến tới 6", color=SEC_C)
        self.play(FadeOut(rows), run_time=0.5)
        rows.submobjects = []
        for hv, rt in ((-1, 3.5), (-0.5, 3.0), (-0.1, 3.0), (-0.01, 3.0)):
            self.play(h.animate.set_value(hv), run_time=rt, rate_func=smooth)
            self.play(FadeIn(add_row(hv)), run_time=0.5)
            self.wait(1.2)
        self.wait(1.5)

        # ---------- tiếp tuyến chạy cùng xe ----------
        self.beat("sync")
        self.swap("Độ dốc tiếp tuyến luôn khớp đồng hồ tốc độ", color=TAN_C)
        speed_src["mode"] = "car"
        self.play(sec_on.animate.set_value(0.0), FadeOut(VGroup(hdr, rows)), run_time=0.8)
        self.remove(sec)
        self.play(tt.animate.set_value(0.2), run_time=2.0)
        self.play(tt.animate.set_value(4.0), run_time=16.0, rate_func=linear)
        self.swap("Xe nhanh dần: tiếp tuyến dốc dần, kim quay lên", color=TAN_C)
        self.play(tt.animate.set_value(1.0), run_time=8.0, rate_func=smooth)
        self.wait(2.0)

        # ---------- tính bằng đại số ----------
        self.beat("algebra")
        self.swap("Tính đúng bằng đại số, không cần thử từng h:\n(s(2 + h) − s(2)) / h", color=SEC_C)
        al = VGroup(*[Text(x, font=FONT, font_size=28, color=c) for x, c in [
            ("(1.5(2 + h)² − 6) / h", WHITE),
            ("= (6h + 1.5h²) / h  =  6 + 1.5h", SEC_C),
            ("h → 0:  6 m/s.   Tổng quát: s′(t) = 3t", GOLD)]]).arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        fitw(al, 8.0).move_to([0, -5.0, 0])
        for l in al:
            self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.7)
            self.wait(1.5)
        self.swap("Rút gọn h trước rồi mới cho h → 0:\nđáp số đúng tuyệt đối, 6 + 1.5h → 6", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(al), run_time=0.6)

        # ---------- xe phanh ----------
        self.beat("brake")
        self.swap("Xe phanh: s(t) = 12t − 1.5t². Lúc đầu 12 m/s,\nchậm dần, dừng hẳn lúc t = 4", color=ROSE)
        self.play(tt.animate.set_value(0.0), run_time=1.0)
        SM["k"] = "brake"
        graph_b = VMobject().set_points_smoothly([G(x, s(x)) for x in np.linspace(0, 4, 120)]).set_stroke(ROSE, 3.2)
        self.play(FadeOut(graph_full), FadeIn(graph_b), run_time=1.0)
        self.play(tt.animate.set_value(4.0), run_time=10.0, rate_func=linear)
        self.swap("Tiếp tuyến thoải dần, kim tụt dần: v(t) = 12 − 3t.\nLúc t = 4 tiếp tuyến nằm ngang, v = 0", color=ROSE)
        self.wait(4.5)

        # ---------- góc nhọn: không có đạo hàm ----------
        self.beat("corner")
        self.swap("Xe lùi về mốc 6 m rồi lập tức chạy tiến:\ns(t) = 6 + 6|t − 2|, đồ thị có góc nhọn", color=SEC_C)
        self.play(tan_on.animate.set_value(0.0), FadeOut(graph_b), run_time=0.8)
        SM["k"] = "corner"
        tt.set_value(0.0)
        graph_c = VMobject().set_points_as_corners([G(0, 18), G(2, 6), G(4, 18)]).set_stroke(SEC_C, 3.2)
        self.play(FadeIn(graph_c), run_time=0.6)
        self.play(tt.animate.set_value(2.0), run_time=3.0, rate_func=linear)
        h.set_value(1.0)
        speed_src["mode"] = "secant"
        self.add(sec)
        self.play(sec_on.animate.set_value(1.0), run_time=0.8)
        self.play(h.animate.set_value(0.05), run_time=2.5)
        self.swap("Phía phải: trung bình luôn là +6", color=SEC_C)
        self.wait(1.5)
        self.play(sec_on.animate.set_value(0.0), run_time=0.4)
        h.set_value(-1.0)
        self.play(sec_on.animate.set_value(1.0), run_time=0.4)
        self.play(h.animate.set_value(-0.05), run_time=2.5)
        self.swap("Phía trái: luôn là −6. Hai phía không gặp nhau:\nkhông có tiếp tuyến, không có đạo hàm tại t = 2", color=ROSE)
        self.wait(4.5)
        self.play(sec_on.animate.set_value(0.0), run_time=0.6)
        self.remove(sec)
        speed_src["mode"] = "car"
        SM["k"] = "acc"
        self.play(FadeOut(graph_c), FadeIn(graph_full), tt.animate.set_value(2.0), tan_on.animate.set_value(1.0), run_time=1.2)

        # ---------- bảng số: trung bình tiến về 6 ----------
        self.beat("table")
        self.swap("Làm bằng số với s = 1.5t² tại t = 2:\ntrung bình (s(2 + h) − s(2)) / h = 6 + 1.5h", color=TAN_C)
        rows_ = [("h", "trung bình")] + [(f"{h_:g}".replace("-", "−"), f"{_q(h_):.4f}".rstrip("0").rstrip(".")) for h_ in (1, 0.1, 0.01, 0.001, -0.1)]
        cells = VGroup(*[Text(x_, font=FONT, font_size=27, color=(DIM if i_ == 0 else (ROSE if r_[0].startswith("−") else WHITE)))
                         for i_, r_ in enumerate(rows_) for x_ in r_])
        cells.arrange_in_grid(rows=len(rows_), cols=2, buff=(1.6, 0.22))
        fitw(cells, 6.0).move_to([0, -5.4, 0])
        self.play(FadeIn(cells[:2]), run_time=0.4)
        for k_ in range(1, len(rows_)):
            self.play(FadeIn(cells[2 * k_: 2 * k_ + 2], shift=UP * 0.1), run_time=0.5)
            self.wait(0.6)
        self.swap("Mẹo: lấy đối xứng (s(2 + h) − s(2 − h)) / (2h)\nthì ra đúng 6 với mọi h (vì s là bậc hai)", color=GOLD)
        self.wait(4.0)
        self.play(FadeOut(cells), run_time=0.5)

        # ---------- tóm tắt + câu đố ----------
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        lines = VGroup(*[Text(x, font=FONT, font_size=30, color=c) for x, c in [
            ("trung bình trên [t, t + h] = (s(t + h) − s(t)) / h", SEC_C),
            ("vận tốc tức thời v(t) = giới hạn khi h → 0", TAN_C),
            ("s = 1.5t²  ⇒  trung bình = 6 + 1.5h → 6", WHITE),
            ("đạo hàm = độ dốc tiếp tuyến = số chỉ đồng hồ", GOLD),
            ("góc nhọn: trái ≠ phải, không có đạo hàm", ROSE)]]).arrange(DOWN, buff=0.32, aligned_edge=LEFT)
        fitw(lines, 8.0).move_to([0, -5.0, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in lines], lag_ratio=0.5), run_time=3.5)
        self.wait(7.0)
        self.beat("puzzle")
        self.swap("Đố bạn: tốc độ trung bình trên cả [0, 4]\nbằng số chỉ đồng hồ vào lúc nào?", color=GOLD)
        self.wait(7.0)
        self.beat("end")
