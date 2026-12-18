// Verifier CR-642: independent behaviour checks on the built requirements site (after).
// usage: node behave.mjs <siteDir> <playwrightCoreDir>
import { createRequire } from "node:module";
import http from "node:http";
import fs from "node:fs";
import path from "node:path";

const [siteDir, pwDir] = process.argv.slice(2);
const require = createRequire(path.join(pwDir, "package.json"));
const { chromium } = require("playwright-core");
const MIME = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".svg": "image/svg+xml", ".json": "application/json" };
const server = await new Promise((resolve) => {
  const s = http.createServer((req, res) => {
    let file = path.join(siteDir, decodeURIComponent(new URL(req.url, "http://x").pathname));
    if (fs.existsSync(file) && fs.statSync(file).isDirectory()) file = path.join(file, "index.html");
    if (!fs.existsSync(file)) { res.writeHead(404); res.end("nf"); return; }
    res.writeHead(200, { "content-type": MIME[path.extname(file)] ?? "application/octet-stream" });
    fs.createReadStream(file).pipe(res);
  });
  s.listen(0, "127.0.0.1", () => resolve(s));
});
const base = `http://127.0.0.1:${server.address().port}/`;
const results = [];
const check = (name, ok, detail = "") => { results.push({ name, ok: !!ok, detail }); console.log(`${ok ? "PASS" : "FAIL"} ${name} ${detail}`); };
const browser = await chromium.launch();
try {
  const ctx = await browser.newContext({ viewport: { width: 1280, height: 900 }, colorScheme: "light" });
  const sideways = () => document.documentElement.scrollWidth - document.documentElement.clientWidth;

  // History (DELIV-010 S2, DELIV-007 S2) and persistence
  let page = await ctx.newPage();
  await page.goto(base + "requirements/gfm/StRS-MDOKFSTUDIO-GFM-001/", { waitUntil: "networkidle" });
  const row = page.locator(".brow.retired", { hasText: "SwRS-MDOKFSTUDIO-GFM-012" });
  check("history: retired row present", (await row.count()) === 1);
  check("history off: retired row hidden", !(await row.isVisible()));
  await page.locator("label.hist-label").click();
  check("history on: retired row visible", await row.isVisible());
  check("history on: stored under okfreq-history", (await page.evaluate(() => Object.keys(localStorage).filter((k) => k.includes("history")))).join(",") === "okfreq-history", await page.evaluate(() => JSON.stringify(Object.entries(localStorage))));
  await page.reload({ waitUntil: "networkidle" });
  check("history on survives a reload", await row.isVisible());
  await page.locator("label.hist-label").click();
  check("history off again hides it", !(await row.isVisible()));
  await page.reload({ waitUntil: "networkidle" });
  check("history off survives a reload", !(await row.isVisible()));

  // Search (DELIV-011, DELIV-017)
  const hits = async (text) => { await page.keyboard.press("/"); await page.locator("#q").fill(text); return page.locator("#results a").evaluateAll((l) => l.map((a) => a.getAttribute("href") ?? "")); };
  await page.goto(base + "requirements/delivery/SwRS-MDOKFSTUDIO-DELIV-001/", { waitUntil: "networkidle" });
  await page.locator("#search-open").click();
  check("search opens by button", await page.locator("#q").isVisible());
  await page.keyboard.press("Escape");
  check("Escape closes search", !(await page.locator("#q").isVisible()));
  await page.reload({ waitUntil: "networkidle" });
  const full = await hits("SwRS-MDOKFSTUDIO-DELIV-017");
  check("search opens by / and finds a full ID first", /\/delivery\/SwRS-MDOKFSTUDIO-DELIV-017\/$/.test(full[0] ?? ""), full[0]);
  const short = await hits("deliv-17");
  check("search short ID DELIV-17: use case then behaviour", /StRS-MDOKFSTUDIO-DELIV-017\/$/.test(short[0] ?? "") || /SwRS-MDOKFSTUDIO-DELIV-017\/$/.test(short[0] ?? ""), short.slice(0, 3).join(" | "));
  const bare = await hits("017");
  check("search bare number 017 lists number-17 requirements first", /-017\/$/.test(bare[0] ?? "") && /-017\/$/.test(bare[1] ?? ""), bare.slice(0, 3).join(" | "));
  await page.keyboard.press("Enter");
  await page.waitForURL(/-017\/$/);
  check("Enter follows the first result", /-017\/$/.test(page.url()), page.url());
  await page.close();

  // Play (DELIV-016)
  page = await ctx.newPage();
  await page.goto(base + "requirements/delivery/StRS-MDOKFSTUDIO-DELIV-003/", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Play path 1" }).click();
  await page.waitForFunction(() => document.querySelector("svg.metro .tok.show") !== null, undefined, { timeout: 15000 });
  const lit = await page.evaluate(() => document.querySelectorAll("svg.metro .tr.on, svg.metro .st.on").length);
  check("Play walks a path (steps lit, token shown)", lit > 0, `lit=${lit}`);
  // cream diagram colours: okfreq falls back from --okfreq-diagram-* to --okfreq-bg / --okfreq-line / --okfreq-ink, which site.css sets to the cream values
  const dia = await page.evaluate(() => { const n = document.querySelector("figure.ucd svg .node rect, figure.ucd svg .actor"); const t = document.querySelector("figure.ucd svg .label text, figure.ucd svg .nodeLabel, figure.ucd svg text"); return { fill: n ? getComputedStyle(n).fill : "none", stroke: n ? getComputedStyle(n).stroke : "none", text: t ? getComputedStyle(t).fill : "none", bg: getComputedStyle(document.querySelector(".okfreq-report")).getPropertyValue("--okfreq-bg").trim() }; });
  check("diagram boxes take the cream background (#f5f1e8 = rgb(245, 241, 232))", dia.fill === "rgb(245, 241, 232)" && dia.stroke === "rgb(214, 205, 189)", JSON.stringify(dia));
  await page.close();
  const rm = await browser.newContext({ viewport: { width: 1280, height: 900 }, reducedMotion: "reduce" });
  page = await rm.newPage();
  await page.goto(base + "requirements/delivery/StRS-MDOKFSTUDIO-DELIV-003/", { waitUntil: "networkidle" });
  await page.getByRole("button", { name: "Play path 1" }).click();
  await page.waitForTimeout(700);
  const lit2 = await page.evaluate(() => document.querySelectorAll("svg.metro .tr.on, svg.metro .st.on").length);
  const tok2 = await page.evaluate(() => document.querySelector("svg.metro .tok.show") !== null);
  check("reduced motion: Play lights nothing, no token", lit2 === 0 && !tok2, `lit=${lit2} token=${tok2}`);
  await rm.close();

  // Narrow widths
  for (const w of [800, 390]) {
    const c = await browser.newContext({ viewport: { width: w, height: 900 } });
    for (const route of ["delivery/StRS-MDOKFSTUDIO-DELIV-003/", "delivery/SwRS-MDOKFSTUDIO-DELIV-001/", "delivery/", ""]) {
      const p = await c.newPage();
      await p.goto(base + "requirements/" + route, { waitUntil: "networkidle" });
      const sw = await p.evaluate(sideways);
      check(`no horizontal scroll at ${w}px: ${route || "home"}`, sw <= 0, `sideways=${sw}`);
      if (w === 390 && route.startsWith("delivery/StRS")) {
        const m = await p.evaluate(() => ({ svg: document.querySelector(".map svg.metro")?.getBoundingClientRect().width ?? 0, list: (() => { const l = document.querySelector(".metro-list"); return l ? getComputedStyle(l).display !== "none" && l.getBoundingClientRect().height > 0 : false; })() }));
        check("below 760px the map becomes a list", m.svg === 0 && m.list, JSON.stringify(m));
      }
      await p.close();
    }
    await c.close();
  }

  // Social tags and pictures on a few pages
  for (const route of ["", "gfm/", "gfm/StRS-MDOKFSTUDIO-GFM-001/", "delivery/SwRS-MDOKFSTUDIO-DELIV-001/", "delivery/"]) {
    const p = await ctx.newPage();
    await p.goto(base + "requirements/" + route, { waitUntil: "networkidle" });
    const tags = await p.evaluate(() => ({ t: document.querySelector('meta[property="og:title"]')?.content, i: document.querySelector('meta[property="og:image"]')?.content, tw: document.querySelector('meta[name="twitter:card"]')?.content, c: document.querySelector('link[rel="canonical"]')?.href }));
    check(`social tags on requirements/${route}`, tags.t && tags.i && tags.tw, JSON.stringify(tags));
    if (tags.i) {
      const local = tags.i.replace(/^https:\/\/gsemet\.github\.io\/markdown-okf-schema-studio\//, base);
      const r = await ctx.request.get(local);
      check(`  og:image resolves (${path.basename(tags.i)})`, r.ok() && (r.headers()["content-type"] ?? "").includes("png"), `${r.status()}`);
    }
    await p.close();
  }
  const red = await ctx.request.get(base + "requirements.html");
  check("requirements.html redirect has og tags", (await red.text()).includes('og:image') && (await red.text()).includes('http-equiv="refresh"'));
} finally {
  await browser.close();
  server.close();
}
fs.writeFileSync(path.join(path.dirname(process.argv[1]), "evidence", "behave-report.json"), JSON.stringify(results, null, 1));
console.log(`\n${results.filter((r) => r.ok).length}/${results.length} passed`);
process.exit(results.every((r) => r.ok) ? 0 : 1);
