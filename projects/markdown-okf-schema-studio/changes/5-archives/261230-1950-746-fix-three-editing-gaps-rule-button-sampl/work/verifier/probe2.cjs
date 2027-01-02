// Verifier probe 2: `node --import ./scripts/register-myst-patches.mjs probe2.cjs <root>`.
// What lies under the pointer 10 px above a rule, under the blocks the CR's tests do not build.
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage } = load("test/page/chromiumPage.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const LEAD = "A line.\n\n".repeat(5);
const CASES = {
  "table above": `${LEAD}| a |\n| - |\n| b |\n\n---\n\nEnd.\n`,
  "admonition above": `${LEAD}:::{note}\nin\n:::\n\n---\n\nEnd.\n`,
  "paragraph above": `${LEAD}Before.\n\n---\n\nEnd.\n`,
  "quote above": `${LEAD}> A quote\n\n---\n\nEnd.\n`,
  "image above": `${LEAD}![alt](missing.png)\n\n---\n\nEnd.\n`,
  "math above": `${LEAD}$$\nx = 1\n$$\n\n---\n\nEnd.\n`,
  "figure above": `${LEAD}:::{figure} missing.png\ncaption\n:::\n\n---\n\nEnd.\n`,
  "details above": `${LEAD}<details>\n<summary>S</summary>\n\nbody\n\n</details>\n\n---\n\nEnd.\n`,
  "definition list above": `${LEAD}Term\n: Def\n\n---\n\nEnd.\n`,
  "card above": `${LEAD}:::{card} T\nbody\n:::\n\n---\n\nEnd.\n`,
  "footer: rule last": `${LEAD}| a |\n| - |\n| b |\n\n---\n`,
};

(async () => {
  const browser = await chromium.launch();
  try {
    for (const [name, body] of Object.entries(CASES)) {
      const pagePath = await buildPage(body);
      for (const zoom of [70, 100, 200]) {
        const found = [];
        for (const target of ["up", "down", "delete"]) {
          const page = await openPage(browser, pagePath);
          await page.evaluate((z) => {
            const html = document.documentElement;
            html.style.setProperty("--vscode-editor-font-size", "14px");
            html.style.setProperty("--sphinx-preview-zoom", String(z / 100));
            html.setAttribute("data-sphinx-preview-zoom", String(z));
          }, zoom);
          await page.click("[data-sphinx-preview-edit-toggle]");
          await hintOver(page);
          await drawn(page);
          const rule = page.locator("#sphinx-myst-preview-content > hr").first();
          if ((await rule.count()) === 0) { found.push("no top-level hr"); await page.context().close(); break; }
          await rule.evaluate((element) => element.scrollIntoView({ block: "center" }));
          await drawn(page);
          const selector = target === "delete" ? ".sphinx-preview-delete" : `[data-sphinx-move="${target}"]`;
          const aim = await page.evaluate((s) => {
            const hr = document.querySelector("#sphinx-myst-preview-content > hr");
            let point = hr.previousElementSibling;
            while (point && !point.classList.contains("sphinx-preview-insert-point")) point = point.previousElementSibling;
            const button = point?.querySelector(s);
            if (!button) return null;
            const b = button.getBoundingClientRect();
            const r = hr.getBoundingClientRect();
            return { x: (b.left + b.right) / 2, y: r.top + r.height / 2 - 10, buttonTop: b.top, buttonBottom: b.bottom,
              ruleTop: r.top, ruleHeight: r.height, marked: point.getAttribute("data-sphinx-before-rule") };
          }, selector);
          if (!aim) { found.push(`${target}: no button`); await page.context().close(); continue; }
          await page.mouse.move(aim.x, aim.y);
          await drawn(page);
          const under = await page.evaluate(({ x, y }) => {
            const hit = document.elementFromPoint(x, y);
            const hr = document.querySelector("#sphinx-myst-preview-content > hr").getBoundingClientRect();
            return { hit: `${hit.tagName}.${hit.getAttribute("aria-label") ?? hit.className}`, ruleTopAfterHover: hr.top };
          }, aim);
          await page.mouse.down();
          await page.mouse.up();
          await drawn(page);
          const posted = await page.evaluate(() => window.__posted
            .filter((m) => /previewEditOpen|Delete|Move/u.test(m.type)).map((m) => `${m.type}@${m.line ?? ""}`).join(",") || "nothing");
          found.push(`${target}: marked=${aim.marked} button ${(aim.buttonTop - aim.ruleTop).toFixed(2)}..${(aim.buttonBottom - aim.ruleTop).toFixed(2)} `
            + `clickY=${(aim.y - aim.ruleTop).toFixed(2)} ruleH=${aim.ruleHeight.toFixed(2)} ruleShift=${(under.ruleTopAfterHover - aim.ruleTop).toFixed(2)} under=${under.hit} -> ${posted}`);
          await page.context().close();
        }
        console.log(`${name} @${zoom}\n  ${found.join("\n  ")}`);
      }
    }
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
