// Time of one placement (planNewThread) and of one render on a large document, base against head.
// node --import ./scripts/register-myst-patches.mjs perf.js <compiled root>
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const load = (out) => ({
  plan: require(path.join(root, out, "src/core/comments/inFilePlacement.js")).planNewThread,
  render: require(path.join(root, out, "src/core/render/mystRenderer.js")).renderMyst,
});
const SIDES = { base: load("out-base"), head: load("out") };
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
let doc = "";
for (let i = 0; i < 300; i++) {
  doc += `## Section ${i}\n\nparagraph ${i} words\\\n\n- item ${i} first\n  and second\n\n| a | b |\n|---|---|\n| ${i} | y |\n\n:::{note}\ninside ${i}\n\n<img src="a.png">\n:::\n\n`;
}
doc += "tail[^1] words\n\n[^1]: The final note.\n";
const at = (s) => doc.indexOf(s);
const SELECTIONS = {
  "word mid document": { kind: "offsets", start: at("paragraph 150 words"), end: at("paragraph 150 words") + "paragraph".length },
  "tight item": { kind: "offsets", start: at("item 150 first"), end: at("item 150 first") + 4 },
  "img closing a note": { kind: "offsets", start: doc.indexOf('<img', at("inside 150")), end: doc.indexOf('>', doc.indexOf('<img', at("inside 150"))) + 1 },
  "footnote first word": { kind: "offsets", start: at("The final"), end: at("The final") + 3 },
  "footnote last word": { kind: "offsets", start: at("note."), end: at("note.") + 4 },
};
const median = (list) => list.sort((a, b) => a - b)[Math.floor(list.length / 2)];
(async () => {
  console.log(`document: ${doc.length} characters, ${doc.split("\n").length} lines`);
  for (const key of ["base", "head"]) await SIDES[key].render(doc);
  const rows = { render: { base: [], head: [] } };
  for (const name of Object.keys(SELECTIONS)) rows[name] = { base: [], head: [] };
  for (let round = 0; round < 7; round++) {
    for (const key of round % 2 ? ["head", "base"] : ["base", "head"]) {
      let t = performance.now();
      await SIDES[key].render(doc);
      rows.render[key].push(performance.now() - t);
      for (const [name, selection] of Object.entries(SELECTIONS)) {
        t = performance.now();
        await SIDES[key].plan(doc, selection, THREAD);
        rows[name][key].push(performance.now() - t);
      }
    }
  }
  for (const [name, r] of Object.entries(rows)) console.log(`${name}: base ${median(r.base).toFixed(0)} ms, head ${median(r.head).toFixed(0)} ms (median of ${r.base.length})`);
})();
