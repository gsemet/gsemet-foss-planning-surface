// Verifier probe: `node probe.cjs <root>`, with <root> a compiled checkout (head or base).
// Real clicks and keys on the built preview page in Chromium; prints one line per fact.
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const load = (file) => require(path.join(root, "out", file));
const { buildPage, drawn, hintOver, openPage, TIMEOUT_MS } = load("test/page/chromiumPage.js");
const { createEditActions } = load("src/page/modules/editActions.js");
const { createMarkdownTableTools } = load("src/page/modules/markdownTable.js");
const { chromium } = require(require.resolve("playwright-core", { paths: [root] }));

const RULES = `${"A line.\n\n".repeat(5)}Before the rule.\n\n---\n\n- An item\n\n---\n\n\`\`\`text\ncode\n\`\`\`\n\n---\n\n`
  + "## A heading\n\n---\n\nBefore the labelled rule.\n\n(my-rule)=\n\n---\n\nAfter the rules.\n";
// Cases the CR's tests do not build.
const OTHER = `${"A line.\n\n".repeat(5)}Before a star rule.\n\n***\n\nBefore a comment.\n\n<!-- hidden -->\n\n___\n\n`
  + "> A quote\n\n---\n\n| a |\n| - |\n| b |\n\n---\n\n:::{note}\nin\n:::\n\n---\n\nBefore blank lines.\n\n\n\n\n---\n\nEnd.\n";

const messages = (page) => page.evaluate(() => window.__posted
  .filter((m) => /previewEditOpen|Delete|Move/u.test(m.type)).map((m) => `${m.type}${m.line ? "@" + m.line : ""}`));

async function open(browser, pagePath, zoom = 100) {
  const page = await openPage(browser, pagePath);
  await page.evaluate((z) => {
    const html = document.documentElement;
    html.style.setProperty("--vscode-editor-font-size", "14px");
    html.style.setProperty("--sphinx-preview-zoom", String(z / 100));
    html.setAttribute("data-sphinx-preview-zoom", String(z));
  }, zoom);
  await page.click("[data-sphinx-preview-edit-toggle]");
  await hintOver(page);
  await drawn(page);
  return page;
}

const geometry = (page) => page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content > hr")].map((rule) => {
  let point = rule.previousElementSibling;
  while (point && !point.classList.contains("sphinx-preview-insert-point")) point = point.previousElementSibling;
  const box = (selector) => {
    const element = point?.querySelector(selector);
    if (!element) return null;
    const r = element.getBoundingClientRect();
    return { left: r.left, right: r.right, top: r.top, bottom: r.bottom, width: r.width, height: r.height };
  };
  return { ruleTop: rule.getBoundingClientRect().top, up: box('[data-sphinx-move="up"]'),
    down: box('[data-sphinx-move="down"]'), remove: box(".sphinx-preview-delete") };
}));

const num = (v) => v.toFixed(2);

async function ruleReport(browser, label, body) {
  const pagePath = await buildPage(body);
  for (const zoom of [70, 100, 200]) {
    const page = await open(browser, pagePath, zoom);
    const rules = await geometry(page);
    console.log(`${label} zoom ${zoom}: ${rules.length} rules; px of each button below the top of the rule's box (up/down/delete, >0 = inside): `
      + rules.map((r) => [r.up, r.down, r.remove].map((b) => (b ? num(b.bottom - r.ruleTop) : "-")).join("/")).join("  "));
    console.log(`${label} zoom ${zoom}: delete heights ${rules.map((r) => (r.remove ? num(r.remove.height) : "-")).join(" ")}`);
    await page.context().close();
  }
  const first = await open(browser, pagePath);
  const count = (await geometry(first)).length;
  await first.context().close();
  for (let index = 0; index < count; index += 1) {
    const results = [];
    for (const target of ["left", "up", "down", "remove"]) {
      const page = await open(browser, pagePath);
      const rule = page.locator("#sphinx-myst-preview-content > hr").nth(index);
      await rule.evaluate((element) => element.scrollIntoView({ block: "center" }));
      await drawn(page);
      const g = (await geometry(page))[index];
      const box = await rule.boundingBox();
      const x = target === "left" ? box.x + 0.5 : (g[target].left + g[target].right) / 2;
      await page.mouse.click(x, box.y + box.height / 2 - 10);
      await drawn(page);
      results.push(`${target}=${(await messages(page)).join(",") || "nothing"}`);
      await page.context().close();
    }
    console.log(`${label} rule ${index}, click 10 px above its line: ${results.join("  ")}`);
  }
}

async function paragraphBox(browser) {
  const page = await open(browser, await buildPage("First.\n\nSecond.\n\nThird.\n"));
  const boxes = await page.evaluate(() => {
    const block = document.querySelectorAll("#sphinx-myst-preview-content > p")[1];
    const point = block.nextElementSibling;
    const origin = point.getBoundingClientRect();
    return [...point.querySelectorAll("button")].map((button) => {
      const r = button.getBoundingClientRect();
      return `${button.getAttribute("aria-label")}: x=${(r.left - origin.left).toFixed(2)} y=${(r.top - origin.top).toFixed(2)} w=${r.width.toFixed(2)} h=${r.height.toFixed(2)}`;
    });
  });
  console.log(`bar in front of a paragraph: ${boxes.join(" | ")}`);
  await page.context().close();
}

async function editor(browser, body) {
  const page = await open(browser, await buildPage(body));
  await page.click("#sphinx-myst-preview-content > p");
  await page.waitForFunction(() => window.__posted.some((m) => m.type === "previewEditOpen"), undefined, { timeout: TIMEOUT_MS });
  const request = await page.evaluate(() => window.__posted.find((m) => m.type === "previewEditOpen"));
  await page.evaluate((data) => { window.dispatchEvent(new MessageEvent("message", { data })); }, {
    type: "previewEditSource", documentId: request.documentId, revision: request.revision, requestId: request.requestId,
    editId: request.editId, originalText: "one two\n",
  });
  await page.waitForSelector(".sphinx-preview-block-editor textarea", { timeout: TIMEOUT_MS });
  await drawn(page);
  // `one t|wo`
  await page.evaluate(() => {
    const box = document.querySelector(".sphinx-preview-block-editor textarea");
    box.focus();
    box.setSelectionRange(5, 5);
  });
  return page;
}

const value = (page) => page.evaluate(() => document.querySelector(".sphinx-preview-block-editor textarea").value);

async function slashReport(browser) {
  for (const query of ["/mermaid", "/table"]) {
    const page = await editor(browser, "one two\n\nNext.\n");
    await page.keyboard.type(query);
    await drawn(page);
    await page.keyboard.press("Enter");
    await drawn(page);
    console.log(`slash menu on the built page, "one t|wo" then ${query} Enter: ${JSON.stringify(await value(page))}`);
    await page.keyboard.press("Control+z");
    await drawn(page);
    console.log(`  after one Undo: ${JSON.stringify(await value(page))}`);
    await page.context().close();
  }
}

function actionReport() {
  const registry = createEditActions([], createMarkdownTableTools());
  const samples = [["details"], ["admonition", "note"], ["dropdown"], ["deflist"], ["math", "display"], ["math", "aligned"],
    ["figure", "pic.png"], ["card"], ["grid"], ["vegaLite"], ["vega"], ["tabs"], ["plantuml"], ["mermaid"], ["table", "2x2"],
    ["htmlTable"], ["tableCaption"], ["toc"]];
  const apply = (id, arg, text, start, end) => {
    const edit = registry.byId.get(id).apply({ value: text, selectionStart: start, selectionEnd: end, scope: "block", ...(arg ? { arg } : {}) });
    const result = text.slice(0, edit.start) + edit.text + text.slice(edit.end);
    return { edit, result, selected: result.slice(edit.selectionStart, edit.selectionEnd) };
  };
  for (const [id, arg] of samples) {
    const alone = apply(id, arg, "", 0, 0);
    const inside = apply(id, arg, "one two\n\nNext.\n", 5, 5);
    const whole = inside.result === `one two\n\n${alone.result}\n\nNext.\n` && inside.selected === alone.selected;
    console.log(`action ${id}${arg ? " " + arg : ""} on "one t|wo": paragraph whole, sample after it, same words selected = ${whole}; `
      + `selected ${JSON.stringify(inside.selected)}; result starts ${JSON.stringify(inside.result.slice(0, 24))}`);
  }
  console.log(`collapsible source text: ${JSON.stringify(apply("details", undefined, "one two", 5, 5).result)}`);
}

(async () => {
  actionReport();
  const browser = await chromium.launch();
  try {
    await ruleReport(browser, "cr-tests body", RULES);
    await ruleReport(browser, "other rules", OTHER);
    await paragraphBox(browser);
    await slashReport(browser);
  } finally {
    await browser.close();
  }
})().catch((error) => { console.error(String(error.stack ?? error).slice(0, 1500)); process.exitCode = 1; });
