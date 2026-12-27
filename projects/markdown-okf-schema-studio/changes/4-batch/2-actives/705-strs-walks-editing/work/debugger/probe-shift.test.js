// Debugger probe (CR-705): when does the content above the selected lines move, around the EDIT-010 S1 drag?
// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
const { test } = require("node:test");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { openWalk } = require(`${W}/out/test/walks/bench.js`);

const CONTENT = "#sphinx-myst-preview-content";
const source = ["# Raw copy", "", "Intro with **bold** and a [link](https://example.com/page) here.", "",
  ":::{note} Heads up", "Paragraph before the table.", "", "| Name | Value |", "| ---- | ----- |",
  "| one  | first |", ":::", "", "Closing line.", "", "[ref]: https://example.com/ref", ""].join("\n");

test("layout around the drag", async (t) => {
  const walk = await openWalk(t, { files: { "raw-copy.md": source }, open: "raw-copy.md" });
  if (!walk) return;
  const page = walk.page;
  await page.locator(`${CONTENT} td`, { hasText: "first" }).waitFor();
  await page.evaluate((selector) => {
    const root = document.querySelector(selector);
    window.__log = [];
    const t0 = performance.now();
    const snap = (why) => {
      const origin = root.getBoundingClientRect();
      const td = root.querySelector("td");
      window.__log.push(`${(performance.now() - t0).toFixed(0)} ${why} content.top=${origin.top.toFixed(2)} h=${origin.height.toFixed(2)} td=${(td.getBoundingClientRect().top - origin.top).toFixed(2)}`
        + ` | ${[...root.children].map((c) => `${c.tagName}.${String(c.className).slice(0, 24)}:${(c.getBoundingClientRect().top - origin.top).toFixed(1)}+${c.getBoundingClientRect().height.toFixed(1)}`).join(" ")}`);
    };
    snap("start");
    new MutationObserver((records) => {
      const what = records.map((r) => r.type === "attributes" ? `attr ${r.attributeName}=${String(r.target.getAttribute(r.attributeName)).slice(0, 200)} on ${r.target.nodeName}.${String(r.target.className).slice(0, 30)}`
        : `+[${[...r.addedNodes].map((n) => `${n.nodeName}.${String(n.className ?? "").slice(0, 30)}`)}] -[${[...r.removedNodes].map((n) => `${n.nodeName}.${String(n.className ?? "").slice(0, 30)}`)}] in ${r.target.nodeName}.${String(r.target.className).slice(0, 30)}`);
      snap(`mutation ${[...new Set(what)].slice(0, 6).join("; ")}`);
    }).observe(document.documentElement, { subtree: true, childList: true, attributes: true });
    for (const type of ["mousedown", "mouseup"]) addEventListener(type, () => snap(type), true);
    document.fonts.ready.then(() => snap("fonts ready"));
    document.fonts.addEventListener("loadingdone", () => snap("fonts loadingdone"));
  }, CONTENT);
  const root = page.locator(CONTENT);
  const corner = await root.boundingBox();
  await page.mouse.move(corner.x + 20, corner.y + 209);
  await page.mouse.down();
  await page.mouse.move(corner.x + 140, corner.y + 260, { steps: 10 });
  await page.mouse.up();
  await new Promise((done) => setTimeout(done, 1500));
  for (const line of await page.evaluate(() => window.__log)) console.log(line);
});
