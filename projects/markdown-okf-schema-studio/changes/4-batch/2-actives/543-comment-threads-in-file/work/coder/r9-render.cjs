// CR-543 round 9: Studio's HTML of a few sources. Reads the project only; writes nothing.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r9-render.cjs <worktree> <cases.json>
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const { renderMyst } = require(path.join(WT, "out/src/core/render/mystRenderer.js"));

const S = "<!-- COMMENT:t_probe001:start -->";
const E = "<!-- COMMENT:t_probe001:end -->";
const SOURCES = require(path.resolve(process.argv[3]));

(async () => {
  for (const source of SOURCES) {
    const written = source.replaceAll("«S»", S).replaceAll("«E»", E);
    console.log(`=== ${JSON.stringify(source)}\n${(await renderMyst(written)).html}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
