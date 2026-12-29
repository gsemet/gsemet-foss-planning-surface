// CR-731 Verifier's probe, second part: what offers nothing, the rest of the written forms, reopening the saved file.
// Run: node extra.js
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const { test } = require("node:test");
const P = require("./probe.js");
const { HOVER, PICKED, COMMENT, BOX, HIGHLIGHT, settle, drawn, move, click, escape, rectsOf, changed, withStudio, nodeSel, arrowSel, groupSel } = P;
const WT = "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-731";
const { build } = require(`${WT}/node_modules/esbuild`);
const { buildHtmlExport } = require(`${WT}/out/src/core/export/htmlExport.js`);
const out = (...a) => console.log(...a);
const fence = (lines) => ["```mermaid", ...lines, "```"].join("\n");

const copied = (frame) => frame.evaluate(() => {
  const content = document.querySelector("#sphinx-myst-preview-content");
  const range = document.createRange();
  range.selectNodeContents(content);
  window.getSelection().removeAllRanges();
  window.getSelection().addRange(range);
  const data = new DataTransfer();
  content.dispatchEvent(new ClipboardEvent("copy", { clipboardData: data, bubbles: true, cancelable: true }));
  window.getSelection().removeAllRanges();
  return `${data.getData("text/plain")}\n${data.getData("text/html")}`.replace(/(?:drawing|mermaid)-\d+/g, "drawing");
});
async function exported(frame) {
  const taken = await build({
    stdin: { contents: 'import { takeExportSnapshot } from "./src/page/modules/exportSnapshot"; globalThis.__snapshot = () => takeExportSnapshot(document, window);', resolveDir: WT, loader: "ts" },
    absWorkingDir: WT, bundle: true, write: false, platform: "browser", format: "iife", logLevel: "silent",
  });
  const snapshot = await frame.evaluate(`${taken.outputFiles[0].text}\n__snapshot()`);
  return buildHtmlExport(snapshot, { stem: "review", maxContentWidth: 0, imageData: () => undefined }).html.replace(/(?:drawing|mermaid)-\d+/g, "drawing");
}

/** Clicks a grid over picture `rank` and the middles of its drawn shapes; returns how often anything was offered. */
async function sweep(page, frame, rank) {
  await frame.evaluate((at) => document.querySelectorAll(".myst-diagram img")[at].scrollIntoView({ block: "start" }), rank);
  await frame.evaluate(() => window.scrollBy(0, -100));
  await settle(frame);
  const r = await frame.evaluate((at) => { const b = document.querySelectorAll(".myst-diagram img")[at].getBoundingClientRect(); return { left: b.left, top: b.top, width: b.width, height: Math.min(b.height, window.innerHeight - b.top - 10) }; }, rank);
  const points = [];
  for (let x = 1; x < 8; x += 1) for (let y = 1; y < 8; y += 1) points.push({ x: r.left + r.width * x / 8, y: r.top + r.height * y / 8 });
  const shapes = await P.rects(frame, rank, "g.node, g.cluster, g.edgeLabel, g.actor-top, g.actor-bottom, g.message > text, g.edge > path, g.transition > path, g.statediagram-cluster, rect.actor, g.pieCircle, path.pieCircle, rect.task");
  for (const s of shapes.slice(0, 40)) if (s.mid.y > 60 && s.mid.y < 900) points.push(s.mid);
  let offered = 0;
  for (const point of points) {
    await click(page, frame, point);
    const n = await frame.locator(`${HOVER}, ${PICKED}, ${COMMENT}`).count();
    if (n) { offered += 1; await escape(frame); }
  }
  return { clicks: points.length, offered };
}

const SEQ = ["sequenceDiagram", "  participant A", "  participant B", "  A->>B: Hello", "  B-->>A: Hi"];
const CLS = ["classDiagram", "  Square --> Circle : turns"];
const STA = ["stateDiagram-v2", "  Open --> Done : go"];
const ER = ["erDiagram", "  CUSTOMER ||--o{ ORDER : places"];

test("extra", { timeout: 900000 }, async (t) => {
  if (process.argv[2] !== "B") {
  // A. Diagrams kept in a file, every other Mermaid type; the first diagram is the positive control.
  const files = { "seq.mmd": `${SEQ.join("\n")}\n`, "cls.mmd": `${CLS.join("\n")}\n`, "sta.mmd": `${STA.join("\n")}\n`, "er.mmd": `${ER.join("\n")}\n` };
  const others = [
    ["pie", ["pie title Pets", "  \"Dogs\" : 3", "  \"Cats\" : 2"]],
    ["mindmap", ["mindmap", "  root", "    A[Review]", "    B[Merge]"]],
    ["gantt", ["gantt", "  title Plan", "  dateFormat YYYY-MM-DD", "  section S", "  Task A :a1, 2026-01-01, 3d"]],
    ["journey", ["journey", "  title Day", "  section Work", "    Read: 3: Me"]],
    ["gitGraph", ["gitGraph", "  commit", "  branch dev", "  commit"]],
    ["requirement", ["requirementDiagram", "  requirement r1 {", "    id: 1", "    text: a", "  }", "  element e1 {", "    type: s", "  }", "  e1 - satisfies -> r1"]],
    ["block", ["block-beta", "  a b", "  a --> b"]],
    ["sequence that fails to draw", ["sequenceDiagram", "  A->>B: ok", "  this is not ((( a statement"]],
  ];
  const doc = ["# Nothing", "", "## control", "", fence(SEQ), "",
    ...Object.keys(files).flatMap((name) => [`## ${name}`, "", `\`\`\`{mermaid} ${name}`, "```", ""]),
    ...others.flatMap(([name, lines]) => [`## ${name}`, "", fence(lines), ""]), "End.", ""].join("\n");
  const labels = ["control (inline sequence)", ...Object.keys(files), ...others.map(([n]) => n)];
  const drawable = 1 + Object.keys(files).length + others.length - 1;
  out("## DOCUMENT OF FILES AND OTHER TYPES");
  await withStudio(t, doc, files, drawable, "light", async (page, frame) => {
    out("pictures:", await frame.locator(".myst-diagram img").count(), "file diagrams:", await frame.locator(".myst-diagram[data-diagram-file]").count(),
      "states:", await frame.evaluate(() => Array.from(document.querySelectorAll(".myst-mermaid-diagram"), (e) => e.getAttribute("data-render-state")).join(" ")));
    for (let rank = 0; rank < await frame.locator(".myst-diagram img").count(); rank += 1) {
      out(`${labels[rank]}: ${JSON.stringify(await sweep(page, frame, rank))}`);
    }
    const failed = frame.locator(".myst-mermaid-diagram").last();
    await failed.scrollIntoViewIfNeeded();
    const box = await failed.boundingBox();
    const fbox = await (await frame.frameElement()).boundingBox();
    await page.mouse.click(box.x + box.width / 2, box.y + box.height / 2);
    await settle(frame);
    out("failed diagram, after a click: outlines and buttons =", await frame.locator(`${HOVER}, ${PICKED}, ${COMMENT}`).count(), Boolean(fbox));
  });

  }
  // B. Directive form, title, member of a class, copy and export, edit mode.
  const directive = ["# Directive", "", "```{mermaid}", ":align: center", "", "sequenceDiagram", "  title Order flow", "  participant A", "  participant B", "  A->>B: Hello", "```", "",
    fence(["classDiagram", "  class Animal {", "    +int age", "    +bark()", "  }", "  Animal --> Food"]), "", "End.", ""].join("\n");
  out("\n## DIRECTIVE, TITLE, MEMBER, COPY, EXPORT, EDIT MODE");
  await withStudio(t, directive, {}, 2, "light", async (page, frame) => {
    let part = await drawn(frame, 0, "text.sequenceTitle, svg > text");
    if (part) { await click(page, frame, part.point); out("sequence title: offered =", await frame.locator(`${HOVER}, ${PICKED}, ${COMMENT}`).count()); await escape(frame); }
    else out("sequence title: NOT DRAWN");
    part = await drawn(frame, 0, "line.actor-line[data-id=\"A\"]");
    await click(page, frame, part.point);
    out("lifeline of A at its middle: ", JSON.stringify(await rectsOf(frame, PICKED)));
    await escape(frame);

    const before = { copy: await copied(frame), file: await exported(frame) };
    part = await drawn(frame, 0, nodeSel("A"));
    await click(page, frame, part.point);
    out("picked before copy/export:", await frame.locator(PICKED).count());
    const after = { copy: await copied(frame), file: await exported(frame) };
    out("Markdown copy unchanged by a pick:", before.copy === after.copy, "| HTML export unchanged:", before.file === after.file,
      "| export holds overlay attr:", /data-okf-comment-(pick|element|create)/.test(after.file.replace(/<style[\s\S]*?<\/style>/g, "")), "| copy holds overlay attr:", /data-okf-comment-(pick|element|create)/.test(after.copy));
    await escape(frame);

    part = await drawn(frame, 0, arrowSel("m:A>B"));
    await click(page, frame, part.point);
    await frame.click(COMMENT);
    await frame.waitForSelector(BOX);
    await frame.fill(`${BOX} textarea`, "directive message");
    await frame.press(`${BOX} textarea`, "Control+Enter");
    const text = await changed(page, frame, 1);
    await frame.waitForSelector(HIGHLIGHT);
    out("directive: highlights", await frame.locator(HIGHLIGHT).count());
    out(text);
    const commented = { copy: await copied(frame), file: await exported(frame) };
    out("with a stored comment: copy holds overlay attr:", /data-okf-comment-(pick|element|create)/.test(commented.copy),
      "| export holds overlay attr:", /data-okf-comment-(pick|element|create)/.test(commented.file.replace(/<style[\s\S]*?<\/style>/g, "")), "| the only mentions are in <style>:", /<style[\s\S]*?data-okf-comment-(pick|element|create)[\s\S]*?<\/style>/.test(commented.file));

    part = await drawn(frame, 1, "g.node[data-id=\"Animal\"] text[data-id=\"Animal#2\"], g.node[data-id=\"Animal\"] [data-id=\"Animal#2\"]");
    if (part) {
      await click(page, frame, part.point);
      await frame.click(COMMENT);
      await frame.waitForSelector(BOX);
      out("click on the member bark() quotes:", JSON.stringify((await frame.innerText(BOX)).replace(/\s+/g, " ")));
      await frame.locator(`${BOX} button`, { hasText: "Cancel" }).click();
    } else out("member: NOT DRAWN");

    await frame.dispatchEvent("[data-sphinx-preview-edit-toggle]", "click");
    await frame.waitForSelector("[data-sphinx-preview-edit-toggle][data-edit-mode='on']");
    await settle(frame);
    part = await drawn(frame, 1, nodeSel("Food"));
    await click(page, frame, part.point);
    out("edit mode, click on a class: outlines and buttons =", await frame.locator(`${HOVER}, ${PICKED}, ${COMMENT}`).count());
  });

  if (process.argv[2] === "B") return;
  // C. The saved file of the first probe, opened again: every stored target is found.
  const saved = fs.readFileSync(path.join(__dirname, "saved-document-light.md"), "utf8");
  out("\n## REOPEN THE SAVED DOCUMENT");
  await withStudio(t, saved, {}, P.KEYS.length, "light", async (page, frame) => {
    await frame.waitForSelector(HIGHLIGHT);
    await frame.waitForTimeout(1500);
    const found = await frame.evaluate(() => Array.from(document.querySelectorAll("[data-okf-comment-element]"), (e) => e.getAttribute("data-okf-comment-thread")));
    out("threads highlighted:", new Set(found).size, "highlight boxes:", found.length);
    out("'Target not found' on the page:", await frame.evaluate(() => (document.body.innerText.match(/Target not found/g) || []).length));
  });
});
