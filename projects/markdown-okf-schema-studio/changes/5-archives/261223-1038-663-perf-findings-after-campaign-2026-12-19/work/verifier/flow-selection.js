// The real flow in headless Chromium: select text on the built page, press Comment, write, press Save,
// and record what the page posts (previewCommentCreate). Run once with the head's page bundle and once
// with a bundle whose three changed sources come from the base commit (`git show`, nothing is edited).
// usage (from the worktree): node --import ./scripts/register-myst-patches.mjs flow-selection.js <base sha>
const fs = require("node:fs");
const path = require("node:path");
const assert = require("node:assert");
const { execFileSync } = require("node:child_process");
const { createRequire } = require("node:module");

const W = process.cwd();
const req = createRequire(path.join(W, "package.json"));
const esbuild = req("esbuild");
const out = (file) => require(path.join(W, "out", file));
const { buildPage, openPage, launch } = out("test/page/chromiumPage.js");
const { highlightLanguageNames } = out("src/core/render/highlight.js");
const base = process.argv[2];
const changed = ["src/core/mapping/rawCopyTree.ts", "src/page/modules/commentPlanMemory.ts", "src/page/modules/commentCompose.ts"];

async function baseBundle() {
  const { pageBundleOptions } = require(path.join(W, "scripts", "page-bundle.mjs"));
  const options = pageBundleOptions({ highlightLanguages: highlightLanguageNames(), minify: false });
  const replaced = [];
  const result = await esbuild.build({
    ...options, define: { ...options.define, STUDIO_ZONE_MARGIN_VIEWPORTS: "1000000" },
    absWorkingDir: W, write: false, logLevel: "silent",
    plugins: [...(options.plugins ?? []), {
      name: "base-sources",
      setup(build) {
        build.onLoad({ filter: /(rawCopyTree|commentPlanMemory|commentCompose)\.ts$/ }, (args) => {
          const file = path.relative(W, args.path).replaceAll("\\", "/");
          if (!changed.includes(file)) return undefined;
          replaced.push(file);
          return { contents: execFileSync("git", ["show", `${base}:${file}`], { cwd: W, encoding: "utf8" }), loader: "ts" };
        });
      },
    }],
  });
  console.log(`base bundle: sources taken from ${base}: ${replaced.sort().join(", ")}`);
  return result.outputFiles[0].text;
}

const SOURCE = [
  "# Title first words", "",
  "alpha *beta* gamma **delta [link](https://example.org)** epsilon end", "",
  "second paragraph", "over two lines", "",
  "- item one", "- item *two* here", "  - nested item", "",
  "| head a | head b |", "| --- | --- |", "| cell `one` | cell two |", "",
  ":::{note}", "body of the note", ":::", "",
  "before `code` between $x^2$ after", "",
  "```python", "value = 1", "other = 2", "```", "",
  ...(process.argv.includes("--comment-line") ? ["% a comment line", ""] : []),
  "last words of the page", "",
].join("\n");

// [name, from text, offset in it, to text, offset in it]; `null` click cases are real mouse clicks.
const RANGES = [
  ["inside a paragraph, inline formatting", "beta", 1, "epsilon", 3],
  ["across two blocks", "epsilon", 0, "over two", 4],
  ["in a list", "item one", 0, "nested item", 6],
  ["table cells", "cell ", 0, "cell two", 8],
  ["in an admonition", "body of", 0, "body of", 7],
  ["inline code and math beside", "before", 0, "after", 6],
  ["both ends of the document", "Title first", 0, "last words", 22],
  ["inside one code block", "value", 0, "other", 5],
];
const CLICKS = [
  ["double click", "gamma", 2], ["triple click on a paragraph", "second paragraph", 3],
  ["triple click on a list item", "item one", 3], ["triple click on the last block", "last words", 3],
  ["triple click on the first block", "Title first", 3],
];

/** The text node holding `word` and the index of it there. Runs in the page. */
const locate = `(word) => {
  const walker = document.createTreeWalker(document.querySelector("#sphinx-myst-preview-content"), NodeFilter.SHOW_TEXT);
  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const index = node.data.indexOf(word);
    if (index >= 0) return { node, index };
  }
  throw new Error("no text " + word);
}`;

async function run(browser, bundle) {
  const results = [];
  for (const [name, ...rest] of [...RANGES, ...CLICKS]) {
    const pagePath = await buildPage(SOURCE);
    if (bundle) fs.writeFileSync(path.join(path.dirname(pagePath), "out", "bundle", "preview.js"), bundle);
    const page = await openPage(browser, pagePath);
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    await page.waitForTimeout(300);
    if (rest.length === 4) {
      await page.evaluate(([locateSource, from, fromOffset, to, toOffset]) => {
        const find = eval(locateSource);
        const a = find(from);
        const b = find(to);
        getSelection().setBaseAndExtent(a.node, a.index + fromOffset, b.node, Math.min(b.node.length, b.index + toOffset));
      }, [locate, ...rest]);
    } else {
      const [word, clickCount] = rest;
      const at = await page.evaluate(([locateSource, text]) => {
        const { node, index } = eval(locateSource)(text);
        node.parentElement.scrollIntoView({ block: "center" });
        const range = document.createRange();
        range.setStart(node, index);
        range.setEnd(node, index + 3);
        const box = range.getBoundingClientRect();
        return { x: box.left + box.width / 2, y: box.top + box.height / 2 };
      }, [locate, word]);
      await page.waitForTimeout(400);
      await page.mouse.click(at.x, at.y, { clickCount });
    }
    let selection = "no Comment button";
    const button = await page.waitForSelector("[data-okf-comment-create]", { timeout: 4000 }).catch(() => null);
    if (button) {
      await button.click();
      const input = await page.waitForSelector("[data-okf-comment-compose-input]", { timeout: 4000 }).catch(() => null);
      if (!input) selection = `no box: ${errors.join("; ")}`;
      else {
        await input.fill("a comment");
        await page.click("[data-okf-comment-compose-save]");
        await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewCommentCreate"), undefined, { timeout: 8000 });
        selection = await page.evaluate(() => window.__posted.find((m) => m.type === "previewCommentCreate").selection);
      }
    }
    results.push([name, selection]);
    await page.close();
  }
  return results;
}

(async () => {
  const browser = await launch({ skip: (why) => { throw new Error(why); }, after: () => {} });
  const old = await run(browser, await baseBundle());
  const head = await run(browser);
  await browser.close();
  let same = 0;
  const differ = [];
  head.forEach(([name, selection], index) => {
    const before = old[index][1];
    try {
      assert.deepStrictEqual(selection, before);
      same += 1;
      console.log(`same    ${name}: ${JSON.stringify(selection)}`);
    } catch {
      differ.push(name);
      console.log(`DIFFER  ${name}:\n    base ${JSON.stringify(before)}\n    head ${JSON.stringify(selection)}`);
    }
  });
  console.log(`${same} of ${head.length} cases post the same selection; differ: ${differ.join(", ") || "none"}`);
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
