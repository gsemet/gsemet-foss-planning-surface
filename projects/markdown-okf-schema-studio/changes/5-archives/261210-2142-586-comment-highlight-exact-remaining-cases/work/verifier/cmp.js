// node cmp.js <dir old> <dir new> <suffix of old files>: rows whose highlight, badges, refusal, height or written text differ.
const fs = require("node:fs");
const [oldDir, newDir, suffix] = process.argv.slice(2);
for (const name of ["request", "limits", "places", "alone", "gaps", "gaps2", "chip", "raw"]) {
  const a = `${oldDir}/${name}${suffix}.json`; const b = `${newDir}/${name}.json`;
  if (!fs.existsSync(a) || !fs.existsSync(b)) { console.log(name, "missing", fs.existsSync(a), fs.existsSync(b)); continue; }
  const x = JSON.parse(fs.readFileSync(a)); const y = JSON.parse(fs.readFileSync(b));
  let diff = 0; let errors = 0;
  for (const key of new Set([...Object.keys(x), ...Object.keys(y)])) {
    const pick = (r) => r && JSON.stringify([r.highlight, r.badges, r.refused, r.height, r.written, r.error ? "error" : undefined]);
    if (y[key]?.error) errors += 1;
    if (pick(x[key]) !== pick(y[key])) { diff += 1; console.log(`  ${name}/${key}: ${pick(x[key])?.slice(0, 200)} -> ${pick(y[key])?.slice(0, 200)}`); }
  }
  console.log(`${name}: ${Object.keys(y).length} cases, ${diff} differ, ${errors} errors`);
}
