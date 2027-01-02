// Probe for CR-767 red 2: the assertLinearTime of the worktree ("old") beside the proposed one
// ("new", four readings of the quarter in one timing). Writes nothing.
//   node helper.js <worktree> real <rounds>   both helpers on "many pages", built-in and JAR
//   node helper.js <worktree> fake            both on a simulated time-sliced core (deterministic)
//   node helper.js <worktree> square <rounds> the new helper on a quadratic reading: must fail
"use strict";
const path = require("node:path");
const assert = require("node:assert/strict");

const [root, mode, roundsText = "8"] = process.argv.slice(2);
const from = (name) => require(path.join(root, "out", name));

const SHORT_MS = 100, LARGEST = 65536, MOST = 9, AGAIN = 8, PARTS = 4;

function proposed(make, read, now = () => Number(process.hrtime.bigint()) / 1e6) {
  const timed = (input, times) => {
    const start = now();
    for (let turn = 0; turn < times; turn += 1) read(input);
    return now() - start;
  };
  let half, quarter;
  for (let size = 16; size <= LARGEST; size *= 2) {
    const input = make(size);
    let full = Infinity;
    for (let turn = 0; turn < 3; turn += 1) full = Math.min(full, timed(input, 1));
    let parts = full >= SHORT_MS && quarter !== undefined ? timed(quarter, PARTS) : 0;
    const tooLong = () => full >= SHORT_MS && full * PARTS >= parts * MOST;
    for (let turn = 0; turn < AGAIN && tooLong(); turn += 1) {
      if (quarter !== undefined) parts = Math.min(parts, timed(quarter, PARTS));
      full = Math.min(full, timed(input, 1));
    }
    assert.ok(!tooLong(), `${full.toFixed(0)} ms at size ${size}, ${parts.toFixed(0)} ms for four readings at a quarter of it`);
    quarter = half;
    half = input;
  }
}

/** The helper as it is, with its clock replaced. */
function current(make, read, now) {
  const { assertLinearTime } = from("test/shared/readingGrowth.js");
  if (!now) return assertLinearTime(make, read);
  const real = process.hrtime.bigint;
  process.hrtime.bigint = () => BigInt(Math.round(now() * 1e6));
  try {
    return assertLinearTime(make, read);
  } finally {
    process.hrtime.bigint = real;
  }
}

const attempt = (run) => {
  try {
    run();
    return "pass";
  } catch (error) {
    return `FAIL ${error.message}`;
  }
};

/** A core that this reading shares with two others: after each slice it runs, it waits for theirs. */
function sliced(msPerSize) {
  let clock = 0, used = 0;
  const SLICE = 20;
  const read = (size) => {
    let left = size * msPerSize(size);
    while (left > 0) {
      const run = Math.min(left, SLICE - used);
      clock += run; used += run; left -= run;
      if (used >= SLICE) { clock += 2 * SLICE; used = 0; }
    }
  };
  return { read, now: () => clock };
}

function real(rounds) {
  const { readPlantUml } = from("src/core/comments/plantUmlSource.js");
  const { tiePlantUml } = from("src/page/modules/plantUmlTie.js");
  const area = { x: 0, y: 0, width: 10, height: 10 };
  const upTo = (size, one) => Array.from({ length: size }, (_, index) => one(index));
  const pages = (size) => {
    const source = ["@startuml", "!include other.puml", "A -> A : x",
      ...upTo(size, (index) => `newpage\nbox\nparticipant C${index}\nend box`), "@enduml"].join("\n");
    const listed = readPlantUml(source).shape;
    const heads = listed.boxes.map((box, index) =>
      ({ uid: box.path, name: box.path, row: box.row, area: { ...area, x: index * 20 }, tail: false }));
    const frames = listed.frames.map((_, index) => ({ area: { ...area, x: index * 20 + 15, width: 20 }, title: "" }));
    return { drawing: { family: "sequence", heads, frames, messages: [], nodes: [], links: [] }, listed };
  };
  const programs = [["built-in", { builtin: true, includedTexts: ["class Other"] }], ["JAR", { builtin: false, doubtedRows: "" }]];
  const failed = { old: 0, new: 0 };
  for (let round = 1; round <= rounds; round += 1) {
    for (const [name, how] of programs) {
      for (const [which, helper] of [["old", current], ["new", proposed]]) {
        const result = attempt(() => helper(pages, ({ drawing, listed }) => tiePlantUml(drawing, listed, how)));
        if (result !== "pass") failed[which] += 1;
        console.log(`${round} ${name} ${which}: ${result}`);
      }
    }
  }
  console.log(`failed of ${rounds * programs.length}: old ${failed.old}, new ${failed.new}`);
}

if (mode === "real") real(Number(roundsText));
if (mode === "fake") {
  for (const [name, cost] of [["linear", () => 0.002], ["quadratic", (size) => size * 2e-7]]) {
    for (const [which, helper] of [["old", current], ["new", proposed]]) {
      const { read, now } = sliced(cost);
      console.log(`fake ${name} ${which}: ${attempt(() => helper((size) => size, read, now))}`);
    }
  }
}
if (mode === "square") {
  // A reading that does go back over its input: one pass and, for each item, a scan of all before it.
  const read = (items) => { let seen = 0; for (let i = 0; i < items.length; i += 1) for (let j = 0; j < i; j += 4) seen += items[j]; return seen; };
  for (let round = 1; round <= Number(roundsText); round += 1) {
    console.log(`${round} quadratic new: ${attempt(() => proposed((size) => new Array(size).fill(1), read))}`);
  }
}
