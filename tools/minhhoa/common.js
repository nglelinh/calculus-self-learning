// Shared helpers, inlined into every Minh hoạ page by build.py.
const $ = s => document.querySelector(s);
const el = id => document.getElementById(id);
const num = id => +el(id).value;
const str = id => el(id).value;
const C = {blue:'#2b6cb0', red:'#c53030', green:'#2f855a', orange:'#dd6b20', purple:'#6b46c1', gray:'#718096', teal:'#319795', ink:'#1f2933'};
// Decimal mark: comma on Vietnamese pages, point on the English (-en) copies.
const DEC = document.documentElement.lang === 'en' ? '.' : ',';
function fmt(x, d = 3) {
  if (x === undefined || x === null || Number.isNaN(x)) return '—';
  if (!isFinite(x)) return x > 0 ? '∞' : '−∞';
  if (Math.abs(x) >= 1e6 || (Math.abs(x) < 1e-4 && x !== 0)) return x.toExponential(2).replace('-', '−').replace('.', DEC);
  let s = (+x).toFixed(d);
  if (s.indexOf('.') >= 0) s = s.replace(/0+$/, '').replace(/\.$/, '');
  if (s === '-0') s = '0';
  return s.replace('-', '−').replace('.', DEC);
}
// Bind every input/select/button change to update(); fill <output id="X_v"> with the value of #X.
function ui(update) {
  const sync = () => document.querySelectorAll('input[type=range]').forEach(r => {
    const o = el(r.id + '_v'); if (o) o.textContent = r.dataset.fmt === 'pi' ? fmt(+r.value / Math.PI, 2) + 'π' : fmt(+r.value, +(r.dataset.d || 2));
  });
  document.querySelectorAll('input,select').forEach(e => e.addEventListener('input', () => { sync(); update(); }));
  window.addEventListener('resize', () => update());
  sync(); update();
}
function niceStep(range, target) {
  const raw = range / target, p = Math.pow(10, Math.floor(Math.log10(raw))), m = raw / p;
  return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * p;
}
class Plot {
  constructor(canvas, o = {}) {
    this.c = typeof canvas === 'string' ? el(canvas) : canvas; this.ctx = this.c.getContext('2d');
    Object.assign(this, {xmin: -5, xmax: 5, ymin: -5, ymax: 5, equal: false, xlabel: 'x', ylabel: 'y', axes: true}, o);
    this.vx = [this.xmin, this.xmax, this.ymin, this.ymax];
  }
  view(xmin, xmax, ymin, ymax) { this.vx = [xmin, xmax, ymin, ymax]; }
  begin() {
    const r = this.c.getBoundingClientRect(), d = window.devicePixelRatio || 1;
    this.W = Math.max(50, r.width); this.H = Math.max(50, r.height);
    if (this.c.width !== Math.round(this.W * d) || this.c.height !== Math.round(this.H * d)) { this.c.width = Math.round(this.W * d); this.c.height = Math.round(this.H * d); }
    this.ctx.setTransform(d, 0, 0, d, 0, 0);
    let [xmin, xmax, ymin, ymax] = this.vx;
    if (this.equal) { // same scale on both axes
      const sx = this.W / (xmax - xmin), sy = this.H / (ymax - ymin), s = Math.min(sx, sy);
      const cx = (xmin + xmax) / 2, cy = (ymin + ymax) / 2, hw = this.W / s / 2, hh = this.H / s / 2;
      xmin = cx - hw; xmax = cx + hw; ymin = cy - hh; ymax = cy + hh;
    }
    Object.assign(this, {xmin, xmax, ymin, ymax});
    this.ctx.clearRect(0, 0, this.W, this.H);
    if (this.axes) this.grid();
    return this;
  }
  X(x) { return (x - this.xmin) / (this.xmax - this.xmin) * this.W; }
  Y(y) { return this.H - (y - this.ymin) / (this.ymax - this.ymin) * this.H; }
  ix(px) { return this.xmin + px / this.W * (this.xmax - this.xmin); }
  iy(py) { return this.ymin + (this.H - py) / this.H * (this.ymax - this.ymin); }
  grid() {
    const g = this.ctx, sx = niceStep(this.xmax - this.xmin, this.W / 70), sy = niceStep(this.ymax - this.ymin, this.H / 50);
    g.lineWidth = 1; g.strokeStyle = '#edf1f5'; g.beginPath();
    for (let x = Math.ceil(this.xmin / sx) * sx; x <= this.xmax; x += sx) { g.moveTo(this.X(x), 0); g.lineTo(this.X(x), this.H); }
    for (let y = Math.ceil(this.ymin / sy) * sy; y <= this.ymax; y += sy) { g.moveTo(0, this.Y(y)); g.lineTo(this.W, this.Y(y)); }
    g.stroke();
    const ox = Math.min(Math.max(this.X(0), 0), this.W), oy = Math.min(Math.max(this.Y(0), 0), this.H);
    g.strokeStyle = '#8a99a8'; g.beginPath(); g.moveTo(0, oy); g.lineTo(this.W, oy); g.moveTo(ox, 0); g.lineTo(ox, this.H); g.stroke();
    g.fillStyle = '#5b6b7b'; g.font = '11px sans-serif';
    g.textAlign = 'center'; g.textBaseline = 'top';
    for (let x = Math.ceil(this.xmin / sx) * sx; x <= this.xmax; x += sx) if (Math.abs(x) > sx / 2) g.fillText(fmt(x, 2), this.X(x), Math.min(oy + 3, this.H - 13));
    g.textAlign = 'right'; g.textBaseline = 'middle';
    for (let y = Math.ceil(this.ymin / sy) * sy; y <= this.ymax; y += sy) if (Math.abs(y) > sy / 2) g.fillText(fmt(y, 2), Math.max(ox - 4, 26), this.Y(y));
    g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    if (this.xlabel) g.fillText(this.xlabel, this.W - 14, oy - 5);
    if (this.ylabel) g.fillText(this.ylabel, ox + 5, 11);
  }
  style(o = {}) {
    const g = this.ctx; g.strokeStyle = o.color || C.blue; g.fillStyle = o.fill || o.color || C.blue;
    g.lineWidth = o.width || 2; g.setLineDash(o.dash || []); g.globalAlpha = o.alpha === undefined ? 1 : o.alpha;
    return g;
  }
  done() { const g = this.ctx; g.setLineDash([]); g.globalAlpha = 1; }
  fn(f, o = {}) { // y = f(x), breaks at non-finite values and big jumps
    const g = this.style(o), a = o.a === undefined ? this.xmin : o.a, b = o.b === undefined ? this.xmax : o.b;
    const n = Math.max(200, Math.round(this.W * 1.5)), big = (this.ymax - this.ymin) * 3;
    g.beginPath(); let pen = false, py = null;
    for (let i = 0; i <= n; i++) {
      const x = a + (b - a) * i / n, y = f(x);
      if (!isFinite(y) || Math.abs(y) > 1e6 || (py !== null && Math.abs(y - py) > big)) { pen = false; py = isFinite(y) ? y : null; continue; }
      const Y = Math.max(-1e4, Math.min(1e4, this.Y(y)));
      if (pen) g.lineTo(this.X(x), Y); else g.moveTo(this.X(x), Y);
      pen = true; py = y;
    }
    g.stroke(); this.done();
  }
  param(fx, fy, t0, t1, o = {}) {
    const g = this.style(o), n = o.n || 600; g.beginPath();
    for (let i = 0; i <= n; i++) { const t = t0 + (t1 - t0) * i / n, x = fx(t), y = fy(t); i ? g.lineTo(this.X(x), this.Y(y)) : g.moveTo(this.X(x), this.Y(y)); }
    g.stroke(); this.done();
  }
  path(pts, o = {}) {
    if (!pts.length) return; const g = this.style(o); g.beginPath();
    pts.forEach(([x, y], i) => i ? g.lineTo(this.X(x), this.Y(y)) : g.moveTo(this.X(x), this.Y(y)));
    if (o.close) g.closePath();
    if (o.fill) { g.globalAlpha = o.alpha === undefined ? 0.25 : o.alpha; g.fill(); g.globalAlpha = 1; }
    if (o.stroke !== false) g.stroke(); this.done();
  }
  between(f, g2, a, b, o = {}) { // shade between y=f and y=g2 on [a,b]
    const n = 200, pts = [];
    for (let i = 0; i <= n; i++) { const x = a + (b - a) * i / n; pts.push([x, f(x)]); }
    for (let i = n; i >= 0; i--) { const x = a + (b - a) * i / n; pts.push([x, g2(x)]); }
    this.path(pts, Object.assign({fill: o.fill || o.color || C.blue, stroke: false, close: true, alpha: 0.2}, o));
  }
  seg(x1, y1, x2, y2, o = {}) { const g = this.style(o); g.beginPath(); g.moveTo(this.X(x1), this.Y(y1)); g.lineTo(this.X(x2), this.Y(y2)); g.stroke(); this.done(); }
  hline(y, o = {}) { this.seg(this.xmin, y, this.xmax, y, o); }
  vline(x, o = {}) { this.seg(x, this.ymin, x, this.ymax, o); }
  rect(x0, y0, x1, y1, o = {}) {
    const g = this.style(o), X = Math.min(this.X(x0), this.X(x1)), Y = Math.min(this.Y(y0), this.Y(y1)), w = Math.abs(this.X(x1) - this.X(x0)), h = Math.abs(this.Y(y1) - this.Y(y0));
    if (o.fill) { g.globalAlpha = o.alpha === undefined ? 0.3 : o.alpha; g.fillRect(X, Y, w, h); g.globalAlpha = 1; }
    if (o.stroke !== false) g.strokeRect(X, Y, w, h); this.done();
  }
  dot(x, y, o = {}) {
    const g = this.style(o); g.beginPath(); g.arc(this.X(x), this.Y(y), o.r || 5, 0, 7);
    if (o.hollow) { g.fillStyle = '#fff'; g.fill(); g.stroke(); } else g.fill(); this.done();
  }
  arrow(x1, y1, x2, y2, o = {}) {
    const g = this.style(o), X1 = this.X(x1), Y1 = this.Y(y1), X2 = this.X(x2), Y2 = this.Y(y2), a = Math.atan2(Y2 - Y1, X2 - X1), L = Math.hypot(X2 - X1, Y2 - Y1), h = Math.min(o.head || 9, L * 0.45);
    g.beginPath(); g.moveTo(X1, Y1); g.lineTo(X2, Y2); g.stroke();
    if (L < 1) { this.done(); return; }
    g.beginPath(); g.moveTo(X2, Y2); g.lineTo(X2 - h * Math.cos(a - 0.4), Y2 - h * Math.sin(a - 0.4)); g.lineTo(X2 - h * Math.cos(a + 0.4), Y2 - h * Math.sin(a + 0.4)); g.closePath(); g.fill(); this.done();
  }
  text(s, x, y, o = {}) {
    const g = this.style(o); g.font = (o.bold ? 'bold ' : '') + (o.size || 13) + 'px sans-serif'; g.textAlign = o.align || 'left'; g.textBaseline = o.base || 'alphabetic';
    g.fillStyle = o.color || C.ink; g.fillText(s, this.X(x) + (o.dx || 0), this.Y(y) + (o.dy || 0)); this.done();
  }
}
// Drag handles: handles() returns [{x, y, set(x, y)}] in data coordinates.
function draggable(plot, handles, redraw) {
  let cur = null;
  const pos = e => { const r = plot.c.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  plot.c.addEventListener('pointerdown', e => {
    const [px, py] = pos(e); let best = 22;
    handles().forEach(h => { const d = Math.hypot(plot.X(h.x) - px, plot.Y(h.y) - py); if (d < best) { best = d; cur = h; } });
    if (cur) { plot.c.setPointerCapture(e.pointerId); e.preventDefault(); }
  });
  plot.c.addEventListener('pointermove', e => {
    const [px, py] = pos(e);
    if (cur) { cur.set(plot.ix(px), plot.iy(py)); redraw(); return; }
    const near = handles().some(h => Math.hypot(plot.X(h.x) - px, plot.Y(h.y) - py) < 22);
    plot.c.style.cursor = near ? 'grab' : 'default';
  });
  const up = () => { cur = null; };
  plot.c.addEventListener('pointerup', up); plot.c.addEventListener('pointercancel', up);
}
const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
function simpson(f, a, b, n = 400) { if (n % 2) n++; const h = (b - a) / n; let s = f(a) + f(b); for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h); return s * h / 3; }
// Marching squares: segments of the curve F(x, y) = 0 inside [x0, x1] × [y0, y1].
function contourSegs(F, x0, x1, y0, y1, N = 120) {
  const hx = (x1 - x0) / N, hy = (y1 - y0) / N, segs = [], V = [];
  for (let i = 0; i <= N; i++) { V.push([]); for (let j = 0; j <= N; j++) V[i].push(F(x0 + i * hx, y0 + j * hy)); }
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) {
    const v = [V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]], p = [[i, j], [i + 1, j], [i + 1, j + 1], [i, j + 1]], cut = [];
    if (!v.every(isFinite)) continue;
    for (let e = 0; e < 4; e++) { const a = v[e], b = v[(e + 1) % 4]; if ((a < 0) !== (b < 0)) { const t = a / (a - b), A = p[e], B = p[(e + 1) % 4]; cut.push([x0 + (A[0] + t * (B[0] - A[0])) * hx, y0 + (A[1] + t * (B[1] - A[1])) * hy]); } }
    if (cut.length >= 2) segs.push([cut[0], cut[1]]); if (cut.length === 4) segs.push([cut[2], cut[3]]);
  }
  return segs;
}
// Level curves of f at the given levels, colored from blue (low) to orange (high).
function levels(plot, f, lv, o = {}) {
  const lo = Math.min(...lv), hi = Math.max(...lv);
  lv.forEach(L => {
    const t = hi > lo ? (L - lo) / (hi - lo) : 0.5, col = `hsl(${220 - 190 * t}, 70%, ${45 + 5 * Math.sin(t * 3)}%)`;
    contourSegs((x, y) => f(x, y) - L, plot.xmin, plot.xmax, plot.ymin, plot.ymax, o.N || 110).forEach(([p, q]) => plot.seg(p[0], p[1], q[0], q[1], {color: o.color || col, width: o.width || 1.4}));
  });
}
// Soft background shading by value (blue low, orange high).
function heat(plot, f, lo, hi, step = 5) {
  const g = plot.ctx;
  for (let px = 0; px < plot.W; px += step) for (let py = 0; py < plot.H; py += step) {
    const v = f(plot.ix(px + step / 2), plot.iy(py + step / 2)); if (!isFinite(v)) continue;
    const t = clamp((v - lo) / (hi - lo), 0, 1);
    g.fillStyle = `hsla(${220 - 190 * t}, 80%, 60%, 0.18)`; g.fillRect(px, py, step, step);
  }
}
function linspace(a, b, n) { return Array.from({length: n}, (_, i) => a + (b - a) * i / (n - 1)); }
// Plotly surface data for z = f(x, y) on a grid.
function surfaceData(f, x0, x1, y0, y1, n = 40) {
  const xs = linspace(x0, x1, n), ys = linspace(y0, y1, n);
  return {x: xs, y: ys, z: ys.map(y => xs.map(x => { const v = f(x, y); return isFinite(v) ? v : null; }))};
}
const cross3 = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const dot3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
// 3D arrows for Plotly as line segments (shaft) plus diamond markers at the tips; length scaled to the largest vector.
function arrows3d(pts, vecs, len, color) {
  const mx = Math.max(1e-9, ...vecs.map(v => Math.hypot(...v))), X = [], Y = [], Z = [], tx = [], ty = [], tz = [];
  pts.forEach((p, i) => { const v = vecs[i], s = len / mx, q = [p[0] + v[0] * s, p[1] + v[1] * s, p[2] + v[2] * s]; if (Math.hypot(...v) < 1e-9) return; X.push(p[0], q[0], null); Y.push(p[1], q[1], null); Z.push(p[2], q[2], null); tx.push(q[0]); ty.push(q[1]); tz.push(q[2]); });
  return [{type: 'scatter3d', mode: 'lines', x: X, y: Y, z: Z, line: {color, width: 5}, hoverinfo: 'skip'}, {type: 'scatter3d', mode: 'markers', x: tx, y: ty, z: tz, marker: {size: 3.5, color, symbol: 'diamond'}, hoverinfo: 'skip'}];
}
