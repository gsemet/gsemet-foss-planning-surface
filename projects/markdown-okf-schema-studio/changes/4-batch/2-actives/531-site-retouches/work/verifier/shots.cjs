// Verifier capture script: node shots.cjs <siteRoot> <repoRoot> <suffix> <outDir>
// Serves <siteRoot> on 127.0.0.1 and takes the S1..S9 screenshots of the CR-531 specification (cream only).
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const { createRequire } = require("node:module");

const [siteArg, repoRoot, suffix, outDir] = process.argv.slice(2);
const siteRoot = path.resolve(siteArg);
const { chromium } = createRequire(path.join(repoRoot, "package.json"))("playwright-core");
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp", ".jpg": "image/jpeg", ".json": "application/json" };

const server = http.createServer((req, res) => {
  const pathname = decodeURIComponent(new URL(req.url, "http://127.0.0.1").pathname);
  const asked = path.join(siteRoot, path.normalize(pathname));
  const file = pathname.endsWith("/") ? path.join(asked, "index.html") : asked;
  if (!file.startsWith(siteRoot) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404).end(); return; }
  res.writeHead(200, { "content-type": TYPES[path.extname(file)] ?? "application/octet-stream" });
  res.end(fs.readFileSync(file));
});

/** Runs in the page: returns the document rect {top,bottom} of the elements named by the spec. */
const LOCATE = ({ from, to, extraBottom, wholeTop }) => {
  const abs = (el) => { const r = el.getBoundingClientRect(); return { top: r.top + window.scrollY, bottom: r.bottom + window.scrollY, left: r.left, right: r.right }; };
  const heading = (re) => [...document.querySelectorAll("h1,h2,h3")].find((h) => new RegExp(re, "i").test(h.textContent));
  const after = (el, sel) => { let n = el.nextElementSibling; while (n) { if (n.matches(sel)) return n; const inner = n.querySelector(sel); if (inner) return inner; n = n.nextElementSibling; } return null; };
  const resolve = (spec) => {
    if (spec.heading) return heading(spec.heading);
    if (spec.nextAfter) return after(heading(spec.nextAfter.heading), spec.nextAfter.sel);
    if (spec.sel) return document.querySelector(spec.sel);
    return null;
  };
  const a = wholeTop ? { top: 0 } : abs(resolve(from));
  const bEl = resolve(to);
  if (!bEl) throw new Error("no end element " + JSON.stringify(to));
  const b = abs(bEl);
  return { top: a.top, bottom: b.bottom + (extraBottom ?? 0) };
};

async function shoot(browser, base, route, width, name, spec, prepare) {
  const page = await browser.newPage({ viewport: { width, height: 900 } });
  await page.goto(base + route, { waitUntil: "load" });
  await page.evaluate(() => document.fonts.ready);
  if (prepare) await page.evaluate(prepare);
  const { top, bottom } = await page.evaluate(LOCATE, spec);
  const y = Math.max(0, top - 12);
  const height = Math.min(bottom + 12, await page.evaluate(() => document.documentElement.scrollHeight)) - y;
  const file = path.join(outDir, `${name}-${suffix}.png`);
  await page.screenshot({ path: file, fullPage: true, clip: { x: 0, y, width, height } });
  const overflow = await page.evaluate(() => ({ scrollWidth: document.documentElement.scrollWidth, innerWidth: window.innerWidth }));
  console.log(name, suffix, route, `${width}px`, `clip y=${Math.round(y)} h=${Math.round(height)}`, `scrollWidth=${overflow.scrollWidth} innerWidth=${overflow.innerWidth}`);
  await page.close();
}

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  const base = `http://127.0.0.1:${server.address().port}`;
  const browser = await chromium.launch();
  try {
    await shoot(browser, base, "/docs/how-we-ship.html", 1128, "S1", { wholeTop: true, to: { nextAfter: { heading: "A change request, from idea", sel: "table" } } });
    await shoot(browser, base, "/docs/how-we-ship.html", 1128, "S2", { from: { heading: "Release 1\\.6\\.1, hour by hour|How a release ships" }, to: { nextAfter: { heading: "What the release taught us", sel: "p" } } });
    await shoot(browser, base, "/docs/how-we-test.html", 1128, "S3", { from: { heading: "The levels at a glance" }, to: { nextAfter: { heading: "Which test proves which requirement", sel: "table" } } });
    await shoot(browser, base, "/docs/how-we-test.html", 420, "S4a", { from: { heading: "Which test proves which requirement" }, to: { nextAfter: { heading: "Which test proves which requirement", sel: "table" } }, extraBottom: 0 });
    await shoot(browser, base, "/contributing.html", 1128, "S4b", { from: { heading: "^Architecture" }, to: { nextAfter: { heading: "^Architecture", sel: "table" } } });
    await shoot(browser, base, "/requirements/", 1128, "S5", { from: { heading: "How it works" }, to: { sel: ".req-diagram" } });
    await shoot(browser, base, "/requirements/", 1128, "S6", { from: { heading: "The figures" }, to: { heading: "Per area" }, extraBottom: 270 });
    await shoot(browser, base, "/requirements/rendering-core/SwRS-MDOKFSTUDIO-CORE-081/", 1128, "S7", { from: { sel: "details.scn:nth-of-type(2)" }, to: { sel: "details.scn:nth-of-type(3)" } },
      () => { document.querySelectorAll("details.scn").forEach((d, i) => { if (i === 1 || i === 2) d.open = true; }); });
    await shoot(browser, base, "/index.html", 1128, "S8", { from: { sel: "main table" }, to: { sel: "main table" } });
    await shoot(browser, base, "/docs/user/comparison.html", 1128, "S9", { from: { sel: "main table" }, to: { sel: "main table" } });
  } finally {
    await browser.close();
    server.close();
  }
})().catch((e) => { console.error(e); process.exit(1); });
