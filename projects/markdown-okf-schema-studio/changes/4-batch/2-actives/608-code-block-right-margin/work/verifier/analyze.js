// Judges probe-base.json and probe-head.json against the specification of CR-608.
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const dir = __dirname;
const { head, base } = Object.fromEntries(["head", "base"].map((l) => [l, JSON.parse(fs.readFileSync(path.join(dir, `probe-${l}.json`)))]));
const key = (r) => [r.dark, r.numbers, r.theme, r.mode, r.at, r.position].join("/");

for (const report of [base, head]) {
  const rows = report.matrix.filter((r) => r.kind !== "other");
  const scrolls = rows.filter((r) => r.scrollWidth > r.clientWidth);
  const gapShort = scrolls.filter((r) => r.drawnGap < r.em - 1);
  const ends = scrolls.filter((r) => r.position === "end");
  const endGap = ends.map((r) => r.innerRight - r.textRight);
  const by = (list) => [...new Set(list.map((r) => `${r.mode}:${r.kind}`))].length;
  console.log(`\n== ${report.label} (Chromium ${report.version})`);
  console.log(`readings ${rows.length}, of scrolling blocks ${scrolls.length}; kinds: ${[...new Set(rows.map((r) => r.kind))].join(",")}`);
  console.log(`something drawn within 1em of the right border: ${gapShort.length} readings (${by(gapShort)} mode:kind)`);
  console.log(`smallest drawn gap over scrolling readings: ${Math.min(...scrolls.map((r) => r.drawnGap))} px (em ${rows[0].em})`);
  if (endGap.length) console.log(`end of scroll, text to border: min ${Math.min(...endGap).toFixed(2)} max ${Math.max(...endGap).toFixed(2)} px over ${endGap.length} readings`);
  console.log(`page scrolls sideways: ${rows.filter((r) => r.pageOverflow > 0).length}; wrapped lines: ${rows.filter((r) => r.lineHeights.some((h) => Math.abs(h - r.lineHeight) > 1)).length}`);
  console.log(`pre display: ${[...new Set(report.matrix.map((r) => `${r.kind === "other" ? "other " : ""}${r.display}`))].join(" | ")}`);
  console.log(`pre children: ${[...new Set(report.matrix.flatMap((r) => r.children))].join(" | ")}`);
  console.log(`bar+borders: ${[...new Set(scrolls.map((r) => r.barAndBorders))].join(",")} (scrolling)`);
}

console.log("\n== end of scroll, worst gap per mode (head)");
for (const mode of ["margin", "auto", "full"]) {
  const rows = head.matrix.filter((r) => r.mode === mode && r.position === "end" && r.scrollWidth > r.clientWidth && r.kind !== "other");
  const gaps = rows.map((r) => r.innerRight - r.textRight);
  console.log(`${mode}: ${rows.length} readings, ${Math.min(...gaps).toFixed(2)}..${Math.max(...gaps).toFixed(2)} px`);
}

const baseBy = new Map(base.matrix.map((r) => [key(r), r]));
const moved = { x: 0, y: 0, w: 0, h: 0 };
const examples = {};
for (const r of head.matrix) {
  if (r.position !== "start") continue;
  const b = baseBy.get(key(r));
  for (const k of ["x", "y", "w", "h"]) {
    if (Math.abs(r.box[k] - b.box[k]) > 0.6) {
      moved[k] += 1;
      (examples[`${k} ${r.mode}`] ||= new Set()).add(`${r.kind} ${(r.box[k] - b.box[k]).toFixed(1)}`);
    }
  }
}
console.log("\n== outer box head vs base (count of differing readings at scroll start)", JSON.stringify(moved));
for (const [k, v] of Object.entries(examples)) console.log(`${k}: ${[...v].slice(0, 14).join("; ")}`);

console.log("\n== fit (head vs base)");
for (const [i, set] of head.fit.entries()) {
  for (const [j, run] of set.runs.entries()) {
    const old = base.fit[i].runs[j];
    const room = (r) => r.clientWidth - r.lead - r.em;
    const wrong = run.rows.filter((r) => (r.scrollWidth > r.clientWidth) !== (r.line > room(r) + 0.5) && Math.abs(r.line - room(r)) > 1);
    const first = run.rows.find((r) => r.scrollWidth > r.clientWidth);
    const firstOld = old.rows.find((r) => r.scrollWidth > r.clientWidth);
    console.log(`numbers=${set.numbers} ${run.mode} pane ${run.pane}: scroll differs from "line wider than room between margins": ${wrong.length}; first scrolling line head ${first ? first.chars : "none"} base ${firstOld ? firstOld.chars : "none"}; page overflow ${run.rows.filter((r) => r.pageOverflow > 0).length}`);
    const sample = run.rows.map((r, n) => ({ r, o: old.rows[n] })).filter(({ r, o }) => Math.abs(r.width - o.width) > 0.5 || (r.scrollWidth > r.clientWidth) !== (o.scrollWidth > o.clientWidth));
    for (const { r, o } of sample.slice(0, 4)) {
      console.log(`    ${r.chars} chars: line ${r.line.toFixed(1)} lead ${r.lead.toFixed(1)}; width ${o.width.toFixed(1)}->${r.width.toFixed(1)}; scroll/client ${o.scrollWidth}/${o.clientWidth}->${r.scrollWidth}/${r.clientWidth}`);
    }
    console.log(`    changed blocks: ${sample.length}`);
  }
}

console.log("\n== features");
for (const l of [base, head]) console.log(l.label, JSON.stringify(l.features, (k, v) => (typeof v === "number" ? Math.round(v * 100) / 100 : v)));

console.log("\n== 1100 px pane");
for (const l of [base, head]) {
  for (const mode of ["margin", "auto", "full"]) {
    const rows = l.wide.filter((r) => r.mode === mode && r.kind !== "other" && r.scrollWidth > r.clientWidth);
    const ends = rows.filter((r) => r.position === "end").map((r) => r.innerRight - r.textRight);
    console.log(`${l.label} ${mode}: scrolling readings ${rows.length}; drawn within 1em: ${rows.filter((r) => r.drawnGap < r.em - 1).length}; end gap ${Math.min(...ends).toFixed(2)}..${Math.max(...ends).toFixed(2)}; page overflow ${l.wide.filter((r) => r.mode === mode && r.pageOverflow > 0).length}; widths ${[...new Set(l.wide.filter((r) => r.mode === mode).map((r) => Math.round(r.box.w)))].join(",")}`);
  }
}
console.log("\n== blocks left out of the margin");
for (const l of [base, head]) console.log(l.label, JSON.stringify(l.excluded));

const { readPng } = require(path.join(process.cwd(), "out/test/page/pngPixels"));
console.log("\n== left 60 px of the block at scroll start (inset, line numbers), base against head");
for (let at = 0; at < 3; at += 1) {
  const [a, b] = ["base", "head"].map((l) => readPng(fs.readFileSync(path.join(dir, `left-${l}-${at}.png`))));
  const same = a.width === b.width && a.height === b.height && JSON.stringify(a) === JSON.stringify(b);
  console.log(`block ${at}: ${a.width}x${a.height} and ${b.width}x${b.height}, identical pixels: ${same}`);
}
