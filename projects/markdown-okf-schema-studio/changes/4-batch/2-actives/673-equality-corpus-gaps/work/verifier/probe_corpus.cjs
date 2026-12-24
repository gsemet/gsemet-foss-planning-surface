// Verifier probe, run from the CR worktree after probe_setup.mjs: what the base corpus and the head
// corpus give the edit equality tests, what the head's check says of each, and refusals on prepared
// text of the Verifier's own.
const path = require("node:path");

const load = (tree) => require(path.join(process.cwd(), "out/verifier", tree, "out/test/page/editEqualityCorpus.js"));
const base = load("base");
const head = load("head");

const changed = (corpus, d) => d.edits.filter((e) => {
  const before = e.prepare ? e.prepare(d.text) : d.text;
  return corpus.textOf(e.apply(before)) !== corpus.textOf(before);
}).length;
const verdict = (run) => { try { run(); return "passes"; } catch (error) { return `FAILS: ${error.message}`; } };

for (const [label, corpus] of [["base corpus 771f1f60", base], ["head corpus 462e7ae", head]]) {
  console.log(`== ${label}, head's assertTestsSomething`);
  for (const d of corpus.shippedDocuments()) {
    console.log(`${d.name}: ${d.edits.length} edits, ${changed(corpus, d)} change the text; check ${verdict(() => head.assertTestsSomething(d))}`);
  }
}

console.log("== refusals on prepared text (head)");
const cases = [
  ["headings, list and fence only", "# Title of the page\n\n- an item of a list, long enough to pass the fifty characters\n\n```\ncode that is long enough to pass the fifty characters line\n```\n"],
  ["empty document", ""],
  ["prose with no word to replace", "The cat sat on the mat and the dog ran off to the big red van."],
  ["wrapped prose with : ; ( ) \"", "A paragraph wrapped over several lines: it holds (brackets); \"quotes\"\nand a second line with words that the edit can change."],
];
for (const [label, text] of cases) {
  const d = head.shippedDocument("prepared/x.md", text);
  console.log(`${label}: ${d.edits.length} edits; ${verdict(() => head.assertTestsSomething(d))}`);
}
const good = head.shippedDocument("prepared/x.md", cases[3][1]);
console.log(`a shipped document with edits and an empty case list: ${verdict(() => head.assertTestsSomething(good, []))}`);
console.log(`an edit that changes nothing among good ones: ${verdict(() => head.assertTestsSomething({ ...good, edits: [...good.edits, { name: "nothing", place: "first", apply: (t) => t }] }))}`);

console.log("== every corpus document (head), with all its edits");
const all = [...head.corpusDocuments(), ...head.shippedDocuments()];
const refused = all.filter((d) => verdict(() => head.assertTestsSomething(d)) !== "passes").map((d) => d.name);
console.log(`${all.length} documents, refused: ${refused.join(", ") || "none"}`);
