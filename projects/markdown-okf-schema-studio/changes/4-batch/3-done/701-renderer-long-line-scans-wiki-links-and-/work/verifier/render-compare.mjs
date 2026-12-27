// Verifier: render the same texts with one build and write one line per text.
// usage: node --import <build>/scripts/register-myst-patches.mjs render-compare.mjs <build> <sources> <out>
// <sources> is the worktree whose tracked Markdown is rendered (the same for both builds).
import { execFileSync } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";
import { createRequire } from "node:module";
import { createHash } from "node:crypto";

const [build, sources, out] = process.argv.slice(2);
const require = createRequire(path.join(build, "package.json"));
const { renderMyst } = require(path.join(build, "out/src/core/render/mystRenderer.js"));

const files = execFileSync("git", ["-C", sources, "ls-files", "-z", "*.md"], { encoding: "utf8", maxBuffer: 1 << 26 })
  .split("\0").filter(Boolean);
const lines = [];
const stats = { files: files.length, inSpecFolders: 0, errors: 0, wikiLink: 0, citation: 0, bytes: 0 };
async function render(name, source) {
  let text;
  try {
    text = JSON.stringify(await renderMyst(source));
  } catch (error) {
    stats.errors += 1;
    text = `ERROR ${error}`;
  }
  stats.bytes += Buffer.byteLength(text);
  lines.push(`${name}\t${createHash("sha256").update(text).digest("hex")}\t${Buffer.byteLength(text)}`);
  return text;
}
for (const file of files) {
  if (/^(docs|test|tests)\//.test(file)) stats.inSpecFolders += 1;
  const text = await render(file, fs.readFileSync(path.join(sources, file), "utf8"));
  if (text.includes("wiki:")) stats.wikiLink += 1;
  if (text.includes("myst-cite")) stats.citation += 1;
}

// Random documents of its own seed and pieces, beside the committed comparison tests.
let state = 0x9e3779b9;
const below = (n) => {
  state ^= state << 13; state >>>= 0;
  state ^= state >>> 17;
  state ^= state << 5; state >>>= 0;
  return state % n;
};
const pieces = [
  "[[", "[[", "]]", "]]", "[", "[", "]", "]", "[^", "[^1]: n", "@", "@", "@key", "-@k2", "@{a b}", ";", "; ", "|", "#", "!",
  "a", "b.c", "see ", " ", " ", " ", "\n", "\n", "\n\n", "\r\n", "\u2028", "\u00a0", "https://", "www.", "x.org/", "<", ">",
  "(", ")", "`", "*", "_", "{", "}", "{cite}`k`", "> ", "- ", "| c |", "[t](u)", "<span>", "</span>", "$", ".", ",", ":", "-", "/",
  "\u{1F600}",
];
const random = { documents: 4000, wikiLink: 0, citation: 0, errors: 0 };
for (let index = 0; index < random.documents; index += 1) {
  let source = "";
  for (let count = 1 + below(40); count > 0; count -= 1) source += pieces[below(pieces.length)];
  const before = stats.errors;
  const text = await render(`random-${index}`, source);
  random.errors += stats.errors - before;
  if (text.includes("wiki:")) random.wikiLink += 1;
  if (text.includes("myst-cite")) random.citation += 1;
}
stats.errors -= random.errors;
fs.writeFileSync(out, `${lines.join("\n")}\n`);
console.log(JSON.stringify({ stats, random }));
