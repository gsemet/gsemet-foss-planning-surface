// Probe for CR-767: Back pressed and held while a block editor is open (real page and host,
// Chromium, simulated window). Writes only its temp fixtures.
//   node held-back.js <worktree>     (needs `npm run compile` and `npm run bundle` in it)
"use strict";
const path = require("node:path");
const { test } = require("node:test");

const root = process.argv[2];
const from = (name) => require(path.join(root, "out", "test", name));
const { openWindow } = from("walks/vscodeWindow.js");
const { fixtures, until } = from("walks/bench.js");
const { pressToolbar } = from("shared/previewPageFacts.js");

const CONTENT = "#sphinx-myst-preview-content";

async function run(t, { held, typed }) {
  const window = await openWindow(t, { files: fixtures("toolbar-navigation", "navigation-trail.md", "navigation-otter.md") });
  window.openFile("navigation-trail.md");
  await window.run("markdown-okf-schema-studio.openPreview");
  await until("the preview tab", () => window.tabs("preview").length === 1);
  const page = await window.page(window.tabs("preview")[0]);
  await until("ready", async () => await page.locator("[data-sphinx-preview-status] > strong").first().textContent() === "Preview ready");
  const shows = (text) => until(text, async () => (await page.locator(CONTENT).innerText()).includes(text));
  await page.locator(`${CONTENT} a`, { hasText: "otter" }).click();
  await shows("Otters swim in the mill race");
  await page.waitForTimeout(500);
  await pressToolbar(page, "data-sphinx-preview-edit-toggle");
  await until("edit mode", async () => await page.locator("html").getAttribute("data-sphinx-preview-edit-mode") === "on");
  await page.waitForTimeout(500);
  if (await page.locator("html").getAttribute("data-sphinx-preview-toolbar-state") === "collapsed") {
    await page.locator("[data-sphinx-preview-toolbar-collapse]").click();
  }
  await page.waitForTimeout(800);
  await page.locator(`${CONTENT} p`, { hasText: "Otters swim" }).first().click();
  const editor = page.locator("[data-sphinx-preview-block-editor] textarea");
  await editor.waitFor();
  if (typed) {
    await editor.press("End");
    await editor.pressSequentially(" Seen.");
  }
  const back = page.locator("[data-sphinx-preview-back]");
  await until("Back to be enabled", () => back.isEnabled());
  const box = await back.boundingBox();
  await page.evaluate(() => {
    const log = (window.__log = []);
    const t0 = performance.now();
    const name = (n) => n && n.getAttribute ? n.tagName + [...n.attributes].filter((a) => a.name.startsWith("data-sphinx")).map((a) => "[" + a.name + "]").join("") : String(n && n.nodeName);
    for (const type of ["pointerdown", "mousedown", "focusout", "focusin", "pointerup", "mouseup", "click", "pointercancel"]) {
      window.addEventListener(type, (e) => {
        const b = document.querySelector("[data-sphinx-preview-back]");
        const r = b.getBoundingClientRect();
        log.push(`${Math.round(performance.now() - t0)} ${type} ${name(e.target)} prevented=${e.defaultPrevented} disabled=${b.disabled} at=${Math.round(r.x)},${Math.round(r.y)} editor=${!!document.querySelector("[data-sphinx-preview-block-editor]")} bar=${document.documentElement.getAttribute("data-sphinx-preview-toolbar-state")}`);
      });
    }
    window.__where = () => { const r = document.querySelector("[data-sphinx-preview-back]").getBoundingClientRect(); return `${Math.round(r.x)},${Math.round(r.y)} top=${name(document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2))}`; };
  });
  console.log("box", JSON.stringify(box), await page.evaluate(() => window.__where()));
  await page.waitForTimeout(800);
  console.log("pressing; editor open:", await page.locator("[data-sphinx-preview-block-editor]").count(), await page.evaluate(() => window.__where()));
  await page.mouse.move(box.x + box.width / 2, box.y + box.height / 2);
  await page.mouse.down();
  await page.waitForTimeout(held);
  await page.mouse.up();
  let went = true;
  const end = Date.now() + 5000;
  while (!(await page.locator(CONTENT).innerText()).includes("Mill note 24:")) {
    if (Date.now() > end) { went = false; break; }
    await page.waitForTimeout(100);
  }
  if (!went) console.log((await page.evaluate(() => window.__log.join('\n'))) + '\nafter ' + await page.evaluate(() => window.__where()));
  console.log(`typed=${typed} held=${held} ms -> back: ${went}; saved: ${window.textOf("navigation-otter.md").includes(" Seen.")}`);
}

for (const typed of [false]) {
  for (const held of [0, 5, 20, 60, 150]) test(`typed=${typed} held=${held}`, (t) => run(t, { held, typed }));
}
