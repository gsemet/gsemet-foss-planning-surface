// Verifier probe (CR-772): nothing of one mutant reaches the next check, across two files.
// Usage: node carryover.probe.mjs <CR worktree> <empty fixture folder>
import * as fs from "node:fs";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const [worktree, root] = process.argv.slice(2).map((p) => path.resolve(p));
const { Ts7Session } = await import(pathToFileURL(path.join(worktree, "scripts/mutation/ts7-checker.mjs")).href);
fs.mkdirSync(root, { recursive: true });
fs.writeFileSync(
  path.join(root, "tsconfig.json"),
  JSON.stringify({ compilerOptions: { strict: true, noEmit: true, target: "ES2022", module: "NodeNext", moduleResolution: "NodeNext", types: [] }, include: ["*.ts"] }),
);
const a = "export const a: number = 1;\n";
const b = "import { a } from \"./a.js\";\nexport const b: number = a + 1;\n";
fs.writeFileSync(path.join(root, "a.ts"), a);
fs.writeFileSync(path.join(root, "b.ts"), b);

const session = new Ts7Session(root);
await session.open();
const steps = [
  ["a.ts broken", "a.ts", a.replace("= 1", "= \"x\""), "compile-error"],
  ["b.ts valid, after a broken a.ts", "b.ts", b.replace("a + 1", "a - 1"), "passed"],
  ["a.ts changes the export type (breaks b.ts)", "a.ts", "export const a: string = \"x\";\n", "compile-error"],
  ["b.ts original, after it", "b.ts", b, "passed"],
  ["b.ts broken", "b.ts", b.replace("a + 1", "\"y\""), "compile-error"],
  ["a.ts valid, after a broken b.ts", "a.ts", a.replace("= 1", "= 2"), "passed"],
  ["a.ts original text (no change)", "a.ts", a, "passed"],
  ["a.ts broken again, after a no-change update", "a.ts", a.replace("= 1", "= \"x\""), "compile-error"],
];
let wrong = 0;
for (const [label, file, text, expected] of steps) {
  const got = session.check(path.join(root, file), text);
  if (got.status !== expected) wrong += 1;
  console.log(`${got.status === expected ? "ok " : "BAD"} ${label}: ${got.status}`);
}
session.close();
console.log(wrong === 0 ? "probe: passed" : `probe: ${wrong} wrong`);
process.exit(wrong === 0 ? 0 : 1);
