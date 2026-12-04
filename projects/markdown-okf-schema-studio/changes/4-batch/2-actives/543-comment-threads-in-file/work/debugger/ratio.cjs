// CR-543, order O-100 final rule: per edit mode, medians of (a) and (c), the ratio of the time without the file
// write (page + render + threads, per repetition then median) and the verdicts:
//   edit off: (a) elements <= 100; edit on: (a) elements < (c) elements and (a) sum <= 1.30 x (c) sum.
// Usage: node ratio.cjs <label> <rows.jsonl>   (MAXCPU as in figures.cjs, default 0.5)
"use strict";
const fs = require("node:fs");
const [label, file] = process.argv.slice(2);
const every = fs.readFileSync(file, "utf8").trim().split("\n").map(JSON.parse);
const MAXCPU = Number(process.env.MAXCPU || 0.5);
const loaded = new Set(every.filter((r) => r.cpuBusy > MAXCPU).map((r) => `${r.mode}:${r.rep}`));
const rows = every.filter((r) => !loaded.has(`${r.mode}:${r.rep}`));
const median = (v) => {
  const s = [...v].sort((x, y) => x - y);
  return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2;
};
const sum = (r) => r.pageMs + r.renderMs + r.threadsMs;
for (const mode of ["off", "on"]) {
  const a = rows.filter((r) => r.kind === "a" && r.mode === mode);
  const c = rows.filter((r) => r.kind === "c" && r.mode === mode);
  const ea = median(a.map((r) => r.elements)), ec = median(c.map((r) => r.elements));
  const sa = median(a.map(sum)), sc = median(c.map(sum)), w = median(a.map((r) => r.writeMs));
  const swa = median(a.map((r) => sum(r) + r.writeMs));
  const pairs = a.map((r) => [r, c.find((o) => o.rep === r.rep)]).filter(([, o]) => o).map(([r, o]) => sum(r) / sum(o));
  const cpu = every.filter((r) => r.mode === mode).map((r) => r.cpuBusy);
  const v = mode === "off"
    ? `${ea <= 100 ? "PASS" : "FAIL"} (elements ${ea} <= 100)`
    : `${ea < ec && sa <= 1.3 * sc ? "PASS" : "FAIL"} (elements ${ea} < ${ec}: ${ea < ec}; ratio ${(sa / sc).toFixed(2)} <= 1.30: ${sa <= 1.3 * sc})`;
  console.log(`${label} | ${mode} | n=${a.length}/${c.length} | (a) ${ea} el, ${sa.toFixed(0)} ms w/o write, ${swa.toFixed(0)} ms with write, write ${w.toFixed(0)} ms | (c) ${ec} el, ${sc.toFixed(0)} ms | ratio ${(sa / sc).toFixed(2)} (same-rep ${Math.min(...pairs).toFixed(2)} to ${Math.max(...pairs).toFixed(2)}, median ${median(pairs).toFixed(2)}); with write ${(swa / sc).toFixed(2)} | cpu ${Math.min(...cpu)} to ${Math.max(...cpu)} | ${v}`);
}
