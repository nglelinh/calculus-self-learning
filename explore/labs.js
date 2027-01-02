(function () {
  "use strict";
  const STORAGE_KEY = "calc-explore-lang";
  const GROUPS = [
{
  "title": {
    "vi": "Phòng thí nghiệm tích hợp (11)",
    "en": "Built-in Interactive Labs (11)"
  },
  "items": [
    {
      "vi": "Đạo hàm & Tiếp tuyến",
      "en": "Differentiation & Tangent Line",
      "url": "./labs/differentiation.html"
    },
    {
      "vi": "Đạo hàm riêng & Mặt phẳng tiếp xúc",
      "en": "Multivariable Differentiation",
      "url": "./labs/differentiation-multidimension.html"
    },
    {
      "vi": "Vector Gradient & Đạo hàm theo hướng",
      "en": "Gradient Vector & Directional Derivative",
      "url": "./labs/gradient-illustration.html"
    },
    {
      "vi": "Đường đồng mức (Level Curves)",
      "en": "Level Curves & Contour Maps",
      "url": "./labs/level-curves.html"
    },
    {
      "vi": "Chuỗi Taylor & Đa thức xấp xỉ",
      "en": "Taylor Series Approximation",
      "url": "./labs/taylor-series.html"
    },
    {
      "vi": "Trường vector, Divergence & Curl",
      "en": "Vector Fields, Divergence & Curl",
      "url": "./labs/vector-calculus-fields.html"
    },
    {
      "vi": "Hàm lồi nhiều biến & Ma trận Hessian",
      "en": "Multivariable Convex Functions",
      "url": "./labs/convex-functions-multivariable.html"
    },
    {
      "vi": "Liên tục vs Liên tục đều ($\\varepsilon$-$\\delta$)",
      "en": "Continuity vs Uniform Continuity",
      "url": "./labs/continuity-uniform-continuity.html"
    },
    {
      "vi": "Tập mở, Tập đóng & Điểm tụ",
      "en": "Set Theory & Topology of R",
      "url": "./labs/set-theory-real-analysis.html"
    },
    {
      "vi": "Dãy Cauchy & Định lý Bolzano–Weierstrass",
      "en": "Cauchy Sequences & Bolzano-Weierstrass",
      "url": "./labs/cauchy-sequences-bolzano.html"
    },
    {
      "vi": "Liên tục & Khả vi (Hàm Weierstrass)",
      "en": "Continuity vs Differentiability",
      "url": "./labs/continuity-differentiability.html"
    }
  ]
}
  ];
  function getLang() {
    try { return localStorage.getItem(STORAGE_KEY) || "vi"; } catch (e) { return "vi"; }
  }
  function render(filter) {
    const tree = document.getElementById("labs-tree");
    if (!tree) return;
    const lang = getLang();
    const q = (filter || "").trim().toLowerCase();
    tree.innerHTML = "";
    GROUPS.forEach(function (g) {
      const items = g.items.filter(function (it) {
        if (!q) return true;
        return (it.vi + " " + it.en).toLowerCase().indexOf(q) !== -1;
      });
      if (!items.length) return;
      const sec = document.createElement("div");
      sec.className = "ov-group";
      const h = document.createElement("h3");
      h.className = "ov-group-title";
      h.textContent = g.title[lang] || g.title.vi;
      sec.appendChild(h);
      const grid = document.createElement("div");
      grid.className = "ov-grid";
      items.forEach(function (it) {
        const a = document.createElement("a");
        a.className = "btn";
        a.href = it.url;
        a.textContent = it[lang] || it.vi;
        grid.appendChild(a);
      });
      sec.appendChild(grid);
      tree.appendChild(sec);
    });
  }
  function init() {
    const btn = document.getElementById("btn-labs");
    const dlg = document.getElementById("labs-dialog");
    const close = document.getElementById("labs-close");
    const search = document.getElementById("labs-search");
    if (!btn || !dlg) return;
    btn.addEventListener("click", function () {
      render(search ? search.value : "");
      dlg.showModal();
    });
    if (close) close.addEventListener("click", function () { dlg.close(); });
    if (search) search.addEventListener("input", function () { render(search.value); });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
