/* ============================================================================
 * common.js — 《微積分：從直覺到形式化》共用互動邏輯
 *
 * 功能：
 *   1. KaTeX 算繪（CDN）
 *   2. 章節目錄（IntersectionObserver 高亮）
 *   3. 深／淺色主題
 *   4. **Lean 程式碼收合**（<details>）與「展開／收合本章全部」
 * ==========================================================================*/
(function () {
  "use strict";

  /* ---------- 主題 ---------- */
  function applyTheme(next) {
    document.documentElement.setAttribute("data-theme", next);
    try { localStorage.setItem("calc-theme", next); } catch (e) {}
    var btn = document.getElementById("themeBtn");
    if (btn) btn.textContent = next === "dark" ? "切換淺色" : "切換深色";
  }

  function initTheme() {
    var saved = null;
    try { saved = localStorage.getItem("calc-theme"); } catch (e) {}
    if (!saved) {
      saved = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches
        ? "dark" : "light";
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
    }, { rootMargin: "-12% 0px -78% 0px" });
    for (var j = 0; j < secs.length; j++) obs.observe(secs[j]);
  }

  /* ---------- 外部資源 ---------- */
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
      .then(function () {
        return loadScript("https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js");
      })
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
      })
      .catch(function () { /* 離線時靜默失敗，公式保留 TeX 原文 */ });
  }

  function initMermaid() {
    if (!document.querySelector(".mermaid")) return;
    return import("https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.esm.min.mjs")
      .then(function (mod) {
        var mermaid = mod.default || mod;
        mermaid.initialize({ startOnLoad: false, theme: "neutral", securityLevel: "loose" });
        return mermaid.run({ nodes: document.querySelectorAll(".mermaid") });
      })
      .catch(function () {});
  }

  /* ---------- Lean 程式碼：展開／收合 ---------- */
  function initLeanToggle() {
    var btn = document.getElementById("leanToggle");
    if (!btn) return;
    function allDetails() {
      return [].slice.call(document.querySelectorAll("details.lean"));
    }
    function update() {
      var list = allDetails();
      var open = list.filter(function (d) { return d.open; }).length;
      btn.textContent = open === 0 ? "展開本章 Lean 程式碼" : "收合本章 Lean 程式碼";
      btn.dataset.state = open === 0 ? "closed" : "open";
    }
    btn.addEventListener("click", function () {
      var list = allDetails();
      var shouldOpen = list.some(function (d) { return !d.open; });
      list.forEach(function (d) { d.open = shouldOpen; });
      update();
    });
    document.addEventListener("toggle", function (e) {
      if (e.target && e.target.matches && e.target.matches("details.lean")) update();
    }, true);
    update();
  }

  /* ---------- 啟動 ---------- */
  function boot() {
    initTheme();
    initToc();
    initLeanToggle();
    initKatex();
    initMermaid();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", boot);
  } else {
    boot();
  }
})();
