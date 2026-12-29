// usage: node c8-compare.cjs <headRoot> <dir with head.json base.json 1b8.json and .html.json>
const fs = require("node:fs");
const path = require("node:path");
const [root, dir] = process.argv.slice(2);
const { sanitizeHtmlFragment } = require(path.resolve(root, "out/src/core/security/html-sanitizer.js"));
const read = (n) => JSON.parse(fs.readFileSync(path.join(dir, n), "utf8"));
const context = { outputRoot: process.cwd(), policy: {}, nonce: "n", resolveResource: () => undefined,
  resolveNavigation: () => ({ kind: "blocked" }) };
const clean = (html) => { const r = sanitizeHtmlFragment(html, context); return { html: r.html, codes: r.diagnostics.map((d) => d.code).sort().join(",") }; };
const head = read("head.json"), headHtml = read("head.html.json");
for (const other of ["base", "1b8"]) {
  const o = read(`${other}.json`), oHtml = read(`${other}.html.json`);
  const groups = { sameRender: 0, sameSanitized: [], differentNotCut: [], differentAndCut: [], baseError: [] };
  for (const name of Object.keys(head)) {
    if (o[name].startsWith("ERROR")) { groups.baseError.push(`${name}: ${o[name]} | head ${head[name].slice(0, 5)}`); continue; }
    if (o[name] === head[name]) { groups.sameRender += 1; continue; }
    const a = clean(headHtml[name]), b = clean(oHtml[name]);
    if (a.html === b.html && a.codes === b.codes) groups.sameSanitized.push(name);
    else if (b.codes.includes("truncated-depth")) groups.differentAndCut.push(name);
    else groups.differentNotCut.push(name);
  }
  console.log(`== head against ${other}: same HTML and diagnostics ${groups.sameRender}`);
  for (const k of ["sameSanitized", "differentNotCut", "differentAndCut", "baseError"]) console.log(`  ${k}: ${groups[k].length}`, groups[k].slice(0, 40).join(" ; "));
}
