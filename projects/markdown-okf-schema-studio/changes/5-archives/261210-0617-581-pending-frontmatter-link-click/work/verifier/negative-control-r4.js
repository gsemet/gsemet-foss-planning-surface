// Verifier negative control: run the new look test with the style change removed from the built
// output only (out/, a build artifact), then put the built file back. Run from the worktree root.
const fs = require("node:fs");
const { spawnSync } = require("node:child_process");

const built = "out/src/core/preview/styles/propertiesStyles.js";
const original = fs.readFileSync(built, "utf8");
const colour = /#sphinx-myst-preview-content \[data-okf-properties\] \.okf-frontmatter-link\.okf-link-pending,\r?\n[^{]*\{\s*color: inherit;\s*\}/;
const outline = /#sphinx-myst-preview-content \[data-okf-properties\] \.okf-frontmatter-link\.okf-link-pending:focus:not\(:focus-visible\) \{\s*outline: none;\s*\}/;
if (!colour.test(original) || !outline.test(original)) throw new Error("style rules not found in the built file");

const mutants = {
  "whole style change removed": original.replace(colour, "").replace(outline, ""),
  "only the pointer-focus outline rule removed": original.replace(outline, ""),
};
try {
  for (const [name, text] of Object.entries(mutants)) {
    fs.writeFileSync(built, text);
    const run = spawnSync(process.execPath, ["scripts/node-test.mjs", "t", "out/test/page/pendingLinkLookInChromium.test.js"], { encoding: "utf8" });
    console.log(`=== ${name}: exit ${run.status}`);
    const lines = (run.stdout + run.stderr).split(/\r?\n/);
    console.log(lines.filter((line) => /^\s*(✔|✖)|ℹ (pass|fail|skipped)|AssertionError|current mode|no outline|a rule sets|rgb\(/.test(line)).slice(0, 30).join("\n"));
  }
} finally {
  fs.writeFileSync(built, original);
  console.log("built file restored:", fs.readFileSync(built, "utf8") === original);
}
