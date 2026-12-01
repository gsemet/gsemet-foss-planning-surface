// CR-532 step 2: rules (a) and (b) measured in real Chromium on the real preview page.
// (a) keep the browser's position (the reader's scroll sets the anchor), (b) re-apply the stored anchor plus the reader's
// own movement (a scroll made by the page), "base" = the pass takes the scroll back (no fix). The rule is switched by
// window.__rule, read by temporary lines of src/page/features/scrollCore.ts that are NOT in the change.
// Run from the CR worktree after `npm run compile`: node --import ./scripts/register-myst-patches.mjs <this file>
const { chromium } = require(process.cwd() + "/node_modules/playwright-core");
const { buildPage, openPage } = require(process.cwd() + "/out/test/page/chromiumPage.js");
const MARKDOWN = `# Title\n\n${Array.from({ length: 150 }, (_, index) => `Paragraph ${index + 1} of the document.`).join("\n\n")}\n`;
const START = 200;
const KEY = "PageDown";

// In the page, before it loads: the rule, a log of scroll events and of the settling passes, per-frame samples.
function installProbe(rule) {
  window.__rule = rule;
  const log = [];
  const pending = new Set();
  const original = window.requestAnimationFrame.bind(window);
  window.requestAnimationFrame = (callback) => {
    const settling = /stabilizeLayout/u.test(new Error().stack ?? "");
    const id = original((time) => { if (settling) { pending.delete(id); log.push(["pass", Math.round(performance.now()), Math.round(window.scrollY), pending.size]); } callback(time); });
    if (settling) pending.add(id);
    return id;
  };
  window.addEventListener("keydown", () => { window.__t0 = performance.now(); log.push(["key", Math.round(performance.now()), Math.round(window.scrollY), pending.size]); }, { capture: true, passive: true });
  window.addEventListener("scroll", () => log.push(["scroll", Math.round(performance.now()), Math.round(window.scrollY), pending.size]), { capture: true, passive: true });
  window.__log = log;
  window.__samples = [];
  const tick = () => { if (window.__t0 !== undefined) window.__samples.push([Math.round(performance.now() - window.__t0), Math.round(window.scrollY)]); original(tick); };
  original(tick);
  window.__target = () => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const paragraphs = Array.from(content.querySelectorAll("p"));
    return { hidden: paragraphs.filter((p) => p.getBoundingClientRect().bottom < 0).pop(), reference: paragraphs.find((p) => p.getBoundingClientRect().top > 150) };
  };
  // Hides the paragraph above the viewport inside a frame callback (layout and the page's observer come after it in that frame).
  window.__hide = (holdMs) => new Promise((resolve) => {
    const { hidden, reference } = window.__target();
    window.__reference = reference;
    window.__referenceDocTop = reference.getBoundingClientRect().top + window.scrollY;
    const before = document.documentElement.scrollHeight;
    const content = document.querySelector("#sphinx-myst-preview-content");
    const observer = new ResizeObserver(() => {
      observer.disconnect();
      log.push(["layout", Math.round(performance.now()), Math.round(window.scrollY), pending.size]);
      if (holdMs > 0) void window.__held();
      setTimeout(() => { if (holdMs > 0) { const end = performance.now() + holdMs; while (performance.now() < end) { /* held */ } } resolve(before - document.documentElement.scrollHeight); }, 0);
    });
    observer.observe(content);
    original(() => { hidden.hidden = true; });
  });
  window.__atRest = (frames) => new Promise((resolve) => { let last = window.scrollY; let still = 0; const f = () => { still = window.scrollY === last ? still + 1 : 0; last = window.scrollY; if (still >= frames) resolve(last); else original(f); }; original(f); });
}

async function run(launchArgs, rule, scenario, withChange) {
  const browser = await chromium.launch({ args: launchArgs });
  try {
    const page = await openPage(browser, await buildPage(MARKDOWN), (tab) => tab.addInitScript(installProbe, rule));
    await page.mouse.move(400, 300);
    await page.evaluate((y) => window.scrollTo({ top: y, behavior: "instant" }), START);
    await page.evaluate(() => window.__atRest(12));
    await page.evaluate(() => new Promise((r) => setTimeout(r, 300)));
    await page.evaluate(() => { window.__log.length = 0; });
    let lost = 0;
    if (scenario === "hold") {
      let key;
      await page.exposeFunction("__held", () => { key = page.keyboard.press(KEY); });
      if (withChange) lost = await page.evaluate(() => window.__hide(400)); else await page.keyboard.press(KEY);
      await key;
    } else {
      // smooth scroll in progress across the pass: the key is pressed, 40 ms later the height changes in a frame callback
      await page.keyboard.press(KEY);
      await page.waitForTimeout(40);
      if (withChange) {
        lost = await page.evaluate(() => {
          const { hidden, reference } = window.__target();
          window.__reference = reference;
          window.__referenceDocTop = reference.getBoundingClientRect().top + window.scrollY;
          const before = document.documentElement.scrollHeight;
          return new Promise((resolve) => requestAnimationFrame(() => { hidden.hidden = true; requestAnimationFrame(() => resolve(before - document.documentElement.scrollHeight)); }));
        });
      }
    }
    await page.evaluate(() => window.__atRest(20));
    await page.evaluate(() => new Promise((r) => setTimeout(r, 600)));
    const rest = await page.evaluate(() => window.__atRest(20));
    const data = await page.evaluate(() => ({
      log: window.__log, samples: window.__samples,
      refTop: window.__reference ? window.__reference.getBoundingClientRect().top : undefined, refDocTop: window.__referenceDocTop,
    }));
    const posted = await page.evaluate(() => window.__posted.filter((m) => m.type === "previewScroll" || m.type === "previewState").map((m) => Math.round(m.scrollTop)));
    return { rest, lost, ...data, posted };
  } finally { await browser.close(); }
}

const fmt = (log) => log.map(([kind, at, y, pending]) => `${kind}@${y}${pending ? `+${pending}p` : ""}(${at - log[0][1]}ms)`).join(" ");
(async () => {
  for (const [launchName, launchArgs] of [["instant (default launch: not animated)", []], ["smooth (--enable-smooth-scrolling: animated)", ["--enable-smooth-scrolling"]]]) {
    for (const scenario of ["hold", "animate"]) {
      console.log(`\n## ${launchName}, scenario ${scenario}`);
      const control = await run(launchArgs, "a", scenario, false);
      const D = control.rest - START;
      const distinct = new Set(control.samples.map((s) => s[1])).size;
      console.log(`control (no height change): rest ${control.rest}, the input scrolls D = ${D} px, distinct per-frame scrollY after the key: ${distinct}`);
      for (const [rule, repeat] of ["base", "a", "b"].flatMap((name) => [1, 2, 3].map((index) => [name, index]))) {
        const r = await run(launchArgs, rule, scenario, true);
        const vtopBefore = r.refDocTop - START;
        const shift = r.refTop - (vtopBefore - D);
        const pendingScroll = r.log.some(([k, , , p]) => k === "scroll" && p > 0);
        console.log(`rule ${rule} (run ${repeat}): lost h = ${r.lost} px; rest ${r.rest} (control ${control.rest}); content shift = ${Math.round(shift * 10) / 10} px; reports (scrollTop) after: ${JSON.stringify(r.posted.slice(-3))}`);
        console.log(`   a scroll event came with the settling pass pending: ${pendingScroll}; scrollY samples after the key: ${[...new Set(r.samples.map((s) => s[1]))].join(" ")}`);
        console.log(`   log: ${fmt(r.log)}`);
      }
    }
  }
})().catch((error) => { console.error(error); process.exit(1); });
