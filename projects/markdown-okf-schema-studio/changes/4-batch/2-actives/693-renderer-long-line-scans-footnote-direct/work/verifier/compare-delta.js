// Verifier, C7 and beyond: base build against head build, through renderMyst and splitIntoRenderChunks.
// Usage, from the head extract: node --import ./scripts/register-myst-patches.mjs <this> <repository> <base compiled src> <head compiled src>
const fs = require("node:fs");
const path = require("node:path");
const { execFileSync } = require("node:child_process");
const { isDeepStrictEqual } = require("node:util");

const [repository, baseSrc, headSrc] = process.argv.slice(2).map((value) => path.resolve(value));
const load = (src) => ({
  render: require(path.join(src, "core/render/mystRenderer.js")).renderMyst,
  split: require(path.join(src, "core/render/incrementalRender.js")).splitIntoRenderChunks,
  anchors: require(path.join(src, "core/render/mystInlineTransforms.js")).normalizeAnchors,
});
const base = load(baseSrc);
const head = load(headSrc);
const body = (source) => source.replace(/^---\r?\n[\s\S]*?\r?\n---[ \t]*(\r?\n|$)/u, "");

async function rendered(build, source) {
  try {
    return await build.render(source);
  } catch (error) {
    return { error: error.message };
  }
}

async function compare(sources) {
  const out = { n: 0, chunked: 0, errors: 0, different: [] };
  for (const [name, source] of sources) {
    out.n += 1;
    const chunks = [base.split(body(source), 1), head.split(body(source), 1)];
    if (chunks[1]) out.chunked += 1;
    const results = [await rendered(base, source), await rendered(head, source)];
    if (results[0].error) out.errors += 1;
    if (!isDeepStrictEqual(chunks[0], chunks[1]) || !isDeepStrictEqual(results[0], results[1])) out.different.push(name);
  }
  return out;
}

const report = (title, out) =>
  console.log(`${title}: ${out.n} documents, ${out.chunked} cut into chunks, ${out.errors} refused by base, ${out.different.length} different ${out.different.slice(0, 10).join(" ")}`);

function random(seed) {
  let state = seed >>> 0;
  const next = () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const below = (n) => Math.floor(next() * n);
  return { below, pick: (values) => values[below(values.length)] };
}

(async () => {
  const files = execFileSync("git", ["-C", repository, "ls-files", "-z", "*.md"], { encoding: "utf8" })
    .split("\0").filter(Boolean);
  const read = (file) => [file, fs.readFileSync(path.join(repository, file), "utf8")];
  const listed = files.filter((file) => /^(docs|test|tests|sphinx|examples|skills)\//u.test(file));
  report("docs/ test/ tests/ sphinx/ examples/ skills/", await compare(listed.map(read)));
  report("every other tracked .md", await compare(files.filter((file) => !listed.includes(file)).map(read)));

  // Each shipped document made large enough to be cut: filler sections and a link definition after it.
  const filler = Array.from({ length: 200 }, (_, i) => `## Filler ${i}\n\nSome words of a paragraph, long enough to fill a page ${i}.\n`).join("\n");
  report("docs/ documents padded past the chunk threshold", await compare(
    files.filter((file) => file.startsWith("docs/")).map(read)
      .map(([name, source]) => [name, `${source}\n\n${filler}\nUse [far] here.\n\n[far]: https://example.org/far\n`])));

  // Random documents of hostile lines and runs of labels, through the whole renderer.
  const pieces = ["[", "[", "[^", "[^", "]", "]", "^", "a", "a b", " ", "  ", "\t", "\u00a0", "\u2028", "\"", "'", "*", "`", "$", "far", ":", "[[", "]]", "(", ")", "<a ", "<div>", "</div>", ">", "<!--", "-->"];
  const small = Array.from({ length: 40 }, (_, i) => `## Part ${i}\n\nWords of part ${i}, a paragraph long enough to fill the page with some text.\n`).join("\n")
    + Array.from({ length: 300 }, (_, i) => `\nLine ${i} of some words that make the document long.\n`).join("");
  const generated = [];
  for (let seed = 1; seed <= 600; seed += 1) {
    const { below, pick } = random(seed);
    const run = () => Array.from({ length: 1 + below(30) }, () => pick(pieces)).join("");
    const extra = [];
    for (let k = 1 + below(5); k > 0; k -= 1) {
      extra.push(pick([
        () => run(),
        () => `:name: ${run()}`,
        () => `:label: ${run()}${" ".repeat(below(40))}`,
        () => "```{figure} x.png\n:name: a b" + " ".repeat(below(50)) + "\n\nCaption\n```",
        () => `{ref}\`${pick(["a b", "a", "l1", "far"])}\``,
        () => "[far]: https://example.org/far",
        () => "[a b]: https://example.org/ab",
        () => `Use [far] and [a\nb] and ${run()}`,
        () => Array.from({ length: 1 + below(6) }, (_, i) => `(${pick(["l", "m"])}${i}${pick(["", " x", "!", ""])})=`).join(pick(["\n", "\n\n"]))
          + pick(["\n", "\n\n"]) + pick(["## Title *x*", "A paragraph.", "- item", "> quote", "```\ncode\n```", "$$\nx\n$$", ""]),
        () => `> (q${below(9)})=\n> (r)=\n> ## Quoted ${run()}`,
        () => `- (i${below(9)})=\n  (j)=\n  text {ref}\`j\``,
      ])());
    }
    const source = seed % 2 === 0 ? extra.join("\n\n") : `${small}\n\n${extra.join("\n\n")}\n\n## Last\n\ntext\n`;
    generated.push([`seed-${seed}`, source]);
  }
  report("random documents (half past the chunk threshold)", await compare(generated));

  // The cut alone, with line breaks of every kind.
  const cutPieces = [...pieces, "\n", "\n\n", "\r", "\r\n", "\u2029", "\ud800", "\n## H\n", "\n:name: ", "\n[far]: u\n", "\n(a)=\n", "{ref}`a`"];
  const lines = Array.from({ length: 700 }, (_, i) => (i % 30 === 0 ? `## S${i}` : i % 2 ? "" : `Words of line ${i}, long enough to fill a page of the preview, and more.`));
  let cut = 0;
  let differ = 0;
  const runs = 20000;
  for (let seed = 1; seed <= runs; seed += 1) {
    const { below, pick } = random(seed + 9000);
    const copy = [...lines];
    for (let k = 1 + below(4); k > 0; k -= 1) {
      copy.splice(below(copy.length), 0, "", Array.from({ length: 1 + below(14) }, () => pick(cutPieces)).join(""), "");
    }
    const source = copy.join("\n");
    const a = base.split(source, 1);
    const b = head.split(source, 1);
    if (b) cut += 1;
    if (!isDeepStrictEqual(a, b)) differ += 1;
  }
  console.log(`splitIntoRenderChunks alone: ${runs} documents, ${cut} cut into chunks, ${differ} different`);
})();
