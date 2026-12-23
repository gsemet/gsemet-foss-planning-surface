// Verifier: seeded random documents and glob patterns, base build against head build (no copy of code).
//   node --import ./scripts/register-myst-patches.mjs <this file> <base out> <head out>
const path = require("node:path");
const [baseSrc, headSrc] = process.argv.slice(2).map((f) => path.resolve(f, "src"));
const build = (src) => ({
  renderMyst: require(path.join(src, "core/render/mystRenderer")).renderMyst,
  list: require(path.join(src, "core/render/documentGlob")).listGlobDocuments,
  thread: require(path.join(src, "core/comments/inFileSource")).readThreadSource,
  fmt: require(path.join(src, "core/comments/inFileFormat")),
  inline: require(path.join(src, "core/render/chartInline")).parseDelimited,
});
const base = build(baseSrc);
const head = build(headSrc);

let seed = 0x5eed666;
const rnd = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 2 ** 32);
const pick = (a) => a[Math.floor(rnd() * a.length)];
const join = (a, max, sep = "") => Array.from({ length: 1 + Math.floor(rnd() * max) }, () => pick(a)).join(sep);

const blockPieces = ["<details>", "<details open>", "<details>\n<summary>S</summary>", "<details><summary>a</summary>b</details>", "<details>   <summary>q</summary>   ", "<details>  x  </details>", "</details>", "<kbd>", "</kbd>", "<span>", '<span style="color:red">', "</span>", "text", "**b** $a$ and $b c$ $19 ($200)", "<div>", "</div>", '<div class="x admonition">', "<div", '<p class="admonition">', ">", "<aside   <", "<a b>", "<ctx>", "</ctx>", "<ctx x>", "<ctx/>", "<ctx />", "<a ", "<a:b c='>'>", "<div/>", "<div />", "</a >", "<!--", "-->", '<a t="', '"', "'", "/>", "- item `= this.o`", "> quote", "<img src=x>", "```\ncode\n```", ":::{note}\nbody\n:::", "|a|b|\n|-|-|\n|1|2|"];
const headingPieces = ["#", "##", " ", "  ", "\t", "a", "b", "{#id}", "{#a", "}", "{", "{}", "[", "]", "(", ")", "`", "*", "_", "~", "<", ">", "\u2028", "\u00a0", "x](y)"];
const entryPieces = ["T", " ", "  ", "<", ">", "target", "a", "\u2028", "\u00a0", "\t", "T <target>", "[", "{"];
const yamlValues = () => pick(["x", "a\\nb", "a \\n\\n b", "  pad  ", "\\n\\n", "long ".repeat(3), "q'uote", "a\\r\\nb", "\\u2028"]);

function randomDocument() {
  const front = `---\no:\n  a: "${yamlValues()}"\n  b: |\n    one\n\n\n    two\n  c: [1, "${yamlValues()}", {d: "${yamlValues()}"}]\n---\n\n`;
  const body = Array.from({ length: 1 + Math.floor(rnd() * 12) }, () => (rnd() < 0.6 ? pick(blockPieces) : join(blockPieces, 4, pick(["", " ", "\n"])))).join(pick(["\n\n", "\n\n", "\n"]));
  const entries = Array.from({ length: 1 + Math.floor(rnd() * 3) }, () => join(entryPieces, 5)).join("\n");
  const toc = "```{toctree}\n" + entries + "\ntarget\n```";
  return `${front}Value \`= this.o\` \`= this.o.b\` \`= this.o.c\`\n\n${toc}\n\n${body}\n`;
}

const outcome = async (fn) => {
  try { return JSON.stringify(await fn()); } catch (error) { return `threw ${error.name}: ${error.message}`; }
};

(async () => {
  let different = 0, threw = 0;
  const seen = { details: 0, kbd: 0, colour: 0, toclink: 0, warnings: 0 };
  for (let i = 0; i < 6000; i += 1) {
    const source = randomDocument();
    const heading = `# ${join(headingPieces, 12)}\n`;
    const context = () => ({ sourcePath: "/p/x.md", enabledMystExtensions: new Set(), resolveInclude: (r) => ({ path: `/p/${r}`, source: heading }) });
    const run = (side) => outcome(async () => { const o = await side.renderMyst(source, context()); return [o.html, o.diagnostics]; });
    const a = await run(base), b = await run(head);
    if (a !== b) { different += 1; if (different < 4) console.log("DIFF", JSON.stringify(source), JSON.stringify(heading)); }
    if (a.startsWith("threw")) threw += 1;
    if (a.includes("<details")) seen.details += 1;
    if (a.includes("<kbd")) seen.kbd += 1;
    if (a.includes("<span style=\\\"color:red")) seen.colour += 1;
    if (a.includes("myst-toctree-link")) seen.toclink += 1;
    if (a.includes("this needs")) seen.warnings += 1;
  }
  console.log(`documents 6000, different ${different}, threw ${threw}, in base output: ${JSON.stringify(seen)}`);

  // Glob patterns through the listing, over one in-memory tree; classes that start with ] left out.
  const tree = { "": [["a.md", "file"], ["ab.md", "file"], ["b.rst", "file"], ["aaaa.md", "file"], ["x[y].md", "file"], ["é😀.md", "file"], ["a+b.md", "file"], ["n\u2028l.md", "file"], ["a\\b.md", "file"], ["sub", "directory"], ["deep", "directory"]], sub: [["a.md", "file"], ["c.md", "file"], ["a]b.md", "file"]], deep: [["er", "directory"], ["b.md", "file"]], "deep/er": [["a.md", "file"]] };
  const files = { readDirectory: async (folder) => tree[path.relative(path.resolve("/p"), folder).replace(/\\/g, "/")] ?? [], isSymbolicLink: async () => false };
  const globPieces = ["*", "**", "**/", "?", "[", "]", "[ab]", "[!a]", "[!]", "[^a]", "[a-z]", "[z-a]", "[a\\]", "[[]", "a", "b", "c", "/", "sub", "deep", "er", ".md", ".rst", "+", "(", ")", "{", "}", "|", "$", "^", ".", "\\", "!", "-", "é", "😀", "x", "y", "n", "l"];
  let gdiff = 0, matched = 0, errors = 0, total = 0, skipped = 0;
  while (total < 100000) {
    const pattern = join(globPieces, 6);
    // Left out: the accepted exception, a `[` that would open a class directly followed by `]`.
    let exception = false;
    for (let i = 0; i < pattern.length; i += 1) {
      if (pattern[i] !== "[") continue;
      if (pattern[i + 1] === "]") { exception = true; break; }
      const close = pattern.indexOf("]", i + 2);
      if (close !== -1) i = close;
    }
    if (exception) { skipped += 1; continue; }
    total += 1;
    const a = await outcome(() => base.list(files, pattern, "/p", () => true));
    const b = await outcome(() => head.list(files, pattern, "/p", () => true));
    if (a !== b) { gdiff += 1; if (gdiff < 6) console.log("GLOB DIFF", JSON.stringify(pattern), a, b); }
    if (a.startsWith("threw")) errors += 1; else if (a !== "[]") matched += 1;
  }
  console.log(`glob patterns ${total}, different ${gdiff}, listing something ${matched}, throwing ${errors}, exception patterns left out ${skipped}`);

  // Comment threads beside <details>.
  let tdiff = 0;
  const comments = [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "first" }];
  const block = head.fmt.serializeThreadBlock("t_1", false, comments, "\n");
  const threadPieces = ["<details>", "<details open>\n<summary>s</summary>", "</details>", "text", "```\ncode\n```", "```{note}\nn\n```", ":::{tip}\nt\n:::", "<details><summary>a</summary>\nb\n</details>", "- item", "> q", head.fmt.markerText("t_1", "start") + "passage" + head.fmt.markerText("t_1", "end")];
  let wrapped = 0;
  for (let i = 0; i < 4000; i += 1) {
    const parts = Array.from({ length: 2 + Math.floor(rnd() * 8) }, () => pick(threadPieces));
    parts.splice(Math.floor(rnd() * parts.length), 0, `${head.fmt.markerText("t_1", "start")}\n\n${pick(["```\nc\n```", "p", "<details>", "</details>"])}\n\n${head.fmt.markerText("t_1", "end")}`);
    const source = `${parts.join("\n\n")}\n\n${block}\n`;
    const a = await outcome(() => base.thread(source)), b = await outcome(() => head.thread(source));
    if (a !== b) { tdiff += 1; if (tdiff < 4) console.log("THREAD DIFF", JSON.stringify(source)); }
    if (source.includes("<details")) wrapped += 1;
  }
  console.log(`thread documents 4000 (${wrapped} with <details>), different ${tdiff}`);

  // Data cells.
  const cellPieces = ["1", "0", "9", ".", "e", "E", "+", "-", "x", " ", "a", "true"];
  let cdiff = 0;
  for (let i = 0; i < 200000; i += 1) {
    const text = `h\n${join(cellPieces, 7)}\n`;
    if (JSON.stringify(base.inline(text, ",")) !== JSON.stringify(head.inline(text, ","))) cdiff += 1;
  }
  console.log(`data cells 200000, different ${cdiff}`);
})();
