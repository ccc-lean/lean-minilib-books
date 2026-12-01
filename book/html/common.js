/* ============================================================================
 * common.js — Minilib 電子書共用互動邏輯
 *
 * 由 Logic.html / Algebra.html（以及後續各章）共用。
 * 各頁只需在載入本檔前設定：
 *   window.PAGE = { vars: { "id": {n, r, t, b, u}, ... } }
 * 其中：
 *   n = 顯示名稱      r = 角色 class（role-pi / role-pe / role-lambda /
 *                          role-case / role-local / role-hole / role-builtin）
 *   t = 型別          b = 綁定者      u = 資料流
 *
 * 頁面中的程式碼以 ⟦id⟧ 標記變數，載入時會被換成可點擊的 <span class="v">。
 * ==========================================================================*/
(function () {
  "use strict";

  var PAGE = window.PAGE || { vars: {} };
  var V = PAGE.vars || {};

  /* ---------- 把 ⟦id⟧ 換成帶樣式的 span ---------- */
  function decorate() {
    var blocks = document.querySelectorAll("pre.lean code");
    for (var i = 0; i < blocks.length; i++) {
      var code = blocks[i];
      var html = code.innerHTML;
      html = html.replace(/⟦([^⟧]+)⟧/g, function (m, id) {
        var v = V[id];
        if (!v) return '<span class="ty">' + m + '</span>';
        return '<span class="v ' + v.r + '" data-v="' + id + '" tabindex="0">' + v.n + "</span>";
      });
      code.innerHTML = html;
    }
  }

  /* ---------- 工具提示 ---------- */
  var tip = document.getElementById("tip");
  var tipTimer = null;

  function esc(s) {
    return String(s).replace(/[&<>]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;" }[c];
    });
  }

  function showTip(el, x, y) {
    var id = el.dataset.v;
    var v = V[id];
    if (!v) return;
    tip.innerHTML =
      '<div class="t-name" style="color:' + getComputedStyle(el).color + '">' + esc(v.n) + " : " + esc(v.t) + "</div>" +
      "<dl>" +
      "<dt>綁定者</dt><dd>" + esc(v.b) + "</dd>" +
      "<dt>資料流</dt><dd>" + esc(v.u) + "</dd>" +
      "</dl>";
    tip.classList.add("show");
    moveTip(x, y);
  }

  function moveTip(x, y) {
    var w = tip.offsetWidth, h = tip.offsetHeight;
    var left = x + 14, top = y + 16;
    if (left + w > window.innerWidth - 8) left = x - w - 14;
    if (top + h > window.innerHeight - 8) top = y - h - 16;
    tip.style.left = Math.max(8, left) + "px";
    tip.style.top = Math.max(8, top) + "px";
  }

  function hideTip() {
    tip.classList.remove("show");
  }

  /* ---------- 選取 ---------- */
  var selected = null;
  var inspector = document.getElementById("inspector");

  function selectVar(el) {
    var id = el.dataset.v;
    if (selected === id) { clearSel(); return; }
    selected = id;
    var all = document.querySelectorAll(".v");
    for (var i = 0; i < all.length; i++) {
      all[i].classList.remove("focus", "ghost");
      if (all[i].dataset.v === id) all[i].classList.add("focus");
    }
    var v = V[id];
    var sec = el.closest("section.sec");
    var h2 = sec ? sec.querySelector("h2").textContent.trim() : "";
    inspector.innerHTML =
      '<div class="n" style="color:' + getComputedStyle(el).color + '">' + esc(v.n) + "</div>" +
      '<div style="font-size:.75rem;color:var(--muted);margin-bottom:.35rem">' + esc(h2) + "</div>" +
      "<dl>" +
      "<dt>型別</dt><dd class=\"mono\">" + esc(v.t) + "</dd>" +
      "<dt>綁定者</dt><dd>" + esc(v.b) + "</dd>" +
      "<dt>資料流</dt><dd>" + esc(v.u) + "</dd>" +
      "</dl>";
  }

  function clearSel() {
    selected = null;
    var all = document.querySelectorAll(".v");
    for (var i = 0; i < all.length; i++) all[i].classList.remove("focus", "ghost");
    inspector.innerHTML =
      '<div class="empty">點擊程式碼中的彩色變數，這裡會顯示它的型別與資料流。</div>';
  }

  /* ---------- 主題 ---------- */
  function applyTheme(next) {
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("minilib-theme", next); } catch (e) {}
    var btn = document.getElementById("themeBtn");
    if (btn) btn.textContent = next === "dark" ? "切換淺色" : "切換深色";
  }

  function initTheme() {
    var saved = null;
    try { saved = localStorage.getItem("minilib-theme"); } catch (e) {}
    if (!saved) {
      saved = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    }
    applyTheme(saved);
    var btn = document.getElementById("themeBtn");
    if (btn) {
      btn.addEventListener("click", function () {
        var cur = document.documentElement.getAttribute("data-theme");
        applyTheme(cur === "dark" ? "light" : "dark");
      });
    }
  }

  /* ---------- 目錄 ---------- */
  function initToc() {
    var toc = document.getElementById("toc");
    if (!toc) return;
    var secs = document.querySelectorAll("section.sec");
    for (var i = 0; i < secs.length; i++) {
      var a = document.createElement("a");
      a.href = "#" + secs[i].id;
      a.textContent = secs[i].querySelector("h2").textContent.trim();
      a.dataset.target = secs[i].id;
      toc.appendChild(a);
    }
    var links = [].slice.call(toc.querySelectorAll("a"));
    if (!("IntersectionObserver" in window)) return;
    var obs = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          links.forEach(function (l) {
            l.classList.toggle("active", l.dataset.target === en.target.id);
          });
        }
      });
    }, { rootMargin: "-10% 0px -80% 0px" });
    for (var j = 0; j < secs.length; j++) obs.observe(secs[j]);
  }

  /* ---------- 外部資源載入 ---------- */
  function loadScript(src) {
    return new Promise(function (res, rej) {
      var s = document.createElement("script");
      s.src = src;
      s.onload = res;
      s.onerror = rej;
      document.head.appendChild(s);
    });
  }

  function loadStyle(href) {
    var l = document.createElement("link");
    l.rel = "stylesheet";
    l.href = href;
    document.head.appendChild(l);
  }

  function initKatex() {
    loadStyle("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css");
    return loadScript("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js")
      .then(function () { return loadScript("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js"); })
      .then(function () {
        if (!window.renderMathInElement) return;
        window.renderMathInElement(document.body, {
          delimiters: [
            { left: "$$", right: "$$", display: true },
            { left: "$", right: "$", display: false }
          ],
          throwOnError: false,
          ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
        });
      });
  }

  function initMermaid() {
    if (!document.querySelector(".mermaid")) return;
    return import("https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.esm.min.mjs")
      .then(function (mod) {
        var mermaid = mod.default || mod;
        mermaid.initialize({ startOnLoad: false, theme: "neutral", securityLevel: "loose" });
        return mermaid.run({ nodes: document.querySelectorAll(".mermaid") });
      });
  }

  /* ---------- 啟動 ---------- */
  function boot() {
    decorate();
    initTheme();
    initToc();

    document.addEventListener("mouseover", function (e) {
      var el = e.target.closest(".v");
      if (el) showTip(el, e.clientX, e.clientY);
    });
    document.addEventListener("mousemove", function (e) {
      var el = e.target.closest(".v");
      if (el && tip.classList.contains("show")) moveTip(e.clientX, e.clientY);
    });
    document.addEventListener("mouseout", function (e) {
      if (e.target.closest(".v")) hideTip();
    });
    document.addEventListener("click", function (e) {
      var el = e.target.closest(".v");
      if (el) { selectVar(el); e.stopPropagation(); }
      else if (!e.target.closest(".side")) clearSel();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") clearSel();
      if (e.key === "Enter") {
        var el = document.activeElement.closest && document.activeElement.closest(".v");
        if (el) selectVar(el);
      }
    });
    var clearBtn = document.getElementById("clearBtn");
    if (clearBtn) clearBtn.addEventListener("click", clearSel);

    initKatex();
    initMermaid();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
