// Verifier probe: draws a Mermaid treemap and a Sankey in the real Chromium chart page of a compiled
// worktree and prints the drawn data (rect fills with opacities, Sankey node fills, gradient stops, link styles).
// usage: node probe-mermaid.mjs <compiled worktree root>   (run with that worktree as cwd)
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const root = path.resolve(process.argv[2]);
const { openPreviewPage } = await import(pathToFileURL(path.join(root, "out/test/page/chartPage.js")).href);

const SANKEY = "# Energy\n\n```mermaid\nsankey-beta\n\nSolar,Grid,40\nWind,Grid,35\nGrid,Homes,50\nGrid,Industry,25\n```\n";
const TREEMAP = "# Budget\n\n```mermaid\ntreemap-beta\n\"Fruit\"\n    \"Apple\": 30\n    \"Pear\": 20:::pear\n\"Vegetables\":::shaded\n    \"Leek\": 25\nclassDef pear fill:#00aa00,color:#ffffff\nclassDef shaded fill:#aa0000,color:#ffffff\n```\n";

const parse = (c) => (c.match(/[\d.]+/g) ?? []).slice(0, 3).map(Number);
const lin = (v) => { const s = v / 255; return s <= 0.03928 ? s / 12.92 : ((s + 0.055) / 1.055) ** 2.4; };
const lum = (rgb) => 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2]);

async function image(opened, svg, name) {
  const folder = fs.mkdtempSync(path.join(os.tmpdir(), "verif-"));
  const file = path.join(folder, name);
  fs.writeFileSync(file, svg);
  const p = await opened.browser.newPage();
  await p.goto(pathToFileURL(file).href);
  return { p, folder };
}

async function draw(markdown, theme) {
  const opened = await openPreviewPage(markdown, {}, theme, undefined, "mermaid");
  if (!opened) throw new Error("no chromium");
  const { page } = opened;
  await page.waitForFunction(() => {
    const d = [...document.querySelectorAll(".myst-mermaid-diagram")];
    return d.length > 0 && d.every((x) => x.getAttribute("data-render-state") !== null);
  }, undefined, { timeout: 60000 });
  const src = await page.evaluate(() => document.querySelector("img.myst-mermaid-image")?.getAttribute("src") ?? "");
  const bg = await page.evaluate(() => getComputedStyle(document.body).backgroundColor);
  const svg = decodeURIComponent(src.slice(src.indexOf(",") + 1));
  return { opened, svg, bg };
}

const out = {};
for (const theme of ["light", "dark"]) {
  {
    const { opened, svg, bg } = await draw(TREEMAP, theme);
    const { p, folder } = await image(opened, svg, "t.svg");
    const rects = await p.evaluate(() => [...document.querySelectorAll("rect.treemapSection, rect.treemapLeaf")]
      .filter((r) => getComputedStyle(r).display !== "none").map((r) => ({
        kind: r.classList.contains("treemapSection") ? "section" : "leaf",
        attrFill: r.getAttribute("fill"), shownFill: getComputedStyle(r).fill, opacity: getComputedStyle(r).fillOpacity,
      })));
    const texts = await p.evaluate(() => [...document.querySelectorAll(".treemapLabel, .treemapValue, .treemapSectionLabel, .treemapSectionValue")]
      .filter((r) => getComputedStyle(r).display !== "none").map((r) => ({
        cls: r.getAttribute("class"), text: r.textContent.trim(), shownFill: getComputedStyle(r).fill,
      })));
    const page = parse(bg);
    for (const r of rects) {
      const f = parse(r.shownFill), a = Number(r.opacity);
      const comp = f.map((v, i) => v * a + page[i] * (1 - a));
      r.composedOverPage = comp.map(Math.round).join(","); r.composedLuminance = +lum(comp).toFixed(4);
    }
    out[`treemap-${theme}`] = { pageBackground: bg, rects, texts };
    await p.close(); fs.rmSync(folder, { recursive: true, force: true }); await opened.close();
  }
  {
    const { opened, svg } = await draw(SANKEY, theme);
    const { p, folder } = await image(opened, svg, "s.svg");
    out[`sankey-${theme}`] = await p.evaluate(() => ({
      nodeFills: [...document.querySelectorAll("rect")].map((r) => r.getAttribute("fill")),
      stops: [...document.querySelectorAll("stop")].map((s) => s.getAttribute("stop-color")),
      linkInlineStyle: [...document.querySelectorAll("g.link")].map((l) => l.getAttribute("style")),
      linkShownBlend: [...document.querySelectorAll("g.link")].map((l) => getComputedStyle(l).mixBlendMode),
      linkStrokeOpacity: [...document.querySelectorAll("g.link path")].map((l) => getComputedStyle(l).strokeOpacity),
    }));
    await p.close(); fs.rmSync(folder, { recursive: true, force: true }); await opened.close();
  }
}
console.log(JSON.stringify(out, null, 1));
