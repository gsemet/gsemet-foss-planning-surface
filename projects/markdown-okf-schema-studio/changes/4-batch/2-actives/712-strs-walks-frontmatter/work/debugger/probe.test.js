// Debugger probe: the real session and built page in Chromium (test/walks/bench), driven from outside
// the worktree. Usage: node --test probe.test.js  (STUDIO_WORKTREE names the built worktree).
const path = require("node:path");
const { test } = require("node:test");

const worktree = process.env.STUDIO_WORKTREE
  || "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-712";
const { openWalk, until } = require(path.join(worktree, "out/test/walks/bench.js"));

const link = (name) => [`  ${name}:`, "    type: string", "    x-okf-link: { resolution: document-relative, syntax: plain }"];
const SCHEMA = ["type: object", "properties:", "  type:", "    const: finding",
  ...link("related"), ...link("implemented"), ...link("other"), ""].join("\n");
const fillers = Array.from({ length: 25 }, (_, index) => `filler_${index}: x`);
const document = (above) => ["---", "type: finding", ...above, "related: a.md", "implemented: b.md", "other: c.md",
  "---", "# Body", "", "First line", ""].join("\n");
const setup = (above = []) => ({
  files: { "finding.md": document(above), "_schema/finding.schema.yaml": SCHEMA, "a.md": "# A\n", "b.md": "# B\n", "c.md": "# C\n", "d.md": "# D\n" },
  open: "finding.md",
  onDisk: true,
});

const LINK = 'tr[data-okf-field="implemented"] a.okf-frontmatter-link';
const valid = (page) => page.locator(`${LINK}[data-okf-link-status="valid"]`).waitFor();

const state = (page) => page.evaluate(() => {
  const active = window.document.activeElement;
  return {
    focus: active ? `${active.tagName}.${active.className} ${active.getAttribute("href") ?? active.textContent.slice(0, 20)}` : "none",
    tooltips: window.document.querySelectorAll(".sphinx-preview-link-tooltip").length,
    scrollY: Math.round(window.scrollY),
    seq: window.document.documentElement.getAttribute("data-okf-properties-seq"),
    request: window.document.documentElement.getAttribute("data-sphinx-preview-request-id"),
  };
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
const pause = () => new Promise((resolve) => setTimeout(resolve, 1500));

test("A: a properties table update while a link has the keyboard", async (t) => {
  const walk = await openWalk(t, setup());
  if (!walk) return;
  const { page } = walk;
  await valid(page);
  console.log("A presses", await tabTo(page));
  await pause();
  console.log("A focused ", JSON.stringify(await state(page)));
  const before = (await state(page)).seq;
  // Another link's value changes in the text editor: the implemented link itself is unchanged.
  await walk.replaceInEditor("other: c.md", "other: d.md");
  await until("a new table", async () => (await state(page)).seq !== before);
  await pause();
  console.log("A updated ", JSON.stringify(await state(page)));
});

test("B: a body edit while a link has the keyboard", async (t) => {
  const walk = await openWalk(t, setup());
  if (!walk) return;
  const { page } = walk;
  await valid(page);
  await tabTo(page);
  await pause();
  console.log("B focused ", JSON.stringify(await state(page)));
  const before = (await state(page)).request;
  await walk.replaceInEditor("First line", "First line changed");
  await until("a new render", async () => (await state(page)).request !== before);
  await pause();
  console.log("B updated ", JSON.stringify(await state(page)));
});

test("C: Tab to a link below the fold", async (t) => {
  const walk = await openWalk(t, setup(fillers));
  if (!walk) return;
  const { page } = walk;
  await page.setViewportSize({ width: 1000, height: 500 });
  await valid(page);
  await pause();
  await page.evaluate(() => window.scrollTo(0, 0));
  await pause();
  console.log("C presses", await tabTo(page));
  await pause();
  console.log("C focused ", JSON.stringify(await state(page)));
});
