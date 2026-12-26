// CR 686, claim C5 (Verifier): the base build and the head build give the same result.
// usage: node --import <worktree>/scripts/register-myst-patches.mjs c5-compare.mjs <worktree>
// Builds: <worktree>/out/verify-base/out (base commit) and <worktree>/out/verify-head/out (head).
import { execFileSync } from "node:child_process";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";
import { isDeepStrictEqual } from "node:util";

const worktree = resolve(process.argv[2]);
const require = createRequire(join(worktree, "package.json"));
const load = (name) => {
  const dir = join(worktree, "out", `verify-${name}`, "out", "src", "core", "render");
  return {
    ...require(join(dir, "mystRenderer.js")),
    ...require(join(dir, "incrementalRender.js")),
  };
};
const base = load("base");
const head = load("head");
if (base.renderMyst === head.renderMyst) throw new Error("the two builds are one module");

async function render(build, source) {
  build.clearIncrementalRenderCache();
  try {
    const { html, htmlChunks, diagnostics } = await build.renderMyst(source);
    return { html, htmlChunks, diagnostics };
  } catch (error) {
    return { error: error.message };
  }
}

const count = (text, pattern) => (text.match(pattern) ?? []).length;
const totals = new Map();
const different = [];
async function compare(group, name, source) {
  const a = await render(base, source);
  const b = await render(head, source);
  const total = totals.get(group)
    ?? { documents: 0, chunked: 0, icons: 0, iconsWithoutId: 0, failed: 0, bytes: 0 };
  total.documents += 1;
  if (b.error) total.failed += 1;
  else {
    if ((b.htmlChunks?.length ?? 1) > 1) total.chunked += 1;
    const icons = b.html.match(/<span[^>]*class="okf-anchor"[^>]*>/gu) ?? [];
    total.icons += icons.length;
    total.iconsWithoutId += icons.filter((icon) => !/ id="/u.test(icon)).length;
    total.bytes += Buffer.byteLength(b.html);
  }
  totals.set(group, total);
  if (!isDeepStrictEqual(a, b)) different.push(name);
}

const files = execFileSync("git", ["-C", worktree, "ls-files", "-z", "--", "*.md", "*.markdown", "*.mdx"], { encoding: "utf8" })
  .split("\0").filter(Boolean);
for (const file of files) {
  const group = file.startsWith("docs/") ? "tracked docs/"
    : /^tests?\//u.test(file) ? "tracked test/ and tests/" : "tracked other";
  await compare(group, file, readFileSync(join(worktree, file), "utf8"));
}

function random(seed) {
  let state = (seed * 7919) % 2147483646 + 1;
  return (limit) => {
    state = (state * 16807) % 2147483647;
    return Math.floor((state / 2147483647) * limit);
  };
}

// Labels before every kind of block, with the same id carried elsewhere in the page or not.
function labels(seed, blocks) {
  const below = random(seed);
  const parts = [];
  for (let i = 0; i < blocks; i += 1) {
    const n = [`Lab_${i}`, `a.b:${i}`, `t-${i}`, `${i}`][below(4)];
    const block = [
      "A paragraph.",
      `## Title ${i}`,
      `## ${n}`,
      "```{figure} a.png\n:name: fig-" + i + "\nCaption.\n```",
      "```{figure} a.png\n:name: " + n + "\nCaption.\n```",
      "```{math}\n:label: " + n + "\nx=1\n```",
      "```{note}\nInside.\n```",
      "| a |\n| - |\n| 1 |",
      "> a quote",
      "1. one",
      `<div title=' id=" id="${n}"'>x</div>`,
      `<p id="${n}">raw</p>`,
      `<p id='${n}'>single quotes</p>`,
      `<p data-id="${n}">data</p>`,
      `Text \`id="${n}"\` and \` id=" id="${n}"\`.`,
      `(${n})=\nThe same label twice.`,
      `{ref}\`${n}\` and {ref}\`text <${n}>\`.`,
      `<span data-okf-anchor-id="${n}"></span> written by hand.`,
    ][below(18)];
    if (i % 30 === 0) parts.push(`## Section ${i}`, "Words.");
    parts.push(`(${n})=\n${block}`);
  }
  return `${parts.join("\n\n")}\n\n(last)=\n`;
}

// Long documents with lines that mix open, closed, unclosed tags and comments.
const pieces = ["<div>", "</div>", "<span>", "</span>", "<div />", "<br>", "<br", "<a ", "<a ", "<a ", "<b", ">", ">",
  " ", " ", "words", "<!--", "-->", "<", "/", "'>'", "=\"x\"", "<details>", "</details>", "<kbd>", "`<a>`"];
function tagLine(below) {
  return Array.from({ length: 1 + below(14) }, () => pieces[below(pieces.length)]).join("");
}
function tags(seed) {
  const below = random(seed);
  const parts = [];
  const sections = 140 + below(40);
  const risky = new Set(Array.from({ length: 1 + below(4) }, () => below(sections)));
  for (let i = 0; i < sections; i += 1) {
    parts.push(`## Heading ${i}`, "Some words of a paragraph, long enough to fill the page.", `Second paragraph ${i}.`);
    if (risky.has(i)) {
      parts.push(tagLine(below));
      if (below(3) !== 0) parts.push("--> </div></div></div></span></span></details></kbd>");
    }
  }
  return `${parts.join("\n\n")}\n`;
}

for (let s = 1; s <= 300; s += 1) await compare("generated: labels, small", `labels-${s}`, labels(s, 10));
for (let s = 1; s <= 15; s += 1) await compare("generated: labels, large", `labels-large-${s}`, labels(1000 + s, 500));
for (let s = 1; s <= 300; s += 1) await compare("generated: tag lines", `tags-${s}`, tags(s));


// Label documents with no cross-reference, so that they are cut into chunks.
function chunkedLabels(seed, sections) {
  const below = random(seed);
  const parts = [];
  for (let i = 0; i < sections; i += 1) {
    parts.push(`## Part ${i}`, "Words of this part.");
    for (let j = 0; j < 40; j += 1) parts.push(`Paragraph ${i}.${j} of the part.`);
    const n = `p-${i}`;
    parts.push(`(${n})=\n${["A paragraph.", `## ${n}`, `<p id="${n}">raw</p>`, `Text \` id=" id="${n}"\` end.`][below(4)]}`, "After it.");
  }
  return `${parts.join("\n\n")}\n`;
}
for (let s = 1; s <= 30; s += 1) await compare("generated: labels, chunked", `labels-chunked-${s}`, chunkedLabels(s, 25));

console.log(`Node ${process.version}`);
let documents = 0;
for (const [group, t] of totals) {
  documents += t.documents;
  console.log(`${group}: ${t.documents} documents, ${t.chunked} in chunks, ${t.icons} anchor icons (${t.iconsWithoutId} without an id), ${t.failed} failed to render, ${(t.bytes / 1e6).toFixed(1)} MB of HTML`);
}
console.log(`compared (html, chunks, diagnostics): ${documents} documents; different: ${different.length}`);
for (const name of different.slice(0, 20)) console.log(`  ${name}`);

// The cut alone, on many random documents: base against head, whole chunks.
let cut = 0;
let cutDifferent = 0;
const runs = 30000;
for (let s = 1; s <= runs; s += 1) {
  const below = random(50000 + s);
  const lines = Array.from({ length: 300 }, (_, i) => (i % 9 === 0 ? `## H ${i}` : i % 2 ? "" : "Some words."));
  const places = 1 + below(5);
  for (let k = 0; k < places; k += 1) lines[below(lines.length)] = tagLine(below);
  if (below(2) === 0) lines[250] = `--> ${"</div></span></details></kbd>".repeat(6)}`;
  const markdown = `${lines.join("\n")}\n${"x".repeat(20000)}\n`;
  const a = base.splitIntoRenderChunks(markdown, 1);
  const b = head.splitIntoRenderChunks(markdown, 1);
  if (b) cut += 1;
  if (!isDeepStrictEqual(a, b)) cutDifferent += 1;
}
console.log(`splitIntoRenderChunks alone: ${runs} documents, ${cut} cut into chunks, different: ${cutDifferent}`);
process.exitCode = different.length === 0 && cutDifferent === 0 ? 0 : 1;
