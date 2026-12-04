// CR-543 round 5 (A4): what the file-write part of a comment save is made of, step by step, on the
// perf547 document. Replays the steps of handleCreate and planNewThread (src/session/features/
// comments.ts, src/core/comments/inFilePlacement.ts) on the compiled tree (out/) and times each one.
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r5-write-steps.cjs <worktree> [repetitions]
// Reads the project only; writes nothing.
"use strict";
const path = require("node:path");
const { createRequire } = require("node:module");
const WT = path.resolve(process.argv[2]);
const REPS = Number(process.argv[3] ?? 12);
const req = createRequire(path.join(WT, "package.json"));
const out = (p) => require(path.join(WT, "out", p));
const MarkdownIt = req("markdown-it");
const { perf547Document, PERF547_FILE } = out("test/probe/perf547Document.js");
const { planNewThread } = out("src/core/comments/inFilePlacement.js");
const { readThreadSource, topLevelBlocks } = out("src/core/comments/inFileSource.js");
const { planCreate } = out("src/core/comments/inFileThreads.js");
const { scanSource } = out("src/core/mapping/rawCopyScan.js");
const { buildLineTable } = out("src/core/mapping/rawCopyAlignment.js");
const { applyTextEdits } = out("src/core/edits/textEdit.js");
const { renderMyst } = out("src/core/render/mystRenderer.js");

const doc = perf547Document()[PERF547_FILE];
const median = (xs) => { const s = [...xs].sort((a, b) => a - b); return s[Math.floor(s.length / 2)]; };
const thread = (n) => ({ id: `t_${String(n).padStart(8, "0")}`, resolved: false,
  comments: [{ id: `c_${String(n).padStart(8, "0")}`, author: "Ada", createdAt: "2026-12-04T10:00:00.000Z", body: "Why?" }] });

async function timed(times, name, run) {
  const t0 = performance.now();
  const value = await run();
  (times[name] ??= []).push(performance.now() - t0);
  return value;
}

(async () => {
  const md = new MarkdownIt({ html: true });
  const times = {};
  for (let rep = 0; rep <= REPS; rep += 1) {
    // A fresh text each time (one character differs), so no cache holds it.
    const source = doc.replace("marker1alpha", `marker1alpha${"x".repeat(rep + 1)}`);
    const word = `marker${(rep % 20) + 2}alpha`;
    const at = source.indexOf(word);
    const run = {};
    await timed(run, "total planNewThread (host count check included)", async () => {
      await readThreadSource(source);
      return planNewThread(source, { kind: "offsets", start: at, end: at + word.length }, thread(rep));
    });
    // The same steps one by one, on another fresh text.
    const text = source.replace("marker1alpha", "marker1alphay");
    const step = {};
    await timed(step, "1 thread read of the text (host count check, cold)", () => readThreadSource(text));
    await timed(step, "2 line scan and line table", () => { scanSource(text); buildLineTable(text); });
    await timed(step, "3 top-level blocks", () => topLevelBlocks(text));
    const { seen } = await timed(step, "4 thread read again (planner, cached)", () => readThreadSource(text));
    const blocks = await topLevelBlocks(text);
    const block = blocks.filter((b) => b.line <= scanSource(text).lines.findIndex((l) => l.end >= at)).pop();
    const edits = await timed(step, "5 marker edits and their text", () => {
      const e = planCreate(text, seen, { start: { kind: "inline", offset: at }, end: { kind: "inline", offset: at + word.length }, after: block.endLine }, thread(rep));
      return e;
    });
    const after = applyTextEdits(text, edits);
    await timed(step, "6 plain reader check (markdown-it, before and after)", () => { md.render(text); md.render(after); });
    await timed(step, "7 thread read of the written text", () => readThreadSource(after));
    await timed(step, "8 Studio render check (renderMyst, before and after)", async () => { await renderMyst(text); await renderMyst(after); });
    if (rep === 0) continue; // warm-up
    for (const [name, list] of Object.entries({ ...run, ...step })) (times[name] ??= []).push(list[0]);
  }
  let sum = 0;
  for (const [name, list] of Object.entries(times)) {
    const m = median(list);
    if (!name.startsWith("total")) sum += m;
    console.log(`${name.padEnd(56)} median ${m.toFixed(1).padStart(6)} ms  (${Math.min(...list).toFixed(1)}-${Math.max(...list).toFixed(1)}), n=${list.length}`);
  }
  console.log(`${"sum of steps 1-8".padEnd(56)}        ${sum.toFixed(1).padStart(6)} ms`);
  console.log(`document: ${doc.length} characters, ${doc.split("\n").length} lines`);
})().catch((error) => { console.error(error); process.exit(1); });
