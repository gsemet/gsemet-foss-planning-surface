// Reads every report.json of the sets and counts, per set: states and messages, light/dark and
// preview/export differences, and any figure that ended rendered with an engine message.
// Usage: node summary.cjs <scratch dir> <set>...
const fs = require("node:fs");
const path = require("node:path");
const [dir, ...sets] = process.argv.slice(2);
let figures = 0;
for (const set of sets) {
  const report = JSON.parse(fs.readFileSync(path.join(dir, set, "report.json"), "utf8"));
  const { light, dark } = report;
  const count = {};
  let differ = 0;
  let renderedWithMessage = 0;
  let failedHidden = 0;
  let drawnShown = 0;
  light.forEach((row, i) => {
    const other = dark[i];
    if (!other || other.id !== row.id || other.state !== row.state || other.msg !== row.msg) differ += 1;
    for (const r of [row, other]) {
      figures += 1;
      const key = r.state + "/" + r.msg;
      count[key] = (count[key] || 0) + 1;
      if (r.state === "rendered" && r.msg !== "none") renderedWithMessage += 1;
      if (r.state !== "rendered" && (r.preview !== "block" || r.export !== "block")) failedHidden += 1;
      if (r.state === "rendered" && (r.preview !== "none" || r.export !== "none")) drawnShown += 1;
    }
  });
  console.log(`${set}: cases=${light.length} mismatching=${[...light, ...dark].filter((r) => !r.ok).length} light!=dark=${differ} rendered-with-engine-message=${renderedWithMessage} failed-with-source-hidden=${failedHidden} drawn-with-source-shown=${drawnShown} ${JSON.stringify(count)}`);
}
console.log(`figure runs (light+dark): ${figures}`);
