// Round 6: the same selection placed and copied by compiled trees: the worktree (out/), the build of
// round 5 (out/r6-r5), the committed head e315377 (out/r6-e315) and the base f2fb635
// (verify-545-base). Run from the worktree root with
// node --import ./scripts/register-myst-patches.mjs <script>.
"use strict";
const path = require("node:path");
const fs = require("node:fs");

const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545";
const ROOTS = {
  head: path.join(WT, "out"),
  r5: path.join(WT, "out/r6-r5/out"),
  e315: path.join(WT, "out/r6-e315/out"),
  base: "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base/out",
};
const cache = {};
function tree(k) {
  if (cache[k]) return cache[k];
  const req = (p) => require(path.join(ROOTS[k], p));
  return (cache[k] = {
    frames: req("test/core/mapping/rawCopyFrames"),
    place: req("src/core/comments/inFilePlacement"),
    edit: req("src/core/edits/textEdit"),
    copy: req("src/core/mapping/rawCopy"),
  });
}

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "why?" }] };
const SM = "<!-- COMMENT:t_1:start -->";
const EM = "<!-- COMMENT:t_1:end -->";

/** Every word of the page, in order, with its text node. */
function words(page) {
  const list = [];
  const visit = (node) => {
    if (node.nodeName === "#text") for (const m of node.value.matchAll(/\S+/gu)) list.push({ node, a: m.index, b: m.index + m[0].length, w: m[0] });
    for (const c of node.childNodes ?? []) visit(c);
  };
  visit(page.main);
  return list;
}

/** The two edges of a selection from character `a` of word `i` to character `b` of word `j`. */
function edges(page, list, i, j, a, b) {
  const s = list[i];
  const e = list[j];
  return {
    start: page.tree.edge({ node: s.node, offset: a === undefined ? s.a : s.a + a }, "start"),
    end: page.tree.edge({ node: e.node, offset: b === undefined ? e.b : e.a + b }, "end"),
  };
}

const posted = (x) => {
  const f = x.frames[x.frames.length - 1];
  return { line: f.line, endLine: Math.max(f.line, f.endLine), text: x.text, offset: x.offset };
};

/** The written source with {S} and {E}, "REFUSED", "NOFRAME" or "ERROR ..." of tree `k`. */
async function comment(k, source, edge) {
  if (!edge.start.frames.length || !edge.end.frames.length) return "NOFRAME";
  try {
    const t = tree(k);
    const res = await t.place.planNewThread(source, { kind: "range", start: posted(edge.start), end: posted(edge.end) }, THREAD);
    if ("refused" in res) return "REFUSED";
    return t.edit.applyTextEdits(source, res.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]").split(SM).join("{S}").split(EM).join("{E}");
  } catch (error) {
    return `ERROR ${error.message}`;
  }
}

/** Copy as Markdown of tree `k`, balance off and on. */
function copy(k, source, edge) {
  return [false, true].map((balanceEdges) => {
    try {
      const out = tree(k).copy.rawMarkdownForSelection(source, edge.start, edge.end, { balanceEdges });
      return out === undefined ? null : out;
    } catch (error) {
      return `ERROR ${error.message}`;
    }
  });
}

const NEVER = new Set(["pre", "script", "style", "textarea", "svg"]);
const CLASSES = ["katex-mathml", "math", "math-display", "myst-mermaid-figure", "myst-plantuml-figure",
  "myst-vega-figure", "myst-diagram-figure", "okf-comment", "okf-chip", "sr-only"];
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

const rendered = new Map();
/** The render of the worktree, whose renderer the planners do not change. */
async function render(source) {
  let html = rendered.get(source);
  if (html === undefined) {
    const { renderMyst } = require(path.join(WT, "out/src/core/render/mystRenderer.js"));
    html = (await renderMyst(source)).html;
    if (rendered.size > 500) rendered.clear();
    rendered.set(source, html);
  }
  return html;
}

/**
 * What the page highlights for a written result, as commentPlan.ts decides it: the text between the
 * two marker elements and the images there, without blanks. `before` and `after` are the numbers of
 * highlightable characters of the page before and after the highlight: they say where it starts and
 * ends. An end before its start highlights nothing.
 */
async function shows(written) {
  const { parseHtml } = require(path.join(WT, "out/test/core/render/dom.js"));
  const full = written.split("{S}").join(SM).split("{E}").join(EM).replace("[T]", "");
  let inside = false;
  let started = false;
  let reversed = false;
  let text = "";
  let before = 0;
  let after = 0;
  const visit = (node) => {
    const names = (node.attrs ?? []).map((a) => a.name);
    if (names.includes("data-okf-comment-start")) inside = started = true;
    if (names.includes("data-okf-comment-end")) {
      if (!started) reversed = true;
      inside = false;
    }
    let found = "";
    if (node.nodeName === "#text" && !skipped(node)) found = strip(node.value);
    // An image takes the highlight itself.
    if (node.nodeName === "img") found = "￼";
    if (found) {
      if (inside) text += found;
      else if (!started) before += found.length;
      else after += found.length;
    }
    for (const child of node.childNodes ?? []) visit(child);
  };
  visit(parseHtml(await render(full)));
  // Without an end marker element the page highlights nothing (it shows a badge).
  if (reversed || !started || inside) return { text: "", before: -1, after: -1 };
  return { text, before: text ? before : -1, after: text ? after : -1 };
}

/** The lines of the markers of a written result, counted in the lines of the source without them. */
function markerLines(written) {
  const lines = written.replace(/\n*\[T\]\n?/u, "\n").split("\n");
  let s = -1;
  let e = -1;
  let line = 0;
  for (const text of lines) {
    const bare = text.split("{S}").join("").split("{E}").join("");
    if (text.includes("{S}")) s = line;
    if (text.includes("{E}")) e = line;
    if (!(bare.replace(/^[> \t]*$/u, "") === "" && bare !== text)) line += 1;
  }
  return [s, e];
}

const THREE = (source) => source;
module.exports = { WT, ROOTS, tree, THREAD, SM, EM, words, edges, posted, comment, copy, shows, skipped, strip, markerLines, render, fs, THREE };
