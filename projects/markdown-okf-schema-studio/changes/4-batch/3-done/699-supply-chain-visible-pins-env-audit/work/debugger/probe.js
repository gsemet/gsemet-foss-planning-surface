// probe.js <worktree> <runs> <cpuThrottle>: repeats the gesture of the test "an image alone in a list
// item or first on its line" (first document) and, when the comment box does not open, prints the
// page's event trace. Prints no path.
const path = require("node:path");
const fs = require("node:fs");
const [wt, runs, rate] = [process.argv[2], Number(process.argv[3] || 50), Number(process.argv[4] || 1)];
const PNG = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";

const trace = () => {
  const log = [];
  window.__log = log;
  const name = (n) => !n ? "-" : n === window ? "window" : n === document ? "document"
    : n.nodeType === 3 ? `#text(${n.textContent.slice(0, 12)})`
      : `${n.nodeName}${[...(n.attributes ?? [])].map((a) => a.name).filter((a) => a.startsWith("data-okf")).map((a) => `[${a}]`).join("")}`;
  const add = (...entry) => log.push([Math.round(performance.now()), ...entry]);
  for (const type of ["pointerdown", "mousedown", "mouseup", "click"]) {
    window.addEventListener(type, (e) => add(type, name(e.target), e.clientX, e.clientY), true);
    window.addEventListener(type, (e) => add(`${type} end`, `prevented=${e.defaultPrevented}`), false);
  }
  document.addEventListener("selectionchange", () => add("selectionchange", JSON.stringify(String(window.getSelection())).slice(0, 40)));
  for (const type of ["load", "error", "scroll", "resize", "focus", "blur"]) window.addEventListener(type, (e) => add(type, name(e.target)), true);
  new MutationObserver((records) => {
    for (const r of records) {
      add("children of", name(r.target), "+", [...r.addedNodes].map(name).join(" "), "-", [...r.removedNodes].map(name).join(" "));
    }
  }).observe(document, { subtree: true, childList: true });
};

(async () => {
  const { chromium } = require(path.join(wt, "node_modules/playwright-core"));
  const { buildPage, openPage, closePages } = require(path.join(wt, "out/test/page/chromiumPage.js"));
  const pagePath = await buildPage("Intro.\n\n- First item\n- ![alt text](a.png)\n- Third\n");
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PNG, "base64"));
  const browser = await chromium.launch();
  let failures = 0;
  const layouts = new Set();
  for (let run = 1; run <= runs; run++) {
    const page = await openPage(browser, pagePath, async (tab) => {
      await tab.addInitScript(trace);
      if (rate > 1) await (await tab.context().newCDPSession(tab)).send("Emulation.setCPUThrottlingRate", { rate });
    });
    await page.evaluate(() => {
      const root = "#sphinx-myst-preview-content";
      const first = document.querySelector(`${root} li`);
      const image = document.querySelector(`${root} li img`);
      const range = document.createRange();
      range.setStart(first.firstChild, 0);
      range.setEnd(image.parentNode, [...image.parentNode.childNodes].indexOf(image) + 1);
      window.__log.push([Math.round(performance.now()), "SELECT", `img complete=${image.complete} h=${image.getBoundingClientRect().height}`]);
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
    });
    try {
      await page.click("[data-okf-comment-create]", { timeout: 10_000 });
      await page.waitForSelector("[data-okf-comment-compose-input]", { timeout: 3_000 });
      const at = await page.evaluate(() => window.__log.find((e) => e[1] === "pointerdown").slice(2));
      layouts.add(JSON.stringify(at));
    } catch (error) {
      failures++;
      console.log(`run ${run} failed: ${String(error).split("\n")[0]}`);
      if (failures <= 3) for (const entry of await page.evaluate(() => window.__log)) console.log("  ", JSON.stringify(entry));
    }
    await closePages(browser);
  }
  console.log(`runs=${runs} throttle=${rate} failures=${failures} press points=${[...layouts].join(" ")}`);
  await browser.close();
  fs.rmSync(path.dirname(pagePath), { recursive: true, force: true, maxRetries: 5 });
})();
