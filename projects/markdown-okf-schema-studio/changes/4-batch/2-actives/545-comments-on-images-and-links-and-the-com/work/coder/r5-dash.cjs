// Round 5: where a row opening with "- " that looks like a table delimiter still takes more.
// Every word of each source: copy and comment on the worktree, e315377, f2fb635 and round 4.
"use strict";
const path = require("node:path");
const lib = require("./r5-lib.cjs");
const { highlight, strip } = require("./r5-judge.cjs");

const four = (k) => require(path.join(lib.WT, "out/r5-r4", k));
const r4copy = (source, edge) => four("src/core/mapping/rawCopy").rawMarkdownForSelection(source, edge.start, edge.end, { balanceEdges: false });

const cases = {
  head: "alpha | bravo\n- | -\n",
  headLater: "alpha | bravo\n- | -\ncharlie\n",
  quoted: "> alpha | bravo\n> - | -\n",
  item: "- alpha | bravo\n- | -\n",
  note: ":::{note}\nalpha | bravo\n- | -\n:::\n",
  pipes: "| alpha | bravo |\n- | -\n",
  fn: "x[^1]\n\n[^1]: First note.\n\n    alpha | bravo\n    - | -\n",
};

(async () => {
  for (const [name, source] of Object.entries(cases)) {
    const page = await lib.T.head.frames.renderPage(source);
    const list = lib.words(page);
    console.log(`## ${name} ${JSON.stringify(source)}`);
    for (let i = 0; i < list.length; i += 1) {
      const word = list[i].w;
      const edge = lib.edges(page, list, i, i);
      if (!edge.start.frames.length || !edge.end.frames.length) continue;
      const copies = ["head", "e315", "base"].map((k) => lib.copy(k, source, edge)[0]);
      copies.push(r4copy(source, edge) ?? null);
      const marks = [];
      for (const k of ["head", "e315"]) {
        const written = await lib.comment(k, source, edge);
        marks.push(written.includes("{S}") && (await highlight(written)) === strip(word) ? "exact" : "wide");
      }
      console.log(`  ${word} copy head/e315/base/r4 ${copies.map((c) => JSON.stringify(c)).join(" ")} comment ${marks.join("/")}`);
    }
  }
})().catch((error) => { console.error(error); process.exit(1); });
