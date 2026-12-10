// Renders Markdown files of <dir> to preview pages with the worktree's own visual harness
// (real renderer, sanitizer, page bundle and stylesheets); no file of the worktree is changed.
// Run from <wt>: node --import ./scripts/register-myst-patches.mjs render.js <wt> <dir> <name>...
const fs = require("node:fs");
const path = require("node:path");
const [wt, dir, ...names] = process.argv.slice(2);
const read = fs.readFileSync;
fs.readFileSync = function patched(file, ...rest) {
  const match = /zz-verify-([a-z0-9-]+)\.md$/.exec(String(file));
  return match ? read.call(fs, path.join(dir, `${match[1]}.md`), ...rest) : read.call(fs, file, ...rest);
};
const { SCENARIOS } = require(path.join(wt, "out/test/visual/scenarios.js"));
const template = SCENARIOS.find((s) => s.fixture === "45-review-threads");
SCENARIOS.length = 0;
for (const name of names) {
  for (const theme of ["light", "dark"]) {
    SCENARIOS.push({
      id: `review-annotations/zz-${name}-${theme}`, group: template.group, fixture: `zz-verify-${name}`, theme,
      width: template.width, height: template.height, render: { commentsEnabled: true }, contentAssertions: [], description: "verify",
    });
  }
}
require(path.join(wt, "out/test/visual/renderFixtures.js"));
