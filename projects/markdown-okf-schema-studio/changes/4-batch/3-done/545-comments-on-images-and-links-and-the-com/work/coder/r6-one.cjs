// Round 6: <cases module> [trees [filter]]; each tree reads its own page.
"use strict";
const path = require("node:path");
const L = require("./r6-lib.cjs");

(async () => {
  const cases = require(path.resolve(process.argv[2]));
  const trees = (process.argv[3] ?? "base,e315,r5,head").split(",");
  const only = process.argv[4] ? new RegExp(`^(?:${process.argv[4]})$`, "u") : undefined;
  for (const [tag, source, from, to = from] of cases) {
    if (only && !only.test(tag)) continue;
    console.log(`\n### [${tag}] ${JSON.stringify(source)} select ${from}${to === from ? "" : ` .. ${to}`}`);
    for (const k of trees) {
      const page = await L.tree(k).frames.renderPage(source);
      const words = L.words(page);
      const i = words.findIndex((w) => w.w === from);
      const j = words.findIndex((w, n) => n >= i && w.w === to);
      if (i < 0 || j < 0) {
        console.log(k, "no words", words.map((w) => w.w).join(" "));
        continue;
      }
      const edge = L.edges(page, words, i, j);
      const written = await L.comment(k, source, edge);
      const shown = /^(REFUSED|ERROR|NOFRAME)/u.test(written) ? { text: "-" } : await L.shows(written);
      console.log(k.padEnd(4), JSON.stringify(written.replace(/\n*\[T\]/u, "")), "| shows", JSON.stringify(shown.text), "| copy", ...L.copy(k, source, edge).map((c) => JSON.stringify(c)));
    }
  }
})();
