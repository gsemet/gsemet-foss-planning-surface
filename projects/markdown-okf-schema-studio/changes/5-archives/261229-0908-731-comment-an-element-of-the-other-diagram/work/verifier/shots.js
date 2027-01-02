// CR-731 Verifier's pictures: per theme, a highlighted and a picked element of each type beside the flowchart.
// Run: node shots.js
"use strict";
const path = require("node:path");
const { test } = require("node:test");
const P = require("./probe.js");
const { PICKED, COMMENT, BOX, HIGHLIGHT, KEYS, DOCUMENT, settle, drawn, click, move, escape, changed, withStudio, nodeSel, arrowSel, groupSel } = P;
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const { chromium } = require(`${WT}/node_modules/playwright-core`);
const EVIDENCE = path.join(__dirname, "evidence");

const BOXES = { flowchart: "g.node[data-id=\"B\"]", sequence: nodeSel("A"), class: nodeSel("Circle"), state: nodeSel("Idle"), er: nodeSel("CUSTOMER") };
const ARROWS = { flowchart: "g.edgeLabel", sequence: arrowSel("m:A>B"), class: arrowSel("id_Square_Circle_1"), state: arrowSel("edge1"), er: "g.edge[data-id=\"id_CUSTOMER_ORDER_0\"] > path:not(.marker)" };
const GROUPS = { flowchart: "g.cluster[data-id=\"G\"]", sequence: groupSel("box:1"), class: groupSel("Shapes"), state: groupSel("Working"), er: groupSel("G1") };

async function clip(page, frame, rank) {
  const inner = await frame.evaluate((at) => { const r = document.querySelectorAll(".myst-diagram img")[at].getBoundingClientRect(); return { left: r.left, top: r.top, width: r.width, height: r.height }; }, rank);
  const outer = await (await frame.frameElement()).boundingBox();
  const size = page.viewportSize();
  const x = Math.max(0, outer.x + inner.left - 24);
  const y = Math.max(0, outer.y + inner.top - 44);
  return page.screenshot({ clip: { x, y, width: Math.min(size.width - x, inner.width + 64), height: Math.min(size.height - y, inner.height + 56) } });
}

async function sheet(name, shots, theme) {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 900 } });
  const dark = theme === "dark";
  await page.setContent(`<body style="margin:0;padding:10px;background:${dark ? "#444" : "#bbb"};font:14px sans-serif;color:${dark ? "#fff" : "#000"};display:flex;flex-wrap:wrap;gap:10px;align-items:flex-start">`
    + shots.map(([key, data]) => `<figure style="margin:0"><figcaption>${key}, ${theme}</figcaption><img src="data:image/png;base64,${data.toString("base64")}"></figure>`).join("") + "</body>");
  await page.screenshot({ path: path.join(EVIDENCE, name), fullPage: true });
  await browser.close();
}

async function write(page, frame, rank, selector, where, body, n) {
  const part = await drawn(frame, rank, selector, 0, where);
  await click(page, frame, part.point);
  await frame.click(COMMENT);
  await frame.waitForSelector(BOX);
  await frame.fill(`${BOX} textarea`, body);
  await frame.press(`${BOX} textarea`, "Control+Enter");
  await changed(page, frame, n);
  await frame.waitForSelector(BOX, { state: "detached" });
  await settle(frame);
  await escape(frame);
  await move(page, frame, { x: 5, y: 5 });
}

for (const theme of ["light", "dark"]) {
  test(`pictures ${theme}`, { timeout: 600000 }, async (t) => withStudio(t, DOCUMENT, {}, KEYS.length, theme, async (page, frame) => {
    const mode = () => frame.getAttribute("[data-sphinx-preview-theme-toggle]", "data-theme-mode");
    for (let i = 0; theme === "dark" && i < 5 && (await mode()) !== "dark"; i += 1) {
      await frame.dispatchEvent("[data-sphinx-preview-theme-toggle]", "click");
      await frame.waitForTimeout(2500);
    }
    console.log(theme, "page theme mode", await mode(), "body background", await frame.evaluate(() => getComputedStyle(document.body).backgroundColor));
    await frame.waitForFunction((w) => Array.from(document.querySelectorAll(".myst-diagram img")).filter((i) => i.complete && i.naturalWidth > 0).length === w, KEYS.length);
    await frame.waitForTimeout(1500);
    let n = 0;
    const first = [], second = [];
    // A box with a thread, then an arrow picked.
    for (const [rank, key] of KEYS.entries()) {
      await write(page, frame, rank, BOXES[key], "mid", `Is this one still needed? (${key})`, (n += 1));
      const arrow = await drawn(frame, rank, ARROWS[key]);
      await click(page, frame, arrow.point);
      await frame.waitForSelector(PICKED);
      first.push([key, await clip(page, frame, rank)]);
      await escape(frame);
      await move(page, frame, { x: 5, y: 5 });
    }
    // An arrow with a thread, then a group picked.
    for (const [rank, key] of KEYS.entries()) {
      await write(page, frame, rank, ARROWS[key], "mid", `On this link (${key})`, (n += 1));
      const group = await drawn(frame, rank, GROUPS[key], 0, "corner");
      await click(page, frame, group.point);
      await frame.waitForSelector(PICKED);
      second.push([key, await clip(page, frame, rank)]);
      await escape(frame);
      await move(page, frame, { x: 5, y: 5 });
    }
    await sheet(`sheet-box-highlighted-arrow-picked-${theme}.png`, first, theme);
    await sheet(`sheet-arrow-highlighted-group-picked-${theme}.png`, second, theme);
    // The popover of a participant, opened on its lower drawing.
    const lower = await drawn(frame, 1, "g.participant > g.actor-bottom[data-id=\"A\"]");
    await click(page, frame, lower.point);
    await frame.waitForSelector("[data-okf-comment-popover]");
    await settle(frame);
    await (await frame.frameElement()).screenshot({ path: path.join(EVIDENCE, `participant-popover-${theme}.png`) });
    console.log(theme, "threads", n, "highlights", await frame.locator(HIGHLIGHT).count(), "body background", await frame.evaluate(() => getComputedStyle(document.body).backgroundColor));
  }));
}
