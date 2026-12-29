"use strict";
// CR-725 verifier: Enter alone (synchronous part, and until two frames), from the Coder's C2 script: find bar timings in headless Chromium on the 2 MB mix of test/probe/perfComplexDocument.ts.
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

  const times = { firstSync: [], laterSync: [], firstDrawn: [], laterDrawn: [] };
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
    const sample = await page.evaluate(async () => {
      const input = document.querySelector("[data-find-input]");
      const frames = () => new Promise((resolve) => requestAnimationFrame(() => requestAnimationFrame(resolve)));
      for (const value of ["l", "lo", "lor", "lore", "lorem"]) {
        await frames();
        input.value = value;
        input.dispatchEvent(new Event("input"));
      }
      const cost = {};
      const wrap = (owner, name, label = name) => {
        const original = owner[name];
        owner[name] = function (...args) {
          const start = performance.now();
          try {
            return original.apply(this, args);
          } finally {
            const entry = (cost[label] ??= { calls: 0, ms: 0 });
            entry.calls += 1;
            entry.ms += performance.now() - start;
          }
        };
        return () => { owner[name] = original; };
      };
      const enters = [];
      for (let index = 0; index < 6; index += 1) {
        await frames();
        for (const key of Object.keys(cost)) delete cost[key];
        const undo = [
          wrap(Document.prototype, "createRange"), wrap(Object.getPrototypeOf(CSS.highlights), "set", "highlights.set"),
          wrap(Range.prototype, "getBoundingClientRect", "range.rect"), wrap(Range.prototype, "getClientRects", "range.rects"),
          wrap(Element.prototype, "getBoundingClientRect", "element.rect"), wrap(Element.prototype, "querySelectorAll"),
          wrap(window, "getComputedStyle"), wrap(window, "scrollTo"), wrap(window, "scrollBy"),
          wrap(MutationObserver.prototype, "takeRecords"),
        ];
        const start = performance.now();
        input.dispatchEvent(new KeyboardEvent("keydown", { key: "Enter", bubbles: true, cancelable: true }));
        const sync = performance.now() - start;
        for (const restore of undo) restore();
        await frames();
        enters.push({ sync, drawn: performance.now() - start, cost: JSON.parse(JSON.stringify(cost)) });
      }
      return { enters, count: document.querySelector("[data-find-count]").textContent };
    });
    if (run < 3) console.log("enter cost", run, JSON.stringify(sample.enters.slice(0, 3)));
    for (const [index, enter] of sample.enters.entries()) {
      (times[index === 0 ? "firstSync" : "laterSync"]).push(enter.sync);
      (times[index === 0 ? "firstDrawn" : "laterDrawn"]).push(enter.drawn);
    }
    counts.push(sample.count);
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
