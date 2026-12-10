// Renders the same documents through the preview pipeline of base (origin/main) and head, and compares.
// usage: node --import ./scripts/register-myst-patches.mjs diff-render.js <worktree>   (cwd = worktree)
const fs = require("node:fs"), path = require("node:path"), cp = require("node:child_process"), crypto = require("node:crypto");
const wt = process.argv[2];
const esbuild = require(path.join(wt, "node_modules/esbuild"));
const baseDir = path.join(wt, "out/verifier-base");
fs.rmSync(baseDir, { recursive: true, force: true });
fs.cpSync(path.join(wt, "out/src"), path.join(baseDir, "src"), { recursive: true });
for (const m of ["mystContextTags", "mystBoxLines"]) {
  const src = cp.execFileSync("git", ["-C", wt, "show", `origin/main:src/core/render/${m}.ts`]).toString();
  const out = esbuild.transformSync(src, { loader: "ts", format: "cjs", target: "es2022" }).code;
  fs.writeFileSync(path.join(baseDir, `src/core/render/${m}.js`), out);
}
const load = (root) => {
  const find = (name, dir) => { for (const e of fs.readdirSync(dir, { withFileTypes: true })) { const p = path.join(dir, e.name); if (e.isDirectory()) { const r = find(name, p); if (r) return r; } else if (e.name === name) return p; } };
  const test = fs.readFileSync(path.join(wt, "out/test/security/trustReq.pageBuild.requirements.test.js"), "utf8");
  const from = (symbol) => {
    // module that the product test imports the symbol from
    const names = [...test.matchAll(/const (\w+) = require\("([^"]+)"\)/g)];
    const use = new RegExp(`\\(0, (\\w+)\\.${symbol}\\)`).exec(test);
    const spec = names.find((n) => n[1] === use[1])[2];
    const abs = path.resolve(wt, "out/test/security", spec);
    return require(spec.startsWith(".") ? path.join(root, path.relative(path.join(wt, "out"), abs)) : spec)[symbol];
  };
  return { render: from("renderPreviewDocument"), page: from("buildPreviewWebviewHtml"), fsys: from("createNodeFileSystem"), assets: from("fakeAssetResolver") };
};
const rootFor = (root) => { // fakeAssetResolver lives under out/test
  if (root !== path.join(wt, "out") && !fs.existsSync(path.join(root, "test"))) fs.cpSync(path.join(wt, "out/test"), path.join(root, "test"), { recursive: true });
  return root;
};
const base = load(rootFor(baseDir)), head = load(path.join(wt, "out"));
const dir = path.join(wt, "out/verifier-doc");
fs.mkdirSync(dir, { recursive: true });
const norm = (s) => s.replace(/'nonce-[^']+'/g, "'nonce-N'").replace(/nonce="[^"]+"/g, 'nonce="N"').replace(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/g, "UUID");
async function run(side, markdown, withPage) {
  const documentPath = path.join(dir, "page.md");
  fs.writeFileSync(documentPath, markdown);
  const r = await side.render({ files: side.fsys(), document: { uri: { scheme: "file", fsPath: documentPath }, languageId: "markdown", version: 1, getText: () => markdown }, workspaceRoot: dir, requestId: 1, isWorkspaceTrusted: () => true, plantUmlEngine: "builtin" });
  const out = { html: norm(r.html), diagnostics: JSON.stringify(r.diagnostics) };
  if (withPage) {
    const assets = side.assets({ cspSource: "vscode-webview://csp", url: (f) => `webview:/${f}`, extensionRoot: dir });
    out.page = norm((await side.page(side.fsys(), r.html, dir, assets, undefined, undefined, undefined, undefined, true, [], "builtin")).html);
  }
  return out;
}
const sha = (s) => crypto.createHash("sha256").update(s ?? "").digest("hex").slice(0, 12);
const nested = (n, body, name = "ctx-x") => `<${name}>\n`.repeat(n) + body + `\n</${name}>`.repeat(n);
const named = {
  shallow: "# T\n\n<outer>\n<inner>\ntext\n</inner>\n</outer>\n\nafter\n",
  "shallow-alert-crlf": "# T\n\n<outer>\n<middle>\n<inner>\n> [!NOTE]\n> careful\n</inner>\n</middle>\n</outer>\n\nafter\n".replace(/\n/g, "\r\n"),
  "deep-alert": `intro\n\n${nested(300, "> [!WARNING]\n> careful\n\n**bold**")}\n\nafter\n`,
  "deep-alert-crlf": `intro\n\n${nested(300, "> [!WARNING]\n> careful\n\n**bold**")}\n\nafter\n`.replace(/\n/g, "\r\n"),
  "deep-plain-crlf": `intro\n\n${nested(300, "text")}\n\nafter\n`.replace(/\n/g, "\r\n"),
  "deep-20000-plain": nested(20000, "body"),
  "deep-4000-alert-crlf": `${nested(4000, "> [!TIP]\n> x")}\n`.replace(/\n/g, "\r\n"),
  "shallow-alert-lf": "# T\n\n<outer>\n<middle>\n<inner>\n> [!NOTE]\n> careful\n</inner>\n</middle>\n</outer>\n\nafter\n",
  "mid-alert-crlf": "# T\n\n<outer>\n<inner>\n\n> [!NOTE]\n> careful\n\n</inner>\n</outer>\n\nafter\n".replace(/\n/g, "\r\n"),
  "shallow-plain-crlf": "# T\n\n<outer>\n<inner>\ntext\n</inner>\n</outer>\n\nafter\n".replace(/\n/g, "\r\n"),
  boxes: "> [!NOTE]\n> <details>\n> <summary>s</summary>\n>\n> inside\n>\n> </details>\n\n:::{note}\n<div>\n<div>\n<p>a</p>\n</div>\n</span>\n</div>\n<b><i>x\n</b>\n:::\n",
};
const atoms = ["<outer>", "</outer>", "<ctx-x>", "</ctx-x>", "<y_c>", "</y_c>", "<search>", "</search>", "<div>", "</div>", "<pre>", "</pre>", "<x>", "</x>", "text", "**b**", "", " ", "\t", "> [!NOTE]", "> q", "```", "~~~", ":::{note}", ":::", "$$", "<!--", "-->", "- item", "  indented", "    code", "# H", "(l)=", "% c", "---", "|a|b|", "|-|-|", ": def", "\u0000", "a\rb", "<br>", "[^f]: n", "{ctx}`x`", "<?php", "<![CDATA[", "  <ctx-x>", "<ctx-x> "];
let seed = 12345;
const rnd = (n) => { seed = (seed * 48271) % 2147483647; return seed % n; };
const names = ["outer", "ctx-x", "x", "search", "inner", "a1"];
function randomDoc() {
  let lines = [];
  const len = 1 + rnd(5);
  for (let i = 0; i < len; i++) lines.push(atoms[rnd(atoms.length)]);
  const depth = 1 + rnd(5);
  for (let d = 0; d < depth; d++) {
    const n = names[rnd(names.length)];
    lines = [`<${n}>`, ...lines, `</${rnd(12) ? n : names[rnd(names.length)]}>`];
    if (!rnd(6)) lines.splice(rnd(lines.length), 0, atoms[rnd(atoms.length)]);
  }
  const wrap = rnd(10);
  if (wrap === 0) lines = lines.map((l) => `> ${l}`);
  if (wrap === 1) lines = lines.map((l, i) => (i ? `  ${l}` : `- ${l}`));
  if (wrap === 2) lines = [":::{note}", ...lines, ":::"];
  return (rnd(2) ? "p\n\n" : "") + lines.join(rnd(4) ? "\n" : "\r\n") + "\n";
}
(async () => {
  let failed = 0;
  for (const [label, doc] of Object.entries(named)) {
    let t = Date.now(); const b = await run(base, doc, true); const tb = Date.now() - t; t = Date.now(); const h = await run(head, doc, true); const th = Date.now() - t;
    const same = ["html", "diagnostics", "page"].every((k) => b[k] === h[k]);
    if (!same) failed++;
    if (process.env.SHOW || ["shallow","shallow-alert-crlf","deep-4000-alert-crlf"].includes(label)) console.log("OUTPUT", label, JSON.stringify(h.html.slice(0, 600)));
    console.log(`${label}: ${same ? "SAME" : "DIFFERENT"} base ${tb} ms head ${th} ms html ${sha(b.html)}/${sha(h.html)} (${h.html.length} chars) page ${sha(b.page)}/${sha(h.page)} diagnostics ${b.diagnostics === h.diagnostics ? h.diagnostics.slice(0, 120) : "DIFFER"} marker=${h.page.includes("[Content cut")} alert=${h.html.includes("markdown-alert") || h.html.includes("admonition")}`);
  }
  const count = Number(process.argv[3] ?? 6000);
  let diff = 0, split = 0, errors = 0;
  for (let i = 0; i < count; i++) {
    const doc = randomDoc();
    let b, h;
    try { b = await run(base, doc, false); } catch (e) { b = { html: `ERR ${e.message}`, diagnostics: "" }; errors++; }
    try { h = await run(head, doc, false); } catch (e) { h = { html: `ERR ${e.message}`, diagnostics: "" }; }
    if (b.html !== h.html || b.diagnostics !== h.diagnostics) { if (++diff <= 5) console.log("DIFF", JSON.stringify(doc)); }
    if (h.html.includes("myst-context-admonition")) split++;
  }
  console.log(`random documents: ${count}, differences: ${diff}, with context tags in the output: ${split}, base render errors: ${errors}`);
  fs.rmSync(baseDir, { recursive: true, force: true });
  fs.rmSync(dir, { recursive: true, force: true });
  process.exitCode = failed || diff ? 1 : 0;
})();
