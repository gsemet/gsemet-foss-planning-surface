// In-memory mutation of compiled modules at load time: no file of the worktree is written.
// Usage: node --import <myst patches> --import file:///.../mutate.mjs?m=context|wiki <test file>
import { readFileSync } from "node:fs";
import { registerHooks } from "node:module";
import { fileURLToPath } from "node:url";

const mode = new URL(import.meta.url).searchParams.get("m");

const EDITS = {
  context: {
    "/out/src/core/render/mystContextTags.js": [
      [/depth < [\w.]*MAX_TREE_DEPTH \? closes\.get\(index\) : undefined/u, "closes.get(index)"],
    ],
    "/out/src/core/render/mystRenderer.js": [[/^\s*\{ name: "context tag depth",.*$/mu, ""]],
  },
  // The form of expandWikiLinks at ea11446b2: no early return on a node without children.
  wiki: {
    "/out/src/core/render/mystInlineTransforms.js": [
      [/if \(!node\.children \|\| (\[[^\]]*\]\.includes\(node\.type\)\))/u, "if ($1"],
      [/(function expandWikiLinks\(node\) \{[\s\S]*?)node\.children = node\.children\.flatMap\(/u, "$1node.children = node.children?.flatMap("],
    ],
  },
}[mode];
if (!EDITS) throw new Error(`unknown mode ${mode}`);

registerHooks({
  load(url, context, nextLoad) {
    const entry = Object.entries(EDITS).find(([suffix]) => url.endsWith(suffix));
    if (!entry) return nextLoad(url, context);
    let source = readFileSync(fileURLToPath(url), "utf8");
    for (const [pattern, replacement] of entry[1]) {
      if (!pattern.test(source)) throw new Error(`mutation not applied: ${entry[0]} ${pattern}`);
      source = source.replace(pattern, replacement);
    }
    process.stderr.write(`mutated in memory (${mode}): ${entry[0]}\n`);
    return { format: "commonjs", source, shortCircuit: true };
  },
});
