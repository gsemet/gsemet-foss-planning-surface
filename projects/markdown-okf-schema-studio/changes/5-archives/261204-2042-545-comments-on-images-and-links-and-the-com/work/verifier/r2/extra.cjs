// CR-545 Verifier, second pass: claims of the PR body not covered by select2.cjs.
// A) an image or a URL selected alone shows no Comment button; B) two <img> in a row can be commented;
// C) a real click on a framed image opens its thread. node ... extra.cjs <tree root> <results dir>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");

const ROOT = path.resolve(process.argv[2]);
const req = createRequire(ROOT + "/package.json");
const out = (p) => require(path.join(ROOT, "out", p));
const { chromium } = req("playwright-core");
const { buildPage, openPage, drawn } = out("test/page/chromiumPage");
const { planNewThread } = out("src/core/comments/inFilePlacement");
const { applyTextEdits } = out("src/core/edits/textEdit");
const { postedDocumentThreads } = out("src/session/features/documentComments");

const PICTURE = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";
const THREAD = { id: "t_1", resolved: false,
  comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "About this." }] };

async function open(browser, markdown) {
  const file = await buildPage(markdown);
  fs.writeFileSync(path.join(path.dirname(file), "a.png"), Buffer.from(PICTURE, "base64"));
  const page = await openPage(browser, file);
  await page.setViewportSize({ width: 900, height: 900 });
  await page.waitForFunction(() => [...document.images].every((i) => i.complete));
  await drawn(page);
  await page.waitForTimeout(900);
  return page;
}

const box = (page, selector, nth = 0) => page.evaluate(([selector, nth]) => {
  const e = document.querySelectorAll("#sphinx-myst-preview-content " + selector)[nth];
  const r = e.getBoundingClientRect();
  return { left: r.left, right: r.right, y: r.top + r.height / 2 };
}, [selector, nth]);

async function drag(page, a, b) {
  await page.mouse.move(a.x, a.y);
  await page.mouse.down();
  await page.mouse.move(b.x, b.y, { steps: 10 });
  await page.mouse.up();
  await drawn(page);
  await page.waitForTimeout(300);
}

async function buttons(page) {
  return page.evaluate(() => ({ selected: window.getSelection().toString(),
    button: [...document.querySelectorAll("[data-okf-comment-create]")].some((e) => e.getClientRects().length > 0) }));
}

(async () => {
  const browser = await chromium.launch();
  try {
    // A) selected alone: drag from just left of the object to just right of it.
    for (const [name, source, selector] of [
      ["md-image", "Intro.\n\n![alt](a.png)\n\nAfter.\n", "img"],
      ["html-img", "Intro.\n\n<img src=\"a.png\" alt=\"alt\">\n\nAfter.\n", "img"],
      ["inline-img", "see <img src=\"a.png\" alt=\"alt\"> now\n", "img"],
      ["url", "see https://e.org/x now\n", "a"],
    ]) {
      const page = await open(browser, source);
      const r = await box(page, selector);
      await drag(page, { x: r.left - 1, y: r.y }, { x: r.right + 1, y: r.y });
      console.log(`A ${name} ${JSON.stringify(await buttons(page))}`);
      await page.close();
    }
    // B) two <img> in a row, from the words before to just after the second one.
    for (const [name, source] of [
      ["two-img-inline", "see <img src=\"a.png\" alt=\"one\"><img src=\"a.png\" alt=\"two\"> now\n"],
      ["two-img-block", "Intro words.\n\n<img src=\"a.png\" alt=\"one\"> <img src=\"a.png\" alt=\"two\">\n\nAfter.\n"],
    ]) {
      const page = await open(browser, source);
      const first = await box(page, "p");
      const second = await box(page, "img", 1);
      await drag(page, { x: first.left + 1, y: first.y }, { x: second.right + 1, y: second.y });
      const state = await buttons(page);
      console.log(`B ${name} ${JSON.stringify(state)}`);
      if (state.button) {
        await page.click("[data-okf-comment-create]");
        await page.fill("[data-okf-comment-compose-input]", "About this.");
        await page.click("[data-okf-comment-compose-save]");
        const message = await page.waitForFunction(() => window.__posted.find((m) => m.type === "previewCommentCreate"));
        const placed = await planNewThread(source, (await message.jsonValue()).selection, THREAD);
        if (!("edits" in placed)) console.log(`B ${name} refused ${placed.refused}`);
        else {
          const written = applyTextEdits(source, placed.edits);
          console.log(`B ${name} written=${JSON.stringify(written.replace(/\n*<!-- COMMENT:t_1:thread[\s\S]*?-->\n?/u, "\n"))}`);
          const after = await open(browser, written);
          const ready = (await after.evaluate(() => window.__posted)).find((m) => m.type === "previewReady");
          await after.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
            type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
            threads: await postedDocumentThreads(written) });
          await after.waitForSelector("[data-okf-comment-thread=t_1]", { state: "attached" });
          await drawn(after);
          console.log(`B ${name} marked=${JSON.stringify(await after.evaluate(() =>
            [...document.querySelectorAll("[data-okf-comment-thread=t_1]")].map((e) => e.tagName + ":" + (e.getAttribute("alt") ?? e.textContent))))}`);
          // C) a real click on the framed image opens its thread.
          const framed = await box(after, "img", 1);
          const before = await after.evaluate(() => document.querySelectorAll("[data-okf-comment-popover]").length);
          await after.mouse.click((framed.left + framed.right) / 2, framed.y);
          await drawn(after);
          await after.waitForTimeout(300);
          const popover = await after.evaluate(() => [...document.querySelectorAll("[data-okf-comment-popover]")]
            .map((e) => ({ shown: e.getClientRects().length > 0, text: e.textContent.includes("About this.") })));
          console.log(`C ${name} popoversBeforeClick=${before} after=${JSON.stringify(popover)}`);
          await after.close();
        }
      }
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log("chromium; tree " + ROOT);
})().catch((e) => { console.error(e); process.exit(1); });
