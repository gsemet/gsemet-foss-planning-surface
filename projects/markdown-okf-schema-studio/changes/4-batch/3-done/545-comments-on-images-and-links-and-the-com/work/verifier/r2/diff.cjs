// What differs between head and base, one case per block: node diff.cjs <head.json> <base.json> [name filter]
"use strict";
const [h, b, f] = process.argv.slice(2);
const base = new Map(require(require("node:path").resolve(b)).map((x) => [x.name, x]));
const view = (x) => x.error || x.refused ? { error: x.error || x.refused } : {
  written: x.written, marks: JSON.stringify(x.marks), dom: x.domSame, px: x.pixelsSame, plain: x.plainSame, visible: x.visible, del: x.deleteBack === true };
let same = 0;
const head = require(require("node:path").resolve(h));
for (const x of head) {
  if (f && !new RegExp(f).test(x.name)) continue;
  const o = base.get(x.name);
  const p = view(x), q = view(o);
  const keys = [...new Set([...Object.keys(p), ...Object.keys(q)])].filter((k) => p[k] !== q[k]);
  if (x.copy !== o.copy) keys.push("copy");
  if (!keys.length) { same++; continue; }
  console.log(`## ${x.name} src=${JSON.stringify(x.source)} sel=${JSON.stringify(x.selected && x.selected.text)}`);
  console.log(`   differs: ${keys.join(",")}`);
  for (const [tag, v, r] of [["H", p, x], ["B", q, o]]) {
    console.log(`   ${tag} ${v.error ? "ERROR " + v.error : `${JSON.stringify(v.written)} marks=${v.marks} dom=${+v.dom} px=${+v.px} plain=${+v.plain} vis=${v.visible} del=${+v.del}`}${keys.includes("copy") ? " copy=" + JSON.stringify(r.copy) : ""}`);
  }
}
console.log(`cases: ${head.length}; identical on both trees: ${same}`);
