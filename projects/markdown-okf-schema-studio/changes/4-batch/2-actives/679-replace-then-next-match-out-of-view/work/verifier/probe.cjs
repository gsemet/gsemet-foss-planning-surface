// Verifier probe (CR 679). Argument: the worktree whose build is probed.
// Two rows of the specification's table that no new test drives in a browser:
// a next match in a sideways-scrolled table, and a Replace all that changes nothing.
const path = require("node:path");
const root = process.argv[2];
const { launchHost, openHostPage, startStudio, appState } = require(path.join(root, "out/test/host-web/hostPage.js"));

const filler = (from) => Array.from({ length: 40 }, (_, i) => `Filler paragraph ${from + i}.`).join("\n\n");
const cells = (make) => `| ${Array.from({ length: 24 }, (_, i) => make(i)).join(" | ")} |`;
const WIDE = [
  "# Replace", "zebra one.", filler(100),
  [cells((i) => `unbreakableheading${i}`), cells(() => "---"), cells((i) => (i === 23 ? "zebra far" : `unbreakablevalue${i}`))].join("\n"),
  filler(200),
].join("\n\n") + "\n";
const THREE = ["# Replace", "zebra one.", filler(100), "zebra two.", filler(200), "zebra three.", filler(300)].join("\n\n") + "\n";

const read = (frame) => frame.evaluate(() => {
  const range = Array.from(CSS.highlights.get("studio-find-current") ?? [])[0];
  const box = range?.getBoundingClientRect();
  return {
    count: document.querySelector("[data-find-count]")?.textContent ?? "",
    note: document.querySelector("[data-find-note]")?.textContent ?? "",
    match: range?.startContainer.textContent ?? "",
    inWindow: !!box && box.height > 0 && box.top >= 0 && box.bottom <= innerHeight && box.left >= 0 && box.right <= innerWidth,
    boxScrollLeft: (() => { for (let e = range?.startContainer.parentElement; e && e !== document.body; e = e.parentElement) if (e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 0 && e.scrollLeft !== undefined && getComputedStyle(e).overflowX !== "visible") return Math.round(e.scrollLeft); return null; })(),
    left: box && Math.round(box.left), top: box && Math.round(box.top), width: innerWidth, scrollY: Math.round(scrollY),
  };
});

async function open(browser, text, act) {
  const { context, page } = await openHostPage(browser);
  try {
    const frame = await startStudio(page, { text, files: { "doc.md": text }, mode: "readwrite" });
    await frame.click("h1");
    for (const delta of [200, -200]) { await page.mouse.wheel(0, delta); await page.waitForTimeout(400); }
    await page.keyboard.press("ControlOrMeta+f");
    await page.keyboard.insertText("zebra");
    await frame.click("[data-find-toggle-replace]");
    await page.waitForTimeout(800);
    await act({ page, frame, changes: async () => (await appState(page)).changes.length });
  } finally {
    await context.close();
  }
}

(async () => {
  const browser = await launchHost({ skip: (why) => console.log("skip", why) });
  try {
    await open(browser, WIDE, async ({ page, frame }) => {
      console.log("sideways before   ", JSON.stringify(await read(frame)));
      await frame.fill("[data-find-replace-input]", "horse");
      await frame.press("[data-find-replace-input]", "Enter");
      await page.waitForTimeout(2000);
      console.log("sideways after    ", JSON.stringify(await read(frame)));
    });
    await open(browser, THREE, async ({ page, frame, changes }) => {
      await frame.press("[data-find-input]", "Enter");
      await page.waitForTimeout(800);
      console.log("no-op all before  ", JSON.stringify(await read(frame)));
      await frame.fill("[data-find-replace-input]", "zebra");
      await frame.press("[data-find-replace-input]", "ControlOrMeta+Alt+Enter");
      await page.waitForTimeout(2000);
      console.log("no-op all after   ", JSON.stringify(await read(frame)), "changes", await changes());
    });
  } finally {
    await browser.close();
  }
  process.exit(0);
})();
