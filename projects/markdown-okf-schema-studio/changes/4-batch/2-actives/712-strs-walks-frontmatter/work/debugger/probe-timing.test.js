// Debugger probe 2: the order of the CI step (change the linked value, revert, Tab at once) with a
// page timeline, and a Tab to a link that is really below the fold.
// Usage: node --import <worktree>/scripts/register-myst-patches.mjs --test probe-timing.test.js
const path = require("node:path");
const { test } = require("node:test");

const worktree = process.env.STUDIO_WORKTREE
  || process.cwd();
const { openWalk, until } = require(path.join(worktree, "out/test/walks/bench.js"));

const link = (name) => [`  ${name}:`, "    type: string", "    x-okf-link: { resolution: document-relative, syntax: plain }"];
const fillerNames = Array.from({ length: 25 }, (_, index) => `filler_${index}`);
const schema = (above) => ["type: object", "properties:", "  type:", "    const: finding",
  ...above.flatMap((name) => [`  ${name}:`, "    type: string"]), ...link("implemented"), ""].join("\n");
const source = (above) => ["---", "type: finding", ...above.map((name) => `${name}: x`), "implemented: b.md",
  "---", "# Body", "", "First line", ""].join("\n");
const setup = (above = []) => ({
  files: { "finding.md": source(above), "_schema/finding.schema.yaml": schema(above), "b.md": "# B\n", "d.md": "# D\n" },
  open: "finding.md",
  onDisk: true,
});

const LINK = 'tr[data-okf-field="implemented"] a.okf-frontmatter-link';
const pause = (ms = 1500) => new Promise((resolve) => setTimeout(resolve, ms));

const watch = (page) => page.evaluate(() => {
  const doc = window.document;
  const log = window.probeLog = [];
  const start = performance.now();
  const note = (what) => log.push(`${Math.round(performance.now() - start)} ${what}`);
  doc.addEventListener("focusin", (event) => note(`focusin ${event.target.tagName}.${event.target.className}`), true);
  window.addEventListener("scroll", () => note(`scroll ${Math.round(window.scrollY)}`), true);
  new MutationObserver((records) => {
    for (const record of records) {
      for (const [list, verb] of [[record.addedNodes, "added"], [record.removedNodes, "removed"]]) {
        for (const node of list) {
          if (node.nodeType !== 1) continue;
          if (node.matches(".sphinx-preview-link-tooltip")) note(`tooltip ${verb}`);
          else if (node.querySelector?.('tr[data-okf-field="implemented"]')) note(`table ${verb}`);
        }
      }
    }
  }).observe(doc.body, { childList: true, subtree: true });
});

async function tabTo(page) {
  const target = page.locator(LINK);
  await page.mouse.click(4, 4);
  for (let presses = 0; presses < 200; presses += 1) {
    if (await target.evaluate((element) => element === element.ownerDocument.activeElement)) return presses;
    await page.keyboard.press("Tab");
  }
  throw new Error("link not reached");
}
const end = (page) => page.evaluate(() => ({
  focus: window.document.activeElement.tagName,
  tooltips: window.document.querySelectorAll(".sphinx-preview-link-tooltip").length,
  log: window.probeLog,
}));

test("D: change the link value, revert, Tab to the link at once", async (t) => {
  const walk = await openWalk(t, setup());
  if (!walk) return;
  const { page } = walk;
  await page.locator(`${LINK}[data-okf-link-status="valid"]`).waitFor();
  await walk.replaceInEditor("implemented: b.md", "implemented: d.md");
  await until("d.md valid", async () => await page.locator(`${LINK}[data-okf-link-status="valid"]`, { hasText: "d.md" }).count() === 1);
  await pause();
  await watch(page);
  await walk.replaceInEditor("implemented: d.md", "implemented: b.md");
  // What the CI step waits for on the page: any valid link (the table of before the revert passes).
  await page.locator(`${LINK}[data-okf-link-status="valid"]`).waitFor();
  console.log("D presses", await tabTo(page));
  await pause(3000);
  console.log("D end", JSON.stringify(await end(page), null, 1));
});

test("E: Tab to a link below the fold", async (t) => {
  const walk = await openWalk(t, setup(fillerNames));
  if (!walk) return;
  const { page } = walk;
  await page.setViewportSize({ width: 1000, height: 400 });
  await page.locator(`${LINK}[data-okf-link-status="valid"]`).waitFor();
  await pause();
  await page.evaluate(() => window.scrollTo(0, 0));
  await pause();
  console.log("E link top, window height", JSON.stringify(await page.evaluate((selector) =>
    [Math.round(window.document.querySelector(selector).getBoundingClientRect().top), window.innerHeight], LINK)));
  await watch(page);
  console.log("E presses", await tabTo(page));
  await pause();
  console.log("E end", JSON.stringify(await end(page), null, 1));
});

test("F: a body edit while a link has the keyboard", async (t) => {
  const walk = await openWalk(t, setup());
  if (!walk) return;
  const { page } = walk;
  await page.locator(`${LINK}[data-okf-link-status="valid"]`).waitFor();
  await tabTo(page);
  await pause();
  await watch(page);
  await walk.replaceInEditor("First line", "First line changed");
  await pause(3000);
  console.log("F end", JSON.stringify(await end(page), null, 1));
});
