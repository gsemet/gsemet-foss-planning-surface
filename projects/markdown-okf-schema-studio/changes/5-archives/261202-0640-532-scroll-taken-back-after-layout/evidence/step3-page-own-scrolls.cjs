// CR-532 step 3 (ruling 2): a scroll made by the page itself (the find bar's scrollIntoView on Enter) in the one frame
// between a height change and its settling pass, at the head of the change. Is it taken back like a layout scroll?
// Run from the CR worktree after `npm run compile`: node --import ./scripts/register-myst-patches.mjs <this file>
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const { buildPage, openPage } = require(process.cwd() + "/out/test/page/chromiumPage.js");
const MARKDOWN = `# Title\n\n${Array.from({ length: 150 }, (_, index) => `Paragraph ${index + 1} of the document.`).join("\n\n")}\n`;
const START = 200;
const QUERY = "Paragraph 14";

function installProbe() {
  const log = [];
  const pending = new Set();
  const original = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = (callback) => {
    const settling = /stabilizeLayout/u.test(new Error().stack ?? "");
    const id = original((time) => { if (settling) { pending.delete(id); log.push(["pass", Math.round(performance.now()), Math.round(window.scrollY), pending.size]); } callback(time); });
    if (settling) pending.add(id);
    return id;
  };
  window.addEventListener("keydown", (e) => log.push([`key ${e.key}`, Math.round(performance.now()), Math.round(window.scrollY), pending.size]), { capture: true, passive: true });
  window.addEventListener("scroll", () => log.push(["scroll", Math.round(performance.now()), Math.round(window.scrollY), pending.size]), { capture: true, passive: true });
  window.__log = log;
  window.__hide = (holdMs) => new Promise((resolve) => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const paragraphs = Array.from(content.querySelectorAll("p"));
    const hidden = paragraphs.filter((p) => p.getBoundingClientRect().bottom < 0).pop();
    const before = document.documentElement.scrollHeight;
    const observer = new ResizeObserver(() => {
      observer.disconnect();
      log.push(["layout", Math.round(performance.now()), Math.round(window.scrollY), pending.size]);
      void window.__held();
      setTimeout(() => { const end = performance.now() + holdMs; while (performance.now() < end) { /* held */ } log.push(["hold-end", Math.round(performance.now()), Math.round(window.scrollY), pending.size]); resolve(before - document.documentElement.scrollHeight); }, 0);
    });
    observer.observe(content);
    original(() => { hidden.hidden = true; });
  });
  window.__atRest = (frames) => new Promise((resolve) => { let last = window.scrollY; let still = 0; const f = () => { still = window.scrollY === last ? still + 1 : 0; last = window.scrollY; if (still >= frames) resolve(last); else original(f); }; original(f); });
}

const fmt = (log) => log.map(([kind, at, y, pending]) => `${kind}@${y}${pending ? `+${pending}p` : ""}(${at - log[0][1]}ms)`).join(" ");

(async () => {
  for (const withHeightChange of [false, true]) {
    const browser = await chromium.launch();
    try {
      const page = await openPage(browser, await buildPage(MARKDOWN), (tab) => tab.addInitScript(installProbe));
      await page.keyboard.press("Control+f");
      await page.keyboard.type(QUERY);
      await page.evaluate(() => window.__atRest(15));
      const count = await page.evaluate(() => document.querySelector("[role=status], .find-count, [data-find-count]")?.textContent ?? "");
      await page.evaluate((y) => window.scrollTo({ top: y, behavior: "instant" }), START);
      await page.evaluate(() => window.__atRest(15));
      await page.evaluate(() => new Promise((r) => setTimeout(r, 400)));
      await page.evaluate(() => { window.__log.length = 0; });
      let key;
      let lost = 0;
      if (withHeightChange) {
        await page.exposeFunction("__held", () => { key = page.keyboard.press("Enter"); });
        lost = await page.evaluate(() => window.__hide(400));
        await key;
      } else {
        await page.keyboard.press("Enter");
      }
      const rest = await page.evaluate(() => window.__atRest(20));
      await page.evaluate(() => new Promise((r) => setTimeout(r, 400)));
      const rest2 = await page.evaluate(() => window.__atRest(20));
      // The current match of the find bar: the paragraph whose text is highlighted, found by the count label and the CSS highlight ranges.
      const view = await page.evaluate(() => {
        const label = Array.from(document.querySelectorAll("*")).find((e) => /^\d+ of \d+\+?$/u.test((e.textContent || "").trim()) && e.children.length === 0);
        const paragraphs = Array.from(document.querySelectorAll("#sphinx-myst-preview-content p"));
        const inView = paragraphs.filter((p) => { const r = p.getBoundingClientRect(); return r.bottom > 0 && r.top < window.innerHeight; }).map((p) => p.textContent.replace(/ of the document\./u, ""));
        return { label: label?.textContent, inView, log: window.__log };
      });
      console.log(`## find bar Enter ${withHeightChange ? "in the frame of a height change (a paragraph above the reader hidden, main thread held 400 ms)" : "with no height change (control)"}`);
      console.log(`start scrollY ${START}, lost height ${lost} px, find count label: ${view.label}`);
      console.log(`rests at ${rest2}; paragraphs in the viewport: ${view.inView.join(", ")}`);
      console.log(`log: ${fmt(view.log)}`);
      console.log("");
    } finally { await browser.close(); }
  }
})().catch((error) => { console.error(error); process.exit(1); });
