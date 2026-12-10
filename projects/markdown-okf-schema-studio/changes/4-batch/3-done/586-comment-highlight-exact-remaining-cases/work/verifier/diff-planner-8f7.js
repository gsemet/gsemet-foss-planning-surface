// Differential probe of planNewThread, base against head, on adversarial shapes.
// node --import ./scripts/register-myst-patches.mjs diff-planner.js <compiled root>
// For every word, word pair and first-to-last span of each source (offsets selections), reports where
// the head is worse than the base: refused, wider, the selection left outside the markers, or a page
// that the markers change.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const load = (out) => ({
  plan: require(path.join(root, out, "src/core/comments/inFilePlacement.js")).planNewThread,
  apply: require(path.join(root, out, "src/core/edits/textEdit.js")).applyTextEdits,
  render: require(path.join(root, out, "src/core/render/mystRenderer.js")).renderMyst,
});
const SIDES = { base: load("out/verify-base/out"), head: load("out") };
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const S = "<!-- COMMENT:t_1:start -->";
const E = "<!-- COMMENT:t_1:end -->";

const SOURCES = require("./sources.js");

function spans(source) {
  const words = [...source.replace(/https?:\/\/\S+|<[^>\n]*>/gu, (m) => " ".repeat(m.length)).matchAll(/[A-Za-z0-9]{3,}|\bx\b/gu)]
    .map((m) => ({ start: m.index, end: m.index + m[0].length }));
  const out = [...words];
  for (let i = 0; i + 1 < words.length; i++) out.push({ start: words[i].start, end: words[i + 1].end });
  if (words.length > 2) out.push({ start: words[0].start, end: words[words.length - 1].end });
  return out;
}

const norm = (html) => html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/>\s+</gu, "><")
  .replace(/\n{2,}/gu, "\n")
  .trim();

async function place(side, source, selection) {
  const placed = await side.plan(source, { kind: "offsets", ...selection }, THREAD);
  if (!placed.edits) return { refused: placed.refused };
  const written = side.apply(source, placed.edits);
  const text = written.slice(0, written.indexOf("<!-- COMMENT:t_1:thread"));
  const from = text.indexOf(S);
  const to = text.indexOf(E);
  const between = text.slice(from + S.length, to);
  return { text, between, size: between.replace(/\s+/gu, "").length, page: norm((await side.render(written)).html) };
}

(async () => {
  const totals = { selections: 0, same: 0, narrower: 0, worse: 0 };
  for (const source of SOURCES) {
    const pages = { base: norm((await SIDES.base.render(source)).html), head: norm((await SIDES.head.render(source)).html) };
    const seen = new Set();
    for (const selection of spans(source)) {
      totals.selections += 1;
      const base = await place(SIDES.base, source, selection);
      const head = await place(SIDES.head, source, selection);
      const picked = source.slice(selection.start, selection.end);
      const problems = [];
      if (head.refused && !base.refused) problems.push("head refuses");
      if (!head.refused && !base.refused) {
        if (head.size > base.size) problems.push("head wider");
        if (head.page !== pages.head && base.page === pages.base) problems.push("head changes the page");
        if (!head.between.includes(picked) && base.between.includes(picked)) problems.push("head leaves the selection outside");
        if (head.text === base.text) totals.same += 1;
        else if (head.size < base.size) totals.narrower += 1;
      }
      if (problems.length) {
        totals.worse += 1;
        const key = problems.join() + "|" + head.text;
        if (!seen.has(key)) {
          seen.add(key);
          console.log(`${problems.join(", ")}: source=${JSON.stringify(source)} sel=${JSON.stringify(picked)}\n   base=${JSON.stringify(base.text ?? base.refused)}\n   head=${JSON.stringify(head.text ?? head.refused)}`);
        }
      }
    }
  }
  console.log(JSON.stringify({ sources: SOURCES.length, ...totals }));
})();
