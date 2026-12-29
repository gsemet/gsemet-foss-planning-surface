// Verifier probe 4: `node --import ./scripts/register-myst-patches.mjs probe4.cjs <root> [natural]`.
// How far below the top of the rule's zone each button still takes the pointer, and whether a real click
// 10 px above the line opens the rule.
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const natural = process.argv[3] === "natural";
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));
const LEAD = "A line.\n\n".repeat(5);
const above = {
  paragraph: "Before.", list: "- An item", code: "```text\ncode\n```", heading: "## A heading", table: "| a |\n| - |\n| b |",
  admonition: ":::{note}\nin\n:::", figure: ":::{figure} missing.png\ncaption\n:::", card: ":::{card} T\nbody\n:::", quote: "> A quote",
};
(async () => {
  const browser = await chromium.launch();
  try {
    for (const [name, block] of Object.entries(above).filter(([n]) => ["table", "admonition", "figure", "paragraph"].includes(n))) {
      const pagePath = await buildPage(`${LEAD}${block}\n\n---\n\nEnd.\n`);
      for (const zoom of [70, 100]) {
        const open = async () => {
          const page = await openPage(browser, pagePath);
          await page.evaluate(([z, keepFont]) => {
            const html = document.documentElement;
            if (!keepFont) html.style.setProperty("--vscode-editor-font-size", "14px");
            html.style.setProperty("--sphinx-preview-zoom", String(z / 100));
            html.setAttribute("data-sphinx-preview-zoom", String(z));
          }, [zoom, natural]);
          await page.evaluate(() => { const sheet = new CSSStyleSheet(); sheet.replaceSync("[data-sphinx-before-rule] button { overflow: hidden !important; }"); document.adoptedStyleSheets = [...document.adoptedStyleSheets, sheet]; });
          await page.click("[data-sphinx-preview-edit-toggle]");
          await hintOver(page);
          await drawn(page);
          return page;
        };
        const page = await open();
        const facts = await page.evaluate(() => {
          const hr = document.querySelector("#sphinx-myst-preview-content > hr");
          let point = hr.previousElementSibling;
          while (!point.classList.contains("sphinx-preview-insert-point")) point = point.previousElementSibling;
          const top = hr.getBoundingClientRect().top;
          return [...point.querySelectorAll("button.sphinx-preview-move, button.sphinx-preview-delete")].map((button) => {
            const b = button.getBoundingClientRect();
            let deepest = null;
            for (let x = Math.ceil(b.left); x < b.right; x += 1) {
              for (let y = 0.05; y < 10; y += 0.25) {
                if (button.contains(document.elementFromPoint(x, top + y))) deepest = Math.max(deepest ?? 0, y);
              }
            }
            const range = document.createRange();
            range.selectNodeContents(button);
            const style = getComputedStyle(button);
            return { label: button.getAttribute("aria-label"), box: (b.bottom - top).toFixed(2), glyphBoxBottom: (range.getBoundingClientRect().bottom - top).toFixed(2),
              deepestHit: deepest === null ? "none" : deepest.toFixed(2), x: (b.left + b.right) / 2, padding: style.padding, overflow: style.overflow };
          });
        });
        await page.context().close();
        const clicks = [];
        for (const fact of facts) {
          const tab = await open();
          const box = await tab.locator("#sphinx-myst-preview-content > hr").boundingBox();
          await tab.mouse.click(fact.x, box.y + box.height / 2 - 10);
          await drawn(tab);
          clicks.push(await tab.evaluate(() => window.__posted.filter((m) => /previewEditOpen|Delete|Move/u.test(m.type)).map((m) => m.type).join(",") || "nothing"));
          await tab.context().close();
        }
        console.log(`${name} above, zoom ${zoom}: ` + facts.map((f, i) => `${f.label}: box ends ${f.box}, glyph box ends ${f.glyphBoxBottom}, takes the pointer down to ${f.deepestHit} px below the zone top, click 10px above line -> ${clicks[i]}`).join(" | ")
          + ` [padding ${facts[0].padding}, overflow ${facts[0].overflow}]`);
      }
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
