// CR 686, description pass (Verifier): BRACKET_TEXT on `[` repeated, run by an `exec` loop as the source runs it.
// usage: node bracket-exec.mjs <worktree>
import { readFileSync } from "node:fs";
import { cpus } from "node:os";
import { join } from "node:path";

const source = readFileSync(join(process.argv[2], "src", "core", "render", "incrementalRender.ts"), "utf8");
const match = /^const BRACKET_TEXT = \/(.*)\/([a-z]*);$/mu.exec(source);
const re = new RegExp(match[1], match[2]);
console.log(`Node ${process.version}, ${process.platform}, ${cpus()[0].model.trim()}; ${re}`);
for (const kib of [50, 100]) {
  for (let run = 1; run <= 2; run += 1) {
    const input = "[".repeat(kib * 1024);
    re.lastIndex = 0;
    const from = performance.now();
    let found = 0;
    while (re.exec(input) !== null) found += 1;
    console.log(`${kib} KB run ${run}: ${((performance.now() - from) / 1000).toFixed(1)} s, ${found} matches`);
  }
}
