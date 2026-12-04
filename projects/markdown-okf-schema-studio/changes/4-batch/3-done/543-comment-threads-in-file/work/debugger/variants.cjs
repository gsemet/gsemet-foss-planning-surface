// Candidate changes for probe.cjs (PROBE_VARIANTS_FILE). Prototypes, applied in memory only: not a fix.
const NL = String.fromCharCode(10);
const lines = (...parts) => parts.join(NL);
const log = (expr) => `;((window as any).__calls ??= []).push(${expr});`;
module.exports = (must) => ({
  transforms: {
    // who calls the layout pass and the width measure; what the morph rebuilds
    who: {
      "scrollCore.ts": (s, f) => must(s, "function stabilizeLayout(): void {", "function stabilizeLayout(): void {" + log('performance.now().toFixed(0) + " stabilizeLayout"'), f),
      "widthMode.ts": (s, f) => must(s, "const update = (): void => {", "const update = (): void => {" + log('performance.now().toFixed(0) + " widthMode.update"'), f),
      "contentMorph.ts": (s, f) => must(s, "return { kept, inserted: fresh };", log('"morph kept " + kept + " inserted " + fresh + " of which elements " + nodes.filter((n: any) => n.nodeType === 1 && incoming.includes(n)).length') + "return { kept, inserted: fresh };", f),
    },
    // C1: data-end-line is a source position too, so it leaves the morph key
    endline: {
      "contentMorph.ts": (s, f) => must(s, lines('"data-sphinx-preview-block",', "] as const;"), lines('"data-sphinx-preview-block",', '    "data-end-line",', "] as const;"), f),
    },
    // C1b: every attribute that only says a source line leaves the morph key
    alllines: {
      "contentMorph.ts": (s, f) => must(s, lines('"data-sphinx-preview-block",', "] as const;"), lines('"data-sphinx-preview-block",',
        '    ...["data-end-line", "data-okf-marker-line", "data-okf-marker-end-line", "data-okf-line", "data-okf-end-line", "data-okf-label-line",',
        '    "data-okf-definition-line", "data-okf-footnote-line", "data-okf-frontmatter-end-line", "data-myst-checkbox-line", "data-myst-radio-line"],',
        "] as const;"), f),
    },
    // C3: a wide candidate keeps its verdict while its text, image sizes, row handles and the widths are unchanged
    // (prototype signature: without the row handles and widths, edit mode kept the read-mode breakout, 75px for 39px)
    widthheld: {
      "widthMode.ts": (s, f) => {
        s = must(s, "const measureWide = (): void => {", lines(
          "const verdictOf = new WeakMap<Element, string>();",
          '  const signature = (w: Element): string => [w.textContent ?? "", [w, ...Array.from(w.querySelectorAll("img"))].map((i: any) => i.naturalWidth ?? "").join(","),',
          '    w.getAttribute("data-okf-row-handles") === "true" || w.querySelector("[data-okf-row-handles=true]") ? "handles" : "", document.getElementById(contentId)?.clientWidth, document.documentElement.clientWidth].join("|");',
          "  const measureWide = (): void => {"), f);
        s = must(s, "clear(held);", lines(
          'for (const w of mode === "auto" ? wrappers ?? [] : []) if (decided.has(w) && verdictOf.get(w) === signature(w)) held.add(w);',
          "    clear(held);"), f);
        return must(s, "restoreScroll(scrolled);", lines("for (const w of measured) verdictOf.set(w, signature(w));", "    restoreScroll(scrolled);"), f);
      },
    },
    // C4: apply() keeps the placements that are already in place
    keepplaced: {
      "commentThreads.ts": (s, f) => must(s, "if (afresh) placements.update([]);", "", f),
    },
  },
  css: {
    // Switches off the "block:hover + insert point button" sibling rules (a test of their cost, not a fix).
    nohoversibling: (html) => {
      const out = html.replace(/\[data-sphinx-source-(?:line|file)\]:hover\s*\+\s*\.sphinx-preview-insert-point/gu, ".x-never .sphinx-preview-insert-point");
      if (out === html) throw new Error("no hover sibling rule found");
      return out;
    },
    // Bisection of the edit-mode invalidation of the move buttons: switch one selector group off (not a fix).
    nomovehover: (html) => html.replace(/\[data-sphinx-source-(?:line|file)\]:hover \+ \.sphinx-preview-insert-point button\.sphinx-preview-move:disabled,/u, ""),
    nomovekeyboard: (html) => html.split('[data-sphinx-actions-shown="true"] button.sphinx-preview-move:disabled').join("[data-x-none] .x-none"),
    nomoveediting: (html) => html.split(".sphinx-preview-insert-point .sphinx-preview-move {").join(".x-none .x-none {"),
    nomoveany: (html) => html.split(".sphinx-preview-move:").join(".x-none:").split(".sphinx-preview-move {").join(".x-none {").split(".sphinx-preview-move--").join(".x-none--"),
    // C5: no style rule keyed on a source-line attribute (stand-in: the constant source-file attribute)
    nolinecss: (html) => {
      if (!html.includes("[data-sphinx-source-line]")) throw new Error("no line selector found");
      return html.split("[data-sphinx-source-line]").join("[data-sphinx-source-file]");
    },
    // C4 alternative: keep the first-block gap behind leading markers with sibling combinators
    siblingfirstrule: (html) => {
      const m = "[data-okf-comment-start], [data-okf-comment-end]";
      const rule = `#sphinx-myst-preview-content > :where(${m}):first-child + :not(${m}), #sphinx-myst-preview-content > :where(${m}):first-child + :where(${m}) + :not(${m}) { margin-top: 40px; }`;
      const out = html.replace(/#sphinx-myst-preview-content > :nth-child\(1 of[^{]*\{[^}]*\}/u, rule);
      if (out === html) throw new Error("first-child rule not found");
      return out;
    },
    // test of the CR's new first-block rule
    nofirstrule: (html) => {
      const out = html.replace(/#sphinx-myst-preview-content > :nth-child\(1 of[^{]*\{[^}]*\}/u, "");
      if (out === html) throw new Error("first-child rule not found");
      return out;
    },
  },
});
