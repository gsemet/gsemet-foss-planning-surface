// CR-543, order O-94: medians, ranges and condition verdicts of the rows written by live.cjs.
// Usage: node figures.cjs <rows.jsonl> [more.jsonl ...]
"use strict";
const fs = require("node:fs");

const rows = process.argv.slice(2).flatMap((f) => fs.readFileSync(f, "utf8").trim().split("\n").map(JSON.parse));
const median = (v) => {
  const s = [...v].sort((a, b) => a - b);
  return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2;
};
const stat = (v, digits = 0) => `${median(v).toFixed(digits)} (${Math.min(...v).toFixed(digits)}-${Math.max(...v).toFixed(digits)})`;
const metrics = {
  elements: (r) => r.elements,
  "page ms": (r) => r.pageMs,
  "of which style ms": (r) => r.styleMs,
  "of which layout ms": (r) => r.layoutMs,
  "host render ms": (r) => r.renderMs,
  "host threads ms": (r) => r.threadsMs,
  "SUM page+render+threads ms": (r) => r.pageMs + r.renderMs + r.threadsMs,
  "host write ms (apart)": (r) => r.writeMs,
  "SUM with write ms": (r) => r.pageMs + r.renderMs + r.threadsMs + r.writeMs,
  "cpu busy share": (r) => r.cpuBusy,
};
const names = { a: "(a) save, head", b: "(b) save, origin/main", c: "(c) word edit, origin/main",
  chead: "(info) word edit, head", idle: "(info) nothing, head" };
const pick = (kind, mode) => rows.filter((r) => r.kind === kind && r.mode === mode);

const widths = [...new Set(rows.map((r) => `width=${r.width} git=${r.git}`))];
console.log(`${rows.length} rows; ${widths.join(", ")}; median (min-max)`);
for (const mode of ["off", "on"]) {
  console.log(`\nedit mode ${mode}`);
  for (const kind of Object.keys(names)) {
    const set = pick(kind, mode);
    if (!set.length) continue;
    console.log(`  ${names[kind]}, n=${set.length}`);
    for (const [label, of] of Object.entries(metrics)) {
      console.log(`    ${label.padEnd(28)} ${stat(set.map(of), label === "elements" ? 0 : label.startsWith("cpu") ? 2 : 1)}`);
    }
    const by = {};
    for (const r of set) for (const k of Object.keys(r.byMessage)) by[k] = 0;
    for (const k of Object.keys(by)) by[k] = median(set.map((r) => r.byMessage[k] ?? 0));
    console.log(`    elements by last message     ${JSON.stringify(by)}`);
  }
}

console.log("\nconditions (judged on medians)");
const verdict = (label, value, limit, unit) =>
  console.log(`  ${value <= limit ? "PASS" : "FAIL"}  ${label}: ${value.toFixed(unit ? 1 : 0)} ${unit} against ${limit.toFixed(unit ? 1 : 0)} ${unit}`);
const m = (kind, mode, name) => median(pick(kind, mode).map(metrics[name]));
if (pick("a", "off").length) verdict("edit off, (a) elements <= 100 (worst run " + Math.max(...pick("a", "off").map(metrics.elements)) + ")", m("a", "off", "elements"), 100, "");
if (pick("a", "on").length && pick("c", "on").length) {
  verdict("edit on, (a) elements <= (c) elements", m("a", "on", "elements"), m("c", "on", "elements"), "");
  for (const name of ["page ms", "host render ms", "SUM page+render+threads ms", "SUM with write ms"]) {
    const a = pick("a", "on");
    const c = pick("c", "on");
    const pairs = a.map((r) => [r, c.find((o) => o.rep === r.rep)]).filter(([, o]) => o);
    const differences = pairs.map(([r, o]) => metrics[name](r) - metrics[name](o));
    verdict(`edit on, (a) <= (c), ${name} [same-repetition (a)-(c): ${stat(differences, 1)}; (a) <= (c) in ${differences.filter((d) => d <= 0).length} of ${differences.length}]`,
      m("a", "on", name), m("c", "on", name), "ms");
  }
}
console.log("\nrows (rep mode case elements page render threads write cpu)");
for (const r of rows) {
  console.log(`  ${r.rep} ${r.mode.padEnd(3)} ${r.kind.padEnd(5)} ${String(r.elements).padStart(6)} ${r.pageMs.toFixed(1).padStart(7)} ${r.renderMs.toFixed(1).padStart(7)} ${r.threadsMs.toFixed(1).padStart(6)} ${r.writeMs.toFixed(1).padStart(7)} ${r.cpuBusy.toFixed(2)}`);
}
