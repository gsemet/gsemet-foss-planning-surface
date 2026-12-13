// Differential probe of preview selections and "Copy as Markdown", base against head.
// node --import ./scripts/register-myst-patches.mjs diff-page.js <compiled root>
// For every shown word, word pair and first-to-last passage of each source: the selection the page
// posts (commentCompose edgeOf over RawCopyTree) is placed by planNewThread and copied by
// rawMarkdownForSelection. Reports where the head is worse than the base.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const SOURCES = require("./sources.js");
const load = (out) => {
  const req = (p) => require(path.join(root, out, p));
  return {
    plan: req("src/core/comments/inFilePlacement.js").planNewThread,
    apply: req("src/core/edits/textEdit.js").applyTextEdits,
    render: req("src/core/render/mystRenderer.js").renderMyst,
    copy: req("src/core/mapping/rawCopy.js").rawMarkdownForSelection,
    page: req("test/core/mapping/rawCopyFrames.js").renderPage,
  };
};
const SIDES = { base: load("out/verify-base/out"), head: load("out") };
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const S = "<!-- COMMENT:t_1:start -->";
const E = "<!-- COMMENT:t_1:end -->";

function words(page) {
  const out = [];
  const visit = (node) => {
    if (node.nodeName === "#text") for (const m of node.value.matchAll(/[A-Za-z0-9]{3,}/gu)) out.push({ node, start: m.index, end: m.index + m[0].length, word: m[0] });
    (node.childNodes || []).forEach(visit);
  };
  visit(page.main);
  return out;
}
const edgeOf = (edge) => {
  const frame = edge.frames[edge.frames.length - 1];
  if (!frame || edge.clamp !== undefined) return undefined;
  return { line: frame.line, endLine: Math.max(frame.line, frame.endLine), text: edge.text, offset: Math.max(0, Math.min(edge.offset, edge.text.length)) };
};
const norm = (html) => html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();

async function run(side, source, page, from, to) {
  const first = { node: from.node, offset: from.start };
  const last = { node: to.node, offset: to.end };
  const start = edgeOf(page.tree.edge(first, "start"));
  const end = edgeOf(page.tree.edge(last, "end"));
  const copied = side.copy(page.source, page.tree.edge(first, "start"), page.tree.edge(last, "end"));
  if (!start || !end) return { copied, refused: "block selection" };
  const placed = await side.plan(source, { kind: "range", start, end }, THREAD);
  if (!placed.edits) return { copied, refused: placed.refused };
  const written = side.apply(source, placed.edits);
  const text = written.slice(0, written.indexOf("<!-- COMMENT:t_1:thread"));
  const between = text.slice(text.indexOf(S) + S.length, text.indexOf(E));
  return { copied, text, between, size: between.replace(/\s+/gu, "").length, page: norm((await side.render(written)).html) };
}

(async () => {
  const totals = { sources: SOURCES.length, selections: 0, placedSame: 0, placedNarrower: 0, placedWorse: 0, copySame: 0, copyNarrower: 0, copyWorse: 0 };
  const seen = new Set();
  for (const source of SOURCES) {
    const pages = {};
    const plain = {};
    const lists = {};
    for (const key of ["base", "head"]) {
      pages[key] = await SIDES[key].page(source);
      plain[key] = norm((await SIDES[key].render(source)).html);
      lists[key] = words(pages[key]);
    }
    const count = Math.min(lists.base.length, lists.head.length);
    const picks = [];
    for (let i = 0; i < count; i++) picks.push([i, i]);
    for (let i = 0; i + 1 < count; i++) picks.push([i, i + 1]);
    if (count > 2) picks.push([0, count - 1]);
    for (const [i, j] of picks) {
      totals.selections += 1;
      const r = {};
      for (const key of ["base", "head"]) {
        try { r[key] = await run(SIDES[key], source, pages[key], lists[key][i], lists[key][j]); }
        catch (error) { r[key] = { refused: "threw " + String(error).split("\n")[0], threw: true }; }
      }
      const { base, head } = r;
      const picked = [lists.head[i].word, lists.head[j].word];
      const problems = [];
      if (head.threw && !base.threw) problems.push("head throws");
      if (head.refused && !base.refused) problems.push("head refuses");
      if (!head.refused && !base.refused) {
        if (head.size > base.size) problems.push("head wider");
        if (head.page !== plain.head && base.page === plain.base) problems.push("head changes the page");
        if (picked.some((w) => !head.between.includes(w)) && picked.every((w) => base.between.includes(w))) problems.push("head leaves the selection outside");
        if (head.text === base.text) totals.placedSame += 1;
        else if (head.size < base.size) totals.placedNarrower += 1;
      }
      if (problems.length) totals.placedWorse += 1;
      const copyProblems = [];
      if ((head.copied ?? "").length > (base.copied ?? "").length) copyProblems.push("copy longer");
      if (picked.some((w) => !(head.copied ?? "").includes(w)) && picked.every((w) => (base.copied ?? "").includes(w))) copyProblems.push("copy misses the selection");
      if (head.copied === base.copied) totals.copySame += 1;
      else if (!copyProblems.length) totals.copyNarrower += 1;
      if (copyProblems.length) totals.copyWorse += 1;
      for (const [kind, list, a, b] of [["place", problems, base.text ?? base.refused, head.text ?? head.refused], ["copy", copyProblems, base.copied, head.copied]]) {
        if (!list.length) continue;
        const key = kind + list.join() + "|" + source + "|" + b;
        if (seen.has(key)) continue;
        seen.add(key);
        console.log(`${kind}: ${list.join(", ")}: source=${JSON.stringify(source)} sel=${JSON.stringify(picked)}\n   base=${JSON.stringify(a)}\n   head=${JSON.stringify(b)}`);
      }
    }
  }
  console.log(JSON.stringify(totals));
})();
