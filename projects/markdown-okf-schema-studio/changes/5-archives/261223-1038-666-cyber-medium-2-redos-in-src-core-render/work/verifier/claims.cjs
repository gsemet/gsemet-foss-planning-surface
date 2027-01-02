// Verifier: (a) each new scenario's input shapes at n, 2n and 4n through the extension's render (head):
// the time must grow about with n; (b) the figures of the "Known issue:" lines, one per process.
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled out> <scratch docs> scaling
//   node ... <this file> <compiled out> <scratch docs> one <shape> <n>
const fs = require("node:fs");
const path = require("node:path");
const src = path.resolve(process.argv[2], "src");
const dir = path.resolve(process.argv[3]);
const [mode, shape, count] = process.argv.slice(4);
const { renderPreviewSource } = require(path.join(src, "core/render/renderPipeline"));
const { createNodeFileSystem } = require(path.join(src, "node-services/nodeFileSystem"));
const { markerText, serializeThreadBlock } = require(path.join(src, "core/comments/inFileFormat"));
const { readThreadSource } = require(path.join(src, "core/comments/inFileSource"));
const { inlineChartFiles } = require(path.join(src, "core/render/chartInline"));
const files = createNodeFileSystem();
const sp = (n) => " ".repeat(n);
const list = (n, f) => Array.from({ length: n }, (_, i) => f(i));
const write = (name, text) => { const f = path.join(dir, name); fs.mkdirSync(path.dirname(f), { recursive: true }); fs.writeFileSync(f, text); return f; };
const block = serializeThreadBlock("t_1", false, [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "first" }], "\n");
const thread = (n) => `${"<details>\n\n".repeat(n)}${markerText("t_1", "start")}passage${markerText("t_1", "end")}\n\n${block}\n`;
const toc = (entry, glob) => "```{toctree}\n" + (glob ? ":glob:\n\n" : "") + entry + "\n```\n";
const render = async (text, name = "s/p.md") => {
  const documentPath = write(name, text);
  return renderPreviewSource({ text, documentPath, workspaceRoot: dir, requestId: 1, enabledMystExtensions: [] }, files);
};
const shapes = {
  "MYST-017 $ spans": [3000, (n) => render(list(n, (i) => `$a${i}$`).join(" ") + "\n")],
  "MYST-017/PREVIEW-012 <div": [25000, (n) => render(`<div>\n${"<div ".repeat(n)}\n`)],
  "PREVIEW-014 value spaces": [25000, (n) => render(`---\no:\n  a: "x${sp(n)}y"\n---\n\n\`= this.o\`\n`)],
  "DIAG-021 data cell (page)": [25000, async (n) => inlineChartFiles({ data: { url: "d.csv" } }, { files: { "d.csv": `a\n${"1".repeat(n)}x\n` } })],
  "MYST-014 entry spaces": [25000, (n) => render(toc(`a${sp(n)}b`))],
  "MYST-014 entry spaces before title": [25000, (n) => render(toc(`a${sp(n)}<b>`))],
  "MYST-014 heading spaces": [25000, (n) => { write(`h${n}/t.md`, `# a${sp(n)}b\n`); return render(toc("t"), `h${n}/p.md`); }],
  "MYST-014 heading [": [25000, (n) => { write(`b${n}/t.md`, `# ${"[".repeat(n)}\n`); return render(toc("t"), `b${n}/p.md`); }],
  "MYST-014 wildcards": [20, (n) => { write(`w/${"a".repeat(100)}.md`, "# t\n"); return render(toc("*a".repeat(n) + "b", true), "w/p.md"); }],
  "MYST-005 <aside spaces": [25000, (n) => render(`<aside${sp(n)}<\n`)],
  "EDIT-005 <a": [25000, (n) => render(`<div>\n${"<a ".repeat(n)}\n`)],
  "PREVIEW-012 <details> spaces": [25000, (n) => render(`<details>${sp(n)}x\n`)],
  "PREVIEW-012 <details open> spaces": [25000, (n) => render(`<details open>${sp(n)}\n`)],
  "PREVIEW-012 <details> blocks": [500, (n) => render("<details>\n\n".repeat(n))],
  "PREVIEW-012 <kbd> blocks": [500, (n) => render("<kbd>\n\n".repeat(n))],
  "PREVIEW-012 colour span blocks": [500, (n) => render('<span style="color:red">\n\n'.repeat(n))],
  "REVIEW-064 <details> + thread": [500, async (n) => { const t = thread(n); await readThreadSource(t); return render(t); }],
};
const paragraph = (tag, n) => `text ${(tag + "x ").repeat(n)}\n`;
const bare = (tag, n) => `a ${tag.repeat(n)}`;
const known = {
  strike: (n) => `${"plain\n".repeat(n)}${"~~a~~\n".repeat(n)}`,
  "bare-colour": (n) => bare('<span style="color:red">', n),
  "bare-details-open": (n) => bare("<details open>", n),
  "bare-kbd-class": (n) => bare('<kbd class="k">', n),
  "bare-a": (n) => bare('<a href="x">', n),
  "bare-b": (n) => bare("<b>", n),
  "colour-open": (n) => paragraph('<span style="color:red">', n),
  "colour-closed": (n) => `text ${'<span style="color:red">x</span> '.repeat(n)}\n`,
  "details-open-attr": (n) => paragraph("<details open>", n),
  "kbd-class": (n) => paragraph('<kbd class="k">', n),
  "span-closed": (n) => `text ${"<span>x</span> ".repeat(n)}\n`,
  "kbd-closed": (n) => `text ${"<kbd>x</kbd> ".repeat(n)}\n`,
  "a-open": (n) => paragraph('<a href="x">', n),
  "a-closed": (n) => `text ${'<a href="x">y</a> '.repeat(n)}\n`,
  "stack-details-blocks": (n) => "<details>\n\n".repeat(n),
  "stack-details-lines": (n) => "<details>\n".repeat(n),
  "stack-kbd-blocks": (n) => "<kbd>\n\n".repeat(n),
  "stack-span-para": (n) => paragraph("<span>", n),
  "stack-details-thread": (n) => thread(n),
};
(async () => {
  await render("# warm\n");
  const timed = async (run) => {
    const started = performance.now();
    try { await run(); return `${(performance.now() - started).toFixed(0)} ms`; }
    catch (error) { return `${(performance.now() - started).toFixed(0)} ms THREW ${error.message.slice(0, 60)}`; }
  };
  if (mode === "scaling") {
    for (const [name, [n, run]] of Object.entries(shapes)) {
      const row = [];
      for (const size of [n, 2 * n, 4 * n]) row.push(`${size}: ${await timed(() => run(size))}`);
      console.log(`${name} | ${row.join(" | ")}`);
    }
    return;
  }
  console.log(`${shape} | ${count} | ${await timed(() => render(known[shape](Number(count))))}`);
})();
