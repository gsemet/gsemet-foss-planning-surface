// usage: node inval.cjs trace.json  -> invalidation reasons per restyle-0 window
const fs = require("fs");
const t = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const ev = Array.isArray(t) ? t : t.traceEvents;
const marks = ev.filter((e) => /perf547:restyle-0/.test(e.name));
console.log(marks.map((m) => m.name + " " + m.ts));
const inp = marks.find((m) => /input/.test(m.name)).ts, end = marks.find((m) => /end/.test(m.name)).ts;
const win = ev.filter((e) => e.ts >= inp && e.ts <= end);
const names = {};
for (const e of win) names[e.name] = (names[e.name] || 0) + 1;
console.log(Object.entries(names).sort((a, b) => b[1] - a[1]).slice(0, 25));
const inv = win.filter((e) => /Invalidat/.test(e.name));
const agg = {};
for (const e of inv) {
  const a = e.args && (e.args.data || e.args);
  const key = [e.name, a.reason, a.extraData, (a.nodeName || "").slice(0, 40), (a.selectorPart||"").slice(0,40)].join(" | ");
  agg[key] = (agg[key] || 0) + 1;
}
console.log(Object.entries(agg).sort((a, b) => b[1] - a[1]).slice(0, 25));
for (const e of win.filter((e) => e.name === "UpdateLayoutTree")) console.log("UpdateLayoutTree", e.dur, JSON.stringify(e.args).slice(0, 300));
