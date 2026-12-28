// Verifier probe: Replace all that changes nothing, in the embedded Studio in a headless Chromium.
// Usage: node probe.cjs <root that holds out/test and out/embed/host> <label> <folder for screenshots>
// It only observes and prints; it asserts nothing, so the same run serves the base and the head.
const path = require("node:path");
const { test } = require("node:test");

const [root, label, shots] = process.argv.slice(2);
const { appState, callStudio, launchHost, openHostPage, startStudio } =
  require(path.resolve(root, "out/test/host-web/hostPage.js"));

const filler = (from) => Array.from({ length: 40 }, (_, i) => `Filler paragraph ${from + i}.`).join("\n\n");
const join = (parts) => parts.join("\n\n") + "\n";
const SHORT = join(["# Replace", "zebra one.", "zebra two.", "zebra three."]);
const LONG = join(["# Replace", "zebra one.", filler(100), "zebra two.", filler(200), "zebra three.", filler(300)]);
const FOLD = join(["# Replace", "## Folded", "zebra one.", "## End", filler(100), "zebra two.", "zebra three.", filler(200)]);

const read = (frame) => frame.evaluate(() => {
  const range = Array.from(CSS.highlights.get("studio-find-current") ?? [])[0];
  const box = range?.getBoundingClientRect();
  return {
    count: document.querySelector("[data-find-count]")?.textContent ?? "",
    note: document.querySelector("[data-find-note]")?.textContent ?? "",
    painted: range?.startContainer.textContent ?? "",
    paintedInWindow: box !== undefined && box.height > 0 && box.top >= 0 && box.bottom <= window.innerHeight,
    scrollTop: Math.round(document.scrollingElement.scrollTop),
    foldedSections: document.querySelectorAll("[data-okf-folded]").length,
    hiddenBlocks: document.querySelectorAll("[hidden='until-found']").length,
  };
});

async function scenario(t, name, text, act) {
  const browser = await launchHost(t);
  if (!browser) return;
  try {
    const { context, page } = await openHostPage(browser);
    const frame = await startStudio(page, { text, files: { "doc.md": text }, mode: "readwrite" });
    await frame.click("h1");
    for (const delta of [200, -200]) {
      await page.mouse.wheel(0, delta);
      await page.waitForTimeout(400);
    }
    await page.keyboard.press("ControlOrMeta+f");
    await page.keyboard.insertText("zebra");
    await frame.click("[data-find-toggle-replace]");
    await page.waitForTimeout(500);
    const show = async (step) => {
      await page.waitForTimeout(1200);
      console.log(`${label} | ${name} | ${step} | ${JSON.stringify(await read(frame))} changes=${(await appState(page)).changes.length}`);
    };
    const shot = async (file) => page.locator("#studio").screenshot({ path: path.join(shots, `${label}-${file}.png`) });
    await act({ page, frame, show, shot });
    await context.close();
  } finally {
    await browser.close();
  }
}

/** Second match by Enter, then the replacement typed (typing in the replace field searches nothing). */
async function second(frame, replacement) {
  await frame.press("[data-find-input]", "Enter");
  await frame.waitForTimeout(500);
  await frame.fill("[data-find-replace-input]", replacement);
}

test("same text, all matches in view", (t) => scenario(t, "short same text", SHORT, async ({ frame, show, shot }) => {
  await second(frame, "zebra");
  await show("before Replace all");
  await shot("short-1-before-replace-all");
  await frame.click("[data-find-replace-all]");
  await show("after Replace all");
  await shot("short-2-after-replace-all");
  await frame.press("[data-find-input]", "Enter");
  await show("then Enter");
}));

for (const [name, replacement, regex] of [["same text", "zebra", false], ["$& with regex", "$&", true]]) {
  test(`${name}, first match out of view`, (t) => scenario(t, `long ${name}`, LONG, async ({ page, frame, show }) => {
    if (regex) await frame.click("[data-find-regex]");
    await second(frame, replacement);
    await show("before Replace all");
    await frame.click("[data-find-replace-all]");
    await show("after Replace all");
    await callStudio(page, "setText", LONG + "\nOne more paragraph.\n");
    await show("after a later content update");
  }));

  test(`${name}, a move before the answer`, (t) => scenario(t, `move ${name}`, LONG, async ({ frame, show }) => {
    if (regex) await frame.click("[data-find-regex]");
    await second(frame, replacement);
    await show("before Replace all");
    // One task: the answer is a message, so it cannot be handled between the two clicks.
    const noteAtMove = await frame.evaluate(() => {
      document.querySelector("[data-find-replace-all]").click();
      document.querySelector("[data-find-next]").click();
      return document.querySelector("[data-find-note]")?.textContent ?? "";
    });
    console.log(`${label} | move ${name} | note when the reader moved: ${JSON.stringify(noteAtMove)}`);
    await show("after the answer");
  }));
}

test("first match in a folded section", (t) => scenario(t, "folded", FOLD, async ({ frame, show, shot }) => {
  await second(frame, "zebra");
  await frame.click("h2:has-text('Folded') [data-okf-fold-toggle]");
  await show("section folded, on the second match");
  await shot("folded-1-before-replace-all");
  await frame.click("[data-find-replace-all]");
  await show("after Replace all");
  await shot("folded-2-after-replace-all");
}));
