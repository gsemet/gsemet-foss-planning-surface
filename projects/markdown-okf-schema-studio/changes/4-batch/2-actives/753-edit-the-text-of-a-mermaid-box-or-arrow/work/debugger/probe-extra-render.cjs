// FM-001 S2 on the walk bench, with and without one extra render before the edit.
// Run from the worktree root (compiled `out/` needed), see diagnosis.md.
const path = require("node:path");
const { test } = require("node:test");

const root = process.cwd();
const load = (file) => require(path.join(root, "out", "test", file));
const { openWalk } = load("walks/bench.js");
const { RELEASE_FRONTMATTER, slowDocument } = load("shared/frontmatterDocuments.js");
const { drawn, hintOver } = load("page/chromiumPage.js");

const OWNER = 'tr[data-okf-field="owner"] [data-okf-value-display]';

async function path2(t, extraRender) {
  const walk = await openWalk(t, { files: { "release.md": slowDocument(RELEASE_FRONTMATTER) }, open: "release.md" });
  if (!walk) return;
  const { page } = walk;
  await drawn(page);
  await hintOver(page);
  const identity = () => page.evaluate(() => document.documentElement.getAttribute("data-sphinx-preview-request-id"));
  if (extraRender) {
    await walk.replaceInEditor("## Step 1\n", "## Step 1 \n");
    await page.waitForFunction(() => document.documentElement.getAttribute("data-sphinx-preview-request-id") === "2");
    await page.waitForTimeout(1500);
  }
  const before = await identity();
  const appears = page.waitForFunction((selector) => {
    const shown = document.querySelector(selector)?.textContent;
    return shown?.trim() === "documentation" && document.documentElement.getAttribute("data-sphinx-preview-request-id");
  }, OWNER, { polling: "raf" });
  const started = Date.now();
  await walk.replaceInEditor("owner: platform", "owner: documentation");
  const seen = await (await appears).jsonValue();
  console.log(`PROBE extraRender=${extraRender} before=${before} seen=${seen} valueAfterMs=${Date.now() - started}`);
}

for (const run of [1, 2, 3]) {
  test(`no extra render, run ${run}`, (t) => path2(t, false));
  test(`one extra render, run ${run}`, (t) => path2(t, true));
}
