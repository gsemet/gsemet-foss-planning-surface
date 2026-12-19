const { chromium } = require(process.argv[2] + "/node_modules/playwright-core");
const http = require("http"), fs = require("fs"), path = require("path");
const site = process.argv[3], out = process.argv[4];
const T = { ".html": "text/html; charset=utf-8", ".md": "text/markdown", ".png": "image/png", ".svg": "image/svg+xml", ".css": "text/css", ".js": "text/javascript" };
const srv = http.createServer((q, r) => {
  let p = decodeURIComponent(new URL(q.url, "http://x").pathname); let f = path.join(site, p);
  if (p.endsWith("/")) f = path.join(f, "index.html");
  if (!fs.existsSync(f) || !fs.statSync(f).isFile()) { r.writeHead(404).end(); return; }
  r.writeHead(200, { "content-type": T[path.extname(f)] || "application/octet-stream" }); r.end(fs.readFileSync(f));
});
srv.listen(0, "127.0.0.1", async () => {
  const base = "http://127.0.0.1:" + srv.address().port;
  const b = await chromium.launch();
  const shot = async (name, vp, url, sel, full) => {
    const pg = await b.newPage({ viewport: vp }); await pg.goto(base + url); await pg.waitForLoadState("networkidle");
    await pg.evaluate(async () => { for (const i of document.images) i.loading = "eager"; await Promise.all([...document.images].map((i) => i.complete ? 1 : new Promise((r) => { i.onload = i.onerror = r; }))); });
    if (sel) { await pg.locator(sel).first().scrollIntoViewIfNeeded(); await pg.evaluate((s) => { const e = document.querySelector(s); e && e.scrollIntoView({ block: "start" }); window.scrollBy(0, -20); }, sel); }
    const bad = await pg.evaluate(() => [...document.images].filter((i) => !i.naturalWidth).length); if (bad) console.log("IMAGES NOT LOADED", bad);
    await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(out, name), fullPage: !!full });
    const sw = await pg.evaluate(() => [document.documentElement.scrollWidth, window.innerWidth]);
    console.log(name, "scrollWidth/innerWidth", sw.join("/"));
    await pg.close();
  };
  const W = { width: 1280, height: 900 }, N = { width: 390, height: 844 };
  await shot("cfm-top-wide.png", W, "/cfm/");
  await shot("cfm-top-narrow.png", N, "/cfm/");
  for (const [n, label] of [[9, "gfm-difference"], [1, "text-thread"], [21, "code-passage"], [24, "image-frames"], [35, "extensions-colour"], [43, "myst-admonition"], [55, "diagram-mermaid"], [62, "properties"]]) {
    await shot(`cfm-example-${n}-${label}-wide.png`, W, "/cfm/", "#example-" + n);
  }
  await shot("cfm-example-1-text-thread-narrow.png", N, "/cfm/", "#example-1");
  await shot("cfm-example-21-code-passage-narrow.png", N, "/cfm/", "#example-21");
  await shot("cfm-0.1-top-wide.png", W, "/cfm/0.1/");
  await b.close(); srv.close();
});
