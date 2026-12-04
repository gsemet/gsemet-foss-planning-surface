// Round 5: how the render writes a generated admonition title, display math and a code block.
"use strict";
const path = require("node:path");

const { renderMyst } = require(path.join(process.cwd(), "out/src/core/render/mystRenderer.js"));

(async () => {
  for (const source of ["a <!-- c -> d --> b\n", "- a\n\n<!--\nlong <b>\n-->\n", "> <!-- c -->\n> words\n", "```{mermaid}\ngraph TD; A-->B\n```\n", "a {abbr}`HTML (Hyper)` b\n"]) {
    console.log(JSON.stringify((await renderMyst(source)).html.slice(0, 600)));
  }
})().catch((error) => { console.error(error); process.exit(1); });
