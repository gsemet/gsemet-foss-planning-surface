// CR-543 round 4: the host's write time of one comment on the perf547 document, and the thread read
// that follows it, measured on the compiled tree of a worktree (out/).
// Usage: node --import file:///<wt>/scripts/register-myst-patches.mjs r4-write-time.cjs <worktree> [repetitions]
// "write" = what handleCreate does on the host: readThreadSource(source) (the thread count check),
// planNewThread on a paragraph selection, applyTextEdits. "read" = postedDocumentThreads of the text
// after the write (the thread read of the post that follows the render). Reads the project only.
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const REPS = Number(process.argv[3] ?? 12);
const out = (p) => require(path.join(WT, "out", p));
const { perf547Document, PERF547_FILE } = out("test/probe/perf547Document.js");
const { planNewThread } = out("src/core/comments/inFilePlacement.js");
const { readThreadSource } = out("src/core/comments/inFileSource.js");
const { postedDocumentThreads } = out("src/session/features/documentComments.js");
const { applyTextEdits } = out("src/core/edits/textEdit.js");

const doc = perf547Document()[PERF547_FILE];
const comment = (n) => ({ id: `c_${String(n).padStart(8, "0")}`, author: "Ada", createdAt: "2026-12-04T10:00:00.000Z", body: "Why?" });

async function write(source, word, n) {
  const at = source.indexOf(word);
  if (at < 0) throw new Error(`no ${word}`);
  const t0 = performance.now();
  await readThreadSource(source);
  const placed = await planNewThread(source, { kind: "offsets", start: at, end: at + word.length },
    { id: `t_${String(n).padStart(8, "0")}`, resolved: false, comments: [comment(n)] });
  if (!placed.edits) throw new Error(`refused ${word}: ${placed.refused}`);
  const after = applyTextEdits(source, placed.edits);
  const t1 = performance.now();
  const threads = await postedDocumentThreads(after);
  const t2 = performance.now();
  return { after, writeMs: t1 - t0, readMs: t2 - t1, threads: threads.length };
}

const median = (xs) => { const s = [...xs].sort((a, b) => a - b); return s[Math.floor(s.length / 2)]; };

(async () => {
  await write(doc, "marker1alpha", 0); // warm-up
  const rows = { first: [], second: [], cell: [] };
  for (let rep = 1; rep <= REPS; rep += 1) {
    const one = await write(doc, `marker${(rep % 20) + 2}alpha`, rep * 10);
    rows.first.push(one);
    const two = await write(one.after, `marker${((rep + 7) % 20) + 2}alpha`, rep * 10 + 1);
    rows.second.push(two);
    let cell;
    try { cell = await write(two.after, `cell${(rep % 20) + 2}x1`, rep * 10 + 2); } catch (error) { cell = { writeMs: NaN, readMs: NaN, threads: String(error.message) }; }
    rows.cell.push(cell);
  }
  for (const [name, list] of Object.entries(rows)) {
    const w = list.map((r) => r.writeMs);
    const r = list.map((x) => x.readMs);
    console.log(`${name.padEnd(7)} write median ${median(w).toFixed(1)} ms (${Math.min(...w).toFixed(1)}-${Math.max(...w).toFixed(1)}), `
      + `read median ${median(r).toFixed(2)} ms (${Math.min(...r).toFixed(2)}-${Math.max(...r).toFixed(2)}), threads ${list[0].threads}, n=${list.length}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
