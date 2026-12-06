// CR-543 round 9: pictures of the highlight on an image and on an autolink, in Chromium on the real preview.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r9-shot.cjs <worktree> <temp folder> <picture>
// The pictures show the preview content only (no path, no username).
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

const S = (id) => `<!-- COMMENT:${id}:start -->`;
const E = (id) => `<!-- COMMENT:${id}:end -->`;
const threadBlock = (id) => `<!-- COMMENT:${id}:thread\n<comment id="c_1" name="Ada" date="2026-12-04T00:00:00.000Z">\nAbout this.\n</comment>\n-->\n`;
const SOURCE = [
  "| Where | Passage |", "| --- | --- |",
  `| image | ${S("t_1")}x ![alt text](a.png)${E("t_1")} y |`,
  `| autolink | x ${S("t_2")}<https://example.com/x> y${E("t_2")} |`,
  "",
  `- First${S("t_3")}`,
  `- ![alt text](a.png)${E("t_3")}`,
  "",
  `Last.${S("t_4")}`,
  "",
  "![alt text](a.png)",
  "",
  `${E("t_4")}`,
  "",
  threadBlock("t_1"), threadBlock("t_2"), threadBlock("t_3"), threadBlock("t_4"),
].join("\n");

(async () => {
  const pagePath = await buildPage(SOURCE);
  const test = fs.readFileSync(path.join(WT, "out/test/page/commentInContainerInChromium.test.js"), "utf8");
  const picture = /const PICTURE = "([^"]+)"/.exec(test)[1];
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(picture, "base64"));
  await buildPage(SOURCE, undefined, pagePath); // renders again now that the picture exists
  const shownPath = path.join(path.dirname(pagePath), "next.html");
  const browser = await launch({ skip: (reason) => { throw new Error(reason); } });
  try {
    const page = await openPage(browser, shownPath);
    const ready = (await page.evaluate(() => window.__posted)).find((message) => message.type === "previewReady");
    await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
      type: "previewComments", documentId: ready.documentId, revision: ready.revision, requestId: ready.requestId,
      threads: await postedDocumentThreads(SOURCE),
    });
    await page.waitForSelector("[data-okf-comment-thread]");
    await page.waitForFunction(() => [...document.querySelectorAll("#sphinx-myst-preview-content img")].every((image) => image.complete && image.naturalWidth > 0), undefined, { timeout: 10000 })
      .catch(() => console.log("an image did not load"));
    await drawn(page);
    console.log(await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content img")].map((image) => `${image.naturalWidth} ${String(image.getAttribute("src")).split("/").pop()}`).join("; ")));
    console.log(await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content [data-okf-comment-thread]")]
      .map((element) => `${element.getAttribute("data-okf-comment-thread")} ${element.tagName} ${JSON.stringify(element.textContent)}`)
      .join("\n")));
    await page.locator("#sphinx-myst-preview-content").screenshot({ path: path.resolve(process.argv[4]) });
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(error); process.exit(1); });
