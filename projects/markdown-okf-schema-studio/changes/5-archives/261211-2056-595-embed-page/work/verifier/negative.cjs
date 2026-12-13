// Verifier probe (CR-595): negative controls of the frame harness. WT=<worktree>
const { test } = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const WT = process.env.WT;
const h = require(path.join(WT, "out/test/page/standaloneFrameHarness.js"));
const { assembleStandalonePage } = require(path.join(WT, "out/src/core/preview/standalonePage.js"));
const { launch } = require(path.join(WT, "out/test/page/chromiumPage.js"));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
const MD = "# Negative\n\ntext\n";
async function run(t, mutate) {
  const browser = await launch(t);
  try {
    const page = await h.builtPage(MD, { themeKind: 1, previewThemeMode: "current" });
    let html = assembleStandalonePage(page.html, page.nonce, h.lookup());
    html = mutate(html, page.nonce);
    const opened = await h.open(browser, html);
    try { await wait(1500); return h.unexpected(opened.problems); } finally { await opened.close(); }
  } finally { await browser.close(); }
}
test("clean control has no unexpected problem", { timeout: 120000 }, async (t) => {
  const p = await run(t, (html) => html); console.log("clean:", JSON.stringify(p)); assert.deepEqual(p, []);
});
test("a nonce-less inline script is caught", { timeout: 120000 }, async (t) => {
  const p = await run(t, (html) => html.replace("</body>", "<script>window.x=1</script></body>")); console.log("nonceless:", JSON.stringify(p)); assert.ok(p.length > 0);
});
test("fetch to the network is caught", { timeout: 120000 }, async (t) => {
  const p = await run(t, (html, n) => html.replace("</body>", `<script nonce="${n}">fetch("https://example.com/x").catch(()=>{})</script></body>`)); console.log("fetch:", JSON.stringify(p)); assert.ok(p.length > 0);
});
test("eval is caught", { timeout: 120000 }, async (t) => {
  const p = await run(t, (html, n) => html.replace("</body>", `<script nonce="${n}">try{eval("1+1")}catch(e){}</script></body>`)); console.log("eval:", JSON.stringify(p)); assert.ok(p.length > 0);
});
test("an external image is caught", { timeout: 120000 }, async (t) => {
  const p = await run(t, (html) => html.replace("</body>", `<img src="https://example.com/a.png"></body>`)); console.log("img:", JSON.stringify(p)); assert.ok(p.length > 0);
});
