// Verifier probe 3: `node --import ./scripts/register-myst-patches.mjs probe3.cjs <root>`: boxes before and after the pointer arrives.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const LEAD = "A line.\n\n".repeat(5);
const CASES = {
  "table above": `${LEAD}| a |\n| - |\n| b |\n\n---\n\nEnd.\n`,
  "admonition above": `${LEAD}:::{note}\nin\n:::\n\n---\n\nEnd.\n`,
  "card above": `${LEAD}:::{card} T\nbody\n:::\n\n---\n\nEnd.\n`,
};
(async () => {
  const browser = await chromium.launch();
  try {
    for (const [name, body] of Object.entries(CASES)) {
      const page = await openPage(browser, await buildPage(body));
      await page.evaluate(() => document.documentElement.style.setProperty("--vscode-editor-font-size", "14px"));
      await page.click("[data-sphinx-preview-edit-toggle]");
      await hintOver(page);
      await drawn(page);
      const state = () => page.evaluate(() => {
        const hr = document.querySelector("#sphinx-myst-preview-content > hr");
        let point = hr.previousElementSibling;
        while (!point.classList.contains("sphinx-preview-insert-point")) point = point.previousElementSibling;
        const above = point.previousElementSibling;
        const f = (r) => `${r.top.toFixed(3)}..${r.bottom.toFixed(3)}`;
        const button = point.querySelector(".sphinx-preview-delete");
        const b = button.getBoundingClientRect();
        const x = (b.left + b.right) / 2;
        const top = hr.getBoundingClientRect().top;
        const hits = [0.1, 0.5, 1, 2, 2.5, 3, 4, 6].map((d) => `${d}:${document.elementFromPoint(x, top + d)?.tagName}`).join(" ");
        const style = getComputedStyle(button);
        return { rule: f(hr.getBoundingClientRect()), point: f(point.getBoundingClientRect()), above: `${above.tagName} ${f(above.getBoundingClientRect())}`,
          button: f(b), height: style.height, hits, x, y: top + hr.getBoundingClientRect().height / 2 - 10 };
      });
      const before = await state();
      await page.mouse.move(before.x, before.y);
      await drawn(page);
      console.log(name, "\n  before", JSON.stringify(before), "\n  after ", JSON.stringify(await state()));
      await page.context().close();
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
