// usage: node lockdiff.mjs <repo>  -- compares origin/main and HEAD lock files, and the installed tree
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const repo = process.argv[2];
const show = (rev, file) =>
  JSON.parse(execFileSync("git", ["-C", repo, "show", `${rev}:${file}`], { encoding: "utf8", maxBuffer: 1 << 27 }));

const pkg = show("HEAD", "package.json");
for (const k of ["vega", "vega-interpreter", "vega-lite"]) console.log("C1", k, pkg.dependencies[k]);

const a = show("origin/main", "package-lock.json").packages;
const b = show("HEAD", "package-lock.json").packages;
const added = Object.keys(b).filter((k) => !(k in a));
const removed = Object.keys(a).filter((k) => !(k in b));
console.log("added", added, "removed", removed);
const fields = new Map();
for (const k of Object.keys(b).filter((k) => k in a)) {
  if (JSON.stringify(a[k]) === JSON.stringify(b[k])) continue;
  const changed = [...new Set([...Object.keys(a[k]), ...Object.keys(b[k])])].filter(
    (f) => JSON.stringify(a[k][f]) !== JSON.stringify(b[k][f]),
  );
  const other = changed.filter((f) => !["version", "resolved", "integrity"].includes(f));
  fields.set(k, changed);
  console.log("moved", JSON.stringify(k), a[k].version, "->", b[k].version, "fields:", changed.join(","));
  for (const f of other) console.log("    ", f, JSON.stringify(a[k][f]), "=>", JSON.stringify(b[k][f]));
}
console.log("moved count", fields.size, "(incl. root entry)");

const nested = Object.keys(b).filter((k) => /node_modules\/vega[^/]*\/node_modules\/vega/.test(k));
console.log("C3 nested vega paths", nested);
const all = Object.keys(b).filter((k) => /(^|\/)node_modules\/vega[^/]*$/.test(k));
const names = all.map((k) => k.split("node_modules/").pop());
console.log("C3 vega entries", all.length, "distinct names", new Set(names).size);
console.log(all.map((k) => `${k.split("node_modules/").pop()}@${b[k].version}`).join(" "));

// installed tree against the HEAD lock, every package
let checked = 0;
const bad = [];
const optionalMissing = [];
for (const [k, v] of Object.entries(b)) {
  if (!k) continue;
  const file = path.join(repo, k, "package.json");
  if (!fs.existsSync(file)) {
    (v.optional || v.peer || v.devOptional ? optionalMissing : bad).push(`${k} missing`);
    continue;
  }
  checked++;
  const got = JSON.parse(fs.readFileSync(file, "utf8")).version;
  if (v.version && got !== v.version) bad.push(`${k} installed ${got} lock ${v.version}`);
}
console.log("installed checked", checked, "mismatch", bad.length, bad.slice(0, 20), "optional missing", optionalMissing.length);
