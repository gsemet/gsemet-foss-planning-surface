"use strict";
// CR-725 C2 probe, round 2: counts the text changes of the content around Enter; and find bar timings in headless Chromium on the 2 MB mix of test/probe/perfComplexDocument.ts.
// Run: node c2-find-bar.cjs <worktree> [runs]   (after `npm run compile`; the page bundle is built from src/).
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");

const worktree = path.resolve(process.argv[2]);
const RUNS = Number(process.argv[3] ?? 7);
const out = (name) => require(path.join(worktree, "out", "test", name));
const { buildPage, launch, drawn } = out("page/chromiumPage.js");
const { perfComplexDocument, PERF_COMPLEX_FILE } = out("probe/perfComplexDocument.js");

const median = (values) => {
  const sorted = [...values].sort((a, b) => a - b);
  const half = Math.floor(sorted.length / 2);
  return sorted.length % 2 ? sorted[half] : (sorted[half - 1] + sorted[half]) / 2;
};

(async () => {
  const { files } = perfComplexDocument("2m", "mix");
  const seed = await buildPage("seed");
  const root = path.dirname(seed);
  for (const [name, text] of Object.entries(files)) {
    if (name === PERF_COMPLEX_FILE) continue;
    fs.mkdirSync(path.dirname(path.join(root, name)), { recursive: true });
    fs.writeFileSync(path.join(root, name), text);
  }
  const pagePath = await buildPage(files[PERF_COMPLEX_FILE], undefined, seed);

  const browser = await launch({ skip: (message) => { throw new Error(message); } });
  const page = await browser.newPage({ viewport: { width: 1200, height: 800 } });
  await page.addInitScript(() => {
    window.acquireVsCodeApi = () => ({ getState: () => ({}), setState: () => undefined, postMessage: () => undefined });
  });
  await page.goto(pathToFileURL(pagePath).href, { timeout: 180_000 });
  await page.waitForLoadState("load", { timeout: 180_000 });
  await page.waitForTimeout(5000);
  await drawn(page);
  const size = await page.evaluate(() => {
    const root = document.getElementById("sphinx-myst-preview-content");
    return { elements: root.getElementsByTagName("*").length, characters: root.textContent.length, children: root.children.length };
  });
  console.log("page", JSON.stringify(size));

  const times = { first: [], next: [], enter: [], edit: [] };
  const counts = [];
  await page.keyboard.press("Control+f");
  await page.waitForSelector("[data-find-input]");
  for (let run = 0; run < RUNS; run += 1) {
    // Closes the bar with an empty query, so the next opening starts from nothing.
    await page.evaluate(() => {
      const input = document.querySelector("[data-find-input]");
      input.value = "";
      input.dispatchEvent(new Event("input"));
      document.querySelector("[data-find-close]").click();
      window.scrollTo(0, 0);
    });
    await drawn(page);
    await page.keyboard.press("Control+f");
    await drawn(page);
    const sample = await page.evaluate(async (run) => {
      const input = document.querySelector("[data-find-input]");
      const frames = () => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      const timed = async (act) => {
        await frames();
        const start = performance.now();
        act();
        return performance.now() - start;
      };
      const type = (value) => timed(() => {
        input.value = value;
        input.dispatchEvent(new Event("input"));
        window.__observer.takeRecords();
        window.__moved = [];
      });
      window.__moved = [];
      window.__observer?.disconnect();
      window.__observer = new MutationObserver((records) => window.__moved.push(...records));
      window.__observer.observe(document.getElementById("sphinx-myst-preview-content"), { subtree: true, childList: true, characterData: true });
      const first = await type("l");
      const next = [];
      for (const value of ["lo", "lor", "lore", "lorem"]) next.push(await type(value));
      const count = document.querySelector("[data-find-count]").textContent;
      // What the bar counts as moved text since its last search: node and text changes of the content.
      await frames();
      window.__moved.push(...window.__observer.takeRecords());
      const movedBeforeEnter = window.__moved.length;
      const enter = await timed(() => input.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true, cancelable: true })));
      await frames();
      window.__moved.push(...window.__observer.takeRecords());
      const movedAfterEnter = window.__moved.length - movedBeforeEnter;
      // A one-paragraph edit, in a paragraph in the middle of the document, then a search.
      const paragraphs = document.querySelectorAll("#sphinx-myst-preview-content > p");
      const paragraph = paragraphs[Math.floor(paragraphs.length / 2)];
      paragraph.append(` lorem edited ${run}`);
      const edit = await type("lore");
      return { first, next, enter, edit, count, movedBeforeEnter, movedAfterEnter };
    }, run);
    times.first.push(sample.first);
    times.next.push(...sample.next);
    times.enter.push(sample.enter);
    times.edit.push(sample.edit);
    counts.push(sample.count);
    console.log("text changes between the last search and Enter", sample.movedBeforeEnter, "during and after Enter", sample.movedAfterEnter);
  }
  const result = Object.fromEntries(Object.entries(times).map(([key, values]) => [key, {
    median: Number(median(values).toFixed(1)), min: Number(Math.min(...values).toFixed(1)),
    max: Number(Math.max(...values).toFixed(1)), samples: values.length,
  }]));
  console.log("count", counts[0]);
  console.log("runs", RUNS, JSON.stringify(result));
  await browser.close();
  fs.rmSync(root, { recursive: true, force: true, maxRetries: 5 });
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
