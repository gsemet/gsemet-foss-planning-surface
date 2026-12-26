// CR-686 C5: renders the same documents with the base build and with the head build, and compares the HTML.
// usage: node --import file:///<worktree>/scripts/register-myst-patches.mjs c5-identical-html.mjs <worktree>
// The builds are <worktree>/out/base-src (compiled before any edit of src/) and <worktree>/out/src.
import { execFileSync } from "node:child_process";
import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
import { join, resolve } from "node:path";

const worktree = resolve(process.argv[2]);
const require = createRequire(join(worktree, "package.json"));
const build = (name) => ({
  ...require(join(worktree, "out", name, "core", "render", "mystRenderer.js")),
  ...require(join(worktree, "out", name, "core", "render", "incrementalRender.js")),
});
const builds = { base: build("base-src"), head: build("src") };
if (builds.base.renderMyst === builds.head.renderMyst) throw new Error("the two builds are one module");

async function render({ renderMyst, clearIncrementalRenderCache }, source) {
  clearIncrementalRenderCache();
  try {
    const result = await renderMyst(source);
    return { html: result.html, chunks: result.htmlChunks?.length ?? 1 };
  } catch (error) {
    return { html: `error: ${error.message}`, chunks: 0, failed: true };
  }
}

const hash = (text) => createHash("sha256").update(text, "utf8").digest("hex");

const totals = new Map();
const different = [];
async function compare(group, name, source) {
  const base = await render(builds.base, source);
  const head = await render(builds.head, source);
  const total = totals.get(group) ?? { documents: 0, chunked: 0, anchors: 0, failed: 0 };
  total.documents += 1;
  if (head.chunks > 1) total.chunked += 1;
  if (head.html.includes('class="okf-anchor"')) total.anchors += 1;
  if (head.failed) total.failed += 1;
  totals.set(group, total);
  if (hash(base.html) !== hash(head.html) || base.chunks !== head.chunks) different.push(name);
}

// Repository Markdown.
const files = execFileSync("git", ["-C", worktree, "ls-files", "-z", "--", "*.md"], { encoding: "utf8" })
  .split("\0").filter(Boolean);
for (const file of files) {
  const group = /^(?:docs|test|tests)\//u.test(file) ? "repository: docs/, test/, tests/" : "repository: other Markdown";
  await compare(group, file, readFileSync(join(worktree, file), "utf8"));
}

// Generated documents that reach the two changed paths.
function random(seed) {
  let state = seed;
  return (limit) => {
    state = (state * 48_271) % 2_147_483_647;
    return state % limit;
  };
}

// Labels before paragraphs, headings, lists, code and at the end; some ids are already in the page.
function labelDocument(seed, blocks) {
  const below = random(seed);
  const parts = [];
  for (let index = 0; index < blocks; index += 1) {
    const name = [`label-${index}`, `l.${index}:x_y`, `section-${index}`][below(3)];
    const block = [
      "Some words of a paragraph under a label.",
      `## Section ${index}`,
      "- a list item\n- another",
      "```text\ncode\n```",
      `<div id="${name}">raw block holding the id</div>\n\nA paragraph after it.`,
      `<span id="${name}"></span> A paragraph holding the id.`,
      `The text \` id=" id="${name}"\` in code.`,
      `(${name}-second)=\nText after two labels.`,
    ][below(8)];
    // A heading with no label: a document is never cut after a label, so only these can start a chunk.
    if (index % 20 === 0) parts.push(`## Part ${index}`, "A paragraph of this part.");
    parts.push(`(${name})=\n${block}`);
    if (below(4) === 0) parts.push(`See {ref}\`${name}\` and [a link](#${name}).`);
  }
  parts.push("(at-the-end)=");
  return `${parts.join("\n\n")}\n`;
}

// Long lines of tags never closed, before and after a `>`, in a document long enough to be cut.
function tagDocument(seed, sections) {
  const below = random(seed);
  const parts = [];
  for (let index = 0; index < sections; index += 1) {
    parts.push(`## Heading ${index}`, "Some words of a paragraph, long enough to fill the page. ".repeat(3));
    for (let line = 0; line < 4; line += 1) parts.push(`A paragraph ${index}.${line} with some words in it.`);
    if (below(3) === 0) {
      const unclosed = "<a ".repeat(1 + below(60));
      parts.push([
        unclosed,
        `<br> ${unclosed}`,
        `${unclosed}> and then ${unclosed}`,
        `<div>${unclosed}`,
        `${unclosed}</div>`,
        `<div/> <div /> <img src="a.png"> ${unclosed}`,
        `<!-- <div> --> <span>x</span> ${unclosed}`,
        `<div>\n\ninside ${unclosed}\n\n</div>`,
        `<!-- open ${unclosed}\nclose --> <br> ${unclosed}`,
        `<span>one</span> <span ${unclosed}`,
      ][below(10)]);
      // Close what the line left open, for most documents: an open tag keeps the whole render.
      if (seed % 4 !== 0) parts.push("</a></a></div></span></div>");
    }
  }
  return `${parts.join("\n\n")}\n`;
}

for (let seed = 1; seed <= 100; seed += 1) await compare("generated: labels, small", `labels-small-${seed}`, labelDocument(seed, 12));
for (let seed = 1; seed <= 20; seed += 1) await compare("generated: labels, large", `labels-large-${seed}`, labelDocument(seed, 400));
for (let seed = 1; seed <= 60; seed += 1) await compare("generated: long tag lines", `tags-${seed}`, tagDocument(seed, 40 + (seed % 3) * 10));

console.log(`Node ${process.version}`);
let documents = 0;
for (const [group, total] of totals) {
  documents += total.documents;
  console.log(`${group}: ${total.documents} documents, ${total.chunked} rendered in chunks, ${total.anchors} with anchor icons, ${total.failed} that failed to render`);
}
console.log(`compared: ${documents} documents; different HTML or chunk count: ${different.length}`);
for (const name of different) console.log(`  ${name}`);
process.exitCode = different.length === 0 ? 0 : 1;
