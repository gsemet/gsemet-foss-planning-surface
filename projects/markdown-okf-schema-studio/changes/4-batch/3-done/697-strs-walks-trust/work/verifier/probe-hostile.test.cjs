// Verifier probe: what the bench page holds of the scripts of hostile.md, with the current build of the worktree.
// Usage: node probe-hostile.test.cjs <worktree>   (writes nothing)
const path = require("node:path");
const { test } = require("node:test");

const worktree = process.argv[2];
const { openWalk, fixtures } = require(path.join(worktree, "out", "test", "walks", "bench.js"));

test("probe", async (t) => {
  const walk = await openWalk(t, { files: fixtures("trust-security", "hostile.md"), open: "hostile.md" });
  if (!walk) return;
  await walk.page.locator("#sphinx-myst-preview-content p", { hasText: "The reader still sees this sentence." }).waitFor();
  console.log(JSON.stringify(await walk.page.evaluate(() => {
    const content = document.getElementById("sphinx-myst-preview-content");
    return {
      ran: String(window.hostileRan),
      scripts: Array.from(content.querySelectorAll("script")).map((element) => element.outerHTML.slice(0, 120)),
      head: (content.innerHTML.match(/.{0,80}(hostile\.js|hostileRan|frame\.html).{0,80}/g) || []),
    };
  }), null, 1));
});
