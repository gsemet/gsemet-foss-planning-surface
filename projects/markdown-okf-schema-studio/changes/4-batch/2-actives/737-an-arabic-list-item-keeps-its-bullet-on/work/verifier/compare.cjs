// Prints the comparison of probe-out/before.json and after.json.
"use strict";
const path = require("node:path");
const read = (tag) => require(path.join(__dirname, "probe-out", `${tag}.json`));
const before = read("before");
const after = read("after");
const r = (n) => Math.round(n * 10) / 10;
for (const key of Object.keys(after)) {
  const a = after[key];
  const b = before[key];
  console.log(`== ${key} items=${a.items.length} scroll ${a.docScrollWidth}/${a.docClientWidth} (before ${b?.docScrollWidth}/${b?.docClientWidth}) rightMost=${r(a.rightMost)} column=${a.column.map(r)} scrollers=${a.scrollers.join(",") || "none"}`
    + (b ? ` samePicture=${a.picture === b.picture}` : "") + (a.listPicture ? ` sameListPicture=${a.listPicture === b.listPicture}` : ""));
  a.items.forEach((item, i) => {
    const old = b?.items[i];
    const side = item.inkRight > 3 && item.inkLeft === 0 ? "R" : item.inkLeft > 3 && item.inkRight === 0 ? "L" : `?(${item.inkLeft}/${item.inkRight})`;
    const oldSide = !old ? "-" : old.inkRight > 3 && old.inkLeft === 0 ? "R" : old.inkLeft > 3 && old.inkRight === 0 ? "L" : `?(${old.inkLeft}/${old.inkRight})`;
    const control = item.control ? ` box=${item.control.map(r)}` : "";
    const moved = old && item.dir === "ltr" ? ` dLeft=${r(item.left - old.left)} dTextLeft=${r(item.textLeft - old.textLeft)} dTop=${r(item.top - old.top)} dRight=${r(item.right - old.right)}` : "";
    console.log(`  ${item.dir} mark=${side} was=${oldSide} box=[${r(item.left)},${r(item.right)}] text=[${r(item.textLeft)},${r(item.textRight)}]${control}${moved} | ${item.text}`);
  });
}
