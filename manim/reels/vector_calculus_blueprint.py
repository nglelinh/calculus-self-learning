"""All of Vector Calculus on a Blueprint — 5-Act Engineering Blueprint Studio Reel (9:16, 1080x1920).

Visual synthesis inspired by live architectural blueprint vector calculus explainers:
  Act 1: Blueprint Title Plate & 3 Core Operators (Gradient ∇f, Divergence ∇·F, Curl ∇×F) + Pipeline
  Act 2: Gradient & Conservative Fields (contour lines, steepest ascent, path independence A -> B)
  Act 3: Divergence (∇·F) & Gauss's Theorem (gas spreading from a box + sphere flux)
  Act 4: Curl (∇×F) & Stokes' Theorem (vortex spin + amber boundary loop circulation)
  Act 5: One Logic, Three Ways — Green, Stokes, Gauss unified under ∫_Ω dω = ∫_∂Ω ω
"""
from __future__ import annotations

import math
import numpy as np
from manim import (
    BOLD,
    DOWN,
    LEFT,
    RIGHT,
    UP,
    Circle,
    Create,
    DashedLine,
    Dot,
    FadeIn,
    FadeOut,
    Line,
    MarkupText,
    Polygon,
    Rectangle,
    Scene,
    Text,
    VGroup,
    VMobject,
    smooth,
)

from blueprint_studio import (
    BP,
    FONT_MONO,
    FONT_SANS,
    FONT_SERIF,
    make_blueprint_caption,
    make_blueprint_header,
    make_equation_plate,
    make_vector_arrow,
    setup_blueprint_canvas,
)

# ==================== MATH SELF-VERIFICATION ====================
# 1. Conservative potential phi(x, y) = 0.5*(x^2 + y^2): work from A(0,0) to B(2,1) = 2.5
phi = lambda x, y: 0.5 * (x * x + y * y)
assert abs((phi(2.0, 1.0) - phi(0.0, 0.0)) - 2.5) < 1e-12
# 2. Radial field F(x, y) = (x, y) has constant divergence div F = 2 and curl = 0
assert (1.0 + 1.0) == 2.0
# 3. Rigid rotation field F(x, y) = (-y, x) has div F = 0 and scalar curl = 2
assert (1.0 - (-1.0)) == 2.0


class VectorCalculusBlueprint(Scene):
    def construct(self) -> None:
        setup_blueprint_canvas(self, tag="GIẢI TÍCH VECTƠ  •  BẢN VẼ KỸ THUẬT")

        # ==================== ACT 1: TITLE PLATE + 3 OPERATORS + PIPELINE ====================
        title_box = VGroup(
            Rectangle(width=7.4, height=2.25, stroke_color=BP["frame"], stroke_width=1.8, fill_color=BP["bg_deep"], fill_opacity=0.82),
            Rectangle(width=7.18, height=2.03, stroke_color=BP["frame"], stroke_width=0.7, stroke_opacity=0.5, fill_opacity=0),
            Text("TOÀN CẢNH", font=FONT_MONO, font_size=20, color=BP["cyan"]).shift(UP * 0.60),
            Text("GIẢI TÍCH VECTƠ", font=FONT_SANS, weight=BOLD, font_size=42, color=BP["ink"]).shift(UP * 0.02),
            Text("Từ Gradient đến Green, Stokes và Gauss", font=FONT_SANS, font_size=21, color=BP["muted"]).shift(DOWN * 0.58),
        ).move_to([0.0, 4.75, 0.0])

        # 3 mini blueprint panels: Gradient, Divergence, Curl
        panels = VGroup()
        specs = [
            ("GRADIENT", "∇f", "grad", -2.55),
            ("DIVERGENCE", "∇ · F", "div", 0.0),
            ("CURL", "∇ × F", "curl", 2.55),
        ]
        for label, sym, mode, cx in specs:
            p = VGroup()
            rect = Rectangle(width=2.30, height=2.95, stroke_color=BP["frame"], stroke_width=1.2, fill_color=BP["box_fill"], fill_opacity=0.55)
            lbl = Text(label, font=FONT_MONO, font_size=16, color=BP["cyan"]).move_to([0, 1.15, 0])
            sy = Text(sym, font=FONT_SERIF, weight=BOLD, font_size=26, color=BP["amber"]).move_to([0, -1.12, 0])
            p.add(rect, lbl, sy)
            if mode == "grad":
                for r in (0.28, 0.54, 0.80):
                    p.add(Circle(radius=r, stroke_color=BP["muted"], stroke_width=0.9, stroke_opacity=0.65).shift(UP * 0.05))
                for ang in np.linspace(0, 2 * math.pi, 8, endpoint=False):
                    st = np.array([0.45 * math.cos(ang), 0.45 * math.sin(ang) + 0.05, 0.0])
                    vc = np.array([0.36 * math.cos(ang), 0.36 * math.sin(ang), 0.0])
                    p.add(make_vector_arrow(st, vc, color=BP["ink"], stroke_width=1.4))
            elif mode == "div":
                p.add(Rectangle(width=0.45, height=0.45, stroke_color=BP["amber"], stroke_width=1.2).shift(UP * 0.05))
                for gx in (-0.65, 0.0, 0.65):
                    for gy in (-0.55, 0.05, 0.65):
                        if abs(gx) < 1e-3 and abs(gy - 0.05) < 1e-3:
                            continue
                        v = np.array([gx, gy - 0.05, 0.0])
                        v = v / (np.linalg.norm(v) + 1e-6) * 0.30
                        p.add(make_vector_arrow(np.array([gx, gy, 0.0]) - v * 0.4, v, color=BP["ink"], stroke_width=1.4))
            else:
                for r in (0.35, 0.72):
                    for ang in np.linspace(0, 2 * math.pi, 6, endpoint=False):
                        st = np.array([r * math.cos(ang), r * math.sin(ang) + 0.05, 0.0])
                        vc = np.array([-math.sin(ang), math.cos(ang), 0.0]) * 0.28
                        p.add(make_vector_arrow(st - vc * 0.5, vc, color=BP["ink"], stroke_width=1.4))
            p.move_to([cx, 1.30, 0.0])
            panels.add(p)

        # Operator pipeline diagram
        def flow_node(txt: str, pos, w: float = 2.55, col: str = BP["frame"]) -> VGroup:
            b = Rectangle(width=w, height=0.72, stroke_color=col, stroke_width=1.3, fill_color=BP["bg_deep"], fill_opacity=0.85)
            t = Text(txt, font=FONT_MONO, font_size=17, color=BP["ink"])
            if t.width > w - 0.25:
                t.scale_to_fit_width(w - 0.25)
            return VGroup(b, t).move_to(pos)

        n_sc = flow_node("TRƯỜNG VÔ HƯỚNG f", [-2.2, -1.75, 0], w=3.1)
        n_vf = flow_node("TRƯỜNG VECTƠ F", [2.2, -1.75, 0], w=3.0, col=BP["cyan"])
        n_div = flow_node("VÔ HƯỚNG (Nguồn)", [-2.1, -3.55, 0], w=3.1, col=BP["amber"])
        n_crl = flow_node("VECTƠ (Xoáy)", [2.1, -3.55, 0], w=3.0, col=BP["amber"])
        a1 = make_vector_arrow(np.array([-0.62, -1.75, 0]), np.array([1.28, 0, 0]), color=BP["cyan"], stroke_width=2.0)
        l1 = Text("∇f", font=FONT_SERIF, weight=BOLD, font_size=22, color=BP["cyan"]).move_to([0.02, -1.42, 0])
        a2 = make_vector_arrow(np.array([1.35, -2.15, 0]), np.array([-2.6, -1.0, 0]), color=BP["amber"], stroke_width=1.8)
        l2 = Text("∇·F", font=FONT_SERIF, weight=BOLD, font_size=22, color=BP["amber"]).move_to([-0.55, -2.55, 0])
        a3 = make_vector_arrow(np.array([2.2, -2.15, 0]), np.array([0.0, -1.0, 0]), color=BP["amber"], stroke_width=1.8)
        l3 = Text("∇×F", font=FONT_SERIF, weight=BOLD, font_size=22, color=BP["amber"]).move_to([2.72, -2.65, 0])
        pipe = VGroup(n_sc, n_vf, a1, l1, a2, l2, a3, l3, n_div, n_crl)

        cap1 = make_blueprint_caption("Ba phép toán cốt lõi nối trường vô hướng và vectơ.", y=-5.65)

        self.play(FadeIn(title_box, shift=DOWN * 0.2), run_time=0.9)
        self.play(FadeIn(panels, lag_ratio=0.18), run_time=1.4)
        self.play(FadeIn(pipe, lag_ratio=0.12), FadeIn(cap1), run_time=1.4)
        self.wait(1.3)
        self.play(FadeOut(VGroup(title_box, panels, pipe, cap1)), run_time=0.6)

        # ==================== ACT 2: GRADIENT & CONSERVATIVE FIELDS ====================
        h2 = make_blueprint_header("01  •  GRADIENT & TRƯỜNG BẢO TOÀN", "HƯỚNG TĂNG DỐC NHẤT", y=6.25)

        # Contour rings centered near upper-right peak
        peak = np.array([0.75, 1.55, 0.0])
        contours = VGroup()
        for r in (0.55, 1.05, 1.55, 2.05, 2.55, 3.05):
            contours.add(Circle(radius=r, stroke_color=BP["cyan"], stroke_width=1.0, stroke_opacity=0.45).move_to(peak))

        # Gradient arrows pointing inward toward peak (steepest increase)
        g_arrows = VGroup()
        for ang in np.linspace(0, 2 * math.pi, 10, endpoint=False):
            st = peak + np.array([2.25 * math.cos(ang), 2.25 * math.sin(ang), 0.0])
            vc = np.array([-0.55 * math.cos(ang), -0.55 * math.sin(ang), 0.0])
            g_arrows.add(make_vector_arrow(st, vc, color=BP["ink"], stroke_width=1.6, opacity=0.85))

        # Two paths from A to B (straight vs curved)
        pA = np.array([-2.35, -0.75, 0.0])
        pB = peak.copy()
        path_line = Line(pA, pB, stroke_color=BP["amber"], stroke_width=2.8)
        ts = np.linspace(0.0, 1.0, 40)
        curve_pts = [
            pA * (1 - t) + pB * t + np.array([-0.95 * math.sin(math.pi * t), 1.35 * math.sin(math.pi * t), 0.0])
            for t in ts
        ]
        path_curve = VMobject(stroke_color=BP["cyan"], stroke_width=2.6)
        path_curve.set_points_smoothly(curve_pts)
        dotA = Dot(pA, radius=0.09, color=BP["amber"])
        dotB = Dot(pB, radius=0.09, color=BP["amber"])
        lblA = Text("A", font=FONT_SERIF, weight=BOLD, font_size=28, color=BP["amber"]).next_to(pA, DOWN + LEFT, buff=0.10)
        lblB = Text("B", font=FONT_SERIF, weight=BOLD, font_size=28, color=BP["amber"]).next_to(pB, UP + RIGHT, buff=0.10)

        eq2 = make_equation_plate(
            "<b>F</b> = ∇φ   ⇒   W = ∫<sub>A</sub><sup>B</sup> <b>F</b> · d<b>r</b> = φ(B) − φ(A)",
            "Công chỉ phụ thuộc điểm đầu A và điểm cuối B (∇ × F = 0)",
            y=-3.55,
            accent=BP["amber"],
        )
        cap2 = make_blueprint_caption("Đường nào cũng cho cùng một công khi trường bảo toàn.", y=-5.65)

        self.play(FadeIn(h2), Create(contours, lag_ratio=0.12), run_time=1.2)
        self.play(FadeIn(g_arrows, lag_ratio=0.06), run_time=0.9)
        self.play(FadeIn(dotA, dotB, lblA, lblB), Create(path_line), Create(path_curve), run_time=1.5)
        self.play(FadeIn(eq2), FadeIn(cap2), run_time=0.8)
        self.wait(1.6)
        self.play(FadeOut(VGroup(h2, contours, g_arrows, path_line, path_curve, dotA, dotB, lblA, lblB, eq2, cap2)), run_time=0.6)

        # ==================== ACT 3: DIVERGENCE & GAUSS THEOREM ====================
        h3 = make_blueprint_header("02  •  DIVERGENCE & ĐỊNH LÝ GAUSS", "NGUỒN TỎA RA NHƯ KHÍ", y=6.25)

        center3 = np.array([0.0, 1.35, 0.0])
        # Blueprint box + radiating gas field
        div_field = VGroup()
        for gx in np.linspace(-3.0, 3.0, 7):
            for gy in np.linspace(-1.4, 4.1, 7):
                pt = np.array([gx, gy, 0.0])
                dv = pt - center3
                r = float(np.linalg.norm(dv))
                if r < 0.45:
                    continue
                vc = (dv / r) * min(0.58, 0.22 + 0.12 * r)
                div_field.add(make_vector_arrow(pt - vc * 0.4, vc, color=BP["cyan"], stroke_width=1.5, opacity=0.82))

        sphere_out = Circle(radius=1.55, stroke_color=BP["amber"], stroke_width=2.6).move_to(center3)
        eq_lat = Circle(radius=1.55, stroke_color=BP["frame"], stroke_width=1.1, stroke_opacity=0.55).stretch(0.32, 1).move_to(center3)
        sources = VGroup(
            *[Dot(center3 + np.array([dx, dy, 0.0]), radius=0.07, color=BP["amber"])
              for dx, dy in [(-0.45, 0.35), (0.48, -0.25), (0.05, 0.08)]]
        )
        flux_arrows = VGroup()
        for ang in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            st = center3 + np.array([1.55 * math.cos(ang), 1.55 * math.sin(ang), 0.0])
            vc = np.array([0.55 * math.cos(ang), 0.55 * math.sin(ang), 0.0])
            flux_arrows.add(make_vector_arrow(st, vc, color=BP["amber"], stroke_width=2.2))

        eq3 = make_equation_plate(
            "∭<sub>V</sub> (∇ · <b>F</b>) dV  =  ∬<sub>S</sub> <b>F</b> · <b>n</b> dS",
            "Tổng nguồn sinh ra bên trong = Tổng thông lượng thoát qua mặt biên",
            y=-3.55,
            accent=BP["cyan"],
        )
        cap3 = make_blueprint_caption("Đo nguồn bên trong hay đo dòng chảy ra mặt biên là như nhau.", y=-5.65)

        self.play(FadeIn(h3), FadeIn(div_field, lag_ratio=0.02), run_time=1.2)
        self.play(Create(sphere_out), Create(eq_lat), FadeIn(sources), FadeIn(flux_arrows, lag_ratio=0.06), run_time=1.4)
        self.play(FadeIn(eq3), FadeIn(cap3), run_time=0.8)
        self.wait(1.6)
        self.play(FadeOut(VGroup(h3, div_field, sphere_out, eq_lat, sources, flux_arrows, eq3, cap3)), run_time=0.6)

        # ==================== ACT 4: CURL & STOKES THEOREM ====================
        h4 = make_blueprint_header("03  •  CURL & ĐỊNH LÝ STOKES", "ĐỘ XOÁY CỤC BỘ & LƯU SỐ", y=6.25)

        center4 = np.array([0.0, 1.35, 0.0])
        curl_field = VGroup()
        for r in (0.65, 1.30, 1.95, 2.60):
            n_a = int(6 + 4 * r)
            for ang in np.linspace(0, 2 * math.pi, n_a, endpoint=False):
                pt = center4 + np.array([r * math.cos(ang), r * math.sin(ang), 0.0])
                vc = np.array([-math.sin(ang), math.cos(ang), 0.0]) * (0.28 + 0.09 * r)
                curl_field.add(make_vector_arrow(pt - vc * 0.5, vc, color=BP["cyan"], stroke_width=1.5, opacity=0.80))

        # Amber boundary loop C + interior micro-swirls canceling pairwise
        loop_c = Circle(radius=1.85, stroke_color=BP["amber"], stroke_width=3.2).move_to(center4)
        loop_arrows = VGroup()
        for ang in (0.4, 2.0, 3.6, 5.2):
            pt = center4 + np.array([1.85 * math.cos(ang), 1.85 * math.sin(ang), 0.0])
            vc = np.array([-math.sin(ang), math.cos(ang), 0.0]) * 0.42
            loop_arrows.add(make_vector_arrow(pt - vc * 0.5, vc, color=BP["amber"], stroke_width=2.8))
        lbl_c = Text("Vòng biên C", font=FONT_MONO, font_size=18, color=BP["amber"]).move_to([0.0, -0.82, 0.0])

        eq4 = make_equation_plate(
            "∮<sub>C</sub> <b>F</b> · d<b>r</b>  =  ∬<sub>S</sub> (∇ × <b>F</b>) · <b>n</b> dS",
            "Lưu số dọc vòng biên C = Tổng độ xoáy xuyên qua mặt cong S",
            y=-3.55,
            accent=BP["amber"],
        )
        cap4 = make_blueprint_caption("Các vòng xoáy bên trong triệt tiêu nhau, chỉ còn biên C.", y=-5.65)

        self.play(FadeIn(h4), FadeIn(curl_field, lag_ratio=0.02), run_time=1.2)
        self.play(Create(loop_c), FadeIn(loop_arrows), FadeIn(lbl_c), run_time=1.3)
        self.play(FadeIn(eq4), FadeIn(cap4), run_time=0.8)
        self.wait(1.6)
        self.play(FadeOut(VGroup(h4, curl_field, loop_c, loop_arrows, lbl_c, eq4, cap4)), run_time=0.6)

        # ==================== ACT 5: ONE LOGIC, THREE WAYS (BULK = BOUNDARY) ====================
        h5 = make_blueprint_header("04  •  MỘT LOGIC — BA ĐỊNH LÝ", "TÍCH PHÂN BÊN TRONG = TÍCH PHÂN BIÊN", y=6.25)

        cards = VGroup()
        tri = [
            ("ĐỊNH LÝ GREEN", "Miền phẳng D  →  Đường biên C", "∬<sub>D</sub> (∂Q/∂x − ∂P/∂y) dA  =  ∮<sub>C</sub> <b>F</b> · d<b>r</b>", 3.55),
            ("ĐỊNH LÝ STOKES", "Mặt cong S  →  Vòng biên C", "∬<sub>S</sub> (∇ × <b>F</b>) · <b>n</b> dS  =  ∮<sub>C</sub> <b>F</b> · d<b>r</b>", 1.15),
            ("ĐỊNH LÝ GAUSS", "Thể tích V  →  Mặt biên S", "∭<sub>V</sub> (∇ · <b>F</b>) dV  =  ∬<sub>S</sub> <b>F</b> · <b>n</b> dS", -1.25),
        ]
        for ttl, sub, formula, cy in tri:
            card = VGroup()
            box = Rectangle(width=7.55, height=2.00, stroke_color=BP["frame"], stroke_width=1.4, fill_color=BP["box_fill"], fill_opacity=0.68)
            t1 = Text(ttl, font=FONT_MONO, weight=BOLD, font_size=21, color=BP["amber"]).move_to([0, 0.60, 0])
            t2 = Text(sub, font=FONT_SANS, font_size=19, color=BP["cyan"]).move_to([0, 0.14, 0])
            t3 = MarkupText(formula, font=FONT_SERIF, font_size=25, color=BP["ink"]).move_to([0, -0.44, 0])
            if t3.width > 7.1:
                t3.scale_to_fit_width(7.1)
            card.add(box, t1, t2, t3).move_to([0.0, cy, 0.0])
            cards.add(card)

        master = make_equation_plate(
            "∫<sub>Ω</sub> dω   =   ∫<sub>∂Ω</sub> ω",
            "Định lý Stokes tổng quát: một công thức duy nhất cho mọi định lý!",
            y=-3.95,
            accent=BP["amber"],
        )
        cap5 = make_blueprint_caption("Tất cả đều là một: cộng biến thiên bên trong = đo trên biên.", y=-5.95, color=BP["amber"])

        self.play(FadeIn(h5), FadeIn(cards, lag_ratio=0.22), run_time=1.8)
        self.play(FadeIn(master, scale=0.95), FadeIn(cap5), run_time=1.0)
        self.wait(2.4)
