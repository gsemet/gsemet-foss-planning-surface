// Verifier probe, pass 2: EDIT-142 S10/S11 under the floating toolbar, real web-host page in Chromium.
// usage: node toolbar.cjs <root>
const path = require("node:path");
const src = require("node:fs").readFileSync(path.join(__dirname, "probe.cjs"), "utf8");
// The helpers of probe.cjs, without its main run.
const helpers = src.slice(0, src.indexOf("(async () => {\n  fs.mkdirSync"));
const body = `
const ROW = "flowchart LR\\n  A[Alpha] --> B[Beta] --> C[Gamma] --> D[Delta] --> E[Epsilon] --> F[Zeta] --> G[Omega]";
const FILL = Array.from({ length: 30 }, (_, i) => "Line " + i + " of plain text.").join("\\n\\n");
const TEXT = ["# Edges", "", FILL, "", "\\u0060\\u0060\\u0060mermaid", ROW, "\\u0060\\u0060\\u0060", "", FILL, ""].join("\\n");
const BAR = "[data-sphinx-preview-toolbar]";
const look = (f, s) => f.evaluate((w) => {
  const n = document.querySelector(w), r = n.getBoundingClientRect();
  return { reached: n.contains(document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2)),
    left: Math.round(r.left), top: Math.round(r.top), right: Math.round(r.right), bottom: Math.round(r.bottom) };
}, s);
withStudio(TEXT, "light", async (page, f) => {
  if (await f.locator("[data-sphinx-preview-toolbar-more]").isHidden()) {
    await f.dispatchEvent("[data-sphinx-preview-toolbar-collapse]", "click");
    await page.waitForTimeout(1500);
  }
  await still(f);
  const node = 'g.node[data-id="G"]';
  const start = await middle(f, node);
  const bar = await look(f, BAR);
  await f.evaluate((by) => window.scrollBy(0, by), start.y - bar.bottom - 30);
  await settle(f);
  const p = await middle(f, node);
  console.log("toolbar", JSON.stringify(bar), "box middle", Math.round(p.x), Math.round(p.y));
  await click(page, f, p);
  console.log("Comment", JSON.stringify(await look(f, COMMENT)));
  console.log("Edit", JSON.stringify(await look(f, EDIT)));
  await f.click(EDIT);
  await settle(f);
  const field = await look(f, INPUT);
  await f.evaluate((by) => window.scrollBy(0, by), (field.top + field.bottom) / 2 - bar.bottom + 20);
  await settle(f);
  console.log("field under the toolbar's rows", JSON.stringify(await look(f, INPUT)), "toolbar bottom", bar.bottom);
}).then(() => process.exit(0), (e) => { console.error(e); process.exit(1); });
`;
eval(helpers.replace("process.argv.slice(2)", '[process.argv[2], "after", ""]') + body);
