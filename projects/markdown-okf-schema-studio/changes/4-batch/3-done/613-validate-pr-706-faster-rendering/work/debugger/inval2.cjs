const fs = require("fs");
const t = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const ev = Array.isArray(t) ? t : t.traceEvents;
const inp = ev.find((m) => m.name === "perf547:restyle-0:input").ts, end = ev.find((m) => m.name === "perf547:restyle-0:end").ts;
const win = ev.filter((e) => e.ts >= inp && e.ts <= end);
const big = win.filter((e) => e.name === "UpdateLayoutTree" && (e.args.elementCount || 0) > 1000)[0];
console.log("BIG", big && big.ts, big && big.dur);
// events just before big on same thread
const before = win.filter((e) => e.tid === big.tid && e.ts < big.ts && e.ts > big.ts - 300000 && /Invalidation|FunctionCall|ScheduleStyle/.test(e.name));
const agg = {};
for (const e of before) {
  const d = (e.args && e.args.data) || {};
  const st = (d.stackTrace || []).slice(0, 4).map((f) => f.functionName + ":" + f.lineNumber + ":" + f.columnNumber + " " + String(f.url||"").split("/").pop()).join(" < ");
  const k = [e.name, d.reason, d.nodeName ? d.nodeName.slice(0,30) : "", d.invalidationSet ? "set" : "", d.changedAttribute||d.changedClass||d.changedId||"", d.selectorPart||"", st].join(" | ");
  agg[k] = (agg[k] || 0) + 1;
}
console.log(Object.entries(agg).sort((a, b) => b[1] - a[1]).slice(0, 30).map(([k, v]) => v + "  " + k).join("\n"));
const tds = win.filter((e) => e.name === "ScheduleStyleInvalidationTracking" && e.args.data.nodeName === "TD").slice(0, 2);
console.log(JSON.stringify(tds, null, 1).slice(0, 2500));
