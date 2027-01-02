// Verifier probe: drag the end grip on the built page, then give the posted selection to the host's
// planTextRetarget, to check "the comment moves" on pages ending in a % text line.
// Usage (from the worktree root): node --import ./scripts/register-myst-patches.mjs <this> <treeRoot>
"use strict";
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const req = (p) => require(path.join(root, "out", p));
const { drawn } = req("test/page/chromiumPage.js");
const { around, thread, boundary, posted, pageWithThreads, dragGrip } = req("test/page/textGripsPage.js");
const { planTextRetarget } = req("src/session/features/textComments.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const C = "#sphinx-myst-preview-content";
const L = "% a comment line";
const head = `Alpha ${around("t_1", "beta gamma")} delta epsilon.\n\n${thread("t_1", "About.")}\n`;

// [name, source, paragraph the end is dropped in, offset there]
const cases = [
  ["comment in the last paragraph, thread after it, page ending in % line", `Intro.\n\nAlpha ${around("t_1", "beta gamma")} delta epsilon.\n\n${thread("t_1", "About.")}\n${L}\n`, 2, "Alpha beta gamma delta".length],
  ["end dropped in the thread's own paragraph, % line further down", `${head}Last words.\n\n${L}\n`, 1, "Alpha beta gamma delta".length],
  ["end dragged toward the next paragraph, % line right after that one", `${head}Last words.\n${L}\n`, 2, 4],
  ["same drag, blank line before the % line", `${head}Last words.\n\n${L}\n`, 2, 4],
  ["same drag, no % line", `${head}Last words.\n`, 2, 4],
];

(async () => {
  const browser = await chromium.launch();
  console.log("tree", path.basename(root));
  for (const [name, source, paragraph, offset] of cases) {
    const errors = [];
    const out = { case: name };
    try {
      const page = await pageWithThreads(browser, source);
      page.on("pageerror", (e) => errors.push(e.message));
      await page.hover("mark[data-okf-comment-thread=t_1]");
      await drawn(page);
      const to = await boundary(page, `${C} > p:nth-of-type(${paragraph})`, offset);
      await dragGrip(page, "end", to);
      const sent = await posted(page, "previewCommentRetarget");
      if (sent.length) out.sent = [sent[0].target.selection.start, sent[0].target.selection.end].map((e) => `${e.line}:${e.offset}`).join("-");
      out.posted = sent.length;
      if (sent.length) {
        const planned = await planTextRetarget(source, "t_1", sent[0].target, false, undefined);
        out.host = "edits" in planned ? "moved" : `refused: ${planned.refused}`;
      }
      await page.close();
    } catch (error) {
      out.failed = error.message.split("\n")[0];
    }
    out.errors = [...new Set(errors)];
    console.log(JSON.stringify(out));
  }
  await browser.close();
})();
