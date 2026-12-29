// CR-731 Verifier's before pictures, on the detached base: the same arrow and group of each type clicked.
// Run: PROBE_WT=<base worktree> node before.js
"use strict";
const path = require("node:path");
const { test } = require("node:test");
const P = require("./probe.js");
const { PICKED, COMMENT, ANY_OUTLINE, KEYS, DOCUMENT, settle, drawn, click, move, escape, withStudio, arrowSel, groupSel } = P;
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const { chromium } = require(`${WT}/node_modules/playwright-core`);
const EVIDENCE = path.join(__dirname, "evidence");

const ARROWS = { flowchart: "g.edgeLabel", sequence: arrowSel("m:A>B"), class: arrowSel("id_Square_Circle_1"), state: arrowSel("edge1"), er: "g.edge[data-id=\"id_CUSTOMER_ORDER_0\"] > path:not(.marker)" };
const GROUPS = { flowchart: "g.cluster[data-id=\"G\"]", sequence: groupSel("box:1"), class: groupSel("Shapes"), state: groupSel("Working"), er: groupSel("G1") };
// The base's drawings carry no element ids for the other types: the plain drawing's own shapes.
const FALLBACK_GROUPS = { sequence: "rect.rect, g > rect[fill=\"Aqua\"]" };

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
    + shots.map(([label, data]) => `<figure style="margin:0"><figcaption>${label}</figcaption><img src="data:image/png;base64,${data.toString("base64")}"></figure>`).join("") + "</body>");
  await page.screenshot({ path: path.join(EVIDENCE, name), fullPage: true });
  await browser.close();
}

for (const theme of ["light", "dark"]) {
  test(`before pictures ${theme}`, { timeout: 600000 }, async (t) => withStudio(t, DOCUMENT, {}, KEYS.length, theme, async (page, frame) => {
    const mode = () => frame.getAttribute("[data-sphinx-preview-theme-toggle]", "data-theme-mode");
    for (let i = 0; theme === "dark" && i < 5 && (await mode()) !== "dark"; i += 1) {
      await frame.dispatchEvent("[data-sphinx-preview-theme-toggle]", "click");
      await frame.waitForTimeout(2500);
    }
    await frame.waitForFunction((w) => Array.from(document.querySelectorAll(".myst-diagram img")).filter((i) => i.complete && i.naturalWidth > 0).length === w, KEYS.length);
    await frame.waitForTimeout(1500);
    for (const [what, parts, where] of [["arrow", ARROWS, "mid"], ["group", GROUPS, "corner"]]) {
      const shots = [];
      for (const [rank, key] of KEYS.entries()) {
        let part = await drawn(frame, rank, parts[key], 0, where);
        if (!part) part = await drawn(frame, rank, FALLBACK_GROUPS[key] || "rect", 0, where);
        await click(page, frame, part.point);
        await frame.waitForTimeout(400);
        const offered = await frame.locator(COMMENT).count();
        const outlines = await frame.locator(ANY_OUTLINE).count();
        console.log(theme, what, key, "comment button", offered, "outlines", outlines);
        shots.push([`${key}, ${theme}: ${what} clicked, ${offered ? "Comment offered" : "nothing offered"}`, await clip(page, frame, rank)]);
        await escape(frame);
        await move(page, frame, { x: 5, y: 5 });
      }
      await sheet(`before-sheet-${what}-clicked-${theme}.png`, shots, theme);
    }
  }));
}
