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
    if (process.env.MARK) await page.evaluate(() => window.addEventListener("keydown", (e) => { if (e.key === "Home" && e.ctrlKey) window.dispatchEvent(new WheelEvent("wheel")); }, true));
    if (process.env.GAP) await new Promise((done) => setTimeout(done, Number(process.env.GAP)));
    if (process.env.DRAWN) await page.evaluate(() => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done))));
    if (process.env.TRACE) await page.evaluate(() => { const log = (w) => console.log(`T ${performance.now().toFixed(0)} ${w} scrollY=${window.scrollY.toFixed(0)}`); window.addEventListener("scroll", () => log("scroll event")); for (const name of ["scrollTo", "scrollBy", "scroll"]) { const real = window[name].bind(window); window[name] = (...a) => { log(`window.${name}(${JSON.stringify(a)}) from ${new Error().stack.split("\n").slice(2, 7).map((l) => l.trim().replace(/\(http[^)]*\//, "(")).join(" < ")}`); real(...a); }; } window.addEventListener("keydown", (e) => log(`keydown ${e.key}`), true); window.addEventListener("keyup", (e) => log(`keyup ${e.key}`), true); });
    if (process.env.TRACE) page.on("console", (m) => { if (m.text().startsWith("T ")) console.log(m.text()); });
    await page.keyboard.press("Control+Home");
    console.log(await state("home"));
    await new Promise((done) => setTimeout(done, 1000));
    console.log(await state("home+1s"));
  });
}
