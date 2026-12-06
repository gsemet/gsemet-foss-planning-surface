// One line per case, head and main: widened (a marker on a line of its own) or inline, the written text,
// whether a plain reader shows markers, and what the highlight holds. node table.cjs <results prefix>
"use strict";
const path = require("node:path");
const prefix = path.resolve(process.argv[2]);
const head = require(`${prefix}-head.json`);
const base = new Map(require(`${prefix}-base.json`).map((x) => [x.name, x]));
const show = (r) => r.error || r.refused ? `ERROR ${r.error || r.refused}`
  : `${/(^|\n)[> ]*\{[SE]\}(\n|$)/.test(r.written) ? "WIDE" : "inline"} vis=${r.visible} dom=${+r.domSame} ${JSON.stringify(r.written)} marks=${JSON.stringify(r.marks).slice(0, 110)}`;
for (const x of head) {
  const o = base.get(x.name);
  const same = x.written === o.written && JSON.stringify(x.marks) === JSON.stringify(o.marks) && x.visible === o.visible;
  console.log(`${x.name} H ${show(x)}`);
  if (!same) console.log(`${" ".repeat(x.name.length)} B ${show(o)}`);
}
