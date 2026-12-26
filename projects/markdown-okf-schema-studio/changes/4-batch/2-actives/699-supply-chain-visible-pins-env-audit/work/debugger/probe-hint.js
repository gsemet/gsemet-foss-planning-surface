// probe-hint.js <worktree> <mode>: the gesture of the test "an image alone in a list item or first on
// its line" with the toolbar's load hint placed around the press. Prints the page state after. Prints no
// path. Modes:
//   geometry  what lies at the Comment button's centre with the hint rows open and closed
//   covered   a real mouse press at the button's centre while the hint rows cover it
//   race      page.click as the test does, the hint starting between Playwright's checks and its press
//   control   page.click as the test does, on a page whose load hint is over
const path = require("node:path");
const fs = require("node:fs");
const [wt, mode] = [process.argv[2], process.argv[3]];
const PNG = "iVBORw0KGgoAAAANSUhEUgAAACgAAAAYCAIAAAAH5iiXAAAAJElEQVR42u3NAQkAAAwDoEVf9MU4HC1geiRisVgsFovFYvGfeGn/oEzmVAbtAAAAAElFTkSuQmCC";

/** Holds the page's load hint back until the probe releases it, so that its moment is chosen. */
const hold = () => {
  const real = window.requestAnimationFrame.bind(window);
  window.__held = [];
  window.requestAnimationFrame = (callback) => {
    if (String(callback).includes("startHint") || /^\(\)\s*=>\s*afterFrame\(/u.test(String(callback)) || callback.name === "startHint") {
      window.__held.push(callback);
      return 0;
    }
    return real(callback);
  };
  const log = [];
  window.__log = log;
  const name = (n) => !n || !n.nodeName ? String(n) : `${n.nodeName}${[...(n.attributes ?? [])].map((a) => a.name)
    .filter((a) => a.startsWith("data-okf") || a.startsWith("data-sphinx-preview")).map((a) => `[${a}]`).join("")}`;
  for (const type of ["pointerdown", "mousedown", "mouseup", "click"]) {
    window.addEventListener(type, (e) => log.push(`${type} target=${name(e.target)} prevented=${e.defaultPrevented}`), false);
  }
  document.addEventListener("selectionchange", () => log.push(`selectionchange ${JSON.stringify(String(window.getSelection())).slice(0, 30)}`));
};

(async () => {
  const { chromium } = require(path.join(wt, "node_modules/playwright-core"));
  const { buildPage, openPage } = require(path.join(wt, "out/test/page/chromiumPage.js"));
  const pagePath = await buildPage("Intro.\n\n- First item\n- ![alt text](a.png)\n- Third\n");
  fs.writeFileSync(path.join(path.dirname(pagePath), "a.png"), Buffer.from(PNG, "base64"));
  const browser = await chromium.launch();
  const page = await openPage(browser, pagePath, async (tab) => { await tab.addInitScript(hold); });
  await page.evaluate(() => {
    const root = "#sphinx-myst-preview-content";
    const first = document.querySelector(`${root} li`);
    const image = document.querySelector(`${root} li img`);
    const range = document.createRange();
    range.setStart(first.firstChild, 0);
    range.setEnd(image.parentNode, [...image.parentNode.childNodes].indexOf(image) + 1);
    window.getSelection().removeAllRanges();
    window.getSelection().addRange(range);
  });
  // Main-world calls only up to the click: as in the test, page.click is the first locator action of the
  // page, so Playwright's own listeners are added after those of the load hint.
  await page.waitForFunction(() => !!document.querySelector("[data-okf-comment-create]"));
  const button = { click: (options) => page.click("[data-okf-comment-create]", options) };
  const box = await page.evaluate(() => document.querySelector("[data-okf-comment-create]").getBoundingClientRect().toJSON());
  const x = box.x + box.width / 2;
  const y = box.y + box.height / 2;
  const under = () => page.evaluate(([x, y]) => {
    const element = document.elementFromPoint(x, y);
    return `${element.nodeName} ${[...element.attributes].map((a) => a.name).join(",")} in toolbar=${!!element.closest("[data-sphinx-preview-toolbar], [data-sphinx-preview-toolbar-more]")}`;
  }, [x, y]);
  // Releases the held frame callbacks: the page's own startHint runs.
  const release = () => page.evaluate(async () => {
    for (let pass = 0; pass < 3; pass++) {
      const held = window.__held.splice(0);
      for (const callback of held) callback(performance.now());
      await new Promise((done) => setTimeout(done, 0));
    }
    return { held: window.__held.length, hint: document.documentElement.getAttribute("data-sphinx-preview-toolbar-hint") };
  });
  console.log(`button centre ${Math.round(x)},${Math.round(y)}; under it, hint not started: ${await under()}`);

  if (mode === "geometry") {
    console.log("release:", JSON.stringify(await release()));
    for (const wait of [0, 60, 120, 250]) {
      await page.waitForTimeout(wait);
      console.log(`+${wait} ms under it: ${await under()}`);
    }
  } else {
    if (mode === "covered") {
      console.log("release:", JSON.stringify(await release()));
      await page.waitForTimeout(300);
      console.log(`under it at the press: ${await under()}`);
      await page.mouse.click(x, y);
    } else if (mode === "race") {
      // The rows are still short when Playwright checks its target, and have their full height when the
      // press is dispatched (the first pointer move of page.click comes between the two).
      await page.evaluate(() => {
        document.documentElement.style.setProperty("--sphinx-preview-motion", "5s");
        window.addEventListener("pointermove", (event) => {
          const rows = document.querySelector("[data-sphinx-preview-toolbar-more]");
          const state = () => `rows height ${Math.round(rows.getBoundingClientRect().height)}, under the pointer ${
            document.elementFromPoint(event.clientX, event.clientY)?.nodeName} hidden=${rows.hidden} at ${Math.round(event.clientX)},${Math.round(event.clientY)}`;
          window.__log.push(`pointermove before: ${state()}`);
          rows.removeAttribute("data-sphinx-preview-toolbar-animating");
          window.__log.push(`pointermove after: ${state()}`);
        }, { once: true, capture: true });
      });
      await release();
      console.log(`under it just before page.click: ${await under()}`);
      await button.click({ timeout: 10_000 }).then(() => console.log("page.click succeeded"),
        (error) => console.log(`page.click failed: ${String(error).split("\n")[0]}`));
    } else {
      console.log("release:", JSON.stringify(await release()));
      await page.waitForFunction(() => !document.querySelector("[data-sphinx-preview-toolbar-hint], [data-sphinx-preview-toolbar-animating]"));
      await button.click({ timeout: 10_000 }).then(() => console.log("page.click succeeded"));
    }
    await page.waitForTimeout(500);
    console.log("state:", JSON.stringify(await page.evaluate(() => ({
      selection: window.getSelection().toString(),
      createButton: !!document.querySelector("[data-okf-comment-create]"),
      composeBox: !!document.querySelector("[data-okf-comment-compose-input]"),
      posted: window.__posted.map((m) => m.type),
    }))));
    console.log((await page.evaluate(() => window.__log)).join("\n"));
  }
  await browser.close();
  fs.rmSync(path.dirname(pagePath), { recursive: true, force: true, maxRetries: 5 });
})();
