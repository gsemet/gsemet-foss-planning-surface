// Verifier probe: typing, an option or the bar reopened before the answer of an unchanged Replace all.
// In one task (the answer cannot be handled in between): Replace all, the action, then Next. An answer that
// still moved the bar would bring it back to "1 of 3"; "2 of 3" means the answer moved nothing.
const path = require("node:path");
const { test } = require("node:test");

const { launchHost, openHostPage, startStudio } = require(path.resolve(".", "out/test/host-web/hostPage.js"));
const TEXT = ["# Replace", "zebra one.", "zebra two.", "zebra three."].join("\n\n") + "\n";

for (const action of ["typing", "option", "reopen"]) {
  test(`${action} before the answer`, async (t) => {
    const browser = await launchHost(t);
    if (!browser) return;
    try {
      const { page } = await openHostPage(browser);
      const frame = await startStudio(page, { text: TEXT, files: { "doc.md": TEXT }, mode: "readwrite" });
      await frame.click("h1");
      await page.keyboard.press("ControlOrMeta+f");
      await page.keyboard.insertText("zebra");
      await frame.click("[data-find-toggle-replace]");
      await frame.press("[data-find-input]", "Enter");
      await frame.fill("[data-find-replace-input]", "zebra");
      await page.waitForTimeout(500);
      const atAction = await frame.evaluate((name) => {
        const $ = (selector) => document.querySelector(selector);
        const note = () => $("[data-find-note]")?.textContent ?? "";
        $("[data-find-replace-all]").click();
        const input = $("[data-find-input]");
        if (name === "typing") {
          input.value = "zebr";
          input.dispatchEvent(new Event("input", { bubbles: true }));
        } else if (name === "option") {
          $("[data-find-case]").click();
        } else {
          input.dispatchEvent(new KeyboardEvent("keydown", { key: "Escape", bubbles: true }));
          window.dispatchEvent(new KeyboardEvent("keydown", { key: "f", code: "KeyF", ctrlKey: true, bubbles: true }));
        }
        $("[data-find-next]").click();
        return { count: $("[data-find-count]").textContent, note: note() };
      }, action);
      await page.waitForTimeout(1200);
      const after = await frame.evaluate(() => ({
        count: document.querySelector("[data-find-count]")?.textContent ?? "",
        note: document.querySelector("[data-find-note]")?.textContent ?? "",
        query: document.querySelector("[data-find-input]")?.value,
      }));
      console.log(`row3 | ${action} | at the move ${JSON.stringify(atAction)} | after the answer ${JSON.stringify(after)}`);
    } finally {
      await browser.close();
    }
  });
}
