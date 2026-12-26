// CR-692 verifier: how many chunks the page of the mixed document has, with some of its parts removed.
// Usage: node --import ./scripts/register-myst-patches.mjs probe-chunks.js <build root>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const load = (...parts) => require(path.join(process.argv[2], "out", ...parts));
const { buildPage, recordOfPage } = load("test", "page", "chromiumPage.js");
const { sections } = load("test", "core", "render", "incrementalCorpus.js");
const source = fs.readFileSync(path.join(__dirname, "probe-positions.js"), "utf8");
const section = source.slice(source.indexOf("const B ="), source.indexOf("// ---- the page"));
const { mixed } = new Function(section + "; return { mixed };")();
const base = `${mixed({ front: false, leading: true })}\n${sections(40).join("\n\n")}\n`;
const noFoot = base.replace(/\[\^[a-z0-9]+\]:?/g, "x");
(async () => {
  for (const [name, text] of [["mixed + sections", base], ["without footnotes", noFoot]]) {
    const record = recordOfPage(await buildPage(text));
    console.log(name, "chunks", record.sanitizedChunks?.length, "outdated", record.outdated);
  }
  process.exit(0);
})();
