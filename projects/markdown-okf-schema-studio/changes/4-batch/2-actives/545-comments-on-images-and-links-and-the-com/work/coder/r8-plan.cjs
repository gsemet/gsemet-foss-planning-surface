// Round 8: the planners of main and of the worktree on the same posted selections (those the head's page
// posts). node --import <wt>/scripts/register-myst-patches.mjs r8-plan.cjs <sel.json>...
"use strict";
const path = require("node:path");
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees";
const tree = (name) => {
  const out = (p) => require(path.join(WT, name, "out/src/core", p));
  return { plan: out("comments/inFilePlacement").planNewThread, apply: out("edits/textEdit").applyTextEdits };
};
const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
(async () => {
  const trees = { main: tree("verify-545-base"), head: tree("batch-11-CR-545") };
  for (const file of process.argv.slice(2)) {
    for (const r of require(path.resolve(file))) {
      if (!r.selection) continue;
      const out = {};
      for (const [k, t] of Object.entries(trees)) {
        const placed = await t.plan(r.source, r.selection, THREAD);
        out[k] = placed.edits ? t.apply(r.source, placed.edits).replace(/<!-- COMMENT:t_1:thread[\s\S]*?-->\n?/u, "")
          .replaceAll("<!-- COMMENT:t_1:start -->", "{S}").replaceAll("<!-- COMMENT:t_1:end -->", "{E}") : placed.refused;
      }
      console.log(r.name, out.main === out.head ? "SAME" : `DIFF\n  main ${JSON.stringify(out.main)}\n  head ${JSON.stringify(out.head)}`);
    }
  }
})();
