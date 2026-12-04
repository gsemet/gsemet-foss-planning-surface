// Renders written variants of a source and prints where Studio and a plain reader differ.
const root = process.cwd().split(require("path").sep).join("/");
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const MarkdownIt = require(`${root}/node_modules/markdown-it`);
const S = "<!-- COMMENT:t_1:start -->", E = "<!-- COMMENT:t_1:end -->";
const norm = (html) => html.replace(/<(span|div)\b[^>]*\bdata-okf-comment-(?:start|end)="[^"]*"[^>]*><\/\1>/g, "")
  .replace(/\sdata-(?:[a-z]+-)*line="[^"]*"/g, "").replace(/\bmyst-(tab|tabpanel|radio-group|radio)-\d+/g, "myst-$1").replace(/>\s+</g, "><").replace(/\n{2,}/g, "\n").trim();
const plain = (s) => new MarkdownIt({ html: true }).render(s).replace(/<!--\s*COMMENT:[^\s:]+:(?:start|end|thread)\b[\s\S]*?-->/g, "").replace(/>\s+</g, "><").replace(/\n{2,}/g, "\n").trim();
(async () => {
  const cases = require(require("path").resolve(process.argv[2]));
  for (const [name, source, ...variants] of cases) {
    const base = norm((await renderMyst(source)).html), p = plain(source);
    console.log("===", name, JSON.stringify(source));
    if (process.env.SHOW) console.log("  base", base);
    for (const v of variants) {
      const after = v.replace(/\[\[/g, S).replace(/\]\]/g, E);
      const raw = (await renderMyst(after)).html;
      const html = norm(raw);
      console.log("  ", JSON.stringify(v), "studio", html === base, "plain", plain(after) === p, "start", raw.includes('data-okf-comment-start="t_1"'), "end", raw.includes('data-okf-comment-end="t_1"'));
      if (html !== base) console.log("     got ", html);
      if (process.env.SHOW) console.log("     raw", raw);
    }
  }
})();
