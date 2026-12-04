// CR-543 Amendment 1 probe. For each container case: what today's planner writes, and candidate
// placements, judged by (1) Studio's render (renderMyst, marker elements removed), (2) a plain
// CommonMark/GFM reader (markdown-it, html on, its default preset with tables), (3) the text the
// page highlights (planThreads of src/page/modules/commentPlan.ts, bundled, run in Chromium).
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r5-probe.cjs <worktree> <filter|""> <cases.cjs>
// Reads the project only; writes nothing.
"use strict";
const path = require("node:path");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const FILTER = process.argv[3];
const req = createRequire(path.join(WT, "package.json"));
const out = (p) => require(path.join(WT, "out", p));
const { chromium } = req("playwright-core");
const esbuild = req("esbuild");
const MarkdownIt = req("markdown-it");
const { renderMyst } = out("src/core/render/mystRenderer.js");
const { planNewThread } = out("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = out("src/core/edits/textEdit.js");

const ID = "t_probe001";
const S = `<!-- COMMENT:${ID}:start -->`;
const E = `<!-- COMMENT:${ID}:end -->`;
const BLOCK = `<!-- COMMENT:${ID}:thread\n<comment id="c_probe001" name="Ada" date="2026-12-04T10:00:00.000Z">\nWhy?\n</comment>\n-->\n`;
const md = new MarkdownIt({ html: true });

// Plain reader: drop the thread block, a marker line alone (block marker), then inline markers;
// a block marker line keeps no trace once removed, an inline marker never takes its newline.
const stripMd = (html) => html.replace(/<!-- COMMENT:[A-Za-z0-9_-]+:thread[\s\S]*?-->\n?/gu, "")
  .replace(/^[ \t]*<!-- COMMENT:[A-Za-z0-9_-]+:(?:start|end) -->[ \t]*\n/gmu, "")
  .replace(/<!-- COMMENT:[A-Za-z0-9_-]+:(?:start|end) -->/gu, "").replace(/>\s+</gu, "><").trim();
const comparable = (html) => html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/\bmyst-(tab|tabpanel|radio-group|radio)-\d+/gu, "myst-$1")
  .replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();

/** Offsets of the `nth` occurrence of `text` (0-based) in `source`. */
function find(source, text, nth = 0) {
  let at = -1;
  for (let i = 0; i <= nth; i += 1) {
    at = source.indexOf(text, at + 1);
    if (at < 0) throw new Error(`not found: ${JSON.stringify(text)}`);
  }
  return at;
}

/** Inserts markers at s and e (e after s), thread block at the end with a blank line. */
function insert(source, s, e, extra = []) {
  const edits = [{ at: e, text: E }, { at: s, text: S }, ...extra].sort((a, b) => b.at - a.at);
  let text = source;
  for (const edit of edits) text = text.slice(0, edit.at) + edit.text + text.slice(edit.at);
  return text.replace(/\n*$/u, "\n\n") + BLOCK;
}

/** The end of the last non-blank line before the line holding `offset`. */
function previousLineEnd(source, offset) {
  let lineStart = source.lastIndexOf("\n", offset - 1) + 1;
  let pos = lineStart - 1; // the "\n" of the line before
  while (pos > 0) {
    const start = source.lastIndexOf("\n", pos - 1) + 1;
    if (source.slice(start, pos).trim() !== "") return pos;
    pos = start - 1;
  }
  return undefined;
}

let bundle;
async function bundlePlan() {
  const result = await esbuild.build({
    entryPoints: [path.join(WT, "src/page/modules/commentPlan.ts")], bundle: true, write: false, format: "iife",
    globalName: "PLAN", platform: "browser", logLevel: "silent", absWorkingDir: WT,
  });
  return result.outputFiles[0].text;
}

async function highlighted(page, html) {
  return page.evaluate(([content, id]) => {
    document.body.innerHTML = `<main id="sphinx-myst-preview-content">${content}</main>`;
    const thread = { id, source: "document", orphaned: false, resolved: false, comments: [],
      anchor: { line: 1, endLine: 1, quote: "", prefix: "", suffix: "" } };
    const [place] = window.PLAN.planThreads(document, [thread], new Set());
    if (place.kind !== "mark") return `[${place.kind}]`;
    return place.pieces.map((p) => {
      // the run's text slice of each piece
      return p.run.text.slice(p.offset, p.offset + p.length);
    }).join("|");
  }, [html, ID]);
}

async function judge(page, original, written) {
  const [a, b] = await Promise.all([renderMyst(original), renderMyst(written)]);
  const studio = comparable(a.html) === comparable(b.html);
  const plain = stripMd(md.render(original)) === stripMd(md.render(written));
  const hl = await highlighted(page, b.html);
  // The text a browser shows for the plain reader's HTML (layout whitespace collapsed).
  const shownText = (html) => page.evaluate((h) => {
    const box = document.createElement("div");
    box.innerHTML = h;
    document.body.append(box);
    const text = box.innerText.replace(/\s+/gu, " ").trim();
    box.remove();
    return text;
  }, html);
  const plainText = (await shownText(md.render(original))) === (await shownText(md.render(written)));
  let diff = "";
  if (!plain) diff = `\n      md before: ${stripMd(md.render(original)).slice(0, 400)}\n      md after : ${stripMd(md.render(written)).slice(0, 400)}`;
  if (!studio) {
    const x = comparable(a.html); const y = comparable(b.html);
    let i = 0; while (i < x.length && x[i] === y[i]) i += 1;
    diff += `\n      studio differs at: ${JSON.stringify(x.slice(Math.max(0, i - 60), i + 80))}\n                vs: ${JSON.stringify(y.slice(Math.max(0, i - 60), i + 80))}`;
  }
  return `studio=${studio ? "same" : "CHANGED"} plain=${plain ? "same" : "CHANGED"} plainText=${plainText ? "same" : "CHANGED"} highlight=${JSON.stringify(hl)}${diff}`;
}

/** Only the changed region of `written` vs `original`, markers shown. */
function shown(written) {
  return written.replace(/\n\n<!-- COMMENT:t_probe001:thread[\s\S]*$/u, "\n   [+ thread block after the block]").replace(/\n/gu, "\n      ");
}

const CASES = require(path.resolve(process.argv[4]));

(async () => {
  bundle = await bundlePlan();
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<html><body></body></html>");
  await page.addScriptTag({ content: bundle });
  for (const c of CASES) {
    if (FILTER && !c.name.includes(FILTER)) continue;
    const s = find(c.source, c.from, c.fromNth ?? 0) + (c.fromShift ?? 0);
    const e = c.to === undefined ? s + c.from.length : find(c.source, c.to, c.toNth ?? 0) + c.to.length;
    console.log(`\n=== ${c.name}  selection=${JSON.stringify(c.source.slice(s, e))}`);
    const placed = await planNewThread(c.source, { kind: "offsets", start: s, end: e },
      { id: ID, resolved: false, comments: [{ id: "c_probe001", author: "Ada", createdAt: "2026-12-04T10:00:00.000Z", body: "Why?" }] });
    if (placed.refused) console.log(`  today: REFUSED (${placed.refused})`);
    else {
      const written = applyTextEdits(c.source, placed.edits);
      console.log(`  today writes:\n      ${shown(written)}\n    -> ${await judge(page, c.source, written)}`);
    }
    const naive = insert(c.source, s, e);
    console.log(`  exact inline:\n      ${shown(naive)}\n    -> ${await judge(page, c.source, naive)}`);
    const prev = previousLineEnd(c.source, s);
    const lineStart = c.source.lastIndexOf("\n", s - 1) + 1;
    if (prev !== undefined && /^[ \t>*+\-|:]*(?:\d+[.)])?[ \t]*(?:\[[ xX]\][ \t]*)?$/u.test(c.source.slice(lineStart, s))) {
      const moved = insert(c.source, prev, e);
      console.log(`  start at end of previous line:\n      ${shown(moved)}\n    -> ${await judge(page, c.source, moved)}`);
    }
    for (const alt of c.alts ?? []) {
      const text = alt.text.replace(/\n*$/u, "\n\n") + BLOCK;
      console.log(`  alt ${alt.name}:\n      ${shown(text)}\n    -> ${await judge(page, c.source, text)}`);
    }
  }
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
