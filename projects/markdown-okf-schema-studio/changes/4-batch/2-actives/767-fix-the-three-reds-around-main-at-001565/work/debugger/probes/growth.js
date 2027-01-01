// Probe for CR-767 red 2: how the time of tying "many pages" grows with its size, and what of it is
// garbage collection. Reads the compiled modules of a worktree; writes nothing.
//   node --expose-gc growth.js <worktree> [JAR|built-in] [runs] [maxSize]
"use strict";
const path = require("node:path");
const { PerformanceObserver, performance } = require("node:perf_hooks");

const [root, program = "JAR", runsText = "15", maxText = "131072"] = process.argv.slice(2);
const from = (name) => require(path.join(root, "out", "src", name));
const { readPlantUml } = from("core/comments/plantUmlSource.js");
const { tiePlantUml } = from("page/modules/plantUmlTie.js");

const how = program === "JAR" ? { builtin: false, doubtedRows: "" } : { builtin: true, includedTexts: ["class Other"] };
const area = { x: 0, y: 0, width: 10, height: 10 };
const upTo = (size, one) => Array.from({ length: size }, (_, index) => one(index));

// The same input as `pages` of test/page/plantUmlTieCost.test.ts.
function pages(size) {
  const source = ["@startuml", "!include other.puml", "A -> A : x",
    ...upTo(size, (index) => `newpage\nbox\nparticipant C${index}\nend box`), "@enduml"].join("\n");
  const listed = readPlantUml(source).shape;
  const heads = listed.boxes.map((box, index) =>
    ({ uid: box.path, name: box.path, row: box.row, area: { ...area, x: index * 20 }, tail: false }));
  const frames = listed.frames.map((_, index) => ({ area: { ...area, x: index * 20 + 15, width: 20 }, title: "" }));
  return { drawing: { family: "sequence", heads, frames, messages: [], nodes: [], links: [] }, listed };
}

const gcs = [];
new PerformanceObserver((list) => gcs.push(...list.getEntries())).observe({ entryTypes: ["gc"] });
const turn = () => new Promise((done) => setTimeout(done, 20));

async function main() {
  console.log(`program=${program} node=${process.version} forced-gc=${typeof global.gc === "function"}`);
  console.log("size | min ms | median ms | min ns/unit | runs with a gc | min ms without any gc | gc ms per run (mean)");
  for (let size = 2048; size <= Number(maxText); size *= 2) {
    const { drawing, listed } = pages(size);
    const spans = [];
    for (let run = 0; run < Number(runsText); run += 1) {
      if (global.gc) global.gc();
      const start = performance.now();
      tiePlantUml(drawing, listed, how);
      spans.push([start, performance.now()]);
    }
    await turn();
    const times = spans.map(([a, b]) => b - a);
    const inside = spans.map(([a, b]) => gcs.filter((g) => g.startTime >= a && g.startTime < b).reduce((s, g) => s + g.duration, 0));
    const clean = times.filter((_, index) => inside[index] === 0);
    const sorted = [...times].sort((a, b) => a - b);
    console.log([size, sorted[0].toFixed(1), sorted[sorted.length >> 1].toFixed(1), (sorted[0] * 1e6 / size).toFixed(0),
      `${inside.filter((ms) => ms > 0).length}/${times.length}`,
      clean.length ? Math.min(...clean).toFixed(1) : "-",
      (inside.reduce((s, ms) => s + ms, 0) / times.length).toFixed(1)].join(" | "));
    gcs.length = 0;
  }
}
main();
