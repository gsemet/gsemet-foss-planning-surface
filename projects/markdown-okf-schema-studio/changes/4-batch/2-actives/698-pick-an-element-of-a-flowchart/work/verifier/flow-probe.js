// Verifier probe of CR-698: the real flow in the built web host in Chromium.
// Run: node --import file:///<worktree>/scripts/register-myst-patches.mjs flow-probe.js <worktree> before|after
// `before` takes the screenshots only (origin/main); `after` also checks the written file and the offers.
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const { test } = require("node:test");
const assert = require("node:assert/strict");

const [, , worktree, mode] = process.argv;
const { launchHost, openHostPage, startStudio, appState, callStudio } = require(path.join(worktree, "out/test/host-web/hostPage.js"));
const EVIDENCE = path.join(__dirname, "evidence");
fs.mkdirSync(EVIDENCE, { recursive: true });
const after = mode === "after";

const CHART = ["```mermaid", "flowchart LR", "  A[Request] --> B[Review]", "  B -->|yes| C[Merge]", "  subgraph Two words", "    D --> E", "  end", "```"];
const SEQUENCE = ["```mermaid", "sequenceDiagram", "  Alice->>Bob: Hello", "```"];
const PLAIN = ["# Review", "", "A flowchart to review.", "", ...CHART, "", "## Sequence", "", ...SEQUENCE, "", "A closing paragraph.", ""].join("\n");
const block = (id, target) => [`<!-- COMMENT-THREAD ${id} -->`];
const whole = (id) => [`<!-- COMMENT:${id}:start -->`, "", ...CHART, "", `<!-- COMMENT:${id}:end -->`, ""];

const OUTLINE = "[data-okf-comment-pick-outline]";
const PICKED = `${OUTLINE}[data-okf-comment-pick-state="picked"]`;
const HOVER = `${OUTLINE}[data-okf-comment-pick-state="hover"]`;
const COMMENT = 'button[data-okf-comment-create="element"]';
const SET = '[data-okf-comment-retarget="element"]';
const BOX = "[data-okf-comment-compose]";
const POPOVER = "[data-okf-comment-popover]";
const HIGHLIGHT = "[data-okf-comment-element]";

const settle = (frame) => frame.evaluate(() => new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 120)))));
const count = (frame, s) => frame.locator(s).count();
const state = async (frame) => ({ outline: await count(frame, OUTLINE), comment: await count(frame, COMMENT), setTarget: await count(frame, SET), popover: await count(frame, POPOVER) });
const log = (...a) => console.log(mode, ...a);

async function measure(frame, rank, kind, name) {
  return frame.evaluate(({ at, element, wanted }) => {
    const image = document.querySelectorAll(".myst-diagram img")[at];
    const source = decodeURIComponent(image.src.slice(image.src.indexOf(",") + 1));
    const svg = document.importNode(new DOMParser().parseFromString(source, "image/svg+xml").documentElement, true);
    for (const s of Array.from(svg.querySelectorAll("style, script"))) s.remove();
    for (const s of [svg, ...Array.from(svg.querySelectorAll("[style]"))]) s.removeAttribute("style");
    const box = image.getBoundingClientRect();
    const host = document.body.appendChild(document.createElement("div"));
    host.style.cssText = `position:fixed;left:${box.left}px;top:${box.top}px`;
    svg.setAttribute("width", String(box.width));
    svg.setAttribute("height", String(box.height));
    host.attachShadow({ mode: "open" }).appendChild(svg);
    const line = element === "arrow" ? svg.querySelector(`path[data-et="edge"][data-id="${wanted}"]`) : null;
    const nodes = element === "box"
      ? [Array.from(svg.querySelectorAll("g.node")).find((n) => n.id.replace(/-\d+$/u, "") === `${svg.id}-flowchart-${wanted}`)]
      : element === "subgraph" ? [svg.querySelector("g.cluster")]
        : [line, svg.querySelector(`g.edgeLabel g.label[data-id="${wanted}"]`)];
    const rects = nodes.map((n) => n && n.getBoundingClientRect()).filter((r) => r && r.width > 0);
    let middle;
    if (line) {
      const on = line.getPointAtLength(line.getTotalLength() / 2).matrixTransform(line.getScreenCTM());
      middle = { x: on.x, y: on.y };
    }
    host.remove();
    if (!rects.length) return null;
    const m = element === "arrow" ? 6 : 0;
    const left = Math.min(...rects.map((r) => r.left)) - m;
    const top = Math.min(...rects.map((r) => r.top)) - m;
    const width = Math.max(...rects.map((r) => r.right)) + m - left;
    const height = Math.max(...rects.map((r) => r.bottom)) + m - top;
    if (element === "box") middle = { x: left + width / 2, y: top + height / 2 };
    if (element === "subgraph") middle = { x: left + 4, y: top + 4 };
    return { left, top, width, height, middle };
  }, { at: rank, element: kind, wanted: name });
}
async function drawn(frame, kind, name, rank = 0) {
  await frame.evaluate((at) => {
    const rect = document.querySelectorAll(".myst-diagram img")[at].getBoundingClientRect();
    if (rect.top < 80 || rect.bottom > window.innerHeight - 20) document.querySelectorAll(".myst-diagram img")[at].scrollIntoView({ block: "center" });
  }, rank);
  await settle(frame);
  const found = await measure(frame, rank, kind, name);
  assert.ok(found, `drawing holds ${kind} ${name}`);
  return found;
}
async function inPage(frame, p) {
  const b = await (await frame.frameElement()).boundingBox();
  return { x: b.x + p.x, y: b.y + p.y };
}
async function hover(page, frame, p) {
  const at = await inPage(frame, p);
  await page.mouse.move(at.x, at.y);
  await settle(frame);
}
async function click(page, frame, p) {
  await hover(page, frame, p);
  const at = await inPage(frame, p);
  await page.mouse.click(at.x, at.y);
  await settle(frame);
}
async function studio(page, text, diagrams, theme) {
  const frame = await startStudio(page, { text, mode: "readwrite", theme, files: { "doc.md": text }, userName: "Ada" });
  await frame.waitForFunction((n) => Array.from(document.querySelectorAll(".myst-diagram img")).filter((i) => i.complete && i.naturalWidth > 0).length === n, diagrams, { timeout: 30000 });
  // The default palette of the Studio is cream whatever the theme: the dark run picks the dark palette.
  if (theme === "dark") {
    for (let step = 0; step < 5 && await frame.getAttribute("html", "data-sphinx-preview-theme-mode") !== "dark"; step += 1) {
      await frame.dispatchEvent("[data-sphinx-preview-theme-toggle]", "click");
      await frame.waitForTimeout(600);
    }
    assert.equal(await frame.getAttribute("html", "data-sphinx-preview-theme-mode"), "dark");
    await frame.waitForFunction((n) => Array.from(document.querySelectorAll(".myst-diagram img")).filter((i) => i.complete && i.naturalWidth > 0).length === n, diagrams, { timeout: 30000 });
  }
  let last = "";
  for (let step = 0, same = 0; step < 100 && same < 6; step += 1) {
    await frame.waitForTimeout(150);
    const now = await frame.evaluate(() => JSON.stringify(Array.from(document.querySelectorAll(".myst-diagram img, [data-okf-comment-badge]"), (e) => e.getBoundingClientRect())) + !!document.querySelector("[data-sphinx-preview-toolbar-hint], [data-sphinx-preview-toolbar-animating]"));
    same = now === last ? same + 1 : 0;
    last = now;
  }
  return frame;
}
async function shot(frame, name) {
  await (await frame.frameElement()).screenshot({ path: path.join(EVIDENCE, `${name}.png`) });
}
async function changed(page, frame, n) {
  for (let step = 0; step < 100; step += 1) {
    const heard = (await appState(page)).changes;
    if (heard.length >= n) { await frame.waitForTimeout(700); await settle(frame); return heard[heard.length - 1]; }
    await frame.waitForTimeout(100);
  }
  throw new Error(`no change ${n}`);
}
const stripComments = (text) => {
  const lines = text.split("\n");
  const out = [];
  let inside = false;
  for (let i = 0; i < lines.length; i += 1) {
    const line = lines[i];
    if (/^<!-- COMMENT:[^ ]+:(start|end) -->$/.test(line)) { if (lines[i + 1] === "") i += 1; continue; }
    if (/^<!--\s*$|^<!-- (COMMENT|okf)/i.test(line) || /^<comment-thread|^<!-- *<?thread/i.test(line)) inside = true;
    if (inside) { if (/-->\s*$/.test(line)) inside = false; continue; }
    out.push(line);
  }
  return out.join("\n");
};
function lineDiff(a, b) {
  const x = a.split("\n"), y = b.split("\n");
  const t = Array.from({ length: x.length + 1 }, () => new Array(y.length + 1).fill(0));
  for (let i = x.length - 1; i >= 0; i -= 1) for (let j = y.length - 1; j >= 0; j -= 1) t[i][j] = x[i] === y[j] ? t[i + 1][j + 1] + 1 : Math.max(t[i + 1][j], t[i][j + 1]);
  const removed = [], added = [];
  let i = 0, j = 0;
  while (i < x.length || j < y.length) {
    if (i < x.length && j < y.length && x[i] === y[j]) { i += 1; j += 1; } else if (j < y.length && (i === x.length || t[i][j + 1] >= t[i + 1][j])) { added.push(y[j]); j += 1; } else { removed.push(x[i]); i += 1; }
  }
  return { removed, added };
}

async function withPage(t, run) {
  const browser = await launchHost(t);
  assert.ok(browser, "Chromium");
  try {
    const { context, page } = await openHostPage(browser);
    try { await run(page); } finally { await context.close(); }
  } finally { await browser.close(); }
}

// Screenshots: the same gestures on both builds.
for (const theme of require.main === module ? ["light", "dark"] : []) {
  test(`screenshots ${mode} ${theme}`, { timeout: 240000 }, async (t) => withPage(t, async (page) => {
    const frame = await studio(page, PLAIN, 2, theme);
    const b = await drawn(frame, "box", "B");
    await hover(page, frame, b.middle);
    log(theme, "hover box B", JSON.stringify(await state(frame)));
    await shot(frame, `${mode}-${theme}-1-hover`);
    await click(page, frame, b.middle);
    log(theme, "click box B", JSON.stringify(await state(frame)));
    await shot(frame, `${mode}-${theme}-2-picked`);
    if (after) {
      await frame.click(COMMENT);
      await frame.waitForSelector(BOX, { timeout: 30000 });
      await frame.fill("[data-okf-comment-compose-input]", "Who reviews here?");
      await shot(frame, `${mode}-${theme}-3-box`);
      await frame.click("[data-okf-comment-compose-save]");
      const text = await changed(page, frame, 1);
      await frame.waitForSelector(HIGHLIGHT, { timeout: 30000 });
      await frame.press("body", "Escape");
      await hover(page, frame, { x: 900, y: 600 });
      await shot(frame, `${mode}-${theme}-4-saved`);
      // Set target: the popover of that thread, then another box.
      await click(page, frame, (await drawn(frame, "box", "B")).middle);
      await frame.waitForSelector(POPOVER, { timeout: 30000 });
      await click(page, frame, (await drawn(frame, "box", "C")).middle);
      log(theme, "thread open, click box C", JSON.stringify(await state(frame)));
      await shot(frame, `${mode}-${theme}-5-set-target`);
      fs.writeFileSync(path.join(__dirname, `saved-${theme}.md`), text);
    } else {
      // The same saved file, shown by the previous build, for the highlight and the thread.
      const saved = fs.existsSync(path.join(__dirname, `saved-${theme}.md`)) ? fs.readFileSync(path.join(__dirname, `saved-${theme}.md`), "utf8") : undefined;
      if (saved) {
        const other = await openHostPage(page.context().browser());
        const shown = await studio(other.page, saved, 2, theme);
        await shown.waitForSelector(HIGHLIGHT, { timeout: 30000 });
        await shot(shown, `${mode}-${theme}-4-saved`);
        await click(other.page, shown, (await drawn(shown, "box", "B")).middle);
        await shown.waitForSelector(POPOVER, { timeout: 30000 });
        await click(other.page, shown, (await drawn(shown, "box", "C")).middle);
        log(theme, "thread open, click box C", JSON.stringify(await state(shown)));
        await shot(shown, `${mode}-${theme}-5-set-target`);
        await other.context.close();
      }
    }
  }));
}
module.exports = { studio, drawn, click, hover, state, count, changed, lineDiff, stripComments, withPage, settle, CHART, SEQUENCE, PLAIN, block, whole };
