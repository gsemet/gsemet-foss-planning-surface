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
const SIDES = { base: load("out-base"), head: load("out") };
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const S = "<!-- COMMENT:t_1:start -->";
const E = "<!-- COMMENT:t_1:end -->";

const SOURCES = [
  "cost $5 for alpha\nand $10 for bravo\n",
  "- cost $5 alpha\n  and $10 bravo\n- other\n",
  "> cost $5 alpha\n> and $10 bravo\n",
  "{alpha} bravo\ncharlie {delta\necho} foxtrot\n",
  "- set {alpha\n  bravo} charlie\n- delta\n",
  "{term}`alpha\nbravo` charlie delta\n",
  "alpha bravo\n---\ncharlie\n",
  "alpha | bravo\ncharlie delta\n--- | ---\necho\n",
  "| alpha |\n|---|\n| bravo |\n--- | ---\ncharlie\n",
  "alpha | bravo\n:--|--:\ncharlie | delta\n",
  "> alpha | bravo\n> --- | ---\n> charlie | delta\n",
  "text alpha|bravo\n---\n\ncharlie\n",
  "alpha | bravo\n--- | ---\ncharlie\\\\ | delta\\\n",
  "- item alpha\n\n    # bravo\n",
  "charlie\n    # delta echo\n",
  "    # echo golf\n\nafter\n",
  "1. foxtrot\n\n    #golf hotel\n",
  "alpha\n    #bravo continuation\n",
  "1. foxtrot\n\n    ## Golf hotel ##\n\nindia\n",
  "alpha\\\nbravo charlie\n",
  "alpha \\\\\n",
  "`delta\\`\necho foxtrot\n",
  "foxtrot\\\n\ngolf\n",
  "- hotel\\\n- india\n",
  "> juliet\\\n> kilo\n",
  "# lima mike\\\n\nnovember\n",
  "oscar **papa\\**\nquebec\n",
  "x[^1] y[^2]\n\n[^1]: alpha bravo\n[^2]: charlie delta\n",
  "x[^1] z[^1]\n\n[^1]: echo foxtrot\n\nafter words\n",
  "- x[^1]\n\n  [^1]: golf hotel\n",
  "> x[^1]\n>\n> [^1]: india juliet\n\nkilo\n",
  "x[^1]\n\n[^1]: lima\n    mike november\n",
  "x[^1]\n\n[^1]: oscar *papa* `quebec` romeo.\n",
  "- alpha\n  bravo\n  - charlie\n    delta\n",
  "1. echo\n   foxtrot\n2. golf\n",
  "- [ ] hotel\n  india juliet\n- [x] kilo\n",
  "- juliet\nkilo lima\n- mike\n",
  "- *lima\n  mike* november\n- oscar\n",
  "- [oscar\n  papa](b.md) quebec\n- romeo\n",
  "- ![romeo\n  sierra](a.png) tango uniform\n- victor\n",
  "- uniform[^1]\n  victor whisky\n\n[^1]: w\n",
  "- xray  \n  yankee zulu\n- a1\n",
  "- zulu ` alpha2\n  bravo2\n- c1\n",
  "- charlie2\n  delta2 `echo2\n- foxtrot2`\n",
  "- alpha\n  <br>\n  bravo\n- charlie\n",
  "- <em>alpha</em> bravo\n  charlie\n- delta\n",
  "- <div>alpha\n  bravo</div>\n- charlie\n",
  "- alpha\n  <!-- bravo -->\n  charlie\n- delta\n",
  "- alpha $x$ bravo\n  ![c](a.png) delta\n- echo\n",
  "alpha $$\nbravo\n",
  "- charlie\n  $$\n  x\n  $$\n  delta echo\n",
  "echo foxtrot\n$$x$$\ngolf\n",
  "golf $$ hotel\nindia\n",
  "alpha\n$$\nx\n$$ (eq)\nbravo\n",
  "> alpha bravo\n> $$\n> x\n> $$\n> charlie\n",
  "[https://e.org/a]\n\n[https://e.org/a]: https://e.org/a\n",
  "see [https://e.org/b] now\n\n[https://e.org/b]: x.md\n",
  "see [https://e.org/c] [delta] here\n\n[delta]: y.md\n\n[https://e.org/c]: x.md\n",
  "see [https://e.org/c][] here\n\n[https://e.org/c]: x.md\n",
  "see [[https://e.org/f]] here\n\n[https://e.org/f]: x.md\n",
  "see \\[https://e.org/g] here\n\n[https://e.org/g]: x.md\n",
  "see `[https://e.org/h]` here\n\n[https://e.org/h]: x.md\n",
  "- item alpha\n\n  ![https://e.org/i] bravo\n\n[https://e.org/i]: a.png\n",
  "x\n\n:::{note}\nalpha bravo\n:::\n\n:::{note}\n<img src=\"a.png\">\n:::\n",
  ":::{note}\nalpha bravo\n\n<img src=\"a.png\">\n:::\n\ncharlie\n",
  "> [!TIP]\n> alpha bravo\n>\n> <img src=\"a.png\">\n\ncharlie\n",
  "::::{note}\n:::{warning}\nalpha\n\n<img src=\"a.png\">\n:::\n::::\n",
  ":::{note}\n- alpha\n\n  <img src=\"a.png\">\n:::\n",
  ":::{note}\n> alpha\n\n<img src=\"a.png\">\n:::\n",
  ":::{note}\nalpha<br>\nbravo <img src=\"a.png\">\n:::\n",
];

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
