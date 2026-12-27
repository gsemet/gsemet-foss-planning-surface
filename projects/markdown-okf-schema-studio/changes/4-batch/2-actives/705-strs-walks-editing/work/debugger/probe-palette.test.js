// Debugger probe (CR-705): the "tall editor" step of scenarioPalette on the walk bench, in a preview of the
// size the CI screenshot shows (665 x 798), MyST palette. Where is the text box after Ctrl+Home?
// Run from the worktree: node --import ./scripts/register-myst-patches.mjs <this file>
const { test } = require("node:test");
const W = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-705";
const { openWalk } = require(`${W}/out/test/walks/bench.js`);
const { clickEdit } = require(`${W}/out/test/walks/editingSteps.js`);

const EDITOR = "[data-sphinx-preview-block-editor] textarea";
const source = ["# Smoke document", "", "First paragraph line one", "continues on line two.", "", "Second paragraph.", "",
  "| Name | Value |", "|------|-------|", "| alpha | one |", "| beta | two |", "", "- item one", "- item two", ""].join("\n");
const sizes = JSON.parse(process.env.PROBE_SIZES || "[[665,798]]");
const delays = JSON.parse(process.env.PROBE_DELAYS || "[0]");

for (const [width, height] of sizes) for (const delay of delays) {
  test(`${width}x${height} key delay ${delay}`, async (t) => {
    const walk = await openWalk(t, { files: { "smoke.md": source }, open: "smoke.md" });
    if (!walk) return;
    const page = walk.page;
    await page.setViewportSize({ width, height });
    await clickEdit(walk);
    await page.locator("p", { hasText: "Second paragraph." }).click();
    await page.locator(EDITOR).waitFor();
    await page.locator("[role='toolbar'][aria-label='Edition palette'] select").selectOption("myst");
    await page.locator(EDITOR).focus();
    await page.keyboard.press("Control+End");
    const state = (label) => page.evaluate(([selector, name]) => {
      const box = document.querySelector(selector);
      const text = box.getBoundingClientRect();
      const bar = document.querySelector("[role='toolbar'][aria-label='Edition palette']").getBoundingClientRect();
      return `${name}: scrollY=${window.scrollY.toFixed(0)} text.top=${text.top.toFixed(1)} text.h=${text.height.toFixed(0)} palette=${bar.top.toFixed(0)}-${bar.bottom.toFixed(0)}`
        + ` padding=${document.documentElement.style.scrollPaddingTop || "none"} caret=${box.selectionStart}`;
    }, [EDITOR, label]);
    for (let line = 0; line < 45; line += 1) { await page.keyboard.press("Enter", { delay }); await page.keyboard.type("x", { delay }); }
    if (!process.env.NO_PAUSE) console.log(await state("typed"));
    await page.keyboard.press("Control+Home");
    console.log(await state("home"));
    await new Promise((done) => setTimeout(done, 1000));
    console.log(await state("home+1s"));
  });
}
