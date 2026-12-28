/* Điều phối điều hướng 4 cấp, song ngữ VI/EN, Bản đồ tổng quan và khung giải thích cho /explore/ (Giải tích) */
(function () {
  const NODES = window.EXPLORE_NODES;
  const SCENES = window.EXPLORE_SCENES;
  const CHAPTERS = window.EXPLORE_CHAPTERS;

  const svgEl = document.getElementById("stage-svg");
  const controlsEl = document.getElementById("stage-controls");
  const infoEl = document.getElementById("info-content");
  const crumbEl = document.getElementById("breadcrumb");
  const chipEl = document.getElementById("chipbar");
  const bannerEl = document.getElementById("step-banner");
  const badgeEl = document.getElementById("step-badge");
  const textEl = document.getElementById("step-text");
  const btnUp = document.getElementById("btn-up");
  const btnTheme = document.getElementById("btn-theme");
  const btnLang = document.getElementById("btn-lang");
  const btnOv = document.getElementById("btn-overview");
  const ovDlg = document.getElementById("overview-dialog");
  const ovClose = document.getElementById("ov-close");
  const ovSearch = document.getElementById("ov-search");
  const ovTree = document.getElementById("ov-tree");

  const params = new URLSearchParams(location.search);
  let lang = params.get("lang") === "en" ? "en" : (localStorage.getItem("calc-explore-lang") === "en" ? "en" : "vi");
  let currentId = "calculus-map";
  let cleanup = function () {};

  const UI_TXT = {
    vi: {
      home: "← Trang chủ", brand: "Khám phá Giải tích", ovBtn: "☰ Bản đồ tổng quan", upBtn: "↑ Lên một cấp",
      dark: "☾ Tối", light: "☀ Sáng",
      ovTitle: "Bản đồ Giải tích 4 cấp",
      ovSub: "Bấm vào bất kỳ chủ đề nào từ Giới hạn ε–δ, Đạo hàm, Tích phân Riemann, Chuỗi Taylor, Gradient, Hessian–Lagrange, Jacobian đến Định lý Stokes để mở trực tiếp.",
      ovPh: "Tìm nhanh (ε-δ, Tiếp tuyến, MVT, Riemann, FTC, Taylor, Gradient, Lagrange, Hessian, Jacobian, Stokes...)",
      zoomIn: "Phóng sâu bên trong:", sameLvl: "Cùng cấp:", zoomBox: "Bấm để phóng sâu hơn",
      what: "Khái niệm cốt lõi", how: "Trực giác hình học & cơ chế", why: "Tại sao quan trọng?",
      specs: "Công thức & tính chất then chốt", rel: "Liên kết tư tưởng",
      fact: "Góc nhìn sâu (Insight)", lessons: "Liên kết bài học",
      thKey: "Hạng mục", thVal: "Biểu thức / Tính chất",
      credit: 'Bố cục khám phá hai khung đồng bộ với hệ sinh thái khóa học Tự học; toàn bộ đồ thị SVG, mô phỏng hình học từng bước và nội dung song ngữ được biên soạn riêng cho Giải tích 1 &amp; 2.'
    },
    en: {
      home: "← Course Home", brand: "Calculus Explorer", ovBtn: "☰ Overview Map", upBtn: "↑ Level Up",
      dark: "☾ Dark", light: "☀ Light",
      ovTitle: "4-Level Calculus Concept Map",
      ovSub: "Jump directly to any topic from ε–δ Limits, Tangents, Riemann Sums & FTC, Taylor Series, Gradients, Hessian–Lagrange, Jacobians to Generalized Stokes.",
      ovPh: "Quick filter (ε-δ, Tangent, MVT, Riemann, FTC, Taylor, Gradient, Lagrange, Hessian, Jacobian, Stokes...)",
      zoomIn: "Inside this pillar:", sameLvl: "Same level:", zoomBox: "Go deeper",
      what: "Core idea", how: "Geometric intuition & mechanism", why: "Why it matters",
      specs: "Key formulas & properties", rel: "Connected concepts",
      fact: "Deep Mathematical Insight", lessons: "Related course chapters",
      thKey: "Item", thVal: "Formula / Property",
      credit: 'Two-pane explorer architecture shared across the Self-Learning course ecosystem; all SVG plots, step-by-step geometric animations and bilingual explanations are built specifically for Calculus I &amp; II.'
    }
  };

  function getTitle(id) {
    return NODES[id] ? NODES[id].title[lang] : id;
  }

  function getParent(id) {
    return NODES[id] ? NODES[id].parent : null;
  }

  function syncChrome() {
    const T = UI_TXT[lang];
    const dark = document.documentElement.getAttribute("data-theme") === "dark";
    btnTheme.textContent = dark ? T.light : T.dark;
    if (btnLang) btnLang.textContent = lang === "vi" ? "EN" : "VI";
    const map = { "ui-home": T.home, "ui-brand": T.brand, "ui-ov-btn": T.ovBtn, "ui-up-btn": T.upBtn, "ov-title": T.ovTitle };
    Object.keys(map).forEach(function (k) { const el = document.getElementById(k); if (el) el.textContent = map[k]; });
    const sub = document.querySelector(".ov-sub");
    if (sub) sub.textContent = T.ovSub;
    if (ovSearch) ovSearch.placeholder = T.ovPh;
    document.title = (lang === "en" ? "Calculus Explorer — Calculus Self-Learning" : "Khám phá Giải tích — Giải tích Tự học");
  }

  if (localStorage.getItem("calc-explore-theme") === "dark") document.documentElement.setAttribute("data-theme", "dark");
  btnTheme.onclick = function () {
    const dark = document.documentElement.getAttribute("data-theme") === "dark";
    if (dark) { document.documentElement.removeAttribute("data-theme"); localStorage.setItem("calc-explore-theme", "light"); }
    else { document.documentElement.setAttribute("data-theme", "dark"); localStorage.setItem("calc-explore-theme", "dark"); }
    syncChrome();
  };
  if (btnLang) {
    btnLang.onclick = function () {
      lang = lang === "vi" ? "en" : "vi";
      localStorage.setItem("calc-explore-lang", lang);
      syncChrome();
      go(currentId, false);
    };
  }

  function renderOverview(filter) {
    const q = (filter || "").trim().toLowerCase();
    const groups = [
      {
        title: lang === "en" ? "Level 1 · The Calculus Universe" : "Cấp 1 · Toàn cảnh Giải tích",
        ids: ["calculus-map"]
      },
      {
        title: lang === "en" ? "Level 2 · Four Core Pillars (Ch. 00–15)" : "Cấp 2 · Bốn trụ cột chính (Chương 00–15)",
        ids: ["limits-continuity", "derivatives", "integrals-series", "multivariable"]
      },
      {
        title: lang === "en" ? "Level 3 · Single-Variable Mechanisms (Calculus I)" : "Cấp 3 · Cơ chế Giải tích 1 (Một biến & Chuỗi)",
        ids: ["epsilon-delta", "tangent-slope", "optimization-1d", "riemann-ftc", "taylor-fourier"]
      },
      {
        title: lang === "en" ? "Level 3 & 4 · Multivariable, Vector Calculus & Stokes Unification" : "Cấp 3 & 4 · Giải tích nhiều biến, Vector & Hợp nhất Stokes",
        ids: ["gradient-tangent", "hessian-lagrange", "multiple-jacobian", "vector-stokes", "stokes-unification"]
      }
    ];

    ovTree.innerHTML = "";
    groups.forEach(function (g) {
      const matched = g.ids.filter(function (id) {
        if (!NODES[id]) return false;
        if (!q) return true;
        const label = getTitle(id).toLowerCase();
        const lead = NODES[id].lead[lang].toLowerCase();
        return id.toLowerCase().indexOf(q) >= 0 || label.indexOf(q) >= 0 || lead.indexOf(q) >= 0;
      });
      if (!matched.length) return;
      const sec = document.createElement("div"); sec.className = "ov-group";
      sec.innerHTML = '<div class="ov-group-title">' + g.title + '</div><div class="ov-grid"></div>';
      const grid = sec.querySelector(".ov-grid");
      matched.forEach(function (id) {
        const b = document.createElement("button");
        b.type = "button";
        b.className = "chip" + (id === currentId ? " active" : "");
        b.textContent = getTitle(id).split(" — ")[0];
        b.onclick = function () { ovDlg.close(); go(id); };
        grid.appendChild(b);
      });
      ovTree.appendChild(sec);
    });
  }

  btnOv.onclick = function () { renderOverview(""); ovSearch.value = ""; ovDlg.showModal(); ovSearch.focus(); };
  ovClose.onclick = function () { ovDlg.close(); };
  ovSearch.oninput = function () { renderOverview(this.value); };

  function renderBreadcrumb(id) {
    const trail = [];
    let cur = id, guard = 0;
    while (cur && guard++ < 8) {
      trail.unshift(cur);
      cur = getParent(cur);
    }
    crumbEl.innerHTML = "";
    trail.forEach(function (tid, i) {
      if (i > 0) { const s = document.createElement("span"); s.textContent = "›"; crumbEl.appendChild(s); }
      const shortName = getTitle(tid).split(" — ")[0];
      if (i === trail.length - 1) {
        const sp = document.createElement("span"); sp.className = "crumb-current"; sp.textContent = shortName; crumbEl.appendChild(sp);
      } else {
        const b = document.createElement("button"); b.type = "button"; b.textContent = shortName; b.onclick = function () { go(tid); }; crumbEl.appendChild(b);
      }
    });
  }

  function renderChipbar(id) {
    const T = UI_TXT[lang];
    chipEl.innerHTML = "";
    const lbl = document.createElement("span"); lbl.className = "chip-label";
    let list = [];
    const node = NODES[id];
    if (node && node.children && node.children.length > 0) {
      lbl.textContent = T.zoomIn; list = node.children;
    } else {
      const p = getParent(id);
      if (p && NODES[p]) { lbl.textContent = T.sameLvl; list = NODES[p].children || []; }
    }
    chipEl.appendChild(lbl);
    list.forEach(function (cid) {
      if (!NODES[cid]) return;
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "chip" + (cid === id ? " active" : "");
      btn.innerHTML = '<span class="chip-dot"></span><span>' + getTitle(cid).split(" — ")[0] + '</span>';
      btn.onclick = function () { go(cid); };
      chipEl.appendChild(btn);
    });
  }

  function renderInfo(node) {
    const T = UI_TXT[lang];
    const lvlLabel = (lang === "en" ? "Level " : "Cấp ") + node.level;
    let html = '<span class="level-tag">' + lvlLabel + '</span>' +
      '<h1 class="info-title">' + node.title[lang] + '</h1>' +
      '<p class="info-lead">' + node.lead[lang] + '</p>';

    if (node.children && node.children.length > 0) {
      html += '<div class="zoom-box"><div class="zoom-box-label">' + T.zoomBox + '</div><div class="zoom-pills">';
      node.children.forEach(function (cid) {
        if (NODES[cid]) html += '<button type="button" class="btn" data-zoom="' + cid + '">' + getTitle(cid).split(" — ")[0] + ' →</button>';
      });
      html += '</div></div>';
    }

    html += '<section class="info-sec"><h2>' + T.what + '</h2><p>' + node.what[lang] + '</p></section>' +
      '<section class="info-sec"><h2>' + T.how + '</h2><p>' + node.how[lang] + '</p></section>' +
      '<section class="info-sec"><h2>' + T.why + '</h2><p>' + node.why[lang] + '</p></section>';

    if (node.specs && node.specs.length > 0) {
      html += '<section class="info-sec"><h2>' + T.specs + '</h2><table class="spec-table"><thead><tr><th>' + T.thKey + '</th><th>' + T.thVal + '</th></tr></thead><tbody>' +
        node.specs.map(function (r) { return '<tr><td>' + (typeof r[0] === "object" ? r[0][lang] : r[0]) + '</td><td>' + (typeof r[1] === "object" ? r[1][lang] : r[1]) + '</td></tr>'; }).join("") + '</tbody></table></section>';
    }

    if (node.rel && node.rel.length > 0) {
      html += '<section class="info-sec"><h2>' + T.rel + '</h2><div class="rel-list">' +
        node.rel.map(function (rid) { return NODES[rid] ? '<button type="button" class="chip" data-zoom="' + rid + '">' + getTitle(rid).split(" — ")[0] + '</button>' : ''; }).join("") +
        '</div></section>';
    }

    if (node.fact) {
      html += '<section class="info-sec"><h2>' + T.fact + '</h2><div class="fact-box">' + node.fact[lang] + '</div></section>';
    }

    if (node.chapters && node.chapters.length > 0) {
      html += '<section class="info-sec"><h2>' + T.lessons + '</h2><ul class="lesson-links">' +
        node.chapters.map(function (ch) {
          const c = CHAPTERS[ch];
          if (!c) return "";
          return '<li><a href="../contents/' + lang + '/chapter' + ch + '/">' + (lang === "en" ? "Chapter " : "Chương ") + ch + ': ' + c[lang] + ' →</a></li>';
        }).join("") + '</ul></section>';
    }

    html += '<p class="credit-note">' + T.credit + '</p>';
    infoEl.innerHTML = html;

    infoEl.querySelectorAll("[data-zoom]").forEach(function (el) {
      el.onclick = function () { go(el.getAttribute("data-zoom")); };
    });
  }

  function go(id, pushHash) {
    if (!NODES[id]) id = "calculus-map";
    cleanup();
    cleanup = function () {};
    currentId = id;
    const node = NODES[id];

    if (pushHash !== false) {
      try { history.replaceState(null, "", "#" + id); } catch (e) {}
    }

    btnUp.hidden = !node.parent;
    btnUp.onclick = function () { if (node.parent) go(node.parent); };

    renderBreadcrumb(id);
    renderChipbar(id);
    renderInfo(node);

    bannerEl.hidden = true;
    controlsEl.innerHTML = "";
    svgEl.innerHTML = "";

    const ctx = {
      svg: svgEl,
      controls: controlsEl,
      banner: bannerEl,
      badge: badgeEl,
      stepText: textEl,
      lang: lang,
      go: go
    };

    const renderer = SCENES[node.scene] || SCENES["calculus-map"];
    const maybeCleanup = renderer(ctx, node);
    if (typeof maybeCleanup === "function") cleanup = maybeCleanup;
  }

  window.addEventListener("hashchange", function () {
    const h = location.hash.replace(/^#/, "");
    if (h && NODES[h] && h !== currentId) go(h, false);
  });

  syncChrome();
  const initHash = location.hash.replace(/^#/, "");
  go(NODES[initHash] ? initHash : "calculus-map", false);
})();
