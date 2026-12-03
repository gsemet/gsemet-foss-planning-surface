// CR-543, order O-94: medians, ranges and condition verdicts of the rows written by live.cjs.
// Usage: node figures.cjs <rows.jsonl> [more.jsonl ...]
// A (edit mode, repetition) group is left out whole when one of its rows saw more than MAXCPU (default 0.5) of all
// processors busy: other work on the machine. MAXCPU=1 keeps every row.
"use strict";
const fs = require("node:fs");

const every = process.argv.slice(2).flatMap((f) => fs.readFileSync(f, "utf8").trim().split("\n").map(JSON.parse));
const MAXCPU = Number(process.env.MAXCPU || 0.5);
const group = (r) => `${r.mode}:${r.rep}`;
const loaded = new Set(every.filter((r) => r.cpuBusy > MAXCPU).map(group));
const rows = every.filter((r) => !loaded.has(group(r)));
const median = (v) => {
  const s = [...v].sort((a, b) => a - b);
  return s.length % 2 ? s[(s.length - 1) / 2] : (s[s.length / 2 - 1] + s[s.length / 2]) / 2;
};
const stat = (v, digits = 0) => `${median(v).toFixed(digits)} (${Math.min(...v).toFixed(digits)} to ${Math.max(...v).toFixed(digits)})`;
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

const widths = [...new Set(every.map((r) => `width=${r.width} git=${r.git}`))];
console.log(`${rows.length} of ${every.length} rows kept (MAXCPU ${MAXCPU}); ${widths.join(", ")}; median (min to max)`);
console.log(`left out (mode:repetition): ${[...loaded].join(" ") || "none"}`);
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
  console.log(`  ${value <= limit ? "PASS" : "FAIL"}  ${label}: ${value.toFixed(unit ? 1 : 0)}${unit} against ${limit.toFixed(unit ? 1 : 0)}${unit}`);
const m = (kind, mode, name) => median(pick(kind, mode).map(metrics[name]));
if (pick("a", "off").length) {
  verdict(`edit off, (a) elements <= 100 (highest run ${Math.max(...pick("a", "off").map(metrics.elements))})`, m("a", "off", "elements"), 100, "");
}
for (const mode of ["on", "off"]) {
  if (!pick("a", mode).length || !pick("c", mode).length) continue;
  // The condition names edit mode on; edit mode off is printed for information.
  const tag = mode === "on" ? "edit on" : "(info) edit off";
  verdict(`${tag}, (a) elements <= (c) elements`, m("a", mode, "elements"), m("c", mode, "elements"), "");
  for (const name of ["page ms", "host render ms", "SUM page+render+threads ms", "SUM with write ms"]) {
    const pairs = pick("a", mode).map((r) => [r, pick("c", mode).find((o) => o.rep === r.rep)]).filter(([, o]) => o);
    const differences = pairs.map(([r, o]) => metrics[name](r) - metrics[name](o));
    verdict(`${tag}, (a) <= (c), ${name} [same repetition (a)-(c): ${stat(differences, 1)}; (a) <= (c) in ${differences.filter((d) => d <= 0).length} of ${differences.length}]`,
      m("a", mode, name), m("c", mode, name), " ms");
  }
}

console.log("\nevery row (rep mode case elements page-ms render-ms threads-ms write-ms cpu-busy; x = left out above)");
for (const r of every) {
  console.log(`  ${String(r.rep).padStart(2)} ${r.mode.padEnd(3)} ${r.kind.padEnd(5)} ${String(r.elements).padStart(6)} ${r.pageMs.toFixed(1).padStart(7)} ${r.renderMs.toFixed(1).padStart(7)} ${r.threadsMs.toFixed(1).padStart(6)} ${r.writeMs.toFixed(1).padStart(7)} ${r.cpuBusy.toFixed(2)}${loaded.has(group(r)) ? " x" : ""}`);
}
