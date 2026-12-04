// CR-543 round 9: what the page shows for a whole-block thread on a block of raw HTML (the block
// path is unchanged this round; the user doc states the result).
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r9-rawblock-page.cjs <worktree> <temp folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const TMP = path.resolve(process.argv[3]);
fs.mkdirSync(TMP, { recursive: true });
process.env.TEMP = TMP;
process.env.TMP = TMP;
const lib = (name) => require(path.join(WT, "out", name));
const { buildPage, launch, openPage, drawn } = lib("test/page/chromiumPage.js");
const { postedDocumentThreads } = lib("src/session/features/documentComments.js");
const { planNewThread } = lib("src/core/comments/inFilePlacement.js");
const { applyTextEdits } = lib("src/core/edits/textEdit.js");

const THREAD = { id: "t_1", resolved: false, comments: [{ id: "c_1", author: "Ada", createdAt: "2026-12-04T00:00:00.000Z", body: "?" }] };
const CASES = [
  ["Intro.\n\n<div>hello</div>\n\nAfter.\n", 3],
  ["Intro.\n\n> <img src=\"a.png\" alt=\"alt\">\n\nAfter.\n", 3],
  ["<div>hello</div>\n\nAfter.\n", 1],
  ["<img src=\"a.png\" alt=\"alt\">\n\nAfter.\n", 1],
  ["Intro.\n\n<img src=\"a.png\" alt=\"alt\">\n\nAfter.\n", 3],
];

(async () => {
  const browser = await launch({ skip: (reason) => { throw new Error(reason); } });
  try {
    for (const [source, line] of CASES) {
      const placed = await planNewThread(source, { kind: "block", line, endLine: line }, THREAD);
      const written = applyTextEdits(source, placed.edits);
      const page = await openPage(browser, await buildPage(written));
      const ready = (await page.evaluate(() => window.__posted)).find((message) => message.type === "previewReady");
      await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
        type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
        threads: await postedDocumentThreads(written),
      });
      await page.waitForSelector("[data-okf-comment-thread], [data-okf-comment-badge], [data-okf-comment-orphan]", { timeout: 10000 }).catch(() => console.log("nothing"));
      await drawn(page);
      console.log(JSON.stringify(source), await page.evaluate(() => [...document.querySelectorAll("[data-okf-comment-thread], [data-okf-comment-badge], [data-okf-comment-orphan]")]
        .map((element) => `${element.tagName} ${[...element.attributes].map((a) => a.name).filter((n) => n.startsWith("data-okf")).join(",")}`)
        .join("; ")));
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exit(1); });
