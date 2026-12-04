// CR-543 Amendment 1, option (b): a start marker before an untitled admonition or alert (both
// readers unchanged) highlights the generated title too. This probe bundles commentPlan.ts with its
// SKIP list extended, in memory only, by `[data-okf-generated-title]`, marks the generated titles of
// the rendered page with that attribute (what the renderer would do), and prints the highlight.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs amend1-title.cjs <worktree>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const req = createRequire(path.join(WT, "package.json"));
const { chromium } = req("playwright-core");
const esbuild = req("esbuild");
const { renderMyst } = require(path.join(WT, "out", "src/core/render/mystRenderer.js"));

const ID = "t_probe001";
const S = `<!-- COMMENT:${ID}:start -->`;
const E = `<!-- COMMENT:${ID}:end -->`;
const BLOCK = `\n<!-- COMMENT:${ID}:thread\n<comment id="c_probe001" name="Ada" date="2026-12-04T10:00:00.000Z">\nWhy?\n</comment>\n-->\n`;
const CASES = [
  ["untitled note, S line before", `Intro.\n\n${S}\n:::{note}\nFirst${E} line of note.\nSecond line.\n:::\n`],
  ["untitled note, S at end of Intro.", `Intro.${S}\n\n:::{note}\nFirst${E} line of note.\n:::\n`],
  ["alert, S line before", `Intro.\n\n${S}\n> [!NOTE]\n> Alert${E} body text.\n> More text.\n`],
  ["nested tip, S at end of Outer text.", `Intro.\n\n::::{note}\nOuter text.${S}\n:::{tip}\nInner${E} text.\n:::\n::::\n`],
  ["range from Intro into the note (title inside the range)", `In${S}tro.\n\n:::{note}\nFirst${E} line of note.\n:::\n`],
];

(async () => {
  const patch = {
    name: "skip-generated-titles",
    setup(build) {
      build.onLoad({ filter: /commentPlan\.ts$/ }, (args) => {
        const text = fs.readFileSync(args.path, "utf8");
        const patched = text.replace('+ "[data-sphinx-preview-included], "', '+ "[data-sphinx-preview-included], [data-okf-generated-title], "');
        if (patched === text) throw new Error("SKIP list not found");
        return { contents: patched, loader: "ts" };
      });
    },
  };
  const result = await esbuild.build({
    entryPoints: [path.join(WT, "src/page/modules/commentPlan.ts")], bundle: true, write: false, format: "iife",
    globalName: "PLAN", platform: "browser", logLevel: "silent", absWorkingDir: WT, plugins: [patch],
  });
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setContent("<html><body></body></html>");
  await page.addScriptTag({ content: result.outputFiles[0].text });
  for (const [name, source] of CASES) {
    const { html } = await renderMyst(source + BLOCK);
    const shown = await page.evaluate(([content, id]) => {
      document.body.innerHTML = `<main id="sphinx-myst-preview-content">${content}</main>`;
      const run = () => {
        const thread = { id, source: "document", orphaned: false, resolved: false, comments: [],
          anchor: { line: 1, endLine: 1, quote: "", prefix: "", suffix: "" } };
        const [place] = window.PLAN.planThreads(document, [thread], new Set());
        return place.kind === "mark" ? place.pieces.map((p) => p.run.text.slice(p.offset, p.offset + p.length)).join("|") : `[${place.kind}]`;
      };
      const before = run();
      // What the renderer would mark: a title the author did not write (the default name of the kind).
      for (const title of document.querySelectorAll(".admonition-title")) {
        const kind = [...title.parentElement.classList].find((c) => c !== "admonition" && c !== "simple") ?? "";
        if (title.textContent.trim().toLowerCase() === kind) title.setAttribute("data-okf-generated-title", "");
      }
      return { before, after: run() };
    }, [html, ID]);
    console.log(`${name}: today ${JSON.stringify(shown.before)} -> generated titles skipped ${JSON.stringify(shown.after)}`);
  }
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
