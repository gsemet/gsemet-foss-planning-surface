// For each case and word: whether the comment widens (a marker alone on its line) or is refused, on
// the worktree and on another compiled tree. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> <other tree>
const path = require("path");
const { execFileSync } = require("child_process");

const roots = [process.cwd(), process.argv[3]];
const probe = path.join(__dirname, "r4-probe.cjs");

function results(root) {
  const register = `file:///${path.join(root, "scripts/register-myst-patches.mjs").replace(/\\/g, "/")}`;
  const out = execFileSync(process.execPath, ["--import", register, probe, path.resolve(process.argv[2]), ".", root], { encoding: "utf8", maxBuffer: 64e6 });
  const found = new Map();
  let name;
  let word;
  for (const line of out.split("\n")) {
    if (line.startsWith("## ")) name = line.split(" ")[1];
    else if (line.startsWith("    comment ")) {
      const text = JSON.parse(line.slice("    comment ".length));
      const widened = /(^|\n)\{S\}\n/.test(text) || !text.includes("{S}");
      found.set(`${name} ${word}`, widened);
    } else if (line.startsWith("  ")) word = line.trim().split(":")[0];
  }
  return found;
}

const [here, there] = roots.map(results);
const summary = new Map();
for (const [key, widened] of here) {
  const other = there.get(key);
  if (!widened && !other) continue;
  const [name, word] = key.split(" ");
  const verdict = widened && other ? "widens on both" : widened ? "WIDENS HERE ONLY" : "improved";
  const label = `${verdict}: ${name}`;
  summary.set(label, [...(summary.get(label) || []), word]);
}
console.log(`${here.size} selections`);
for (const [label, list] of [...summary].sort()) console.log(`${label}: ${list.join(" ")}`);
