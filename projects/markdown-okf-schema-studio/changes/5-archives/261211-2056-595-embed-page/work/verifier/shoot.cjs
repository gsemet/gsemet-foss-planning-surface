// Verifier probe (CR-595): screenshots of the standalone frame, and negative controls of the harness.
// Run from the verification worktree: WT=<worktree> OUT=<evidence dir> node --test shoot.cjs
const { test } = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const WT = process.env.WT;
const OUT = process.env.OUT;
const h = require(path.join(WT, "out/test/page/standaloneFrameHarness.js"));
const { assembleStandalone } = {};
const { assembleStandalonePage } = require(path.join(WT, "out/src/core/preview/standalonePage.js"));
const { launch } = require(path.join(WT, "out/test/page/chromiumPage.js"));

const IDENTITY = h.IDENTITY;
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

async function shoot(t, name, markdown, options, steps) {
  const browser = await launch(t);
  try {
    const page = await h.builtPage(markdown, options);
    const opened = await h.open(browser, assembleStandalonePage(page.html, page.nonce, h.lookup()));
    try {
      await steps(opened);
      await wait(400);
      await opened.page.locator("#frame").screenshot({ path: path.join(OUT, `${name}.png`) });
      return opened.problems.slice();
    } finally { await opened.close(); }
  } finally { await browser.close(); }
}

const SAMPLE = "# Standalone page\n\nA formula $a^2 + b^2 = c^2$ and a [link](https://example.com/).\n\n> A quote.\n\n| a | b |\n| - | - |\n| 1 | 2 |\n\n```ts\nconst x: number = 1;\n```\n";

test("screenshots", { timeout: 600000 }, async (t) => {
  const report = {};
  for (const [theme, kind] of [["light", 1], ["dark", 2]]) {
    report[`theme-${theme}`] = await shoot(t, `theme-${theme}`, SAMPLE, { themeKind: kind, previewThemeMode: "current" }, async (o) => { await o.frame().waitForSelector(".katex"); });
  }
  report["theme-cream"] = await shoot(t, "theme-cream", SAMPLE, { themeKind: 1, previewThemeMode: "cream" }, async (o) => { await o.frame().waitForSelector(".katex"); });
  report["theme-dark-after-themeChanged"] = await shoot(t, "theme-light-then-dark-no-reload", SAMPLE, { themeKind: 1, previewThemeMode: "current" }, async (o) => {
    await o.frame().waitForSelector(".katex");
    await o.send({ type: "themeChanged", ...IDENTITY, themeKind: 2 });
    await o.frame().waitForFunction(() => document.body.classList.contains("vscode-dark"));
  });
  for (const engine of h.ENGINES) {
    const md = `# ${engine} in the sandboxed frame\n\nA formula $a^2$ above the figure.\n\n${h.FENCES[engine]}`;
    for (const [theme, kind] of [["light", 1], ["dark", 2]]) {
      report[`${engine}-${theme}`] = await shoot(t, `${engine}-${theme}`, md, { themeKind: kind, previewThemeMode: "current" }, async (o) => {
        await h.rendered(o.frame(), engine);
        await o.frame().locator(`.myst-${engine}-diagram`).first().scrollIntoViewIfNeeded();
      });
    }
  }
  fs.writeFileSync(path.join(OUT, "..", "shoot-problems.json"), JSON.stringify(report, null, 2));
});
