// Verifier: the scans that run only when the project's MyST extensions are known (the syntax check of
// detectMystSyntax), through renderPreviewSource with enabledMystExtensions, plus `<a ` with no `>` after.
//   node --import ./scripts/register-myst-patches.mjs <this file> <compiled out folder>
const path = require("node:path");
const crypto = require("node:crypto");
const src = path.resolve(process.argv[2], "src");
const { renderPreviewSource } = require(path.join(src, "core/render/renderPipeline"));
const { createNodeFileSystem } = require(path.join(src, "node-services/nodeFileSystem"));

const cases = [
  ["dollar spans, 4000", Array.from({ length: 4000 }, (_, i) => `$a${i}$`).join(" ") + "\n"],
  ["dollar spans, 12000", Array.from({ length: 12000 }, (_, i) => `$a${i}$`).join(" ") + "\n"],
  ["<div x 40000 (admonition test)", `<div ${"<div ".repeat(40000)}\n`],
  ["<a x 60000, no > after", `<div>\n${"<a ".repeat(60000)}\n`],
  ["syntax lines of a mixed page", 'Intro costs $19 and ($200).\n\n$a$ and $b c$\nthen $a$ again\nand $b\nc$ and $d$\n\n<div id="x">\n<div\n class="note admonition">t</div>\n\n<div>\n<p class="admonition">no</p>\n\n<p><div class=\'admonition\'>yes</div>\n\n- item $z$\n\n> quote $q$ $a$\n'],
  ["admonition only after a closed div", '<div></div>\n<p class="admonition">x</p>\n'],
];

(async () => {
  const files = createNodeFileSystem();
  const documentPath = path.resolve("out/verifier-probe.md");
  const render = (text, enabled) => renderPreviewSource({ text, documentPath, requestId: 1, ...(enabled ? { enabledMystExtensions: enabled } : {}) }, files);
  await render("# warm\n", []);
  for (const [name, text] of cases) {
    const started = performance.now();
    const out = await render(text, []);
    const ms = performance.now() - started;
    const json = JSON.stringify([out.html, out.diagnostics]);
    console.log(`${name} | ${ms.toFixed(0)} ms | ${crypto.createHash("sha256").update(json).digest("hex").slice(0, 10)} (${json.length}) | ${JSON.stringify(out.diagnostics.map((d) => `${d.line}: ${d.message.slice(0, 40)}`))}`);
  }
})();
