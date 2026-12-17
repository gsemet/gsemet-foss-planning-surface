// The host's own script: theme button, "/" for the page menu (the report's "/" is turned off),
// and the diagram drawn with the host's own Mermaid (vendor/mermaid.min.js).
"use strict";
(() => {
  const root = document.documentElement;
  const KEY = "site-theme";

  // ---- theme button: dark by default, light behind the button
  const themeBtn = document.getElementById("theme-toggle");
  const label = () => { if (themeBtn) themeBtn.textContent = root.getAttribute("data-theme") === "light" ? "Dark theme" : "Light theme"; };
  label();
  if (themeBtn) themeBtn.addEventListener("click", () => {
    const next = root.getAttribute("data-theme") === "light" ? "dark" : "light";
    root.setAttribute("data-theme", next);
    try { localStorage.setItem(KEY, next); } catch (e) { /* storage refused: the choice lasts for this page */ }
    label();
    drawDiagrams();
  });

  // ---- "/" belongs to the site: it opens the page menu. Escape closes it.
  const menu = document.getElementById("site-menu");
  if (menu) {
    addEventListener("keydown", e => {
      const t = e.target;
      const typing = /INPUT|TEXTAREA|SELECT/.test(t.tagName) || t.isContentEditable;
      if (e.key === "/" && !typing && !e.ctrlKey && !e.metaKey && !e.altKey) {
        e.preventDefault();
        menu.open = true;
        const first = menu.querySelector("a");
        if (first) first.focus();
      } else if (e.key === "Escape" && menu.open) {
        menu.open = false;
        const s = menu.querySelector("summary");
        if (s) s.focus();
      }
    });
  }

  // ---- diagrams: keep the source, draw it with the theme in use, show .ucd-fail on failure
  const nodes = [...document.querySelectorAll("pre.mermaid")];
  nodes.forEach(n => { n.dataset.source = n.textContent; });
  async function drawDiagrams() {
    if (!nodes.length || !window.mermaid) return;
    const dark = root.getAttribute("data-theme") !== "light";
    window.mermaid.initialize({
      startOnLoad: false,
      securityLevel: "strict",
      theme: dark ? "dark" : "neutral",
      fontFamily: "Georgia, serif",
      flowchart: { curve: "linear" }
    });
    for (const n of nodes) {
      n.removeAttribute("data-processed");
      n.textContent = n.dataset.source;
      const fail = n.parentElement && n.parentElement.querySelector(".ucd-fail");
      try {
        await window.mermaid.run({ nodes: [n] });
        if (fail) fail.hidden = true;
      } catch (err) {
        n.removeAttribute("data-processed");
        n.textContent = n.dataset.source;
        if (fail) fail.hidden = false;
      }
    }
  }
  drawDiagrams();
})();
