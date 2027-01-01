// Probe for CR-767 red 1: the walk of PREVIEW-015 S1 (real page and host, Chromium, simulated
// window), with the click on the link split into press and release. Writes only its temp fixtures.
//   node held-click.js <worktree>     (needs `npm run compile` and `npm run bundle` in it)
"use strict";
const path = require("node:path");
const { test } = require("node:test");

const root = process.argv[2];
const from = (name) => require(path.join(root, "out", "test", name));
const { openWindow } = from("walks/vscodeWindow.js");
const { fixtures, until } = from("walks/bench.js");
const { pressToolbar } = from("shared/previewPageFacts.js");

const CONTENT = "#sphinx-myst-preview-content";
const files = () => fixtures("toolbar-navigation", "navigation-trail.md", "navigation-otter.md");

/** `held`: milliseconds between press and release, or `undefined` for Playwright's own click. */
async function run(t, { held, typed }) {
  const window = await openWindow(t, { files: files() });
  window.openFile("navigation-trail.md");
  await window.run("markdown-okf-schema-studio.openPreview");
  await until("the preview tab", () => window.tabs("preview").length === 1);
  const page = await window.page(window.tabs("preview")[0]);
  await until("ready", async () => await page.locator("[data-sphinx-preview-status] > strong").first().textContent() === "Preview ready");
  await page.mouse.move(300, 350);
  await page.mouse.wheel(0, await page.locator(`${CONTENT} p`, { hasText: "Mill note 20:" }).evaluate((n) => n.getBoundingClientRect().top) - 40);
  await page.waitForTimeout(500);
  await pressToolbar(page, "data-sphinx-preview-edit-toggle");
  await until("edit mode", async () => await page.locator("html").getAttribute("data-sphinx-preview-edit-mode") === "on");
  await page.waitForTimeout(500);
  await page.locator(`${CONTENT} p`, { hasText: "Mill note 24:" }).click();
  const editor = page.locator("[data-sphinx-preview-block-editor] textarea");
  await editor.waitFor();
  if (typed) {
    await editor.press("End");
    await editor.pressSequentially(" Seen.");
  }
  await page.evaluate(() => {
    window.__events = [];
    for (const type of ["mousedown", "mouseup", "click"]) {
      document.addEventListener(type, (e) => {
        const link = [...document.querySelectorAll("#sphinx-myst-preview-content a")].find((a) => a.textContent === "otter");
        window.__events.push(`${type} on ${e.target.tagName}${e.target.textContent === "otter" ? "(otter)" : ""}, link top ${link ? Math.round(link.getBoundingClientRect().top) : "-"}`);
      }, true);
    }
  });
  if (process.env.STUDIO_FIX) {
    // The proposed fix, injected: a press on a link that navigates does not take the focus from the editor.
    await page.evaluate(() => document.addEventListener("mousedown", (e) => {
      if (e.button < 2 && e.target.closest?.("a[data-sphinx-preview-navigation]")) e.preventDefault();
    }, true));
  }
  const link = page.locator(`${CONTENT} a`, { hasText: "otter" });
  if (held === undefined) {
    await link.click({ modifiers: ["ControlOrMeta"] });
  } else {
    const box = await link.boundingBox();
    await page.keyboard.down("Control");
    await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
    await page.mouse.down();
    await page.waitForTimeout(held);
    await page.mouse.up();
    await page.keyboard.up("Control");
  }
  let opened = true;
  const end = Date.now() + 5000;
  while (!(await page.locator(CONTENT).innerText()).includes("Otters swim in the mill race")) {
    if (Date.now() > end) { opened = false; break; }
    await page.waitForTimeout(100);
  }
  const events = await page.evaluate(() => window.__events || ["(new page)"]);
  console.log(`typed=${typed} held=${held === undefined ? "playwright click" : `${held} ms`} -> otter opened: ${opened}; `
    + `saved: ${window.textOf("navigation-trail.md").includes(" Seen.")}; ${events.join(" | ")}`);
}

for (const typed of [true, false]) {
  for (const held of (process.env.STUDIO_HELD ? process.env.STUDIO_HELD.split(",").map(Number) : [undefined, 0, 20, 60, 150, 600])) {
    test(`typed=${typed} held=${held}`, (t) => run(t, { held, typed }));
  }
}
