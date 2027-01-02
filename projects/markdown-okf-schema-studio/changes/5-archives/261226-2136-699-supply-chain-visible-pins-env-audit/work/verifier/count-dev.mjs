// Usage: node count-dev.mjs <worktree> <folder of shipped lists>
// Counts the shipped npm packages (name@version) whose every lock entry is marked dev.
import { readFileSync } from "node:fs";
import * as path from "node:path";

const [worktree, lists] = process.argv.slice(2);
const lock = JSON.parse(readFileSync(path.join(worktree, "package-lock.json"), "utf8"));
const entries = new Map();
for (const [key, value] of Object.entries(lock.packages)) {
  if (!key) continue;
  const name = value.name ?? key.slice(key.lastIndexOf("node_modules/") + "node_modules/".length);
  const id = `${name}@${value.version}`;
  entries.set(id, [...(entries.get(id) ?? []), Boolean(value.dev)]);
}
for (const target of ["vsix", "embed", "canvas"]) {
  const { packages } = JSON.parse(readFileSync(path.join(lists, `${target}.json`), "utf8"));
  const ids = packages.map(({ name, version }) => `${name}@${version}`);
  const allDev = ids.filter((id) => entries.get(id)?.every(Boolean));
  const unknown = ids.filter((id) => !entries.has(id));
  console.log(`${target}: ${ids.length} listed, ${allDev.length} marked dev in every lock entry, ${unknown.length} not in the lock ${unknown.join(" ")}`);
}
