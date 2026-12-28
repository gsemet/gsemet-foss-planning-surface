const path = require("node:path");
const { test } = require("node:test");
const worktree = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-712";
const { openWalk } = require(path.join(worktree, "out/test/walks/bench.js"));
const { fileBrowser } = require(path.join(worktree, "out/test/page/chromiumPage.js"));
test("why not ready", async (t) => {
  const browser = await fileBrowser(t);
  console.log("browser", browser && browser.version());
  const newContext = browser.newContext.bind(browser);
  browser.newContext = async (...args) => {
    const context = await newContext(...args);
    context.on("response", async (r) => { const b = await r.text().catch(() => ""); console.log("response", r.url(), b.length, b.replace(/<style[^]*?<\/style>/g, "").replace(/<script[^]*?<\/script>/g, "[script]").replace(/<[^>]+>/g, " ").replace(/\s+/g, " ").slice(0,900)); });
    context.on("page", (page) => {
      page.on("console", (m) => console.log("console", m.text().slice(0, 300)));
      page.on("pageerror", (e) => console.log("pageerror", e.message));
      page.on("requestfailed", (r) => console.log("requestfailed", r.url(), r.failure()?.errorText));
      page.on("response", (r) => { if (r.status() >= 400) console.log("status", r.status(), r.url()); });
    });
    return context;
  };
  await openWalk(t, { files: { "a.md": "# A\n" }, open: "a.md" });
  console.log("ready");
});
