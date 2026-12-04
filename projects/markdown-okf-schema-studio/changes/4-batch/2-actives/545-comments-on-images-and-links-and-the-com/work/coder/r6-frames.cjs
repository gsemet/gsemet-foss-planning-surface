// Round 6: the posted frames of one word in main and in the worktree.
"use strict";
const path = require("node:path");
const L = require("./r6-lib.cjs");
(async () => {
  for (const [tag, source, from] of require(path.resolve(process.argv[2]))) {
    for (const k of ["base", "head"]) {
      const page = await L.tree(k).frames.renderPage(source);
      const words = L.words(page);
      const i = words.findIndex((w) => w.w === from);
      const edge = L.edges(page, words, i, i);
      console.log(tag, k, JSON.stringify(edge.start.frames), JSON.stringify(edge.start.text), edge.start.offset);
    }
  }
})();
