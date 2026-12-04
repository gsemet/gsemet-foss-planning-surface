// Round 5: the same selection placed and copied by three compiled trees: the worktree (out/), the
// committed head e315377 (exported to out/r5-e315) and the base f2fb635 (verify-545-base).
// Run with: node --import ./scripts/register-myst-patches.mjs <script> from the worktree root.
"use strict";
const path = require("node:path");

const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-11-CR-545";
const ROOTS = {
  head: path.join(WT, "out"),
  e315: path.join(WT, "out/r5-e315/out"),
  base: "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/verify-545-base/out",
};
const load = (k) => {
  const req = (p) => require(path.join(ROOTS[k], p));
  return {
    frames: req("test/core/mapping/rawCopyFrames"),
    place: req("src/core/comments/inFilePlacement"),
    edit: req("src/core/edits/textEdit"),
    copy: req("src/core/mapping/rawCopy"),
    align: req("src/core/mapping/rawCopyAlignment"),
  };
};
const T = { head: load("head"), e315: load("e315"), base: load("base") };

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

/** The two edges of a selection from word `i` to word `j` of the page of tree `k`. */
function edges(page, list, i, j) {
  const s = list[i];
  const e = list[j];
  return {
    start: page.tree.edge({ node: s.node, offset: s.a }, "start"),
    end: page.tree.edge({ node: e.node, offset: e.b }, "end"),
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
    const t = T[k];
    const res = await t.place.planNewThread(source, { kind: "range", start: posted(edge.start), end: posted(edge.end) }, THREAD);
    if ("refused" in res) return "REFUSED";
    return t.edit.applyTextEdits(source, res.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->/u, "[T]").split(SM).join("{S}").split(EM).join("{E}");
  } catch (error) {
    return `ERROR ${error.message}`;
  }
}

function copy(k, source, edge) {
  return ["false", "true"].map((balance) => {
    try {
      const out = T[k].copy.rawMarkdownForSelection(source, edge.start, edge.end, { balanceEdges: balance === "true" });
      return out === undefined ? null : out;
    } catch (error) {
      return `ERROR ${error.message}`;
    }
  });
}

/** A marker alone on its line, or no marker pair: the comment took a block (or was not placed). */
const widened = (written) => !written.includes("{S}") || !written.includes("{E}") || /(^|\n)[> \t]*\{S\}\r?\n(?![ \t>]*\r?\n)/u.test(written) && /(^|\n)\{S\}\r?\n/u.test(written);

module.exports = { WT, ROOTS, T, THREAD, words, edges, comment, copy, posted, SM, EM, widened };
