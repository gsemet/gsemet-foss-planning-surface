// one line per case: selection, head highlight, base highlight: node compact.cjs <head.json> <base.json>
"use strict";
const [h, b] = process.argv.slice(2);
const base = new Map(require(b).map((x) => [x.name, x]));
const cut = (s) => (s.length > 130 ? s.slice(0, 130) + "~" : s);
const line = (x) => x.error || x.refused ? `ERROR ${x.error || x.refused}`
  : `dom=${x.domSame ? 1 : 0}px=${x.pixelsSame ? 1 : 0}pl=${x.plainSame ? 1 : 0} ${cut(JSON.stringify(x.marks))}`;
for (const x of require(h)) {
  const o = base.get(x.name);
  console.log(`## ${x.name} sel=${JSON.stringify(x.selected && x.selected.text)} img=${x.selected && x.selected.images}`);
  console.log(`   H ${line(x)}`);
  if (o) console.log(`   B ${line(o)}`);
}
