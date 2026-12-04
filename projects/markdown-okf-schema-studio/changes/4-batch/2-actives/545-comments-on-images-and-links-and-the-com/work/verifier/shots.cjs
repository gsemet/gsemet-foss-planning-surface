// Before (base tree) and after (head tree) pictures of one comment, made with a real drag in the shipped
// page, on words with an image and a URL in a pipe table cell, in the white and dark preview themes.
// node --import <head>/scripts/register-myst-patches.mjs shots.cjs <head root> <base root> <out folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const [headRoot, baseRoot, outDir] = process.argv.slice(2).map((p) => path.resolve(p));
const req = createRequire(headRoot + "/package.json");
const { chromium } = req("playwright-core");

const SOURCE = "| Step | Look |\n| --- | --- |\n| Weekly | see ![load graph](a.png) at https://example.com/notes today |\n"
  + "| Daily | nothing to check |\n";
const THREAD = { id: "t_1", resolved: false,
  comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };
const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const CLICKS = { dark: 1, white: 2 };

const tree = (root) => {
  const out = (p) => require(path.join(root, "out", p));
  return { ...out("test/page/chromiumPage"), ...out("src/core/comments/inFilePlacement"), ...out("src/core/edits/textEdit"),
    ...out("src/session/features/documentComments") };
};

async function show(browser, t, markdown, theme, beside) {
  const pagePath = await t.buildPage(markdown, undefined, beside);
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PICTURE, "base64"));
  const page = await t.openPage(browser, pagePath);
  await page.setViewportSize({ width: 900, height: 500 });
  await page.waitForFunction(() => [...document.images].every((i) => i.complete));
  // The toolbar button is folded away at this width: its click handler is called by script.
  for (let i = 0; i < CLICKS[theme]; i++) await page.evaluate(() => document.querySelector("[data-sphinx-preview-theme-toggle]").click());
  await t.drawn(page);
  await page.waitForTimeout(900);
  return { page, pagePath };
}

const textPoint = (page, text, offset) => page.evaluate(([text, offset]) => {
  const walker = document.createTreeWalker(document.querySelector("#sphinx-myst-preview-content"), NodeFilter.SHOW_TEXT);
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const at = node.data.indexOf(text);
    if (at < 0) continue;
    const range = document.createRange();
    range.setStart(node, at + offset);
    range.setEnd(node, at + offset + 1);
    const r = range.getClientRects()[0];
    return { x: r.left + 0.5, y: r.top + r.height / 2 };
  }
  return null;
}, [text, offset]);

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const browser = await chromium.launch();
  try {
    for (const [when, root] of [["before", baseRoot], ["after", headRoot]]) {
      const t = tree(root);
      for (const theme of ["white", "dark"]) {
        const first = await show(browser, t, SOURCE, theme);
        // From the start of "see" to inside the URL: the passage holds the image and ends in the address.
        const from = await textPoint(first.page, "see ", 0);
        const to = await textPoint(first.page, "example.com", 7);
        await first.page.mouse.move(from.x, from.y);
        await first.page.mouse.down();
        await first.page.mouse.move(to.x, to.y, { steps: 12 });
        await first.page.mouse.up();
        await t.drawn(first.page);
        const selected = await first.page.evaluate(() => window.getSelection().toString());
        await first.page.click("[data-okf-comment-create]", { timeout: 4000 });
        await first.page.fill("[data-okf-comment-compose-input]", "About this.");
        await first.page.click("[data-okf-comment-compose-save]", { timeout: 8000 });
        const created = await first.page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
        const placed = await t.planNewThread(SOURCE, (await created.jsonValue()).selection, THREAD);
        const written = t.applyTextEdits(SOURCE, placed.edits);
        const next = await show(browser, t, written, theme, first.pagePath);
        const ready = (await next.page.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
        await next.page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
          type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
          threads: await t.postedDocumentThreads(written),
        });
        await next.page.waitForSelector("[data-okf-comment-thread=t_1]", { state: "attached" });
        await next.page.mouse.move(0, 499);
        await t.drawn(next.page);
        const table = await next.page.locator("#sphinx-myst-preview-content table").boundingBox();
        const file = path.join(outDir, `${when}-${theme}.png`);
        await next.page.screenshot({ path: file, animations: "disabled",
          clip: { x: Math.max(0, table.x - 12), y: Math.max(0, table.y - 12), width: table.width + 24, height: table.height + 24 } });
        console.log(`${when} ${theme}: selected=${JSON.stringify(selected)}`);
        const marked = await next.page.evaluate(() => [...document.querySelectorAll("[data-okf-comment-thread=t_1]")]
          .map((e) => (e.tagName === "IMG" ? `IMG ${getComputedStyle(e).outlineStyle}` : `${e.tagName} ${e.textContent.trim().slice(0, 40)}`)));
        await next.page.click("#sphinx-myst-preview-content img");
        await t.drawn(next.page);
        console.log(`   highlighted=${JSON.stringify(marked)} popover after a click on the image=${await next.page.locator("[data-okf-comment-popover]").count()}`);
        console.log(`   written row=${JSON.stringify(written.split("\n").find((l) => l.includes("Weekly")))}`);
        await first.page.close();
        await next.page.close();
      }
    }
  } finally {
    await browser.close();
  }
  process.exit(0);
})().catch((e) => { console.error(e); process.exit(1); });
