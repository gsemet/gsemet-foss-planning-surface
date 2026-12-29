// usage: node --import <root>/scripts/register-myst-patches.mjs c7-deep.cjs <root> <label>
// Render and page build on the main thread, as the in-process fallback; then the sanitized page and its diagnostics.
const path = require("node:path");
const fs = require("node:fs");
const [root, label] = process.argv.slice(2);
const h = require(path.resolve(root, "out/test/page/chromiumPage.js"));
const lines = (u, n) => Array.from({ length: n }, () => u).join("\n");
const cases = [["<div>", 16000], ["<span>", 16000], ["<p>", 16000], ["<li>", 16000], ["<details>", 16000], [":::{note}", 2000]];
(async () => {
  for (const [unit, n] of cases) {
    const source = `# Before\n\n${lines(unit, n)}\nLast line inside.\n`;
    const a = performance.now();
    try {
      const page = await h.buildPage(source);
      const html = fs.readFileSync(page, "utf8");
      const content = /<main id="sphinx-myst-preview-content"[^>]*>([^]*?)<\/main>/u.exec(html)?.[1] ?? html;
      const diagnostics = [...new Set(h.diagnosticsOfPage(page).map((d) => d.code))];
      const record = h.recordOfPage(page);
      console.log(label, `${unit} x ${n}`.padEnd(20), "rendered", JSON.stringify({ ms: Math.round(performance.now() - a),
        renderDiagnostics: diagnostics, pageDiagnosticsInHtml: (html.match(/truncated-depth/gu) ?? []).length,
        markers: (content.match(/Content nested too deeply[^<]*|data-okf-truncated[a-z-]*|truncated[^<"]{0,40}/gu) ?? []).slice(0, 3),
        tags: (content.match(new RegExp(unit.startsWith("<") ? unit.replace(">", "[ >]") : "admonition[ \"]", "gu")) ?? []).length,
        lastLineShown: content.includes("Last line inside"), bytes: content.length }));
      for (const k of Object.keys(record)) if (/diagnostic/iu.test(k)) console.log(label, "  record", k, JSON.stringify(record[k]).slice(0, 300));
    } catch (error) {
      console.log(label, `${unit} x ${n}`.padEnd(20), "ERROR", error.constructor.name, String(error.message).slice(0, 80));
    }
  }
  process.exit(0);
})();
