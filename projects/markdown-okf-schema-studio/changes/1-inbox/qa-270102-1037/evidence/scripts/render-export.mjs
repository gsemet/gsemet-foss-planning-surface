import { createRequire } from "node:module"; import { pathToFileURL } from "node:url";
const [w, html, png] = process.argv.slice(2);
const { chromium } = createRequire(w + "/package.json")("playwright-core");
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1100, height: 900 } });
const errors = []; p.on("console", m => m.type() === "error" && errors.push(m.text().slice(0, 200)));
await p.goto(pathToFileURL(html).href); await p.getByRole("heading", { name: "Diagrams" }).scrollIntoViewIfNeeded(); await p.mouse.wheel(0, 500); await p.waitForTimeout(800);
await p.screenshot({ path: png }); console.log("errors", errors); await b.close();
