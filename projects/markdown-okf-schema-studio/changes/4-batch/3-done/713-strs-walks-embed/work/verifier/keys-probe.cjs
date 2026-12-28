// Real flow of the editing keys in an embedded Studio (web host of one checkout, in Chromium).
// Run with PROBE_ROOT=<checkout, built with compile, bundle and bundle:web-host>, PROBE_SHOT=<png to write>.
const path = require("node:path");
const { test } = require("node:test");

const root = process.env.PROBE_ROOT;
const { launchHost, openHostPage, startStudio } = require(path.join(root, "out/test/host-web/hostPage.js"));

const TEXT = "# Keys\n\nalpha line\nbravo line\ncharlie line\n\n| Name | Value |\n| --- | --- |\n| one two | three |\n\nLast paragraph.\n";

const box = (frame) => frame.evaluate(() => {
  const e = document.activeElement;
  return { tag: e.tagName, value: e.value, sel: [e.selectionStart, e.selectionEnd] };
});

test("editing keys in the text boxes of an embedded Studio", { timeout: 240000 }, async (t) => {
  const browser = await launchHost(t);
  if (!browser) return;
  const say = (step, state) => console.log(step.padEnd(44), JSON.stringify(state));
  try {
    const { context, page } = await openHostPage(browser);
    const frame = await startStudio(page, { text: TEXT, files: { "doc.md": TEXT }, latency: 0 });
    await frame.click("h1");
    await frame.press("body", "e");
    await frame.waitForSelector("[data-sphinx-preview-edit-toggle][data-edit-mode='on']");
    const k = async (key) => { await page.keyboard.press(key); await page.waitForTimeout(150); return box(frame); };

    for (const [name, target, sel] of [["block", 'p:has-text("alpha line")', ".sphinx-preview-block-editor textarea"], ["cell", 'td:has-text("one two")', undefined]]) {
      await frame.click(target);
      if (sel) await frame.waitForSelector(sel);
      else await frame.waitForFunction(() => ["TEXTAREA", "INPUT"].includes(document.activeElement?.tagName));
      await page.waitForTimeout(400);
      say(`${name}: opened`, await box(frame));
      await page.keyboard.press("End");
      await page.keyboard.type(" typed");
      say(`${name}: typed " typed"`, await box(frame));
      say(`${name}: Ctrl+Z (undo)`, await k("Control+z"));
      say(`${name}: Ctrl+Y (redo)`, await k("Control+y"));
      say(`${name}: Ctrl+Z again`, await k("Control+z"));
      say(`${name}: Ctrl+Shift+Z (redo)`, await k("Control+Shift+z"));
      if (name === "block") {
        await page.keyboard.press("Control+Home");
        await page.keyboard.press("ArrowDown");
        say("block: caret in line 2, Ctrl+Shift+K", await k("Control+Shift+K"));
        say("block: Ctrl+Z (line back)", await k("Control+z"));
      }
      say(`${name}: Ctrl+A (select all)`, await k("Control+a"));
      if (name === "block" && process.env.PROBE_SHOT) await page.screenshot({ path: process.env.PROBE_SHOT });
      say(`${name}: Ctrl+Shift+K (delete line)`, await k("Control+Shift+K"));
      await page.keyboard.press("Escape");
      await page.waitForTimeout(1200);
    }
    say("keys the application heard", await page.evaluate(() => window.__app.keys.filter((e) => e.ctrl).map((e) => (e.shift ? "Ctrl+Shift+" : "Ctrl+") + e.key)));
    await context.close();
  } finally {
    await browser.close();
  }
});
