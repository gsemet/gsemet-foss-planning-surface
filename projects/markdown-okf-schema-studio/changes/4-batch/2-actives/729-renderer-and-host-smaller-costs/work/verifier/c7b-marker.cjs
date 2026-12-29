const path = require("node:path");
const fs = require("node:fs");
const [root] = process.argv.slice(2);
const h = require(path.resolve(root, "out/test/page/chromiumPage.js"));
const { DEPTH_MARKER_TEXT } = require(path.resolve(root, "out/src/core/security/html-sanitizer.js"));
const marker = DEPTH_MARKER_TEXT ?? "Content cut: nesting is too deep for the preview.";
const lines = (u, n) => Array.from({ length: n }, () => u).join("\n");
(async () => {
  console.log("marker text:", marker);
  for (const [unit, n] of [["<div>", 16000], ["<span>", 16000], ["<details>", 16000], [":::{note}", 2000], ["<p>", 16000], ["<li>", 16000]]) {
    const page = await h.buildPage(`# Before\n\n${lines(unit, n)}\nLast line inside.\n`);
    const html = fs.readFileSync(page, "utf8");
    console.log(`${unit} x ${n}`.padEnd(20), "markers in the sanitized page:", html.split(marker).length - 1, "| diagnostics:", h.recordOfPage(page).diagnostics.map((d) => d.code).join(",") || "none");
  }
  process.exit(0);
})();
