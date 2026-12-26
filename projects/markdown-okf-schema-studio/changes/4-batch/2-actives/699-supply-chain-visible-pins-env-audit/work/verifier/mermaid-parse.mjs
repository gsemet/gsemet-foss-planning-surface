// Usage: node mermaid-parse.mjs <worktree> <markdown file>
// Parses each mermaid fence of the file with the repository's own mermaid and prints the result.
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const [worktree, file] = process.argv.slice(2);
const require = createRequire(path.join(worktree, "package.json"));
const DOMPurify = require("dompurify");
// Without a DOM, DOMPurify is only its factory: give the calls mermaid makes on labels a pass-through.
Object.assign(DOMPurify, { addHook() {}, removeHook() {}, sanitize: (text) => text });
const folder = path.dirname(require.resolve("mermaid/package.json"));
const { default: mermaid } = await import(pathToFileURL(path.join(folder, "dist/mermaid.core.mjs")).href);
const esm = await import(pathToFileURL(path.join(path.dirname(createRequire(path.join(folder, "package.json")).resolve("dompurify")), "purify.es.mjs")).href);
Object.assign(esm.default, { addHook() {}, removeHook() {}, sanitize: (text) => text });
const fences = [...readFileSync(file, "utf8").matchAll(/```mermaid\r?\n([\s\S]*?)```/g)];
for (const [, source] of fences) console.log(JSON.stringify(await mermaid.parse(source)));
console.log(`${fences.length} mermaid fence(s) parsed with mermaid ${require("mermaid/package.json").version}`);
