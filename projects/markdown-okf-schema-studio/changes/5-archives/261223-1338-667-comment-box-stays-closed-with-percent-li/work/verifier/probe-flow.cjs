// Verifier probe: real selections (mouse drag, triple click) on the built preview in Chromium.
// Usage (from a worktree root): node --import ./scripts/register-myst-patches.mjs <this> <treeRoot> [shotsDir]
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const root = path.resolve(process.argv[2]);
const shots = process.argv[3];
const req = (p) => require(path.join(root, "out", p));
const { buildPage, drawn, openPage } = req("test/page/chromiumPage.js");
const { around, thread, boundary, hostSays, posted, pageWithThreads, dragGrip } = req("test/page/textGripsPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const C = "#sphinx-myst-preview-content";
const L = "% a comment line";
const two = `Alpha words here.\n\nSome **bold** words.\n\n`;

// [name, source, selector, [from, to] | "triple"]
const cases = [
  ["request page: first paragraph", `one\n${L}\ntwo\n`, `${C} > p:nth-of-type(1)`, [0, 3]],
  ["request page: second paragraph", `one\n${L}\ntwo\n`, `${C} > p:nth-of-type(2)`, [0, 3]],
  ["last line: word", `${two}${L}\n`, `${C} > p:nth-of-type(1)`, [6, 11]],
  ["last line: word of the paragraph above it", `${two}${L}\n`, `${C} > p:nth-of-type(2)`, [10, 15]],
  ["last line: triple click, first paragraph", `${two}${L}\n`, `${C} > p:nth-of-type(1)`, "triple"],
  ["last line, no final newline: word", `${two}${L}`, `${C} > p:nth-of-type(1)`, [6, 11]],
  ["two comment lines at end: word", `${two}${L}\n% another\n`, `${C} > p:nth-of-type(1)`, [6, 11]],
  ["CRLF, last line: word", `Alpha words here.\r\n\r\n${L}\r\n`, `${C} > p:nth-of-type(1)`, [6, 11]],
  ["tight item: triple click", `Intro.\n\n- first item\n  ${L}\n- second item\n\nAfter.\n`, `${C} li:first-child p`, "triple"],
  ["tight item: word", `Intro.\n\n- first item\n  ${L}\n- second item\n\nAfter.\n`, `${C} li:first-child p`, [0, 5]],
  ["definition: triple click", `Intro.\n\nTerm\n: Definition text\n  ${L}\n\nAfter.\n`, `${C} dd`, "triple"],
  ["quote ending in one: word", `> quoted words\n> ${L}\n\nAfter.\n`, `${C} blockquote p`, [0, 6]],
  ["note ending in one: word", `:::{note}\nNote words.\n${L}\n:::\n\nAfter.\n`, `${C} .admonition p:last-of-type`, [0, 4]],
  ["under a heading: word", `## Title\n${L}\n\nBody words.\n\nAfter.\n`, `${C} p`, [0, 4]],
  ["first line: word", `${L}\n\nAlpha words.\n\nAfter.\n`, `${C} p`, [0, 5]],
  ["after front matter: word", `---\ntitle: T\n---\n${L}\n\nAlpha words.\n\nAfter.\n`, `${C} > p`, [0, 5]],
  // The pr-body's second Known gaps bullet: triple click on the last paragraph of a page.
  ["triple last paragraph, % line after it", `${two}${L}\n`, `${C} > p:nth-of-type(2)`, "triple"],
  ["triple last paragraph, no % line", two, `${C} > p:nth-of-type(2)`, "triple"],
  ["triple only paragraph, no % line", "Alpha words here.\n", `${C} > p`, "triple"],
  ["triple only paragraph, % line after it", `Alpha words here.\n${L}\n`, `${C} > p`, "triple"],
  ["word, last paragraph, no % line", two, `${C} > p:nth-of-type(2)`, [10, 15]],
];

const slug = (s) => s.replace(/[^a-z0-9]+/gi, "-").toLowerCase();

async function select(page, selector, gesture) {
  if (gesture === "triple") { await page.click(selector, { clickCount: 3 }); }
  else {
    const a = await boundary(page, selector, gesture[0]);
    const b = await boundary(page, selector, gesture[1]);
    await page.mouse.move(a.x, a.y);
    await page.mouse.down();
    await page.mouse.move(b.x, b.y, { steps: 5 });
    await page.mouse.up();
  }
  await drawn(page);
}

async function copy(page, source) {
  await hostSays(page, { type: "previewSourceText", text: source });
  await page.evaluate(() => {
    window.__copied = undefined;
    window.addEventListener("copy", (e) => {
      window.__copied = { text: e.clipboardData.getData("text/plain"), prevented: e.defaultPrevented };
    }, { once: true });
  });
  await page.keyboard.press("ControlOrMeta+c");
  const h = await page.waitForFunction(() => window.__copied, undefined, { timeout: 5000 });
  return h.jsonValue();
}

(async () => {
  const browser = await chromium.launch();
  console.log("tree", root);
  for (const [name, source, selector, gesture] of cases) {
    const errors = [];
    const page = await openPage(browser, await buildPage(source), async (tab) => { tab.on("pageerror", (e) => errors.push(e.message)); });
    const out = { case: name };
    try {
      await select(page, selector, gesture);
      out.selected = await page.evaluate(() => getSelection().toString().trim());
      out.button = (await page.$("[data-okf-comment-create]")) !== null;
      if (out.button) {
        await page.click("[data-okf-comment-create]", { timeout: 5000 });
        out.box = await page.waitForSelector("[data-okf-comment-compose-input]", { timeout: 2000 }).then(() => true, () => false);
      } else out.box = false;
      if (shots && ["last line: word of the paragraph above it", "tight item: triple click"].includes(name)) {
        await page.screenshot({ path: path.join(shots, `${slug(name)}.png`), clip: { x: 0, y: 0, width: 800, height: 420 } });
      }
      if (out.box) {
        await page.fill("[data-okf-comment-compose-input]", "About this.");
        await page.click("[data-okf-comment-compose-save]");
        const [m] = await posted(page, "previewCommentCreate");
        const s = m.selection;
        out.sent = `${s.start.line}:${s.start.offset}-${s.end.line}:${s.end.offset}`;
      }
      // Raw copy on a fresh tab of the same page.
      const tab = await openPage(browser, await buildPage(source), async (t) => { t.on("pageerror", (e) => errors.push(e.message)); });
      await select(tab, selector, gesture);
      out.copy = await copy(tab, source);
      await tab.close();
    } catch (error) {
      out.failed = error.message.split("\n")[0];
    }
    out.errors = [...new Set(errors)];
    console.log(JSON.stringify(out));
    await page.close();
  }

  // Release of a comment's grip (textRetarget.ts, the third user of domTree).
  for (const [name, tail] of [["grip release, page ending in % line", `${L}\n`], ["grip release, no % line", ""]]) {
    const source = `Alpha ${around("t_1", "beta gamma")} delta epsilon.\n\n${thread("t_1", "About.")}\nLast words.\n\n${tail}`;
    const errors = [];
    const out = { case: name };
    try {
      const page = await pageWithThreads(browser, source);
      page.on("pageerror", (e) => errors.push(e.message));
      await page.hover("mark[data-okf-comment-thread=t_1]");
      await drawn(page);
      const to = await boundary(page, `${C} > p:nth-of-type(1)`, "Alpha beta gamma delta".length);
      await dragGrip(page, "end", to);
      const sent = await posted(page, "previewCommentRetarget");
      out.posted = sent.length;
      if (sent.length) out.selection = `${sent[0].target.selection.start.offset}-${sent[0].target.selection.end.offset}`;
      await page.close();
    } catch (error) {
      out.failed = error.message.split("\n")[0];
    }
    out.errors = [...new Set(errors)];
    console.log(JSON.stringify(out));
  }
  await browser.close();
})();
