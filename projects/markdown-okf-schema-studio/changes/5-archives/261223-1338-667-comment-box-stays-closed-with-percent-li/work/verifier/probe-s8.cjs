// Verifier probe of REVIEW-014 S8: the two ends a page with a % line sends equal those of the same page
// without it, but for the line numbers. Selections: triple clicks and ranges with element boundaries,
// which count child nodes (the comment node among them).
// Usage (from the worktree root): node --import ./scripts/register-myst-patches.mjs <this> <treeRoot>
"use strict";
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const req = (p) => require(path.join(root, "out", p));
const { buildPage, drawn, openPage } = req("test/page/chromiumPage.js");
const { posted } = req("test/page/textGripsPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const sources = [
  ["between two lines", "one\n% a comment line\ntwo\n"],
  ["between blocks", "Alpha words here.\n\n% c\n\nSome **bold** words.\n\nLast.\n"],
  ["last line", "Alpha words here.\n\nSome **bold** words.\n\n% c\n"],
  ["tight item", "Intro.\n\n- first item\n  % c\n- second item\n\nAfter.\n"],
  ["item, % mid text", "Intro.\n\n- first item\n  % c\n  more of it\n- second item\n\nAfter.\n"],
  ["definition", "Intro.\n\nTerm\n: Definition text\n  % c\n\nAfter.\n"],
  ["quote", "> quoted words\n> % c\n> more words\n\nAfter.\n"],
  ["note", ":::{note}\nNote words.\n% c\n:::\n\nAfter.\n"],
  ["heading", "## Title\n% c\n\nBody words.\n\nAfter.\n"],
];

const BLOCKS = "p, li, dd, dt, h2, blockquote, .admonition";

async function run(browser, source, index, gesture) {
  const page = await openPage(browser, await buildPage(source));
  const errors = [];
  page.on("pageerror", (e) => errors.push(e.message));
  try {
    const target = page.locator(`#sphinx-myst-preview-content :is(${BLOCKS})`).nth(index);
    if (gesture === "triple") await target.click({ clickCount: 3 });
    else await target.evaluate((el, kind) => {
      const range = document.createRange();
      const parent = el.parentNode;
      const at = Array.prototype.indexOf.call(parent.childNodes, el);
      range.setStart(el, 0);
      if (kind === "inside") range.setEnd(el, el.childNodes.length);
      else if (kind === "after") range.setEnd(parent, at + 1);
      else if (kind === "next") { const n = el.nextElementSibling; if (n) range.setEnd(n, 0); else range.setEnd(parent, parent.childNodes.length); }
      else range.setEnd(parent, parent.childNodes.length);
      getSelection().removeAllRanges();
      getSelection().addRange(range);
    }, gesture);
    await drawn(page);
    let sent = "no button";
    if (await page.$("[data-okf-comment-create]")) {
      await page.click("[data-okf-comment-create]", { timeout: 4000 });
      await page.fill("[data-okf-comment-compose-input]", "b", { timeout: 4000 });
      await page.click("[data-okf-comment-compose-save]", { timeout: 4000 });
      const [m] = await posted(page, "previewCommentCreate");
      sent = JSON.stringify(m.selection, (k, v) => (k === "line" || k === "endLine" ? undefined : v));
    }
    return { sent, errors };
  } catch (error) {
    return { sent: "failed: " + error.message.split("\n")[0], errors };
  } finally {
    await page.close();
  }
}

(async () => {
  const browser = await chromium.launch();
  let total = 0, differ = 0;
  for (const [name, source] of sources) {
    const without = source.split("\n").filter((l) => !/^[\s>]*% /.test(l)).join("\n");
    const probe = await openPage(browser, await buildPage(source));
    const count = await probe.locator(`#sphinx-myst-preview-content :is(${BLOCKS})`).count();
    await probe.close();
    let same = 0, boxes = 0;
    const bad = [];
    for (let i = 0; i < count; i++) {
      for (const gesture of ["triple", "inside", "after", "next", "end of parent"]) {
        const a = await run(browser, source, i, gesture);
        const b = await run(browser, without, i, gesture);
        total++;
        if (a.sent === b.sent && !a.errors.length && !a.sent.startsWith("failed")) { same++; if (a.sent !== "no button") boxes++; }
        else { differ++; bad.push({ block: i, gesture, with: a, without: b }); }
      }
    }
    console.log(`${name}: blocks ${count}, same as without the % line ${same} (${boxes} with a box), differing ${bad.length}`);
    for (const one of bad) console.log("   " + JSON.stringify(one));
  }
  console.log(`selections ${total}, differing ${differ}`);
  await browser.close();
})();
