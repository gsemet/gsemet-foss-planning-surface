// usage: node --import <root>/scripts/register-myst-patches.mjs c8-same.cjs <root> <corpusRoot> <out.json>
// The render of nested documents and of the repository's Markdown files: a hash of the HTML and the diagnostics of each.
const fs = require("node:fs");
const path = require("node:path");
const [root, corpus, outFile] = process.argv.slice(2);
const { render, hash } = require("./render.cjs")(root);
const rep = (u, n, sep = "\n") => Array.from({ length: n }, () => u).join(sep);
const unclosed = ["<div>", "<span>", "<details>", "<p>", "<li>", "<dt>", "<dd>", "<h2>", "<a href=\"#x\">", "<b>", "<em>", "<section>", "<ul><li>", "<table><tr><td>", "<blockquote>", "<kbd>", "<sup>", "<figure>", "<center>", "<option>"];
const closed = [["<div>", "</div>"], ["<span>", "</span>"], ["<details>", "</details>"], ["<ul><li>", "</li></ul>"], ["<table><tr><td>", "</td></tr></table>"], ["<blockquote>", "</blockquote>"]];
const inner = "# Heading\n\n**bold** text[^n]\n\n| a | b |\n|:--|--:|\n| 1 | 2 |\n\n- [ ] task\n\n```python\nx = 1\n```\n\n[^n]: note";
const docs = {};
for (const unit of unclosed) {
  for (const n of [1, 3, 40, 120, 250, 254, 255, 256, 257, 300, 499, 500, 501, 600, 700, 1000, 1500]) {
    docs[`unclosed ${unit} x${n}`] = `# T\n\n${rep(unit, n)}\nbody\n\nafter **the** block\n`;
  }
  docs[`unclosed ${unit} x3 with content`] = `${rep(unit, 3)}\n\n${inner}\n`;
  docs[`unclosed ${unit} x120 with content`] = `${rep(unit, 120)}\n\n${inner}\n`;
  docs[`unclosed ${unit} x300 one line`] = `${rep(unit, 300, "")}text\n`;
  docs[`unclosed ${unit} x300 blank lines`] = `${rep(unit, 300, "\n\n")}\n\ntext\n`;
}
for (const [open, close] of closed) {
  for (const n of [5, 60, 120, 200, 250, 256, 300]) {
    docs[`closed ${open} x${n}`] = `# T\n\n${rep(open, n)}\ninside\n${rep(close, n)}\n\nafter\n`;
    docs[`closed ${open} x${n} with markdown`] = `${rep(open, n, "\n\n")}\n\n${inner}\n\n${rep(close, n, "\n\n")}\n`;
  }
}
for (const n of [5, 50, 100, 120, 200]) {
  const fences = Array.from({ length: n }, (_, i) => ":".repeat(3 + n - i));
  docs[`closed note x${n}`] = `${fences.map((f) => `${f}{note}`).join("\n")}\ninside **x**\n${[...fences].reverse().join("\n")}\n`;
  docs[`quotes x${n}`] = `${"> ".repeat(n)}deep\n`;
  docs[`lists x${n}`] = `${Array.from({ length: n }, (_, i) => `${"  ".repeat(i)}- item ${i}`).join("\n")}\n`;
  docs[`emphasis x${n}`] = `${"*a ".repeat(n)}b${" a*".repeat(n)}\n`;
}
let files = 0;
const walk = (dir) => {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
    if (["node_modules", "out", ".git", "vendor"].includes(entry.name)) continue;
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(p);
    else if (entry.name.endsWith(".md")) { docs[`file ${path.relative(corpus, p).replace(/\\/g, "/")}`] = fs.readFileSync(p, "utf8"); files += 1; }
  }
};
walk(corpus);
(async () => {
  const result = {};
  const keep = {};
  for (const [name, text] of Object.entries(docs)) {
    try {
      const out = await render(text);
      result[name] = hash([out.html, out.diagnostics, out.plantUmlBases ?? null]);
      keep[name] = out.html;
    } catch (error) {
      result[name] = `ERROR ${String(error.message).slice(0, 60)}`;
    }
  }
  fs.writeFileSync(outFile, JSON.stringify(result));
  fs.writeFileSync(outFile.replace(".json", ".html.json"), JSON.stringify(keep));
  console.log(root, "documents", Object.keys(docs).length, "of which repository files", files, "errors", Object.values(result).filter((v) => v.startsWith("ERROR")).length);
  process.exit(0);
})();
