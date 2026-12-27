// Verifier: the published citations.js against the head's patched one, on texts weighted on addresses.
// usage: node citations-compare.mjs <headWorktree>   (no load hook: both are loaded from data: addresses)
import * as fs from "node:fs";
import * as path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const [head] = process.argv.slice(2);
const require = createRequire(path.join(head, "package.json"));
const MarkdownIt = require("markdown-it");
const { patchMystSource } = await import(pathToFileURL(path.join(head, "scripts/myst-patches.mjs")).href);
const file = path.join(head, "node_modules/markdown-it-myst/dist/citations.js");
const published = fs.readFileSync(file, "utf8");
const patched = patchMystSource(file, published);
if (!patched || patched === published) throw new Error("not patched");
const load = (source) => import(`data:text/javascript;base64,${Buffer.from(source).toString("base64")}`);
const parsers = [await load(published), await load(patched)].map((m) => new MarkdownIt().use(m.citationsPlugin));
const tokens = (parser, source) => {
  const list = [];
  parser.inline.parse(source, parser, {}, list);
  return JSON.stringify(list);
};

let state = 0x1234567;
const below = (n) => {
  state ^= state << 13; state >>>= 0;
  state ^= state >>> 17;
  state ^= state << 5; state >>>= 0;
  return state % n;
};
const sets = {
  addresses: ["a", "ab", "A", "1", ".", ".", ".", "-", "/", "@", "@", "@x", "[", "[", "[@k]", "]", " ", "www.", "www", "://", ":", "<", ">", "K", "\u212a", "\u017f", "_", "%"],
  parts: ["[", "[", "]", "]", "@", "@k", "-@", ";", ";", "a", " ", "\n", "\n", "\r", "\u2028", "\u2029", "\u0085", "\u000b", "\f", "^", "-", "see ", ", p. 3", "{", "}", "(", ":"],
};
for (const [name, pieces] of Object.entries(sets)) {
  const runs = 300000;
  let cited = 0;
  for (let index = 0; index < runs; index += 1) {
    let source = below(200) === 0 ? "[".repeat(95 + below(12)) : "";
    for (let count = 1 + below(14); count > 0; count -= 1) source += pieces[below(pieces.length)];
    const expected = tokens(parsers[0], source);
    if (tokens(parsers[1], source) !== expected) {
      console.log("DIFFERENCE", JSON.stringify(source));
      process.exit(1);
    }
    if (expected.includes('"type":"cite"')) cited += 1;
  }
  console.log(`${name}: ${runs} texts, ${cited} with a citation, 0 differences`);
}
