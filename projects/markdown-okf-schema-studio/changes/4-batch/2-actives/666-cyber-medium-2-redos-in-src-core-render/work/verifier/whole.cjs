// Verifier: crafted documents through the extension's own render (renderPreviewSource with the Node
// file system: includes, toctree targets and glob listing read from disk), one compiled copy at a time.
// From the worktree:
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled out folder> <scratch folder>
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const src = path.resolve(process.argv[2], "src");
const dir = path.resolve(process.argv[3]);
const { renderPreviewSource } = require(path.join(src, "core/render/renderPipeline"));
const { createNodeFileSystem } = require(path.join(src, "node-services/nodeFileSystem"));
const { inlineChartFiles } = require(path.join(src, "core/render/chartInline"));
const { markerText, serializeThreadBlock } = require(path.join(src, "core/comments/inFileFormat"));

const sp = (n) => " ".repeat(n);
const write = (name, text) => {
  const file = path.join(dir, name);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, text, "utf8");
  return file;
};
const toc = (entry, glob) => "# Page\n\nBefore.\n\n```{toctree}\n" + (glob ? ":glob:\n\n" : "") + entry + "\n```\n\nAfter.\n";
const never = (tag, n) => `${`${tag}\n\n`.repeat(n)}end\n`;
const thread = serializeThreadBlock("t_1", false, [{ id: "c_1", author: "Ada", createdAt: "2026-12-03T13:00:00.000Z", body: "first" }], "\n");

write("h1/target.md", `# a${sp(60000)}b\n`);
write("h2/target.md", `# ${"[".repeat(100000)}\n`);
write("g1/" + "a".repeat(30) + ".md", "# Long name\n");
write("g2/" + "a".repeat(27) + ".md", "# Long name\n");
for (const name of ["a.md", "ab.md", "b.md", "x.md", "y.md", "sub/c.md"]) write("e/" + name, `# ${name}\n`);

// [name, document path, text]
const cases = [
  ["dollar spans, 12000", "c/p.md", Array.from({ length: 12000 }, (_, i) => `$a${i}$`).join(" ") + "\n"],
  ["object value, 100000 spaces", "c/p.md", `---\no:\n  a: "x${sp(100000)}y"\n---\n\nValue: \`= this.o\`\n`],
  ["toctree entry, 100000 spaces", "c/p.md", toc(`a${sp(100000)}b`)],
  ["target heading, 60000 spaces", "h1/p.md", toc("target")],
  ["target heading, 100000 [", "h2/p.md", toc("target")],
  ["context tag, 100000 spaces", "c/p.md", `<aside${sp(100000)}<\n`],
  ["<a x 60000 in one HTML block", "c/p.md", `<div>\n${"<a ".repeat(60000)}\n</div>\n`],
  ["<details> + 100000 spaces", "c/p.md", `<details>${sp(100000)}x\n`],
  ["<details> + 450000 spaces", "c/p.md", `<details>${sp(450000)}x\n`],
  ["<div x 100000 in one HTML block", "c/p.md", `<div>\n${"<div ".repeat(100000)}\n`],
  ["<div x 40000 (admonition test)", "c/p.md", `<div ${"<div ".repeat(40000)}\n`],
  ["<details> never closed, 2000 blocks", "c/p.md", never("<details>", 2000)],
  ["<kbd> never closed, 2000 blocks", "c/p.md", never("<kbd>", 2000)],
  ["colour span never closed, 2000 blocks", "c/p.md", never('<span style="color:red">', 2000)],
  ["2000 <details> and a comment thread", "c/p.md", `${"<details>\n\n".repeat(2000)}${markerText("t_1", "start")}passage${markerText("t_1", "end")}\n\n${thread}\n`],
  ["nested: span opened in a details, closed after it", "c/p.md", '<details>\n\n<span style="color:red">\n\ntext\n\n</details>\n\nmore\n\n</span>\n\n<kbd>\n\n<details>\n\n</kbd>\n\nk\n\n</details>\n'],
  ["glob *a x14 b, name of 30 a", "g1/p.md", toc("*a".repeat(14) + "b", true)],
  ["glob []*(a+)+[b], name of 27 a", "g2/p.md", toc("[]*(a+)+[b]", true)],
  ["exception []a]*", "e/p.md", toc("[]a]*", true)],
  ["exception []", "e/p.md", toc("[]", true)],
  ["exception []*x[y]", "e/p.md", toc("[]*x[y]", true)],
  ["exception []*[a]", "e/p.md", toc("[]*[a]", true)],
  ["invalid class [z-a]", "e/p.md", toc("[z-a]*", true)],
  ["ordinary globs", "e/p.md", toc("*\n**/*\n?\n[ab]*\n[!a]*\n[!]\nsub/*\n**\na[\n{a,b}*", true)],
];

(async () => {
  const files = createNodeFileSystem();
  const render = (documentPath, text) => renderPreviewSource({ text, documentPath, workspaceRoot: dir, requestId: 1 }, files);
  await render(path.join(dir, "c/p.md"), "# warm\n");
  for (const [name, at, text] of cases) {
    const documentPath = write(at, text);
    const started = performance.now();
    let line;
    try {
      const out = await render(documentPath, text);
      const ms = performance.now() - started;
      const json = JSON.stringify([out.html, out.diagnostics]);
      line = `${ms.toFixed(0)} ms | ${crypto.createHash("sha256").update(json).digest("hex").slice(0, 10)} (${json.length})`;
      if (/^(exception|invalid|ordinary|glob)/u.test(name)) {
        const links = [...out.html.matchAll(/<a[^>]*myst-toctree-link[^>]*>/gu)].map((m) => /href="([^"]*)"/u.exec(m[0])?.[1]);
        const missing = [...out.html.matchAll(/class="myst-toctree-missing"[^>]*>([^<]*)</gu)].map((m) => m[1]);
        line += `\n    links ${JSON.stringify(links)} missing ${JSON.stringify(missing)} "After." ${out.html.includes("After.")} diagnostics ${JSON.stringify(out.diagnostics.map((d) => d.message.slice(0, 120)))}`;
      }
    } catch (error) {
      line = `${(performance.now() - started).toFixed(0)} ms | THREW ${error.name}: ${error.message.slice(0, 160)}`;
    }
    console.log(`${name} | ${line}`);
  }
  // The data cell: the page reads the CSV the render hands over (vegaView calls inlineChartFiles).
  const csv = `a\n${"1".repeat(100000)}x\n1.\n.5\n1e3\n1.x\n`;
  const started = performance.now();
  const spec = inlineChartFiles({ data: { url: "d.csv" } }, { files: { "d.csv": csv } });
  const json = JSON.stringify(spec);
  console.log(`chart data cell, 100000 digits (page module) | ${(performance.now() - started).toFixed(0)} ms | ${crypto.createHash("sha256").update(json).digest("hex").slice(0, 10)} (${json.length}) ${JSON.stringify(spec.data.values.slice(1))}`);
})();
