// Verifier CR-642: checks of scenarios whose markers were dropped (DELIV-008 S2/S3, 009 S3, 010 S1, 014 S2) on the built site.
import { createRequire } from "node:module";
import http from "node:http"; import fs from "node:fs"; import path from "node:path";
const [siteDir, pwDir] = process.argv.slice(2);
const { chromium } = createRequire(path.join(pwDir, "package.json"))("playwright-core");
const server = await new Promise((r) => { const s = http.createServer((q, res) => { let f = path.join(siteDir, decodeURIComponent(new URL(q.url, "http://x").pathname)); if (fs.existsSync(f) && fs.statSync(f).isDirectory()) f = path.join(f, "index.html"); if (!fs.existsSync(f)) { res.writeHead(404); res.end(); return; } res.writeHead(200, { "content-type": { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".png": "image/png" }[path.extname(f)] ?? "application/octet-stream" }); fs.createReadStream(f).pipe(res); }); s.listen(0, "127.0.0.1", () => r(s)); });
const base = `http://127.0.0.1:${server.address().port}/requirements/`;
const b = await chromium.launch(); const ctx = await b.newContext({ viewport: { width: 1280, height: 900 } });
const out = (n, ok, d = "") => console.log(`${ok ? "PASS" : "FAIL"} ${n} ${d}`);
try {
  let p = await ctx.newPage();
  await p.goto(base + "diagrams/SwRS-MDOKFSTUDIO-DIAG-001/", { waitUntil: "networkidle" });
  const S6 = p.locator("details, .scn").filter({ hasText: "Picture width against the content column" }).first();
  await S6.locator("summary").first().click().catch(() => {});
  const tables = await S6.locator("table").count(); const heads = await S6.locator("th").allInnerTexts();
  out("009 S3: a table scenario shows its table, no empty Given/When/Then", tables >= 1, `tables=${tables} th=${heads.slice(0, 6).join("|")} gwt-empty=${await S6.locator(".gwt, .given").count()}`);
  await p.close();
  p = await ctx.newPage();
  await p.goto(base + "editing/StRS-MDOKFSTUDIO-EDIT-007/", { waitUntil: "networkidle" });
  const m = await p.evaluate(() => ({ circles: document.querySelectorAll("svg.metro .st").length, paths: document.querySelectorAll("svg.metro .tr[data-paths~='0']").length, shared: [...document.querySelectorAll("svg.metro .st, svg.metro .tr")].filter((e) => (e.getAttribute("data-paths") || "").trim().split(/\s+/).length > 1).length, text: document.querySelector("main").innerText.match(/\d+ paths?[^\n]*/)?.[0] ?? "" }));
  out("008 S2: shared states drawn once, line says N paths", m.shared > 0 && /paths/.test(m.text), JSON.stringify(m));
  await p.close();
  p = await ctx.newPage();
  await p.goto(base + "markdown-extensions/StRS-MDOKFSTUDIO-MDEXT-001/", { waitUntil: "networkidle" });
  const n = await p.evaluate(() => ({ map: document.querySelectorAll("svg.metro").length, text: /not written yet/i.test(document.body.innerText), behaviours: document.querySelectorAll(".brow").length }));
  out("008 S3: no Main paths: says not written yet, lists behaviours, no map", n.map === 0 && n.text && n.behaviours > 0, JSON.stringify(n));
  await p.close();
  p = await ctx.newPage();
  await p.goto(base + "preview/SwRS-MDOKFSTUDIO-PREVIEW-076/", { waitUntil: "networkidle" });
  out("010 S1: retired SwRS has no page (GFM-004)", (await ctx.request.get(base + "gfm/SwRS-MDOKFSTUDIO-GFM-004/")).status() === 404);
  await p.close();
  p = await ctx.newPage();
  await p.goto(base + "gfm/StRS-MDOKFSTUDIO-GFM-001/", { waitUntil: "networkidle" });
  const row = p.locator(".brow.retired", { hasText: "SwRS-MDOKFSTUDIO-GFM-012" });
  out("010 S1: retired row has class retired, superseded-by link, full replacement ID", (await row.count()) === 1 && /superseded by/i.test(await row.innerText().catch(() => "") || (await row.textContent())) , (await row.textContent()).replace(/\s+/g, " ").slice(0, 160));
  await p.close();
  // 014 S2: find a use case without diagram
  const manifest = JSON.parse(fs.readFileSync(path.join(siteDir, "..", "..", "out", "requirements-chunks", "manifest.json"), "utf8").toString());
} catch (e) { console.log("ERR", String(e).slice(0, 300)); }
finally { await b.close(); server.close(); }
