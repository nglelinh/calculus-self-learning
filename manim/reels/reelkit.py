"""reelkit.py - khung chung cho các reel mới (bút phát sáng, nền navy, 1080x1920).

    from reelkit import *
    class MyReel(Reel):
        TITLE = "..."; HOOK = "dòng mở đầu\\ndòng hai"
        def scenes(self): ...
Reel cung cấp: beat(name), swap(text, color), Plot (ánh xạ toạ độ dữ liệu -> màn hình), curve(), fade(), summary(), puzzle().
"""
from common import *
from fx_glow import glow_dot, comet_trail, spectral, flash, smooth
from reel_bg import add_bg, TITLE_FONT


class Plot:
    """Khung đồ thị: dữ liệu [x0,x1]x[y0,y1] -> hộp màn hình tâm (cx,cy), rộng w, cao h."""

    def __init__(self, x0, x1, y0, y1, cx=0.0, cy=0.0, w=7.4, h=4.0):
        self.x0, self.x1, self.y0, self.y1, self.cx, self.cy, self.w, self.h = x0, x1, y0, y1, cx, cy, w, h

    def P(self, x, y):
        return np.array([self.cx - self.w / 2 + (x - self.x0) / (self.x1 - self.x0) * self.w,
                         self.cy - self.h / 2 + (y - self.y0) / (self.y1 - self.y0) * self.h, 0.0])

    def axes(self, xticks=(), yticks=(), xlab="", ylab="", fs=19, grid=False, zero=True):
        g = VGroup()
        ya = 0.0 if self.y0 <= 0 <= self.y1 else self.y0
        xa = 0.0 if self.x0 <= 0 <= self.x1 else self.x0
        g.add(Line(self.P(self.x0, ya), self.P(self.x1, ya), color=DIM, stroke_width=1.4),
              Line(self.P(xa, self.y0), self.P(xa, self.y1), color=DIM, stroke_width=1.4))
        for v in xticks:
            g.add(Line(self.P(v, ya) + DOWN * 0.05, self.P(v, ya) + UP * 0.05, color=DIM, stroke_width=1.2))
            if grid:
                g.add(Line(self.P(v, self.y0), self.P(v, self.y1), color=DIM, stroke_width=0.6).set_opacity(0.25))
            if zero or abs(v) > 1e-9:
                g.add(Text(f"{v:g}".replace("-", "−"), font=FONT, font_size=fs, color=DIM).move_to(self.P(v, ya) + DOWN * 0.25))
        for v in yticks:
            g.add(Line(self.P(xa, v) + LEFT * 0.05, self.P(xa, v) + RIGHT * 0.05, color=DIM, stroke_width=1.2))
            if grid:
                g.add(Line(self.P(self.x0, v), self.P(self.x1, v), color=DIM, stroke_width=0.6).set_opacity(0.25))
            if abs(v) > 1e-9:
                g.add(Text(f"{v:g}".replace("-", "−"), font=FONT, font_size=fs, color=DIM).move_to(self.P(xa, v) + LEFT * 0.3))
        if xlab:
            g.add(Text(xlab, font=FONT, font_size=fs + 2, color=DIM).move_to(self.P(self.x1, ya) + DOWN * 0.3 + LEFT * 0.1))
        if ylab:
            g.add(Text(ylab, font=FONT, font_size=fs + 2, color=DIM).move_to(self.P(xa, self.y1) + UP * 0.22 + RIGHT * 0.3))
        return g

    def curve(self, fn, a, b, color, width=3.2, n=300, halo=True, clip=None):
        pts = []
        lo, hi = (self.y0 - 0.05 * (self.y1 - self.y0), self.y1 + 0.05 * (self.y1 - self.y0)) if clip is None else clip
        runs, cur = [], []
        for x in np.linspace(a, b, n):
            y = fn(x)
            if np.isfinite(y) and lo <= y <= hi:
                cur.append(self.P(x, y))
            else:
                if len(cur) > 1:
                    runs.append(cur)
                cur = []
        if len(cur) > 1:
            runs.append(cur)
        core = VGroup(*[VMobject().set_points_as_corners(r).set_stroke(color, width) for r in runs])
        if not halo:
            return core
        hal = VGroup(*[VMobject().set_points_as_corners(r).set_stroke(color, width * 4, opacity=0.16) for r in runs])
        return VGroup(hal, core)


def seg_arrow(a, b, color=WHITE, w=3.0, tip=0.18):
    return Arrow(a, b, buff=0, color=color, stroke_width=w, max_tip_length_to_length_ratio=0.35, tip_length=tip)


class Reel(Scene):
    TITLE = ""
    HOOK = ""

    def beat(self, name):
        print(f"BEAT {name} {self.renderer.time:.2f}", flush=True)

    def swap(self, text, color=WHITE, rt=0.5):
        new = para(text, size=27, color=color, y=5.45, w=8.2)
        self.play(FadeTransform(self.capt, new), run_time=rt)
        self.capt = new

    def begin(self):
        add_bg(self)
        t = Text(self.TITLE, font=TITLE_FONT, font_size=44, color=GOLD)
        fitw(t, 8.3).move_to([0, 6.45, 0])
        self.capt = para(self.HOOK, size=27, y=5.45, w=8.2)
        self.add(t, self.capt)

    def out(self, *mobs, rt=0.6):
        mobs = [m for m in mobs if m is not None]
        self.play(*[FadeOut(m) for m in mobs], run_time=rt)

    def listing(self, items, y, size=27, buff=0.28, w=8.0, lag=0.55, each=1.2, shift=RIGHT * 0.2, run=0.6):
        """Hiện từng dòng (text, color) lần lượt; trả VGroup."""
        g = VGroup(*[Text(s, font=FONT, font_size=size, color=c) for s, c in items]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
        fitw(g, w).move_to([0, y, 0])
        for l in g:
            self.play(FadeIn(l, shift=shift), run_time=run)
            self.wait(each)
        return g

    def summary(self, lines, y=-1.0, size=30, hold=9.0):
        self.beat("summary")
        self.swap("Tóm tắt", color=GOLD)
        g = VGroup(*[Text(s, font=FONT, font_size=size, color=c) for s, c in lines]).arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        fitw(g, 8.0).move_to([0, y, 0])
        self.play(LaggedStart(*[FadeIn(l, shift=UP * 0.15) for l in g], lag_ratio=0.5), run_time=3.5)
        self.wait(hold)
        return g

    def puzzle(self, text, hold=10.0):
        self.beat("puzzle")
        self.swap(text, color=GOLD)
        self.wait(hold)
        self.beat("end")
