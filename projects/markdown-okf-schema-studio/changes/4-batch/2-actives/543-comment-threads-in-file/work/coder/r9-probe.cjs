// CR-543 round 9 probe: for each case, what planNewThread writes (markers shown as S and E, the
// thread block left out), whether Studio and a plain markdown-it page are unchanged without the
// markers, and what the page highlights (planThreads, bundled, run in Chromium; <img> = an image).
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r9-probe.cjs <worktree> <filter|-> <cases.cjs>
// Reads the project only; writes nothing.
"use strict";
const path = require("node:path");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const FILTER = process.argv[3] === "-" ? "" : process.argv[3];
const req = createRequire(path.join(WT, "package.json"));
const out = (p) => require(path.join(WT, "out", p));
const { chromium } = req("playwright-core");
const esbuild = req("esbuild");
const MarkdownIt = req("markdown-it");
const { renderMyst } = out("src/core/render/mystRenderer.js");
const { planNewThread } = out("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = out("src/core/edits/textEdit.js");

const ID = "t_probe001";
const md = new MarkdownIt({ html: true });
const stripMd = (html) => html.replace(/<!-- COMMENT:[A-Za-z0-9_-]+:thread[\s\S]*?-->\n?/gu, "")
  .replace(/<!-- COMMENT:[A-Za-z0-9_-]+:(?:start|end) -->/gu, "").replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();
const comparable = (html) => html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();

function range(c) {
  const at = c.source.indexOf(c.from);
  if (at < 0) throw new Error(`not found: ${c.from}`);
  if (c.to === undefined) return [at, at + c.from.length];
  const end = c.source.indexOf(c.to, at);
  if (end < 0) throw new Error(`not found: ${c.to}`);
  return [at, end + c.to.length];
}

const shown = (written) => JSON.stringify(written
  .replace(/\n*<!-- COMMENT:t_probe001:thread[\s\S]*?-->\n?/u, "§")
  .replaceAll(`<!-- COMMENT:${ID}:start -->`, "«S»").replaceAll(`<!-- COMMENT:${ID}:end -->`, "«E»"));

async function highlighted(page, html) {
  return page.evaluate(([content, id]) => {
    document.body.innerHTML = `<main id="sphinx-myst-preview-content">${content}</main>`;
    const thread = { id, source: "document", orphaned: false, resolved: false, comments: [],
      anchor: { line: 1, endLine: 1, quote: "", prefix: "", suffix: "" } };
    const [place] = window.PLAN.planThreads(document, [thread], new Set());
    if (place.kind !== "mark") return `[${place.kind}]`;
    const text = place.pieces.map((p) => p.run.text.slice(p.offset, p.offset + p.length)).join("|");
    return text + (place.images ?? []).map((image) => `+<img ${image.getAttribute("alt")}>`).join("");
  }, [html, ID]);
}

(async () => {
  const bundle = (await esbuild.build({
    entryPoints: [path.join(WT, "src/page/modules/commentPlan.ts")], bundle: true, write: false, format: "iife",
    globalName: "PLAN", platform: "browser", logLevel: "silent", absWorkingDir: WT,
  })).outputFiles[0].text;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<html><body></body></html>");
  await page.addScriptTag({ content: bundle });
  for (const c of require(path.resolve(process.argv[4]))) {
    if (!c.name.includes(FILTER)) continue;
    const [start, end] = range(c);
    const placed = await planNewThread(c.source, { kind: "offsets", start, end },
      { id: ID, resolved: false, comments: [{ id: "c_probe001", author: "Ada", createdAt: "2026-12-04T10:00:00.000Z", body: "Why?" }] });
    console.log(`=== ${c.name}  ${JSON.stringify(c.source.slice(start, end))}`);
    if (placed.refused) {
      console.log("  REFUSED");
      continue;
    }
    const written = applyTextEdits(c.source, placed.edits);
    const [a, b] = await Promise.all([renderMyst(c.source), renderMyst(written)]);
    const studio = comparable(a.html) === comparable(b.html) ? "same" : "CHANGED";
    const plain = stripMd(md.render(c.source)) === stripMd(md.render(written)) ? "same" : "CHANGED";
    console.log(`  ${shown(written)}\n  studio=${studio} plain=${plain} highlight=${JSON.stringify(await highlighted(page, b.html))}`);
  }
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
