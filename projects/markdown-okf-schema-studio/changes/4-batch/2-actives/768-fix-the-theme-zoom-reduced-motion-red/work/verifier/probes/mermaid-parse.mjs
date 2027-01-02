// Parses every mermaid fence of a markdown file. argv: <repo root> <file.md>
import { readFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
const [root, file] = process.argv.slice(2);
const at = (p) => pathToFileURL(`${root}/node_modules/${p}`).href;
const purify = (await import(at("dompurify/dist/purify.es.mjs"))).default;
// No DOM in node: the parser only sanitizes label text.
Object.assign(purify, { sanitize: (s) => s, addHook() {}, removeHook() {} });
const mermaid = (await import(at("mermaid/dist/mermaid.core.mjs"))).default;
const blocks = [...readFileSync(file, "utf8").matchAll(/```mermaid\n([\s\S]*?)```/g)];
console.log("mermaid blocks:", blocks.length);
for (const [, src] of blocks) console.log(JSON.stringify(await mermaid.parse(src)));
