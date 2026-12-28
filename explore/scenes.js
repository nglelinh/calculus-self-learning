/* Sơ đồ toán học SVG phẳng sáng & mô phỏng từng bước cho 15 cảnh Giải tích (4 cấp độ) */
window.EXPLORE_SCENES = {};

(function () {
  const NS = "http://www.w3.org/2000/svg";

  function el(tag, attrs, text) {
    const n = document.createElementNS(NS, tag);
    if (attrs) Object.keys(attrs).forEach(function (k) { n.setAttribute(k, attrs[k]); });
    if (text != null) n.textContent = text;
    return n;
  }

  function addDefs(svg) {
    const defs = el("defs", {});
    const pat = el("pattern", { id: "calc-dots", width: "24", height: "24", patternUnits: "userSpaceOnUse" });
    pat.appendChild(el("circle", { cx: "2", cy: "2", r: "1.1", fill: "#cbd5e1", opacity: "0.75" }));
    defs.appendChild(pat);

    const arrowColors = {
      emerald: "#059669", blue: "#2563eb", amber: "#d97706", rose: "#e11d48", slate: "#475569", violet: "#7c3aed"
    };
    Object.keys(arrowColors).forEach(function (k) {
      const m = el("marker", { id: "arr-" + k, viewBox: "0 0 10 10", refX: "8", refY: "5", markerWidth: "7", markerHeight: "7", orient: "auto-start-reverse" });
      m.appendChild(el("path", { d: "M 0 1 L 10 5 L 0 9 z", fill: arrowColors[k] }));
      defs.appendChild(m);
    });
    svg.appendChild(defs);
    svg.appendChild(el("rect", { x: 0, y: 0, width: 960, height: 620, rx: 14, fill: "#f8fafc" }));
    svg.appendChild(el("rect", { x: 0, y: 0, width: 960, height: 620, rx: 14, fill: "url(#calc-dots)" }));
  }

  function addHeader(svg, title, sub) {
    svg.appendChild(el("text", { x: 40, y: 44, fill: "#0f172a", "font-size": "21", "font-weight": "700" }, title));
    if (sub) svg.appendChild(el("text", { x: 40, y: 66, fill: "#475569", "font-size": "13.5" }, sub));
  }

  function makeCard(parent, x, y, w, h, opts) {
    const o = opts || {};
    const g = el("g", o.targetId ? { class: "clickable", tabindex: "0", role: "button", "aria-label": o.title || o.targetId } : {});
    g.appendChild(el("rect", {
      x: x, y: y, width: w, height: h, rx: o.rx || 14,
      fill: o.fill || "#ffffff", stroke: o.stroke || "#cbd5e1", "stroke-width": o.sw || "2"
    }));
    if (o.accent) {
      g.appendChild(el("rect", { x: x, y: y, width: w, height: 6, rx: 3, fill: o.accent }));
    }
    if (o.badge) {
      g.appendChild(el("text", { x: x + 16, y: y + 28, fill: o.accent || "#059669", "font-size": "11.5", "font-weight": "700", "font-family": "ui-monospace, monospace" }, o.badge));
    }
    if (o.title) {
      g.appendChild(el("text", { x: x + 16, y: y + (o.badge ? 50 : 34), fill: o.dark ? "#f8fafc" : "#0f172a", "font-size": o.titleSize || "16", "font-weight": "700" }, o.title));
    }
    if (o.sub) {
      g.appendChild(el("text", { x: x + 16, y: y + (o.badge ? 72 : 56), fill: o.dark ? "#cbd5e1" : "#475569", "font-size": "12.5" }, o.sub));
    }
    if (o.formula) {
      g.appendChild(el("text", { x: x + 16, y: y + h - 18, fill: o.accent || "#0f766e", "font-size": "13", "font-weight": "700", "font-family": "ui-monospace, monospace" }, o.formula));
    }
    if (o.targetId && o.go) {
      const pill = el("g", {});
      pill.appendChild(el("rect", { x: x + w - 34, y: y + 12, width: 22, height: 20, rx: 6, fill: "rgba(16,185,129,0.16)", stroke: "#10b981", "stroke-width": "1.2" }));
      pill.appendChild(el("text", { x: x + w - 23, y: y + 26, "text-anchor": "middle", fill: "#059669", "font-size": "12.5", "font-weight": "700" }, "↗"));
      g.appendChild(pill);
      g.onclick = function () { o.go(o.targetId); };
      g.onkeydown = function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); o.go(o.targetId); } };
    }
    parent.appendChild(g);
    return g;
  }

  function makeAxes(parent, ox, oy, xmin, xmax, ymin, ymax, sx, sy, xLabel, yLabel) {
    const g = el("g", {});
    const x1 = ox + xmin * sx, x2 = ox + xmax * sx;
    const y1 = oy - ymax * sy, y2 = oy - ymin * sy;
    g.appendChild(el("line", { x1: x1, y1: oy, x2: x2, y2: oy, stroke: "#64748b", "stroke-width": "1.8", "marker-end": "url(#arr-slate)" }));
    g.appendChild(el("line", { x1: ox, y1: y2, x2: ox, y2: y1, stroke: "#64748b", "stroke-width": "1.8", "marker-end": "url(#arr-slate)" }));
    if (xLabel) g.appendChild(el("text", { x: x2 - 4, y: oy + 20, fill: "#334155", "font-size": "13", "font-weight": "600", "text-anchor": "end" }, xLabel));
    if (yLabel) g.appendChild(el("text", { x: ox + 10, y: y1 + 12, fill: "#334155", "font-size": "13", "font-weight": "600" }, yLabel));
    parent.appendChild(g);
    return g;
  }

  function plotPath(fn, x0, x1, steps, ox, oy, sx, sy) {
    const pts = [];
    for (let i = 0; i <= steps; i++) {
      const x = x0 + (x1 - x0) * (i / steps);
      const y = fn(x);
      pts.push((i === 0 ? "M " : "L ") + (ox + x * sx).toFixed(1) + " " + (oy - y * sy).toFixed(1));
    }
    return pts.join(" ");
  }

  function makeStepController(ctx, steps, onStep, ms) {
    let idx = -1, timer = null, slow = false;
    const baseMs = ms || 2300;
    const lang = ctx.lang;

    function stop() {
      if (timer) { clearInterval(timer); timer = null; }
      updateBtns();
    }
    function show(i) {
      idx = i;
      if (idx < 0) {
        ctx.banner.hidden = true;
        onStep(-1, null);
      } else {
        const st = steps[idx];
        ctx.banner.hidden = false;
        const ch = st.ch || "01";
        ctx.badge.textContent = (lang === "en" ? "Step " : "Bước ") + (idx + 1) + "/" + steps.length + " · Ch." + ch + " ↗";
        ctx.badge.href = "../contents/" + lang + "/chapter" + ch + "/";
        ctx.stepText.textContent = st.title[lang] + ": " + st.desc[lang];
        onStep(idx, st);
      }
      updateBtns();
    }
    function next() { show((idx + 1) >= steps.length ? 0 : idx + 1); }
    function play() {
      if (timer) { stop(); return; }
      if (idx < 0 || idx >= steps.length - 1) show(0);
      timer = setInterval(function () {
        if (idx + 1 >= steps.length) stop();
        else show(idx + 1);
      }, slow ? baseMs * 1.7 : baseMs);
      updateBtns();
    }

    const left = document.createElement("div"); left.className = "ctrl-group";
    const btnPlay = document.createElement("button"); btnPlay.type = "button"; btnPlay.className = "btn btn-primary"; btnPlay.onclick = play;
    const btnStep = document.createElement("button"); btnStep.type = "button"; btnStep.className = "btn";
    btnStep.textContent = lang === "en" ? "Next step →" : "Bước tiếp →";
    btnStep.onclick = function () { stop(); next(); };
    const btnSlow = document.createElement("button"); btnSlow.type = "button"; btnSlow.className = "btn";
    btnSlow.onclick = function () { slow = !slow; updateBtns(); };
    const btnReset = document.createElement("button"); btnReset.type = "button"; btnReset.className = "btn btn-ghost";
    btnReset.textContent = lang === "en" ? "↺ Reset" : "↺ Đặt lại";
    btnReset.onclick = function () { stop(); show(-1); };

    left.append(btnPlay, btnStep, btnSlow, btnReset);
    const hint = document.createElement("span");
    hint.className = "ctrl-hint";
    hint.textContent = lang === "en" ? "Click any card with ↗ to zoom deeper" : "Bấm vào khối có dấu ↗ để phóng sâu hơn";
    ctx.controls.append(left, hint);

    function updateBtns() {
      btnPlay.textContent = timer ? (lang === "en" ? "⏸ Pause" : "⏸ Tạm dừng") : (lang === "en" ? "▶ Animate" : "▶ Chạy mô phỏng");
      btnSlow.textContent = slow ? (lang === "en" ? "Speed: 0.6×" : "Tốc độ: 0.6×") : (lang === "en" ? "Speed: 1×" : "Tốc độ: 1×");
    }
    updateBtns();
    return function () { stop(); };
  }

  /* =====================================================================
     1. LEVEL 1: CALCULUS-MAP (4 Pillars + Grand Stokes Banner)
     ===================================================================== */
  window.EXPLORE_SCENES["calculus-map"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "The Calculus Universe (Chapters 00–16)" : "Bản đồ Giải tích 1 & 2 (Chương 00–16)",
      L === "en" ? "Four interconnected pillars unified by the boundary theorem ∫∂Ω ω = ∫Ω dω" : "Bốn trụ cột liên kết chặt chẽ, hội tụ về Công thức Stokes tổng quát ∫∂Ω ω = ∫Ω dω"
    );

    const cards = [
      makeCard(svg, 46, 98, 412, 166, {
        accent: "#2563eb", badge: L === "en" ? "PILLAR I · CH. 00–01" : "TRỤ CỘT I · CHƯƠNG 00–01",
        title: L === "en" ? "Limits & Continuity" : "Giới hạn & Tính liên tục",
        sub: L === "en" ? "Completeness of ℝ, ε–δ game, IVT & Weierstrass" : "Tính đầy đủ ℝ, trò chơi ε–δ, IVT & Weierstrass",
        formula: "∀ε > 0, ∃δ > 0 : |x−a| < δ ⇒ |f(x)−L| < ε",
        targetId: "limits-continuity", go: go
      }),
      makeCard(svg, 502, 98, 412, 166, {
        accent: "#059669", badge: L === "en" ? "PILLAR II · CH. 02–03" : "TRỤ CỘT II · CHƯƠNG 02–03",
        title: L === "en" ? "Derivatives & Optimization" : "Đạo hàm & Tối ưu 1 biến",
        sub: L === "en" ? "Secant → Tangent, Chain Rule, MVT & Curvature" : "Cát tuyến → Tiếp tuyến, Quy tắc chuỗi, MVT & Độ cong",
        formula: "f'(x₀) = lim(h→0) [f(x₀+h) − f(x₀)] / h",
        targetId: "derivatives", go: go
      }),
      makeCard(svg, 46, 306, 412, 166, {
        accent: "#d97706", badge: L === "en" ? "PILLAR III · CH. 04–08" : "TRỤ CỘT III · CHƯƠNG 04–08",
        title: L === "en" ? "Integrals & Infinite Series" : "Tích phân & Chuỗi vô hạn",
        sub: L === "en" ? "Riemann Sums, FTC, Improper, Taylor & Fourier" : "Tổng Riemann, FTC, Tích phân suy rộng, Taylor & Fourier",
        formula: "∫_a^b f(x) dx = F(b) − F(a)  |  ∑ f^(n)(a)/n! (x−a)^n",
        targetId: "integrals-series", go: go
      }),
      makeCard(svg, 502, 306, 412, 166, {
        accent: "#7c3aed", badge: L === "en" ? "PILLAR IV · CH. 09–15" : "TRỤ CỘT IV · CHƯƠNG 09–15",
        title: L === "en" ? "Multivariable & Vector Calculus" : "Giải tích Nhiều biến & Vector",
        sub: L === "en" ? "Gradient ∇f, Hessian, Lagrange, Jacobian, Div & Curl" : "Gradient ∇f, Hessian, Lagrange, Jacobian, Div & Curl",
        formula: "∇f · u  |  |det J|  |  div F = ∇·F  |  curl F = ∇×F",
        targetId: "multivariable", go: go
      })
    ];

    // Connecting flow arrows
    svg.appendChild(el("path", { d: "M 458 180 L 498 180", stroke: "#2563eb", "stroke-width": "2.4", "marker-end": "url(#arr-blue)" }));
    svg.appendChild(el("path", { d: "M 502 252 Q 480 285 458 320", fill: "none", stroke: "#059669", "stroke-width": "2.2", "stroke-dasharray": "5 4", "marker-end": "url(#arr-emerald)" }));
    svg.appendChild(el("path", { d: "M 458 388 L 498 388", stroke: "#d97706", "stroke-width": "2.4", "marker-end": "url(#arr-amber)" }));

    // Bottom Unification Banner (clickable directly to Level 4!)
    const stokesBanner = makeCard(svg, 46, 504, 868, 86, {
      fill: "#0f172a", stroke: "#10b981", sw: "2.5", dark: true,
      title: L === "en" ? "Grand Unification: Generalized Stokes' Theorem  ∫∂Ω ω = ∫Ω dω" : "Hợp nhất đỉnh cao: Công thức Stokes Tổng quát  ∫∂Ω ω = ∫Ω dω",
      sub: L === "en" ? "Unifies Newton–Leibniz (1D), Green (2D), Stokes (Surface), and Gauss Divergence (3D) into one boundary law" : "Thống nhất Newton–Leibniz (1D), Green (2D), Stokes (mặt 3D) và Gauss (khối 3D) thành một nguyên lý biên duy nhất",
      targetId: "stokes-unification", go: go
    });

    const steps = [
      { ch: "01", title: { vi: "Nền móng Giới hạn", en: "Foundation of Limits" }, desc: { vi: "Kiểm soát vô hạn bằng trò chơi ε–δ và tính đầy đủ của ℝ.", en: "Tame infinity using the ε–δ game and completeness of ℝ." } },
      { ch: "02", title: { vi: "Kính hiển vi Đạo hàm", en: "Derivative Microscope" }, desc: { vi: "Phóng đại cục bộ đường cong thành tiếp tuyến tuyến tính và tìm cực trị.", en: "Zoom in locally to linearize curves into tangents and find extrema." } },
      { ch: "04", title: { vi: "Tích lũy & Chuỗi", en: "Accumulation & Series" }, desc: { vi: "Cộng dồn mảnh vi phân thành tích phân (FTC) và khai triển hàm thành chuỗi Taylor.", en: "Sum infinitesimals via FTC and expand functions into Taylor series." } },
      { ch: "15", title: { vi: "Lên không gian ℝⁿ & Stokes", en: "Into ℝⁿ & Generalized Stokes" }, desc: { vi: "Mở rộng sang Gradient, Jacobian, trường vector và hợp nhất bởi ∫∂Ω ω = ∫Ω dω.", en: "Extend to Gradients, Jacobians, vector fields, unified by ∫∂Ω ω = ∫Ω dω." } }
    ];

    return makeStepController(ctx, steps, function (i) {
      cards.forEach(function (c, idx) {
        c.style.opacity = (i < 0 || i === idx) ? "1" : "0.38";
      });
      stokesBanner.style.opacity = (i < 0 || i === 3) ? "1" : "0.45";
    });
  };

  /* =====================================================================
     2. LEVEL 2: LIMITS-CONTINUITY
     ===================================================================== */
  window.EXPLORE_SCENES["limits-continuity"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Limits, Continuity & Completeness of ℝ" : "Giới hạn, Tính liên tục & Tính đầy đủ của ℝ",
      L === "en" ? "Continuous curve on [a, b]: Intermediate Value Theorem (IVT) & Extreme Value Theorem" : "Đường cong liên tục trên [a, b]: Định lý Giá trị Trung gian (IVT) & Weierstrass"
    );

    // Plot area card
    svg.appendChild(el("rect", { x: 40, y: 88, width: 570, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 110, oy = 350, sx = 105, sy = 75;
    makeAxes(svg, ox, oy, -0.4, 4.4, -2.2, 2.9, sx, sy, "x", "y = f(x)");

    const fn = function (x) { return 0.32 * Math.pow(x - 2, 3) - 0.85 * (x - 2) + 0.35; };
    const curve = el("path", { d: plotPath(fn, 0.3, 3.9, 100, ox, oy, sx, sy), fill: "none", stroke: "#2563eb", "stroke-width": "3.2" });
    svg.appendChild(curve);

    // Endpoints a, b, root c, max M, min m
    const a = 0.5, b = 3.7, c = 2.43;
    const pA = el("circle", { cx: ox + a * sx, cy: oy - fn(a) * sy, r: 6.5, fill: "#e11d48" });
    const pB = el("circle", { cx: ox + b * sx, cy: oy - fn(b) * sy, r: 6.5, fill: "#059669" });
    const pC = el("circle", { cx: ox + c * sx, cy: oy, r: 7.5, fill: "#f59e0b", stroke: "#0f172a", "stroke-width": "2" });
    const pMax = el("circle", { cx: ox + 1.06 * sx, cy: oy - fn(1.06) * sy, r: 6.5, fill: "#7c3aed" });
    const pMin = el("circle", { cx: ox + 2.94 * sx, cy: oy - fn(2.94) * sy, r: 6.5, fill: "#7c3aed" });

    svg.appendChild(el("text", { x: ox + a * sx - 12, y: oy - fn(a) * sy + 22, fill: "#be123c", "font-size": "12.5", "font-weight": "700" }, "f(a) < 0"));
    svg.appendChild(el("text", { x: ox + b * sx - 20, y: oy - fn(b) * sy - 12, fill: "#047857", "font-size": "12.5", "font-weight": "700" }, "f(b) > 0"));
    const lblC = el("text", { x: ox + c * sx + 8, y: oy + 20, fill: "#b45309", "font-size": "13", "font-weight": "700" }, "f(c) = 0 (IVT)");
    const lblMax = el("text", { x: ox + 1.06 * sx - 25, y: oy - fn(1.06) * sy - 12, fill: "#6d28d9", "font-size": "12.5", "font-weight": "700" }, "Max M");
    const lblMin = el("text", { x: ox + 2.94 * sx - 18, y: oy - fn(2.94) * sy + 22, fill: "#6d28d9", "font-size": "12.5", "font-weight": "700" }, "Min m");
    svg.append(pA, pB, pC, pMax, pMin, lblC, lblMax, lblMin);

    // Right side clickable card to zoom into ε–δ
    makeCard(svg, 636, 88, 284, 210, {
      accent: "#2563eb", badge: L === "en" ? "LEVEL 3 · ZOOM IN" : "CẤP 3 · PHÓNG SÂU",
      title: L === "en" ? "The ε–δ Game" : "Trò chơi sai số ε–δ",
      sub: L === "en" ? "Interactive shrinking ε-band & δ-window" : "Mô phỏng co hẹp dải ε và cửa sổ δ",
      formula: "0 < |x−a| < δ ⇒ |f(x)−L| < ε",
      targetId: "epsilon-delta", go: go
    });

    makeCard(svg, 636, 322, 284, 258, {
      accent: "#059669", badge: L === "en" ? "WHY COMPLETENESS MATTERS" : "VÌ SAO CẦN TÍNH ĐẦY ĐỦ ℝ",
      title: L === "en" ? "No Gaps on ℝ" : "Không lỗ hổng trên ℝ",
      sub: L === "en" ? "Over ℚ, x² − 2 jumps over √2" : "Trên ℚ, x² − 2 nhảy qua √2",
      formula: "sup S ∈ ℝ  ⇒  IVT & Weierstrass"
    });

    const steps = [
      { ch: "00", title: { vi: "Đoạn đóng [a, b] trên ℝ", en: "Closed Interval [a, b] in ℝ" }, desc: { vi: "Đồ thị đi liên tục từ f(a) < 0 đến f(b) > 0 không bị đứt gãy.", en: "Curve runs continuously from f(a) < 0 to f(b) > 0 with no breaks." } },
      { ch: "01", title: { vi: "Định lý Giá trị Trung gian (IVT)", en: "Intermediate Value Theorem" }, desc: { vi: "Chắc chắn tồn tại ít nhất một nghiệm c ∈ (a, b) sao cho f(c) = 0.", en: "Guaranteed at least one root c ∈ (a, b) where f(c) = 0." } },
      { ch: "01", title: { vi: "Định lý Weierstrass", en: "Extreme Value Theorem" }, desc: { vi: "Hàm liên tục trên đoạn đóng [a, b] luôn đạt cực đại M và cực tiểu m.", en: "Continuous function on closed [a, b] always attains global Max M and Min m." } },
      { ch: "01", title: { vi: "Phóng sâu vào ε–δ", en: "Zoom into ε–δ" }, desc: { vi: "Bấm thẻ 'Trò chơi sai số ε–δ ↗' để xem định nghĩa chặt chẽ của giới hạn.", en: "Click 'The ε–δ Game ↗' to inspect the rigorous limit definition." } }
    ];

    return makeStepController(ctx, steps, function (i) {
      pC.setAttribute("r", i === 1 ? "10" : "7");
      lblC.setAttribute("opacity", (i < 0 || i === 1) ? "1" : "0.35");
      pMax.setAttribute("r", i === 2 ? "10" : "6.5");
      pMin.setAttribute("r", i === 2 ? "10" : "6.5");
      lblMax.setAttribute("opacity", (i < 0 || i === 2) ? "1" : "0.35");
      lblMin.setAttribute("opacity", (i < 0 || i === 2) ? "1" : "0.35");
    });
  };

  /* =====================================================================
     3. LEVEL 3: EPSILON-DELTA (Interactive Shrinking Band)
     ===================================================================== */
  window.EXPLORE_SCENES["epsilon-delta"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "ε–δ Limit Definition: f(x) = 0.25x² + 0.6 at a = 2" : "Định nghĩa Giới hạn ε–δ: f(x) = 0.25x² + 0.6 tại a = 2",
      L === "en" ? "Watch how tightening ε forces a narrower δ corridor around x = a" : "Quan sát khi co hẹp dải dung sai ε, cửa sổ δ quanh x = a co lại tương ứng"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 140, oy = 520, sx = 175, sy = 110;
    const fn = function (x) { return 0.25 * x * x + 0.6; };
    const a = 2.0, Lval = fn(a); // 1.6

    // Dynamic bands
    const epsBand = el("rect", { x: ox, y: 0, width: 700, height: 0, fill: "rgba(16,185,129,0.16)", stroke: "#10b981", "stroke-width": "1.5", "stroke-dasharray": "5 4" });
    const delBand = el("rect", { x: 0, y: 120, width: 0, height: oy - 120, fill: "rgba(37,99,235,0.14)", stroke: "#2563eb", "stroke-width": "1.5", "stroke-dasharray": "5 4" });
    const boxSafe = el("rect", { x: 0, y: 0, width: 0, height: 0, fill: "rgba(16,185,129,0.22)", stroke: "#059669", "stroke-width": "2" });
    svg.append(epsBand, delBand, boxSafe);

    makeAxes(svg, ox, oy, -0.3, 4.1, -0.3, 3.6, sx, sy, "x", "y");
    svg.appendChild(el("path", { d: plotPath(fn, 0.1, 3.55, 90, ox, oy, sx, sy), fill: "none", stroke: "#0f172a", "stroke-width": "3.2" }));

    // Center point (a, L)
    svg.appendChild(el("line", { x1: ox + a * sx, y1: oy, x2: ox + a * sx, y2: oy - Lval * sy, stroke: "#64748b", "stroke-dasharray": "4 4" }));
    svg.appendChild(el("line", { x1: ox, y1: oy - Lval * sy, x2: ox + a * sx, y2: oy - Lval * sy, stroke: "#64748b", "stroke-dasharray": "4 4" }));
    svg.appendChild(el("circle", { cx: ox + a * sx, cy: oy - Lval * sy, r: 6.5, fill: "#ffffff", stroke: "#e11d48", "stroke-width": "3" }));
    svg.appendChild(el("text", { x: ox + a * sx - 6, y: oy + 22, fill: "#1d4ed8", "font-size": "13.5", "font-weight": "700" }, "a = 2"));
    svg.appendChild(el("text", { x: ox - 56, y: oy - Lval * sy + 5, fill: "#047857", "font-size": "13.5", "font-weight": "700" }, "L = 1.6"));

    const readout = el("text", { x: 640, y: 150, fill: "#0f172a", "font-size": "15", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    const readout2 = el("text", { x: 640, y: 176, fill: "#2563eb", "font-size": "14", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    svg.append(readout, readout2);

    function setEps(eps) {
      // For f(x)=0.25x^2+0.6 around a=2, slope ~1, exact safe delta = sqrt(4 + 4*eps) - 2
      const del = Math.sqrt(4 + 4 * eps) - 2;
      const yTop = oy - (Lval + eps) * sy, h = 2 * eps * sy;
      const xLeft = ox + (a - del) * sx, w = 2 * del * sx;
      epsBand.setAttribute("y", yTop); epsBand.setAttribute("height", h);
      delBand.setAttribute("x", xLeft); delBand.setAttribute("width", w);
      boxSafe.setAttribute("x", xLeft); boxSafe.setAttribute("y", yTop);
      boxSafe.setAttribute("width", w); boxSafe.setAttribute("height", h);
      readout.textContent = "ε = " + eps.toFixed(2);
      readout2.textContent = "δ = " + del.toFixed(3);
    }
    setEps(0.8);

    const epsLevels = [0.90, 0.50, 0.25, 0.10];
    const steps = [
      { ch: "01", title: { vi: "Dung sai rộng ε = 0.90", en: "Wide band ε = 0.90" }, desc: { vi: "Với dải ngang rộng, cửa sổ δ = 0.755 giữ trọn đường cong bên trong hộp xanh.", en: "With a wide horizontal band, δ = 0.755 keeps the curve inside the green box." } },
      { ch: "01", title: { vi: "Siết chặt ε = 0.50", en: "Tighten ε = 0.50" }, desc: { vi: "Đối thủ thu hẹp ε còn 0.50; ta co δ xuống 0.449 để không điểm nào thoát ra.", en: "Adversary shrinks ε to 0.50; we tighten δ to 0.449 so no point escapes." } },
      { ch: "01", title: { vi: "Siết tiếp ε = 0.25", en: "Tighter ε = 0.25" }, desc: { vi: "ε = 0.25 ⇒ δ = 0.236. Tỷ lệ δ/ε tiến dần về 1/|f'(2)| = 1.", en: "ε = 0.25 ⇒ δ = 0.236. Ratio δ/ε approaches 1/|f'(2)| = 1." } },
      { ch: "01", title: { vi: "Cực hẹp ε = 0.10", en: "Ultra-tight ε = 0.10" }, desc: { vi: "Dù ε nhỏ tùy ý, luôn tồn tại δ > 0 thắng trò chơi ⇒ lim(x→2) f(x) = 1.6.", en: "No matter how tiny ε gets, a winning δ > 0 always exists ⇒ lim(x→2) f(x) = 1.6." } }
    ];

    return makeStepController(ctx, steps, function (i) {
      setEps(i < 0 ? 0.80 : epsLevels[i]);
    });
  };

  /* =====================================================================
     4. LEVEL 2: DERIVATIVES
     ===================================================================== */
  window.EXPLORE_SCENES["derivatives"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Derivatives: Local Linearization & Shape Analysis" : "Đạo hàm: Xấp xỉ Tuyến tính & Phân tích Hình dáng",
      L === "en" ? "Two core views: microscopic tangent slope (Ch. 02) and global extrema / curvature (Ch. 03)" : "Hai góc nhìn cốt lõi: độ dốc tiếp tuyến cục bộ (Ch. 02) và cực trị / độ cong toàn cục (Ch. 03)"
    );

    const c1 = makeCard(svg, 46, 102, 418, 220, {
      accent: "#059669", badge: L === "en" ? "LEVEL 3 · CH. 02" : "CẤP 3 · CHƯƠNG 02",
      title: L === "en" ? "Secant → Tangent Line" : "Cát tuyến → Tiếp tuyến",
      sub: L === "en" ? "Collapse step h → 0 to get instantaneous rate f'(x₀)" : "Thu hẹp bước h → 0 để nhận vận tốc tức thời f'(x₀)",
      formula: "dy = f'(x₀) dx  |  (f∘g)' = f'(g)·g'",
      targetId: "tangent-slope", go: go
    });

    const c2 = makeCard(svg, 496, 102, 418, 220, {
      accent: "#e11d48", badge: L === "en" ? "LEVEL 3 · CH. 03" : "CẤP 3 · CHƯƠNG 03",
      title: L === "en" ? "Extrema, MVT & Curvature" : "Cực trị, MVT & Độ cong",
      sub: L === "en" ? "Fermat f'=0, concave up/down f'', L'Hôpital & Newton" : "Fermat f'=0, lồi/lõm f'', L'Hôpital & Newton",
      formula: "f'(c) = [f(b)−f(a)]/(b−a)  |  f''(c) ≷ 0",
      targetId: "optimization-1d", go: go
    });

    // Visual ladder comparing f, f', f''
    svg.appendChild(el("rect", { x: 46, y: 354, width: 868, height: 226, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const boxes = [
      { x: 76, label: "f(x)", desc: L === "en" ? "Position / Height" : "Vị trí / Độ cao", col: "#2563eb" },
      { x: 370, label: "f'(x)", desc: L === "en" ? "Velocity / Slope" : "Vận tốc / Độ dốc", col: "#059669" },
      { x: 664, label: "f''(x)", desc: L === "en" ? "Acceleration / Concavity" : "Gia tốc / Độ cong", col: "#e11d48" }
    ];
    const bEls = boxes.map(function (b) {
      const g = el("g", {});
      g.appendChild(el("rect", { x: b.x, y: 400, width: 220, height: 132, rx: 12, fill: "#f8fafc", stroke: b.col, "stroke-width": "2.4" }));
      g.appendChild(el("text", { x: b.x + 110, y: 454, "text-anchor": "middle", fill: b.col, "font-size": "28", "font-weight": "800", "font-family": "ui-monospace, monospace" }, b.label));
      g.appendChild(el("text", { x: b.x + 110, y: 492, "text-anchor": "middle", fill: "#334155", "font-size": "14", "font-weight": "600" }, b.desc));
      svg.appendChild(g);
      return g;
    });
    svg.appendChild(el("line", { x1: 296, y1: 466, x2: 364, y2: 466, stroke: "#059669", "stroke-width": "2.6", "marker-end": "url(#arr-emerald)" }));
    svg.appendChild(el("text", { x: 330, y: 452, "text-anchor": "middle", fill: "#047857", "font-size": "13", "font-weight": "700" }, "d/dx"));
    svg.appendChild(el("line", { x1: 590, y1: 466, x2: 658, y2: 466, stroke: "#e11d48", "stroke-width": "2.6", "marker-end": "url(#arr-rose)" }));
    svg.appendChild(el("text", { x: 624, y: 452, "text-anchor": "middle", fill: "#be123c", "font-size": "13", "font-weight": "700" }, "d/dx"));

    const steps = [
      { ch: "02", title: { vi: "Hàm gốc f(x)", en: "Original function f(x)" }, desc: { vi: "Cho biết độ cao hay vị trí tại mỗi thời điểm x.", en: "Gives height or position at each instant x." } },
      { ch: "02", title: { vi: "Đạo hàm bậc nhất f'(x)", en: "First derivative f'(x)" }, desc: { vi: "Đo tốc độ biến thiên: f' > 0 tăng, f' < 0 giảm, f' = 0 là điểm dừng.", en: "Measures rate of change: f' > 0 rising, f' < 0 falling, f' = 0 stationary." } },
      { ch: "03", title: { vi: "Đạo hàm bậc hai f''(x)", en: "Second derivative f''(x)" }, desc: { vi: "Đo độ cong: f'' > 0 lồi lên (cực tiểu), f'' < 0 lõm xuống (cực đại).", en: "Measures curvature: f'' > 0 bowl (min), f'' < 0 dome (max)." } },
      { ch: "03", title: { vi: "Đi sâu vào mô phỏng", en: "Dive into mechanisms" }, desc: { vi: "Bấm vào một trong hai thẻ ↗ phía trên để chạy mô phỏng Cát tuyến hoặc MVT.", en: "Click either ↗ card above to animate Secant→Tangent or MVT." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      bEls.forEach(function (g, idx) { g.style.opacity = (i < 0 || i === idx || i === 3) ? "1" : "0.35"; });
      c1.style.opacity = (i === 2) ? "0.45" : "1";
      c2.style.opacity = (i === 1) ? "0.45" : "1";
    });
  };

  /* =====================================================================
     5. LEVEL 3: TANGENT-SLOPE (Secant collapsing to Tangent)
     ===================================================================== */
  window.EXPLORE_SCENES["tangent-slope"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Secant → Tangent on f(x) = 0.35x² + 0.5 at x₀ = 1" : "Cát tuyến → Tiếp tuyến trên f(x) = 0.35x² + 0.5 tại x₀ = 1",
      L === "en" ? "As h shrinks toward 0, Q slides into P and the secant slope converges to f'(1) = 0.70" : "Khi h tiến về 0, điểm Q trượt về P và độ dốc cát tuyến hội tụ về f'(1) = 0.70"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 150, oy = 520, sx = 175, sy = 95;
    const fn = function (x) { return 0.35 * x * x + 0.5; };
    const x0 = 1.0, y0 = fn(x0);

    makeAxes(svg, ox, oy, -0.3, 4.0, -0.3, 4.2, sx, sy, "x", "y");
    svg.appendChild(el("path", { d: plotPath(fn, 0, 3.3, 90, ox, oy, sx, sy), fill: "none", stroke: "#0f172a", "stroke-width": "3.2" }));

    // True tangent line (dashed green reference)
    const mTan = 0.7;
    svg.appendChild(el("line", {
      x1: ox + 0.0 * sx, y1: oy - (y0 + mTan * (0.0 - x0)) * sy,
      x2: ox + 3.4 * sx, y2: oy - (y0 + mTan * (3.4 - x0)) * sy,
      stroke: "#10b981", "stroke-width": "2.2", "stroke-dasharray": "6 5", opacity: "0.7"
    }));

    const secLine = el("line", { stroke: "#e11d48", "stroke-width": "2.8" });
    const triH = el("line", { stroke: "#2563eb", "stroke-width": "2", "stroke-dasharray": "4 3" });
    const triV = el("line", { stroke: "#d97706", "stroke-width": "2", "stroke-dasharray": "4 3" });
    const ptP = el("circle", { cx: ox + x0 * sx, cy: oy - y0 * sy, r: 7, fill: "#059669", stroke: "#ffffff", "stroke-width": "2" });
    const ptQ = el("circle", { r: 7, fill: "#e11d48", stroke: "#ffffff", "stroke-width": "2" });
    const stat = el("text", { x: 560, y: 150, fill: "#0f172a", "font-size": "15", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    const stat2 = el("text", { x: 560, y: 178, fill: "#e11d48", "font-size": "14.5", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    svg.append(secLine, triH, triV, ptP, ptQ, stat, stat2);

    function setH(h) {
      const m = h > 0.001 ? (fn(x0 + h) - y0) / h : mTan;
      const xA = 0.1, xB = 3.35;
      secLine.setAttribute("x1", ox + xA * sx); secLine.setAttribute("y1", oy - (y0 + m * (xA - x0)) * sy);
      secLine.setAttribute("x2", ox + xB * sx); secLine.setAttribute("y2", oy - (y0 + m * (xB - x0)) * sy);
      secLine.setAttribute("stroke", h < 0.01 ? "#059669" : "#e11d48");

      const qx = ox + (x0 + h) * sx, qy = oy - fn(x0 + h) * sy;
      ptQ.setAttribute("cx", qx); ptQ.setAttribute("cy", qy);
      ptQ.setAttribute("opacity", h < 0.01 ? "0" : "1");
      triH.setAttribute("x1", ox + x0 * sx); triH.setAttribute("y1", oy - y0 * sy);
      triH.setAttribute("x2", qx); triH.setAttribute("y2", oy - y0 * sy);
      triV.setAttribute("x1", qx); triV.setAttribute("y1", oy - y0 * sy);
      triV.setAttribute("x2", qx); triV.setAttribute("y2", qy);
      stat.textContent = h < 0.01 ? "h → 0  (Tangent)" : ("h = " + h.toFixed(2));
      stat2.textContent = (h < 0.01 ? "f'(1) = " : "m_sec = ") + m.toFixed(3);
      stat2.setAttribute("fill", h < 0.01 ? "#059669" : "#e11d48");
    }
    setH(1.8);

    const hVals = [1.8, 1.0, 0.35, 0.0];
    const steps = [
      { ch: "02", title: { vi: "Cát tuyến xa (h = 1.80)", en: "Wide secant (h = 1.80)" }, desc: { vi: "Độ dốc trung bình m = 1.330 còn lệch xa độ dốc tiếp tuyến thực 0.700.", en: "Average slope m = 1.330 is still far from true tangent slope 0.700." } },
      { ch: "02", title: { vi: "Thu hẹp h = 1.00", en: "Shrink h = 1.00" }, desc: { vi: "Q trượt gần hơn về P; độ dốc cát tuyến giảm còn 1.050.", en: "Q slides closer to P; secant slope drops to 1.050." } },
      { ch: "02", title: { vi: "Rất gần (h = 0.35)", en: "Close secant (h = 0.35)" }, desc: { vi: "Độ dốc cát tuyến 0.823 đã áp sát đường tiếp tuyến nét đứt màu xanh.", en: "Secant slope 0.823 nearly hugs the green dashed tangent line." } },
      { ch: "02", title: { vi: "Giới hạn h → 0 (Tiếp tuyến)", en: "Limit h → 0 (Tangent)" }, desc: { vi: "Cát tuyến khớp hoàn toàn vào tiếp tuyến với hệ số góc f'(1) = 0.700.", en: "Secant collapses into the exact tangent line with slope f'(1) = 0.700." } }
    ];
    return makeStepController(ctx, steps, function (i) { setH(i < 0 ? 1.8 : hVals[i]); });
  };

  /* =====================================================================
     6. LEVEL 3: OPTIMIZATION-1D (MVT + Max/Min/Inflection)
     ===================================================================== */
  window.EXPLORE_SCENES["optimization-1d"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Mean Value Theorem, Local Extrema & Inflection Point" : "Định lý Giá trị Trung bình (MVT), Cực trị & Điểm uốn",
      L === "en" ? "Reading f'(x) = 0 (peaks/valleys) and f''(x) sign (concavity) on a cubic curve" : "Đọc cực đại/cực tiểu (f' = 0), điểm uốn (f'' = 0) và tiếp tuyến song song dây cung (MVT)"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 150, oy = 355, sx = 150, sy = 95;
    const fn = function (x) { return 0.35 * Math.pow(x - 2, 3) - 0.9 * (x - 2) + 0.3; };
    const dfn = function (x) { return 1.05 * Math.pow(x - 2, 2) - 0.9; };

    makeAxes(svg, ox, oy, -0.3, 4.5, -1.9, 2.3, sx, sy, "x", "y");
    svg.appendChild(el("path", { d: plotPath(fn, 0.25, 3.85, 100, ox, oy, sx, sy), fill: "none", stroke: "#0f172a", "stroke-width": "3.2" }));

    // Critical points: 1.05*(x-2)^2 = 0.9 => x = 2 ± 0.9258
    const xMax = 2 - 0.9258, xMin = 2 + 0.9258, xInf = 2.0;
    const gMax = el("g", {});
    gMax.appendChild(el("line", { x1: ox + (xMax - 0.6) * sx, y1: oy - fn(xMax) * sy, x2: ox + (xMax + 0.6) * sx, y2: oy - fn(xMax) * sy, stroke: "#e11d48", "stroke-width": "2.4" }));
    gMax.appendChild(el("circle", { cx: ox + xMax * sx, cy: oy - fn(xMax) * sy, r: 7, fill: "#e11d48" }));
    gMax.appendChild(el("text", { x: ox + xMax * sx, y: oy - fn(xMax) * sy - 14, "text-anchor": "middle", fill: "#be123c", "font-size": "13", "font-weight": "700" }, "f'=0, f''<0 (Max)"));

    const gMin = el("g", {});
    gMin.appendChild(el("line", { x1: ox + (xMin - 0.6) * sx, y1: oy - fn(xMin) * sy, x2: ox + (xMin + 0.6) * sx, y2: oy - fn(xMin) * sy, stroke: "#059669", "stroke-width": "2.4" }));
    gMin.appendChild(el("circle", { cx: ox + xMin * sx, cy: oy - fn(xMin) * sy, r: 7, fill: "#059669" }));
    gMin.appendChild(el("text", { x: ox + xMin * sx, y: oy - fn(xMin) * sy + 24, "text-anchor": "middle", fill: "#047857", "font-size": "13", "font-weight": "700" }, "f'=0, f''>0 (Min)"));

    const gInf = el("g", {});
    gInf.appendChild(el("circle", { cx: ox + xInf * sx, cy: oy - fn(xInf) * sy, r: 7.5, fill: "#f59e0b", stroke: "#0f172a", "stroke-width": "1.8" }));
    gInf.appendChild(el("text", { x: ox + xInf * sx + 14, y: oy - fn(xInf) * sy - 8, fill: "#b45309", "font-size": "13", "font-weight": "700" }, "f''=0 (Inflection)"));

    // MVT chord from a=0.5 to b=3.6
    const a = 0.5, b = 3.6, mChord = (fn(b) - fn(a)) / (b - a);
    // Solve 1.05*(c-2)^2 - 0.9 = mChord => c = 2 + sqrt((mChord + 0.9)/1.05)
    const cMvt = 2 + Math.sqrt((mChord + 0.9) / 1.05);
    const gMvt = el("g", {});
    gMvt.appendChild(el("line", { x1: ox + a * sx, y1: oy - fn(a) * sy, x2: ox + b * sx, y2: oy - fn(b) * sy, stroke: "#2563eb", "stroke-width": "2.2", "stroke-dasharray": "6 4" }));
    gMvt.appendChild(el("line", {
      x1: ox + (cMvt - 0.7) * sx, y1: oy - (fn(cMvt) - 0.7 * mChord) * sy,
      x2: ox + (cMvt + 0.65) * sx, y2: oy - (fn(cMvt) + 0.65 * mChord) * sy,
      stroke: "#2563eb", "stroke-width": "2.8"
    }));
    gMvt.appendChild(el("circle", { cx: ox + cMvt * sx, cy: oy - fn(cMvt) * sy, r: 6.5, fill: "#2563eb" }));
    gMvt.appendChild(el("text", { x: ox + cMvt * sx + 12, y: oy - fn(cMvt) * sy + 18, fill: "#1d4ed8", "font-size": "12.5", "font-weight": "700" }, "MVT: f'(c) = m_AB"));

    svg.append(gMax, gMin, gInf, gMvt);

    const steps = [
      { ch: "03", title: { vi: "Cực đại địa phương (f'=0, f''<0)", en: "Local Maximum (f'=0, f''<0)" }, desc: { vi: "Tiếp tuyến nằm ngang trên đỉnh vòm lõm xuống.", en: "Horizontal tangent atop a concave-down dome." } },
      { ch: "03", title: { vi: "Điểm uốn (f'' = 0 đổi dấu)", en: "Inflection Point (f'' = 0)" }, desc: { vi: "Đường cong chuyển từ bề lõm xuống sang bề lồi lên.", en: "Curve switches from concave down to concave up." } },
      { ch: "03", title: { vi: "Cực tiểu địa phương (f'=0, f''>0)", en: "Local Minimum (f'=0, f''>0)" }, desc: { vi: "Tiếp tuyến nằm ngang tại đáy chảo lồi lên.", en: "Horizontal tangent at the bottom of a concave-up bowl." } },
      { ch: "03", title: { vi: "Định lý Giá trị Trung bình (MVT)", en: "Mean Value Theorem (MVT)" }, desc: { vi: "Luôn có điểm c mà tiếp tuyến song song đúng với dây cung nối A và B.", en: "There is always a point c whose tangent is parallel to chord AB." } }
    ];
    const groups = [gMax, gInf, gMin, gMvt];
    return makeStepController(ctx, steps, function (i) {
      groups.forEach(function (g, idx) { g.style.opacity = (i < 0 || i === idx) ? "1" : "0.22"; });
    });
  };

  /* =====================================================================
     7. LEVEL 2: INTEGRALS-SERIES
     ===================================================================== */
  window.EXPLORE_SCENES["integrals-series"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Integrals & Infinite Series: Continuous vs Discrete Accumulation" : "Tích phân & Chuỗi vô hạn: Tích lũy Liên tục và Rời rạc",
      L === "en" ? "Click either mechanism below to animate Riemann Sums / FTC or Taylor Polynomials" : "Bấm vào một trong hai cơ chế bên dưới để mô phỏng Tổng Riemann / FTC hoặc Đa thức Taylor"
    );

    const c1 = makeCard(svg, 46, 108, 418, 232, {
      accent: "#d97706", badge: L === "en" ? "LEVEL 3 · CH. 04–06" : "CẤP 3 · CHƯƠNG 04–06",
      title: L === "en" ? "Riemann Sums & FTC" : "Tổng Riemann & Định lý FTC",
      sub: L === "en" ? "Refining strips n = 4 → 8 → 16 → exact area F(b) − F(a)" : "Chia mịn dải n = 4 → 8 → 16 → diện tích chính xác F(b) − F(a)",
      formula: "d/dx ∫_a^x f(t) dt = f(x)",
      targetId: "riemann-ftc", go: go
    });

    const c2 = makeCard(svg, 496, 108, 418, 232, {
      accent: "#7c3aed", badge: L === "en" ? "LEVEL 3 · CH. 07–08" : "CẤP 3 · CHƯƠNG 07–08",
      title: L === "en" ? "Taylor & Fourier Series" : "Chuỗi Taylor & Fourier",
      sub: L === "en" ? "Higher-order polynomials P₁ → P₃ → P₅ → P₇ hugging sin(x)" : "Đa thức bậc cao P₁ → P₃ → P₅ → P₇ bám sát đường cong sin(x)",
      formula: "f(x) = ∑ [f^(n)(a)/n!] (x−a)^n",
      targetId: "taylor-fourier", go: go
    });

    // Bridge banner: Integral Test & Term-by-term integration
    const bridge = makeCard(svg, 46, 378, 868, 194, {
      accent: "#059669", badge: L === "en" ? "THE BRIDGE BETWEEN ∫ AND ∑" : "CẦU NỐI GIỮA TÍCH PHÂN ∫ VÀ CHUỖI ∑",
      title: L === "en" ? "Integral Test & Term-by-Term Integration" : "Tiêu chuẩn Tích phân & Tích phân từng số hạng",
      sub: L === "en" ? "∑ 1/n^p converges ⇔ ∫₁^∞ dx/x^p converges (p > 1);  ∫ e^(−x²) dx = ∑ (−1)^n x^(2n+1) / [n!(2n+1)]" : "∑ 1/n^p hội tụ ⇔ ∫₁^∞ dx/x^p hội tụ (p > 1);  ∫ e^(−x²) dx = ∑ (−1)^n x^(2n+1) / [n!(2n+1)]",
      formula: "Discrete ∑  ⇄  Continuous ∫"
    });

    const steps = [
      { ch: "04", title: { vi: "Tích phân Riemann", en: "Riemann Integration" }, desc: { vi: "Cộng dồn vô hạn dải mảnh liên tục dx để tìm diện tích và thể tích.", en: "Accumulate infinitesimal continuous strips dx for area and volume." } },
      { ch: "05", title: { vi: "Tích phân suy rộng", en: "Improper Integrals" }, desc: { vi: "Mở rộng cận ra vô cực: ∫₁^∞ 1/x² dx = 1 hữu hạn dù miền dài vô tận.", en: "Extend bounds to infinity: ∫₁^∞ 1/x² dx = 1 is finite over an infinite domain." } },
      { ch: "07", title: { vi: "Tiêu chuẩn Tích phân", en: "The Integral Test" }, desc: { vi: "Dùng tích phân suy rộng để phán quyết sự hội tụ của chuỗi số ∑ a_n.", en: "Use improper integrals to decide convergence of discrete series ∑ a_n." } },
      { ch: "08", title: { vi: "Chuỗi Taylor & Fourier", en: "Taylor & Fourier Series" }, desc: { vi: "Biểu diễn các hàm không có nguyên hàm sơ cấp thành chuỗi lũy thừa dễ tích phân.", en: "Represent non-elementary functions as easily integrable power series." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      c1.style.opacity = (i === 3) ? "0.4" : "1";
      c2.style.opacity = (i === 0 || i === 1) ? "0.4" : "1";
      bridge.style.opacity = (i < 0 || i >= 2) ? "1" : "0.45";
    });
  };

  /* =====================================================================
     8. LEVEL 3: RIEMANN-FTC (Refining Rectangles n = 4 -> 8 -> 16 -> exact)
     ===================================================================== */
  window.EXPLORE_SCENES["riemann-ftc"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Riemann Sums → Exact Area & FTC: f(x) = 0.25x² + 0.6 on [0.5, 3.5]" : "Tổng Riemann → Diện tích chính xác & FTC: f(x) = 0.25x² + 0.6 trên [0.5, 3.5]",
      L === "en" ? "Watch rectangular bars refine until they lock onto the exact integral F(3.5) − F(0.5) = 5.3625" : "Quan sát các cột chữ nhật chia mịn dần cho tới khi khớp đúng tích phân F(3.5) − F(0.5) = 5.3625"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 130, oy = 520, sx = 185, sy = 95;
    const fn = function (x) { return 0.25 * x * x + 0.6; };
    const a = 0.5, b = 3.5, exact = (Math.pow(b, 3) - Math.pow(a, 3)) / 12 + 0.6 * (b - a);

    const barsLayer = el("g", {});
    svg.appendChild(barsLayer);

    makeAxes(svg, ox, oy, -0.2, 4.0, -0.3, 4.2, sx, sy, "x", "y");
    svg.appendChild(el("path", { d: plotPath(fn, 0.1, 3.7, 90, ox, oy, sx, sy), fill: "none", stroke: "#0f172a", "stroke-width": "3.2" }));

    const readout = el("text", { x: 180, y: 150, fill: "#0f172a", "font-size": "16", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    const readout2 = el("text", { x: 180, y: 178, fill: "#059669", "font-size": "14.5", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    svg.append(readout, readout2);

    function drawN(n) {
      barsLayer.innerHTML = "";
      if (n === 0) {
        // Exact shaded area + FTC strip at right edge
        const d = plotPath(fn, a, b, 80, ox, oy, sx, sy) +
          " L " + (ox + b * sx).toFixed(1) + " " + oy +
          " L " + (ox + a * sx).toFixed(1) + " " + oy + " Z";
        barsLayer.appendChild(el("path", { d: d, fill: "rgba(16,185,129,0.28)", stroke: "#059669", "stroke-width": "1.8" }));
        // Highlight thin FTC differential strip f(x) dx
        const sx0 = ox + (b - 0.12) * sx, sw = 0.12 * sx, sh = fn(b - 0.06) * sy;
        barsLayer.appendChild(el("rect", { x: sx0, y: oy - sh, width: sw, height: sh, fill: "rgba(245,158,11,0.65)", stroke: "#d97706", "stroke-width": "1.8" }));
        readout.textContent = "n → ∞  |  Exact ∫ f(x) dx = " + exact.toFixed(4);
        readout2.textContent = "FTC: dA = f(x)·dx  ⇒  A'(x) = f(x)";
        return;
      }
      const dx = (b - a) / n;
      let sum = 0;
      for (let k = 0; k < n; k++) {
        const xm = a + (k + 0.5) * dx;
        const h = fn(xm);
        sum += h * dx;
        barsLayer.appendChild(el("rect", {
          x: ox + (a + k * dx) * sx, y: oy - h * sy, width: dx * sx, height: h * sy,
          fill: "rgba(217,119,6,0.22)", stroke: "#d97706", "stroke-width": n > 12 ? "1" : "1.6"
        }));
      }
      readout.textContent = "n = " + n + "  |  Midpoint S_" + n + " = " + sum.toFixed(4);
      readout2.textContent = "Exact = " + exact.toFixed(4) + "  |  Error = " + Math.abs(sum - exact).toFixed(4);
    }
    drawN(4);

    const nVals = [4, 8, 20, 0];
    const steps = [
      { ch: "04", title: { vi: "Chia thô n = 4 hình chữ nhật", en: "Coarse n = 4 rectangles" }, desc: { vi: "Tổng Riemann điểm giữa S₄ = 5.3156 đã xấp xỉ khá gần diện tích thực.", en: "Midpoint Riemann sum S₄ = 5.3156 already approximates the area." } },
      { ch: "04", title: { vi: "Tăng gấp đôi n = 8", en: "Double to n = 8" }, desc: { vi: "Sai số giảm mạnh 4 lần (O(1/n²)), các cột bám sát đường cong hơn.", en: "Error drops 4× (O(1/n²)) as bars hug the curve tighter." } },
      { ch: "04", title: { vi: "Chia mịn n = 20", en: "Fine n = 20 strips" }, desc: { vi: "S₂₀ = 5.3606 — sai lệch chỉ còn dưới 0.002 so với diện tích chính xác.", en: "S₂₀ = 5.3606 — error is now under 0.002 from the exact integral." } },
      { ch: "04", title: { vi: "Giới hạn n → ∞ & Định lý FTC", en: "Limit n → ∞ & FTC Strip" }, desc: { vi: "Dải vàng mảnh ở mép phải có diện tích dA = f(x)dx ⇒ A'(x) = f(x) ⇒ ∫_a^b f = F(b) − F(a).", en: "The amber right-edge strip has area dA = f(x)dx ⇒ A'(x) = f(x) ⇒ ∫_a^b f = F(b) − F(a)." } }
    ];
    return makeStepController(ctx, steps, function (i) { drawN(i < 0 ? 4 : nVals[i]); });
  };

  /* =====================================================================
     9. LEVEL 3: TAYLOR-FOURIER (P1, P3, P5, P7 hugging sin(x))
     ===================================================================== */
  window.EXPLORE_SCENES["taylor-fourier"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Taylor Polynomials Approximating sin(x) around a = 0" : "Đa thức Taylor xấp xỉ sin(x) quanh tâm a = 0",
      L === "en" ? "Adding higher odd powers extends the hug zone past ±π" : "Thêm từng bậc lẻ mở rộng vùng bám sát đường cong vượt qua ±π"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 480, oy = 340, sx = 100, sy = 115;
    makeAxes(svg, ox, oy, -4.0, 4.0, -1.8, 1.8, sx, sy, "x", "y");

    // True sin(x)
    svg.appendChild(el("path", { d: plotPath(Math.sin, -3.9, 3.9, 140, ox, oy, sx, sy), fill: "none", stroke: "#0f172a", "stroke-width": "3.4" }));

    const polyFn = function (deg) {
      return function (x) {
        let s = x;
        if (deg >= 3) s -= Math.pow(x, 3) / 6;
        if (deg >= 5) s += Math.pow(x, 5) / 120;
        if (deg >= 7) s -= Math.pow(x, 7) / 5040;
        return Math.max(-1.85, Math.min(1.85, s));
      };
    };

    const pPaths = [
      { deg: 1, col: "#e11d48", txt: "P₁(x) = x" },
      { deg: 3, col: "#d97706", txt: "P₃(x) = x − x³/6" },
      { deg: 5, col: "#2563eb", txt: "P₅(x) = x − x³/6 + x⁵/120" },
      { deg: 7, col: "#059669", txt: "P₇(x) = x − x³/6 + x⁵/120 − x⁷/5040" }
    ].map(function (p) {
      const path = el("path", { d: plotPath(polyFn(p.deg), -3.85, 3.85, 140, ox, oy, sx, sy), fill: "none", stroke: p.col, "stroke-width": "2.8", "stroke-dasharray": p.deg === 7 ? "none" : "7 4" });
      svg.appendChild(path);
      return { path: path, col: p.col, txt: p.txt };
    });

    const lbl = el("text", { x: 80, y: 136, fill: "#059669", "font-size": "15", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "sin(x) vs P₁, P₃, P₅, P₇");
    svg.appendChild(lbl);

    const steps = [
      { ch: "08", title: { vi: "Bậc 1: Tiếp tuyến P₁(x) = x", en: "Degree 1: Tangent P₁(x) = x" }, desc: { vi: "Chỉ bám sát sin(x) quanh góc nhỏ |x| < 0.5 rad (xấp xỉ con lắc đơn).", en: "Only accurate for small angles |x| < 0.5 rad (simple pendulum)." } },
      { ch: "08", title: { vi: "Bậc 3: P₃(x) = x − x³/6", en: "Degree 3: P₃(x) = x − x³/6" }, desc: { vi: "Bẻ cong đường thẳng xuống theo độ cong của sóng sin tới tận ±1.6 rad.", en: "Bends the line to match sine's curvature out past ±1.6 rad." } },
      { ch: "08", title: { vi: "Bậc 5: P₅(x)", en: "Degree 5: P₅(x)" }, desc: { vi: "Kéo vùng khớp vượt qua cực trị ±π/2 và tiến sát ±2.5 rad.", en: "Hugs past both peaks ±π/2 and holds tight out to ±2.5 rad." } },
      { ch: "08", title: { vi: "Bậc 7: P₇(x)", en: "Degree 7: P₇(x)" }, desc: { vi: "Ôm trọn hơn một chu kỳ sóng sin(x) từ −π đến +π với sai số cực nhỏ!", en: "Hugs more than a full wave cycle from −π to +π with tiny remainder!" } }
    ];
    return makeStepController(ctx, steps, function (i) {
      pPaths.forEach(function (p, idx) {
        p.path.setAttribute("opacity", (i < 0 || i === idx) ? "1" : "0.15");
      });
      lbl.textContent = i < 0 ? "sin(x) (black) vs P₁, P₃, P₅, P₇" : pPaths[i].txt;
      lbl.setAttribute("fill", i < 0 ? "#0f172a" : pPaths[i].col);
    });
  };

  /* =====================================================================
     10. LEVEL 2: MULTIVARIABLE (4 Sub-Nodes Hub)
     ===================================================================== */
  window.EXPLORE_SCENES["multivariable"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Multivariable & Vector Calculus (Chapters 09–15)" : "Giải tích Nhiều biến & Vector (Chương 09–15)",
      L === "en" ? "Click any of the four ℝⁿ engines below to zoom into its geometric mechanism" : "Bấm vào bất kỳ động cơ ℝⁿ nào bên dưới để phóng sâu vào cơ chế hình học"
    );

    const cards = [
      makeCard(svg, 46, 102, 418, 212, {
        accent: "#2563eb", badge: L === "en" ? "LEVEL 3 · CH. 09–11" : "CẤP 3 · CHƯƠNG 09–11",
        title: L === "en" ? "Gradient ∇f & Chain Rule" : "Gradient ∇f & Quy tắc chuỗi",
        sub: L === "en" ? "Orthogonal to contours · Steepest ascent · Backprop" : "Vuông góc đường đồng mức · Hạ Gradient · Backprop",
        formula: "D_u f = ∇f · u  |  θ ← θ − η∇L",
        targetId: "gradient-tangent", go: go
      }),
      makeCard(svg, 496, 102, 418, 212, {
        accent: "#e11d48", badge: L === "en" ? "LEVEL 3 · CH. 12" : "CẤP 3 · CHƯƠNG 12",
        title: L === "en" ? "Hessian & Lagrange Multipliers" : "Ma trận Hessian & Nhân tử Lagrange",
        sub: L === "en" ? "Saddle vs Minimum · Constrained tangency ∇f = λ∇g" : "Điểm yên ngựa vs Cực tiểu · Tiếp xúc ràng buộc ∇f = λ∇g",
        formula: "∇f = λ∇g  |  D = f_xx f_yy − f_xy²",
        targetId: "hessian-lagrange", go: go
      }),
      makeCard(svg, 46, 352, 418, 212, {
        accent: "#d97706", badge: L === "en" ? "LEVEL 3 · CH. 13" : "CẤP 3 · CHƯƠNG 13",
        title: L === "en" ? "Multiple Integrals & Jacobian" : "Tích phân bội & Định thức Jacobian",
        sub: L === "en" ? "Fubini iterated integrals · Polar/Spherical |det J|" : "Tích phân lặp Fubini · Co giãn diện tích/thể tích |det J|",
        formula: "dA = r dr dθ  |  dV = |det J| du dv dw",
        targetId: "multiple-jacobian", go: go
      }),
      makeCard(svg, 496, 352, 418, 212, {
        accent: "#059669", badge: L === "en" ? "LEVEL 3 → 4 · CH. 14–15" : "CẤP 3 → 4 · CHƯƠNG 14–15",
        title: L === "en" ? "Vector Fields & Green–Stokes–Gauss" : "Trường Vector & Green–Stokes–Gauss",
        sub: L === "en" ? "Divergence, Curl, Flux, Circulation → Stokes Unification" : "Div, Curl, Thông lượng, Lưu thông → Hợp nhất Stokes",
        formula: "∮ F·dr = ∬ (∇×F)·dS  |  ∬ F·dS = ∭ (∇·F)dV",
        targetId: "vector-stokes", go: go
      })
    ];

    const steps = [
      { ch: "11", title: { vi: "Đạo hàm nhiều biến → Gradient", en: "Multivariable Derivative → Gradient" }, desc: { vi: "Tổng quát tiếp tuyến thành siêu phẳng tiếp xúc và mũi tên dốc nhất ∇f.", en: "Generalize tangents into tangent hyperplanes and steepest-ascent vector ∇f." } },
      { ch: "12", title: { vi: "Tối ưu nhiều chiều", en: "Multivariable Optimization" }, desc: { vi: "Dùng ma trận Hessian phân loại cực trị và Nhân tử Lagrange xử lý ràng buộc.", en: "Use Hessian for curvature classification and Lagrange for constraints." } },
      { ch: "13", title: { vi: "Đổi biến bằng Jacobian", en: "Change of Variables via Jacobian" }, desc: { vi: "Uốn miền cong thành hình hộp đơn giản nhờ hệ số co giãn |det J|.", en: "Straighten curved domains into simple boxes using scaling factor |det J|." } },
      { ch: "15", title: { vi: "Đỉnh cao Giải tích Vector", en: "Summit of Vector Calculus" }, desc: { vi: "Nối div và curl bên trong miền với thông lượng và lưu thông trên biên.", en: "Connect interior div and curl with boundary flux and circulation." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      cards.forEach(function (c, idx) { c.style.opacity = (i < 0 || i === idx) ? "1" : "0.38"; });
    });
  };

  /* =====================================================================
     11. LEVEL 3: GRADIENT-TANGENT (Contours + Orthogonal ∇f + Descent)
     ===================================================================== */
  window.EXPLORE_SCENES["gradient-tangent"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Contour Map of f(x, y) = x² + 2y², Gradient ∇f & Steepest Descent" : "Đường đồng mức f(x, y) = x² + 2y², Gradient ∇f & Hạ Gradient",
      L === "en" ? "∇f is always perpendicular to level curves; −∇f steers straight toward the valley minimum" : "∇f luôn vuông góc với đường đồng mức; bước −η∇f dẫn thẳng về đáy thung lũng"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const cx = 480, cy = 340;
    // Elliptical contours x^2 + 2y^2 = c
    [45, 90, 145, 205, 270].forEach(function (rx, k) {
      svg.appendChild(el("ellipse", { cx: cx, cy: cy, rx: rx, ry: rx / Math.SQRT2, fill: k === 0 ? "rgba(16,185,129,0.12)" : "none", stroke: "#94a3b8", "stroke-width": "1.5" }));
    });
    svg.appendChild(el("circle", { cx: cx, cy: cy, r: 5.5, fill: "#059669" }));
    svg.appendChild(el("text", { x: cx + 10, y: cy + 5, fill: "#047857", "font-size": "13", "font-weight": "700" }, "Min (0,0)"));

    // Descent trajectory points
    const pts = [
      { x: 700, y: 200 }, { x: 615, y: 270 }, { x: 545, y: 312 }, { x: 495, y: 334 }
    ];
    const pathEls = [];
    for (let k = 0; k < pts.length; k++) {
      const p = pts[k];
      const g = el("g", {});
      // Gradient outward arrow ∇f = (2(x-cx), 4(y-cy)) normalized
      const dx = p.x - cx, dy = 2 * (p.y - cy);
      const len = Math.hypot(dx, dy) || 1;
      const gx = (dx / len) * 58, gy = (dy / len) * 58;
      g.appendChild(el("line", { x1: p.x, y1: p.y, x2: p.x + gx, y2: p.y + gy, stroke: "#e11d48", "stroke-width": "2.6", "marker-end": "url(#arr-rose)" }));
      if (k === 0) g.appendChild(el("text", { x: p.x + gx + 8, y: p.y + gy, fill: "#be123c", "font-size": "13.5", "font-weight": "700" }, "+∇f"));
      if (k < pts.length - 1) {
        g.appendChild(el("line", { x1: p.x, y1: p.y, x2: pts[k + 1].x, y2: pts[k + 1].y, stroke: "#2563eb", "stroke-width": "3", "marker-end": "url(#arr-blue)" }));
      }
      g.appendChild(el("circle", { cx: p.x, cy: p.y, r: 6.5, fill: "#2563eb", stroke: "#ffffff", "stroke-width": "1.8" }));
      g.appendChild(el("text", { x: p.x - 16, y: p.y - 12, fill: "#1e293b", "font-size": "12.5", "font-weight": "700" }, "x" + k));
      svg.appendChild(g);
      pathEls.push(g);
    }

    const steps = [
      { ch: "11", title: { vi: "Điểm khởi đầu x₀ & +∇f", en: "Start x₀ & +∇f" }, desc: { vi: "Mũi tên đỏ +∇f vuông góc với elip đồng mức và chỉ hướng tăng nhanh nhất.", en: "Red arrow +∇f is orthogonal to the contour ellipse, pointing strictly uphill." } },
      { ch: "11", title: { vi: "Bước Hạ Gradient 1 (x₀ → x₁)", en: "Gradient Step 1 (x₀ → x₁)" }, desc: { vi: "Đi ngược hướng −η∇f giúp hạ nhanh xuống đường đồng mức thấp hơn.", en: "Stepping along −η∇f drops rapidly to a lower elevation contour." } },
      { ch: "11", title: { vi: "Bước Hạ Gradient 2 (x₁ → x₂)", en: "Gradient Step 2 (x₁ → x₂)" }, desc: { vi: "Càng gần đáy, độ lớn ‖∇f‖ càng nhỏ lại, bước đi tự động dịu dần.", en: "Near the valley, ‖∇f‖ shrinks and steps naturally become gentler." } },
      { ch: "11", title: { vi: "Hội tụ về đáy cực tiểu", en: "Convergence to Minimum" }, desc: { vi: "Tại đáy thung lũng, ∇f = 0 — nền tảng trực tiếp của huấn luyện mạng nơ-ron.", en: "At the bottom, ∇f = 0 — the direct core of neural-network training." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      pathEls.forEach(function (g, idx) { g.style.opacity = (i < 0 || idx <= i) ? "1" : "0.18"; });
    });
  };

  /* =====================================================================
     12. LEVEL 3: HESSIAN-LAGRANGE (Expanding Contours Kissing Constraint)
     ===================================================================== */
  window.EXPLORE_SCENES["hessian-lagrange"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Lagrange Multipliers: min f(x, y) = x² + y² subject to x + y = c" : "Nhân tử Lagrange: min f(x, y) = x² + y² với ràng buộc x + y = c",
      L === "en" ? "Expand f-contours until they kiss the constraint line g(x, y) = c: at tangency, ∇f = λ∇g" : "Nở rộng vòng tròn f cho tới khi chạm tiếp tuyến đường ràng buộc g: ngay điểm chạm, ∇f = λ∇g"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 872, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const ox = 280, oy = 460;
    makeAxes(svg, ox, oy, -1.2, 4.4, -0.7, 3.0, 110, 110, "x", "y");

    // Constraint line x + y = 2.6 (in pixel: from (0, 2.6) to (2.6, 0))
    const cLine = el("line", { x1: ox - 40, y1: oy - 326, x2: ox + 340, y2: oy + 54, stroke: "#2563eb", "stroke-width": "3.2" });
    svg.appendChild(cLine);
    svg.appendChild(el("text", { x: ox + 295, y: oy - 24, fill: "#1d4ed8", "font-size": "14", "font-weight": "700" }, "g(x,y) = x + y = c"));

    // Tangency point is (1.3, 1.3), distance = 1.3 * sqrt(2) * 110 = 202.2 px
    const rOpt = 1.3 * Math.SQRT2 * 110;
    const dynCircle = el("circle", { cx: ox, cy: oy, r: 90, fill: "rgba(16,185,129,0.12)", stroke: "#059669", "stroke-width": "2.8" });
    svg.appendChild(dynCircle);

    const tx = ox + 1.3 * 110, ty = oy - 1.3 * 110;
    const gTan = el("g", {});
    gTan.appendChild(el("circle", { cx: tx, cy: ty, r: 7.5, fill: "#e11d48", stroke: "#ffffff", "stroke-width": "2" }));
    gTan.appendChild(el("line", { x1: tx, y1: ty, x2: tx + 68, y2: ty - 68, stroke: "#e11d48", "stroke-width": "3", "marker-end": "url(#arr-rose)" }));
    gTan.appendChild(el("line", { x1: tx, y1: ty, x2: tx + 46, y2: ty - 46, stroke: "#2563eb", "stroke-width": "2.6", "marker-end": "url(#arr-blue)" }));
    gTan.appendChild(el("text", { x: tx + 76, y: ty - 66, fill: "#be123c", "font-size": "14.5", "font-weight": "700" }, "∇f = λ∇g"));
    svg.appendChild(gTan);

    const status = el("text", { x: 590, y: 150, fill: "#0f172a", "font-size": "15", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    svg.appendChild(status);

    const radii = [110, rOpt, 255, rOpt];
    function setR(r, showGrad) {
      dynCircle.setAttribute("r", r.toFixed(1));
      dynCircle.setAttribute("stroke", Math.abs(r - rOpt) < 2 ? "#059669" : "#d97706");
      gTan.style.opacity = showGrad ? "1" : "0.15";
      if (r < rOpt - 5) status.textContent = L === "en" ? "Too small: misses g(x,y) = c" : "Quá nhỏ: chưa chạm g(x,y) = c";
      else if (r > rOpt + 5) status.textContent = L === "en" ? "Cuts g: can still lower f!" : "Cắt ngang g: vẫn giảm f được!";
      else status.textContent = L === "en" ? "Tangent! Optimum: ∇f = λ∇g" : "Tiếp xúc! Tối ưu: ∇f = λ∇g";
    }
    setR(rOpt, true);

    const steps = [
      { ch: "12", title: { vi: "Vòng tròn quá nhỏ", en: "Contour too small" }, desc: { vi: "Không có điểm nào thỏa mãn đồng thời vòng tròn nhỏ và đường ràng buộc g.", en: "No point satisfies both this small level curve and the constraint g." } },
      { ch: "12", title: { vi: "Khoảnh khắc vừa chạm tiếp tuyến", en: "Exact tangency point" }, desc: { vi: "Vòng tròn nhỏ nhất chạm g chính là cực tiểu có ràng buộc; ∇f và ∇g cùng phương!", en: "The smallest circle kissing g gives the constrained minimum; ∇f ∥ ∇g!" } },
      { ch: "12", title: { vi: "Vòng tròn quá lớn (cắt ngang g)", en: "Overshot contour (crosses g)" }, desc: { vi: "Khi đường đồng mức cắt ngang g, ta vẫn trượt dọc g để hạ f xuống thấp hơn.", en: "Crossing g means sliding along g still decreases f — not optimal." } },
      { ch: "12", title: { vi: "Hệ phương trình Lagrange", en: "Lagrange System" }, desc: { vi: "Giải ∇f = λ∇g và g = c tìm chính xác điểm tối ưu và giá bóng λ = df*/dc.", en: "Solving ∇f = λ∇g and g = c gives the optimum and shadow price λ = df*/dc." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      if (i < 0) setR(rOpt, true);
      else setR(radii[i], i === 1 || i === 3);
    });
  };

  /* =====================================================================
     13. LEVEL 3: MULTIPLE-JACOBIAN (Polar Transformation dr dθ -> r dr dθ)
     ===================================================================== */
  window.EXPLORE_SCENES["multiple-jacobian"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Change of Variables: Polar Jacobian dA = r · dr dθ" : "Đổi biến Tích phân bội: Định thức Jacobian cực dA = r · dr dθ",
      L === "en" ? "Left: uniform rectangle in (r, θ) space  →  Right: stretched curved sector in (x, y) plane" : "Trái: ô chữ nhật đều trong miền (r, θ)  →  Phải: mảnh quạt bị uốn giãn trong mặt phẳng (x, y)"
    );

    // Left panel: (r, θ) space
    svg.appendChild(el("rect", { x: 40, y: 92, width: 390, height: 484, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    svg.appendChild(el("text", { x: 64, y: 126, fill: "#1d4ed8", "font-size": "15", "font-weight": "700" }, "(r, θ) Parameter Box"));
    makeAxes(svg, 95, 515, -0.1, 2.7, -0.1, 3.1, 105, 110, "r", "θ");

    // Right panel: (x, y) space
    svg.appendChild(el("rect", { x: 520, y: 92, width: 400, height: 484, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    svg.appendChild(el("text", { x: 544, y: 126, fill: "#059669", "font-size": "15", "font-weight": "700" }, "(x, y) = (r cos θ, r sin θ)"));
    makeAxes(svg, 575, 515, -0.1, 2.9, -0.1, 3.1, 105, 110, "x", "y");

    // Mapping arrow
    svg.appendChild(el("line", { x1: 438, y1: 330, x2: 510, y2: 330, stroke: "#d97706", "stroke-width": "3", "marker-end": "url(#arr-amber)" }));
    svg.appendChild(el("text", { x: 475, y: 314, "text-anchor": "middle", fill: "#b45309", "font-size": "13.5", "font-weight": "700" }, "T(r,θ)"));

    // Draw grid + highlighted patch
    const boxEl = el("rect", { fill: "rgba(37,99,235,0.28)", stroke: "#2563eb", "stroke-width": "2.4" });
    const secEl = el("path", { fill: "rgba(16,185,129,0.28)", stroke: "#059669", "stroke-width": "2.4" });
    const infoTxt = el("text", { x: 544, y: 154, fill: "#0f172a", "font-size": "13.5", "font-weight": "700", "font-family": "ui-monospace, monospace" }, "");
    svg.append(boxEl, secEl, infoTxt);

    function showPatch(r0, dr, th0, dth) {
      boxEl.setAttribute("x", 95 + r0 * 105);
      boxEl.setAttribute("y", 515 - (th0 + dth) * 180);
      boxEl.setAttribute("width", dr * 105);
      boxEl.setAttribute("height", dth * 180);

      // Curved sector path in (x,y)
      const R1 = r0 * 105, R2 = (r0 + dr) * 105;
      const ox2 = 575, oy2 = 515;
      const p1x = ox2 + R1 * Math.cos(th0), p1y = oy2 - R1 * Math.sin(th0);
      const p2x = ox2 + R2 * Math.cos(th0), p2y = oy2 - R2 * Math.sin(th0);
      const p3x = ox2 + R2 * Math.cos(th0 + dth), p3y = oy2 - R2 * Math.sin(th0 + dth);
      const p4x = ox2 + R1 * Math.cos(th0 + dth), p4y = oy2 - R1 * Math.sin(th0 + dth);
      const d = "M " + p1x.toFixed(1) + " " + p1y.toFixed(1) +
        " L " + p2x.toFixed(1) + " " + p2y.toFixed(1) +
        " A " + R2.toFixed(1) + " " + R2.toFixed(1) + " 0 0 0 " + p3x.toFixed(1) + " " + p3y.toFixed(1) +
        " L " + p4x.toFixed(1) + " " + p4y.toFixed(1) +
        " A " + R1.toFixed(1) + " " + R1.toFixed(1) + " 0 0 1 " + p1x.toFixed(1) + " " + p1y.toFixed(1) + " Z";
      secEl.setAttribute("d", d);
      const rMid = r0 + dr / 2;
      infoTxt.textContent = "r = " + rMid.toFixed(2) + "  ⇒  |det J| = r = " + rMid.toFixed(2) + "×";
    }
    showPatch(1.5, 0.45, 0.45, 0.45);

    const patches = [
      [0.45, 0.45, 0.45, 0.45],
      [1.20, 0.45, 0.45, 0.45],
      [2.05, 0.45, 0.45, 0.45],
      [1.50, 0.45, 0.85, 0.45]
    ];
    const steps = [
      { ch: "13", title: { vi: "Gần gốc tọa độ (r nhỏ)", en: "Near origin (small r)" }, desc: { vi: "Cùng ô dr·dθ nhưng diện tích mảnh quạt bên phải co nhỏ vì |det J| = r ≈ 0.68.", en: "Same dr·dθ box maps to a tiny sector since |det J| = r ≈ 0.68." } },
      { ch: "13", title: { vi: "Bán kính trung bình (r ≈ 1.43)", en: "Mid radius (r ≈ 1.43)" }, desc: { vi: "Cung tròn mở rộng tỷ lệ thuận với r: chiều dài cung là r·dθ.", en: "Arc length stretches proportionally to r: arc width equals r·dθ." } },
      { ch: "13", title: { vi: "Xa gốc tọa độ (r ≈ 2.28)", en: "Far from origin (r ≈ 2.28)" }, desc: { vi: "Cùng kích thước ô (dr, dθ), diện tích thực phóng to hơn 3 lần so với gần gốc!", en: "Identical (dr, dθ) box inflates over 3× larger in area!" } },
      { ch: "13", title: { vi: "Hệ số Jacobian |det J| = r", en: "Jacobian factor |det J| = r" }, desc: { vi: "Nhân thêm r bù chính xác độ kéo giãn diện tích: ∬ f(x,y) dx dy = ∬ f(r,θ) r dr dθ.", en: "Multiplying by r compensates exact stretching: ∬ f dx dy = ∬ f r dr dθ." } }
    ];
    return makeStepController(ctx, steps, function (i) {
      const p = i < 0 ? [1.5, 0.45, 0.45, 0.45] : patches[i];
      showPatch(p[0], p[1], p[2], p[3]);
    });
  };

  /* =====================================================================
     14. LEVEL 3: VECTOR-STOKES (Swirl Vector Field + Clickable Zoom to Level 4)
     ===================================================================== */
  window.EXPLORE_SCENES["vector-stokes"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Vector Field F(x, y) = (−y, x): Curl Inside & Circulation on ∂D" : "Trường Vector F(x, y) = (−y, x): Độ xoáy bên trong & Lưu thông trên biên ∂D",
      L === "en" ? "Green & Stokes equate total microscopic spin inside to the macroscopic loop integral around ∂D" : "Định lý Green & Stokes nối tổng độ xoáy vi mô bên trong với tích phân vòng trên đường biên ∂D"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 560, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));
    const cx = 324, cy = 334;

    // Boundary circle ∂D
    const bnd = el("circle", { cx: cx, cy: cy, r: 175, fill: "rgba(16,185,129,0.09)", stroke: "#059669", "stroke-width": "3.4", "stroke-dasharray": "10 6" });
    svg.appendChild(bnd);

    // Swirl vector arrows
    const vecLayer = el("g", {});
    for (let gx = -2; gx <= 2; gx++) {
      for (let gy = -2; gy <= 2; gy++) {
        if (gx === 0 && gy === 0) continue;
        const px = cx + gx * 68, py = cy + gy * 68;
        const vx = -gy, vy = gx;
        const len = Math.hypot(vx, vy) || 1;
        const sc = 26;
        vecLayer.appendChild(el("line", {
          x1: px - (vx / len) * 10, y1: py - (vy / len) * 10,
          x2: px + (vx / len) * sc, y2: py + (vy / len) * sc,
          stroke: "#2563eb", "stroke-width": "2.2", "marker-end": "url(#arr-blue)"
        }));
      }
    }
    svg.appendChild(vecLayer);

    // Tiny paddlewheel at center showing positive curl = 2
    const wheel = el("g", {});
    wheel.appendChild(el("circle", { cx: cx, cy: cy, r: 22, fill: "rgba(225,29,72,0.14)", stroke: "#e11d48", "stroke-width": "2.2" }));
    wheel.appendChild(el("text", { x: cx, y: cy + 5, "text-anchor": "middle", fill: "#be123c", "font-size": "13", "font-weight": "700" }, "curl=2"));
    svg.appendChild(wheel);

    // Clickable Level 4 card on the right
    makeCard(svg, 630, 88, 286, 224, {
      fill: "#0f172a", stroke: "#10b981", sw: "2.5", dark: true,
      badge: L === "en" ? "LEVEL 4 · GRAND SUMMIT" : "CẤP 4 · ĐỈNH CAO HỢP NHẤT",
      title: L === "en" ? "Stokes Unification" : "Hợp nhất Stokes",
      sub: L === "en" ? "See interior walls cancel to leave ∂Ω" : "Xem vách ngăn nội miền tự triệt tiêu",
      formula: "∫∂Ω ω = ∫Ω dω",
      targetId: "stokes-unification", go: go
    });

    makeCard(svg, 630, 336, 286, 244, {
      accent: "#2563eb", badge: L === "en" ? "TWO LOCAL OPERATORS" : "HAI TOÁN TỬ ĐỊA PHƯƠNG",
      title: L === "en" ? "Div & Curl" : "Độ phân kỳ & Độ xoáy",
      sub: L === "en" ? "∇·F measures source/sink flux; ∇×F measures local spin" : "∇·F đo nguồn/rò thông lượng; ∇×F đo độ xoáy cục bộ",
      formula: "div(curl F) = 0  |  curl(∇f) = 0"
    });

    const steps = [
      { ch: "14", title: { vi: "Trường vector xoáy F = (−y, x)", en: "Swirl vector field F = (−y, x)" }, desc: { vi: "Tại mọi điểm, mũi tên dòng chảy xoay ngược chiều kim đồng hồ quanh tâm.", en: "At every point, flow arrows circulate counterclockwise around the center." } },
      { ch: "15", title: { vi: "Độ xoáy vi mô (Curl = 2)", en: "Microscopic Curl (= 2)" }, desc: { vi: "Một bánh xe guồng nhỏ đặt ở bất kỳ đâu trong miền đều quay đều với curl = 2.", en: "A tiny paddlewheel placed anywhere spins with constant curl = 2." } },
      { ch: "15", title: { vi: "Lưu thông dọc biên ∂D", en: "Circulation around ∂D" }, desc: { vi: "Định lý Green/Stokes: ∮∂D F·dr = ∬D (curl F) dA = 2 · (πR²).", en: "Green/Stokes: ∮∂D F·dr = ∬D (curl F) dA = 2 · (πR²)." } },
      { ch: "15", title: { vi: "Phóng lên Cấp 4: Hợp nhất Stokes", en: "Zoom to Level 4: Stokes Unification" }, desc: { vi: "Bấm thẻ tối 'Hợp nhất Stokes ↗' bên phải để xem cơ chế triệt tiêu cạnh chung!", en: "Click the dark 'Stokes Unification ↗' card to watch interior edge cancellation!" } }
    ];
    return makeStepController(ctx, steps, function (i) {
      vecLayer.style.opacity = (i === 2) ? "0.3" : "1";
      wheel.style.opacity = (i < 0 || i === 1) ? "1" : "0.35";
      bnd.setAttribute("stroke-width", i === 2 ? "5" : "3.2");
    });
  };

  /* =====================================================================
     15. LEVEL 4: STOKES-UNIFICATION (Interior Edge Cancellation Grid!)
     ===================================================================== */
  window.EXPLORE_SCENES["stokes-unification"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang;
    addDefs(svg);
    addHeader(svg,
      L === "en" ? "Generalized Stokes: ∫∂Ω ω = ∫Ω dω — Interior Edge Cancellation" : "Công thức Stokes Tổng quát: ∫∂Ω ω = ∫Ω dω — Triệt tiêu Cạnh Chung Nội Miền",
      L === "en" ? "Opposite arrows on every shared interior wall cancel to zero, leaving only the outer boundary ∂Ω" : "Mọi mũi tên ngược chiều trên vách ngăn chung tự triệt tiêu về 0, chỉ còn lại đường biên ngoài cùng ∂Ω"
    );

    svg.appendChild(el("rect", { x: 44, y: 88, width: 556, height: 492, rx: 14, fill: "#ffffff", stroke: "#cbd5e1", "stroke-width": "1.8" }));

    const x0 = 112, y0 = 148, cell = 105, cols = 4, rows = 3;
    const microLoops = el("g", {});
    const sharedWalls = el("g", {});
    const outerBnd = el("g", {});

    // Draw 4x3 cells with counterclockwise micro-loops
    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const cx = x0 + c * cell, cy = y0 + r * cell;
        microLoops.appendChild(el("rect", { x: cx + 8, y: cy + 8, width: cell - 16, height: cell - 16, rx: 10, fill: "rgba(37,99,235,0.08)", stroke: "#2563eb", "stroke-width": "1.8", "stroke-dasharray": "5 4" }));
        microLoops.appendChild(el("text", { x: cx + cell / 2, y: cy + cell / 2 + 5, "text-anchor": "middle", fill: "#1d4ed8", "font-size": "14", "font-weight": "700" }, "↺ dω"));
      }
    }

    // Shared interior edges with opposing red arrows (cancel!)
    for (let r = 0; r < rows; r++) {
      for (let c = 1; c < cols; c++) {
        const vx = x0 + c * cell, vy = y0 + r * cell;
        sharedWalls.appendChild(el("line", { x1: vx - 4, y1: vy + 18, x2: vx - 4, y2: vy + cell - 18, stroke: "#e11d48", "stroke-width": "2.2", "marker-end": "url(#arr-rose)" }));
        sharedWalls.appendChild(el("line", { x1: vx + 4, y1: vy + cell - 18, x2: vx + 4, y2: vy + 18, stroke: "#e11d48", "stroke-width": "2.2", "marker-end": "url(#arr-rose)" }));
      }
    }
    for (let r = 1; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const hx = x0 + c * cell, hy = y0 + r * cell;
        sharedWalls.appendChild(el("line", { x1: hx + 18, y1: hy - 4, x2: hx + cell - 18, y2: hy - 4, stroke: "#e11d48", "stroke-width": "2.2", "marker-end": "url(#arr-rose)" }));
        sharedWalls.appendChild(el("line", { x1: hx + cell - 18, y1: hy + 4, x2: hx + 18, y2: hy + 4, stroke: "#e11d48", "stroke-width": "2.2", "marker-end": "url(#arr-rose)" }));
      }
    }

    // Surviving outer boundary ∂Ω (bright emerald)
    const W = cols * cell, H = rows * cell;
    outerBnd.appendChild(el("rect", { x: x0, y: y0, width: W, height: H, rx: 8, fill: "none", stroke: "#059669", "stroke-width": "4.5" }));
    // Boundary orientation arrows (CCW)
    outerBnd.appendChild(el("line", { x1: x0 + W * 0.35, y1: y0 + H, x2: x0 + W * 0.65, y2: y0 + H, stroke: "#059669", "stroke-width": "4", "marker-end": "url(#arr-emerald)" }));
    outerBnd.appendChild(el("line", { x1: x0 + W, y1: y0 + H * 0.65, x2: x0 + W, y2: y0 + H * 0.35, stroke: "#059669", "stroke-width": "4", "marker-end": "url(#arr-emerald)" }));
    outerBnd.appendChild(el("line", { x1: x0 + W * 0.65, y1: y0, x2: x0 + W * 0.35, y2: y0, stroke: "#059669", "stroke-width": "4", "marker-end": "url(#arr-emerald)" }));
    outerBnd.appendChild(el("line", { x1: x0, y1: y0 + H * 0.35, x2: x0, y2: y0 + H * 0.65, stroke: "#059669", "stroke-width": "4", "marker-end": "url(#arr-emerald)" }));
    outerBnd.appendChild(el("text", { x: x0 + W / 2, y: y0 + H + 38, "text-anchor": "middle", fill: "#047857", "font-size": "16", "font-weight": "800" }, "∂Ω :  ∫∂Ω ω = ∫Ω dω"));

    svg.append(microLoops, sharedWalls, outerBnd);

    // Right side summary table of the 4 theorems
    const thms = [
      { y: 96, dim: "1D", name: "Newton–Leibniz (FTC)", eq: "∫_a^b f' dx = f(b) − f(a)", col: "#2563eb" },
      { y: 214, dim: "2D", name: "Green's Theorem", eq: "∬_D (Q_x − P_y) dA = ∮_∂D F·dr", col: "#059669" },
      { y: "332", dim: "2D in ℝ³", name: "Classical Stokes", eq: "∬_S (∇×F)·dS = ∮_∂S F·dr", col: "#d97706" },
      { y: 450, dim: "3D", name: "Gauss Divergence", eq: "∭_V (∇·F) dV = ∬_∂V F·dS", col: "#7c3aed" }
    ];
    thms.forEach(function (t) {
      makeCard(svg, 624, Number(t.y), 292, 100, {
        accent: t.col, badge: t.dim, title: t.name, titleSize: "14.5", formula: t.eq
      });
    });

    const steps = [
      { ch: "15", title: { vi: "Chia miền Ω thành vô số ô nhỏ", en: "Tile Ω into micro-cells" }, desc: { vi: "Mỗi ô mang một vòng biến thiên vi phân cục bộ dω ngược chiều kim đồng hồ.", en: "Each micro-cell carries a counterclockwise local differential loop dω." } },
      { ch: "15", title: { vi: "Cặp mũi tên ngược chiều ở vách chung", en: "Opposing arrows on shared walls" }, desc: { vi: "Trên mọi vách ngăn nội miền (màu đỏ), hai ô kề nhau đi ngược chiều nên triệt tiêu về 0!", en: "On every interior wall (red), adjacent cells travel in opposite directions and cancel to 0!" } },
      { ch: "15", title: { vi: "Chỉ còn đường biên ngoài cùng ∂Ω", en: "Only outer boundary ∂Ω survives" }, desc: { vi: "Các cạnh ngoài cùng (màu xanh) không có ô hàng xóm triệt tiêu ⇒ tạo thành ∫∂Ω ω.", en: "Outer edges (green) have no neighbor to cancel them ⇒ surviving as ∫∂Ω ω." } },
      { ch: "15", title: { vi: "Một công thức cho cả 4 định lý", en: "One formula for all 4 theorems" }, desc: { vi: "FTC (1D), Green (2D), Stokes (mặt 3D) và Gauss (khối 3D) đều là ∫∂Ω ω = ∫Ω dω!", en: "FTC (1D), Green (2D), Stokes (surface) and Gauss (3D) are all ∫∂Ω ω = ∫Ω dω!" } }
    ];
    return makeStepController(ctx, steps, function (i) {
      microLoops.style.opacity = (i === 2) ? "0.22" : "1";
      sharedWalls.style.opacity = (i === 0 || i === 2) ? "0.15" : "1";
      outerBnd.style.opacity = (i === 0 || i === 1) ? "0.25" : "1";
    });
  };
})();
