// CR-543 round 10 probe, through the page's own selection path: each case selects rendered text (a
// substring of the page text and its occurrence, or a side of an image) on the real built preview in
// Chromium, saves a comment with the page's button and takes the selection the page posts. The host's
// planner writes it; the written text is rendered (Studio and plain markdown-it must be unchanged
// apart from the markers) and shown again to read the highlight.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r10-page-probe.cjs <worktree> <cases.cjs> [name filter]
// Writes only temporary folders under <worktree>/out/r10-tmp, removed at the end.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const TMP = path.join(WT, "out", "r10-tmp", String(process.pid));
fs.mkdirSync(TMP, { recursive: true });
process.env.TEMP = TMP;
process.env.TMP = TMP;
process.env.TMPDIR = TMP;
const req = createRequire(path.join(WT, "package.json"));
const lib = (name) => require(path.join(WT, "out", name));
const MarkdownIt = req("markdown-it");
const { buildPage, launch, openPage, drawn } = lib("test/page/chromiumPage.js");
const { postedDocumentThreads } = lib("src/session/features/documentComments.js");
const { planNewThread } = lib("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = lib("src/core/edits/textEdit.js");
const { renderMyst } = lib("src/core/render/mystRenderer.js");

const ID = "t_1";
const THREAD = { id: ID, resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "?" }] };
const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const md = new MarkdownIt({ html: true });
const stripPlain = (html) => html.replace(/<!-- COMMENT:[A-Za-z0-9_-]+:thread[\s\S]*?-->\n?/gu, "")
  .replace(/<!--\s*COMMENT:[A-Za-z0-9_-]+:(?:start|end)\s*-->/gu, "").replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();
const comparable = (html) => html
  .replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/gu, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/gu, "")
  .replace(/\bmyst-(tab|tabpanel|radio-group|radio)-\d+/gu, "myst-$1")
  .replace(/>\s+</gu, "><").replace(/\n{2,}/gu, "\n").trim();
const shown = (written) => JSON.stringify(written
  .replace(/\n*<!-- COMMENT:t_1:thread[\s\S]*?-->\n?/u, "§")
  .replaceAll(`<!-- COMMENT:${ID}:start -->`, "«S»").replaceAll(`<!-- COMMENT:${ID}:end -->`, "«E»"));

/** Sets the selection of a case on the page; returns an error text when a point is not found. */
const select = (page, from, to) => page.evaluate(([from, to]) => {
  const content = document.querySelector("#sphinx-myst-preview-content");
  const point = (spec, side) => {
    if (spec.img !== undefined) {
      const image = content.querySelectorAll("img")[spec.img];
      if (!image) return `no image ${spec.img}`;
      const index = [...image.parentNode.childNodes].indexOf(image);
      return [image.parentNode, spec.side === "after" ? index + 1 : index];
    }
    const walker = document.createTreeWalker(content, NodeFilter.SHOW_TEXT);
    const nodes = [];
    let text = "";
    for (let node = walker.nextNode(); node; node = walker.nextNode()) {
      nodes.push([node, text.length]);
      text += node.textContent;
    }
    let at = -1;
    for (let n = 0; n < (spec.n ?? 1); n += 1) {
      at = text.indexOf(spec.t, at + 1);
      if (at < 0) return `not rendered: ${spec.t} #${spec.n ?? 1}`;
    }
    const offset = at + (spec.at ?? (side === "start" ? 0 : spec.t.length));
    // A start stands in the node that holds the next character, an end in the one of the last.
    const found = nodes.find(([node, begin]) => (side === "start" ? offset < begin + node.textContent.length : offset <= begin + node.textContent.length));
    return [found[0], offset - found[1]];
  };
  const first = point(from, "start");
  const last = point(to, "end");
  if (typeof first === "string") return first;
  if (typeof last === "string") return last;
  const range = document.createRange();
  range.setStart(...first);
  range.setEnd(...last);
  window.getSelection().removeAllRanges();
  window.getSelection().addRange(range);
  return range.collapsed ? "collapsed selection" : "";
}, [from, to]);

const highlight = (page) => page.evaluate(() => {
  const found = [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread]")].map((element) => {
    if (element.tagName !== "IMG") return element.textContent.trim();
    return `<img ${element.getAttribute("alt")}${getComputedStyle(element).outlineStyle === "solid" ? "" : " NO FRAME"}>`;
  }).filter((entry) => entry !== "");
  if (document.querySelector("[data-okf-comment-badge]")) found.push("[badge]");
  if (document.querySelector("[data-okf-comment-orphan]")) found.push("[orphan]");
  return found;
});

async function run(browser, c) {
  const pagePath = await buildPage(c.source);
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PICTURE, "base64"));
  const page = await openPage(browser, pagePath);
  const out = [];
  try {
    const failed = await select(page, c.from, c.to);
    if (failed) return [`  ${failed}`];
    try {
      await page.click("[data-okf-comment-create]", { timeout: 3000 });
    } catch {
      return ["  NO BUTTON"];
    }
    await page.fill("[data-okf-comment-compose-input]", "?");
    await page.click("[data-okf-comment-compose-save]", { timeout: 10000 });
    const created = await page.waitForFunction(() => window.__posted.find((message) => message.type === "previewCommentCreate"), undefined, { timeout: 10000 });
    const { selection } = await created.jsonValue();
    if (process.env.R10_DEBUG) out.push(`  selection=${JSON.stringify(selection)}`);
    const placed = await planNewThread(c.source, selection, THREAD);
    if (!("edits" in placed)) return [`  REFUSED ${placed.refused} exact=${placed.exact}`];
    const written = applyTextEdits(c.source, placed.edits);
    const studio = comparable((await renderMyst(c.source)).html) === comparable((await renderMyst(written)).html) ? "same" : "CHANGED";
    const plain = stripPlain(md.render(c.source)) === stripPlain(md.render(written)) ? "same" : "CHANGED";
    const widened = /(?:^|\n)[ \t>]*<!-- COMMENT:t_1:(?:start|end) -->[ \t]*(?:\r?\n|$)/u.test(written) ? " BLOCK-MARKER" : "";
    out.push(`  ${shown(written)}`);
    const after = await openPage(browser, await buildPage(written, undefined, pagePath));
    const ready = (await after.evaluate(() => window.__posted)).find((message) => message.type === "previewReady");
    await after.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
      type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
      threads: await postedDocumentThreads(written),
    });
    await after.waitForSelector("[data-okf-comment-thread], [data-okf-comment-badge], [data-okf-comment-orphan]", { timeout: 5000 }).catch(() => undefined);
    await drawn(after);
    const marks = await highlight(after);
    await after.close();
    out.push(`  kind=${selection.kind} exact=${placed.exact} studio=${studio} plain=${plain}${widened} highlight=${JSON.stringify(marks)}`);
    return out;
  } finally {
    await page.close();
  }
}

(async () => {
  const cases = require(path.resolve(process.argv[3]));
  const filter = process.argv[4] ?? "";
  const browser = await launch({ skip: (reason) => { throw new Error(reason); } });
  try {
    for (const c of cases) {
      if (!c.name.includes(filter)) continue;
      console.log(`=== ${c.name}  source=${JSON.stringify(c.source)}`);
      try {
        for (const line of await run(browser, c)) console.log(line);
      } catch (error) {
        console.log(`  ERROR ${String(error.message).split("\n")[0]}`);
      }
    }
  } finally {
    await browser.close();
    fs.rmSync(TMP, { recursive: true, force: true, maxRetries: 5 });
  }
})().catch((error) => { console.error(error); process.exit(1); });
