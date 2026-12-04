// Round 5: what the page highlights between the two marker elements, as commentPlan.ts decides it
// (code blocks, display math, figures, chips and generated titles are never highlighted).
"use strict";
const path = require("node:path");

const SM = "<!-- COMMENT:t_1:start -->";
const EM = "<!-- COMMENT:t_1:end -->";
const NEVER = new Set(["pre", "script", "style", "textarea", "svg"]);
const CLASSES = ["katex-mathml", "math", "math-display", "myst-mermaid-figure", "myst-plantuml-figure",
  "myst-vega-figure", "myst-diagram-figure", "okf-comment", "okf-chip"];
const ATTRIBUTES = ["data-okf-generated-title", "data-okf-properties", "data-sphinx-preview-included"];

const strip = (text) => String(text).replace(/\s+|↩︎?/gu, "");

/** Whether the page never highlights the text of `node`, a parse5 node. */
function skipped(node) {
  for (let at = node.parentNode; at; at = at.parentNode) {
    if (NEVER.has(at.nodeName)) return true;
    const attrs = at.attrs ?? [];
    const classes = (attrs.find((a) => a.name === "class")?.value ?? "").split(/\s+/u);
    if (classes.includes("math-inline")) continue;
    if (classes.some((name) => CLASSES.includes(name))) return true;
    if (attrs.some((a) => ATTRIBUTES.includes(a.name))) return true;
  }
  return false;
}

/** The highlighted text of a written result ({S} and {E}), without blanks. */
async function highlight(written) {
  const { renderMyst } = require(path.join(process.cwd(), "out/src/core/render/mystRenderer.js"));
  const { parseHtml } = require(path.join(process.cwd(), "out/test/core/render/dom.js"));
  const full = written.split("{S}").join(SM).split("{E}").join(EM).replace("[T]", "");
  let inside = false;
  let started = false;
  let reversed = false;
  let text = "";
  const visit = (node) => {
    const names = (node.attrs ?? []).map((a) => a.name);
    if (names.includes("data-okf-comment-start")) inside = started = true;
    if (names.includes("data-okf-comment-end")) {
      if (!started) reversed = true;
      inside = false;
    }
    if (node.nodeName === "#text" && inside && !skipped(node)) text += node.value;
    for (const child of node.childNodes ?? []) visit(child);
  };
  visit(parseHtml((await renderMyst(full)).html));
  // An end element before its start element highlights nothing, a badge only.
  return reversed ? "" : strip(text);
}

/** The selected words from `i` to `j` that the page can highlight, without blanks. */
const wanted = (words, i, j) => strip(words.slice(i, j + 1).filter((w) => !skipped(w.node)).map((w) => w.w).join(""));

module.exports = { highlight, skipped, strip, wanted };
