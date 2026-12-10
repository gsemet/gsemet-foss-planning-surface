// Parse the Mermaid fences of the posted PR body with the project's Mermaid, as scripts/check-use-case-diagrams.mjs does.
// Usage: node parse-mermaid.mjs <worktree> <body file>
import { readFileSync } from "node:fs";

import { pathToFileURL } from "node:url";

const [worktree, body] = process.argv.slice(2);

const { default: purify } = await import(pathToFileURL(`${worktree}/node_modules/dompurify/dist/purify.es.mjs`).href);
purify.addHook ??= () => {};
purify.removeHook ??= () => {};
purify.sanitize ??= (text) => text;
const { default: mermaid } = await import(pathToFileURL(`${worktree}/node_modules/mermaid/dist/mermaid.core.mjs`).href);
const fences = [...readFileSync(body, "utf8").replaceAll("\r\n", "\n").matchAll(/^```mermaid\n([\s\S]*?)\n```$/gm)];
for (const [, source] of fences) {
  const result = await mermaid.parse(source);
  console.log(`parses: ${result.diagramType}`);
}
console.log(`${fences.length} fence(s) checked`);
