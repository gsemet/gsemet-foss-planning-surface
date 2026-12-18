// Verifier CR-642: photograph 10 pages of the built site, before and after, light mode, 1280 px, full page.
// usage: node shoot.mjs <beforeSiteDir> <afterSiteDir> <outDir> <playwrightCoreDir>
import { createRequire } from "node:module";
import http from "node:http";
import fs from "node:fs";
import path from "node:path";

const [beforeDir, afterDir, outDir, pwDir] = process.argv.slice(2);
const require = createRequire(path.join(pwDir, "package.json"));
const { chromium } = require("playwright-core");

const PAGES = [
  ["01-home", "requirements/"],
  ["02-scope-gfm", "requirements/gfm/"],
  ["03-scope-delivery-apart", "requirements/delivery/"],
  ["04-embed-001", "requirements/embed/StRS-MDOKFSTUDIO-EMBED-001/"],
  ["05-usecase-diagram-gfm-001", "requirements/gfm/StRS-MDOKFSTUDIO-GFM-001/"],
  ["06-usecase-shared-state-edit-007", "requirements/editing/StRS-MDOKFSTUDIO-EDIT-007/"],
  ["07-usecase-no-paths-mdext-001", "requirements/markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001/"],
  ["08-behaviour-table-diag-001", "requirements/diagrams/SwRS-MDOKFSTUDIO-DIAG-001/"],
  ["09-behaviour-exempt-work-056", "requirements/workspace/SwRS-MDOKFSTUDIO-WORK-056/"],
  ["10-behaviour-retired-preview-076-history", "requirements/preview/SwRS-MDOKFSTUDIO-PREVIEW-076/"],
];

const MIME = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".svg": "image/svg+xml", ".json": "application/json" };
function serve(dir) {
  const server = http.createServer((req, res) => {
    let p = decodeURIComponent(new URL(req.url, "http://x").pathname);
    let file = path.join(dir, p);
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
    if (!fs.existsSync(file)) { res.writeHead(404); res.end("nf"); return; }
    res.writeHead(200, { "content-type": MIME[path.extname(file)] ?? "application/octet-stream" });
    fs.createReadStream(file).pipe(res);
  });
  return new Promise((resolve) => server.listen(0, "127.0.0.1", () => resolve(server)));
}

fs.mkdirSync(outDir, { recursive: true });
const servers = { before: await serve(beforeDir), after: await serve(afterDir) };
const browser = await chromium.launch();
const report = [];
try {
  for (const side of ["before", "after"]) {
    const port = servers[side].address().port;
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: "light", deviceScaleFactor: 1 });
    for (const [name, url] of PAGES) {
      const page = await context.newPage();
      const errors = [];
      page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
      page.on("pageerror", (e) => errors.push(String(e)));
      page.on("requestfailed", (r) => errors.push(`requestfailed ${r.url()}`));
      await page.goto(`http://127.0.0.1:${port}/${url}`, { waitUntil: "networkidle" });
      if (name.includes("history")) { await page.locator(`label[for="history"]`).first().click(); if (!(await page.isChecked("#history"))) throw new Error("history not checked on " + side); }
      await page.waitForTimeout(400);
      const dims = await page.evaluate(() => ({ h: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
      await page.screenshot({ path: path.join(outDir, `${name}-${side}.png`), fullPage: true });
      report.push({ side, name, url, errors, ...dims });
      await page.close();
    }
    await context.close();
  }
} finally {
  await browser.close();
  servers.before.close(); servers.after.close();
}
fs.writeFileSync(path.join(outDir, "shoot-report.json"), JSON.stringify(report, null, 1));
console.log(JSON.stringify(report.map((r) => [r.side, r.name, r.h, r.sw, r.cw, r.errors.length])));
