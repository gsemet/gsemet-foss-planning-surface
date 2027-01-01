// One line per case, base and head side by side: node show.cjs <base.json> <head.json> [prefix]
const fs = require("node:fs");
const [basePath, headPath, prefix = ""] = process.argv.slice(2);
const load = (p) => JSON.parse(fs.readFileSync(p, "utf8"));
const base = load(basePath), head = load(headPath);
const unesc = (s) => s.replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, "&");
function line(name, r) {
  if (r.threw) return `THREW ${r.threw}`;
  if (name.startsWith("C6")) {
    const title = /class="okf-frontmatter-link[^>]*? title="([^"]*)"/.exec(r.html);
    const excerpt = /class="okf-link-excerpt" title="([^"]*)"/.exec(r.html);
    return `tooltip=${JSON.stringify(unesc(title?.[1] ?? "(none)"))} excerpt=${JSON.stringify(unesc(excerpt?.[1] ?? "(none)"))}`;
  }
  const fields = Object.entries(r.fields).map(([n, f]) => {
    const issues = f.issues.map((i) => i.replace(/^error: /, "E:")).join(",");
    const links = f.links ? ` links=${f.links.map((l) => l.status)}` : "";
    return `${n}<${f.type}${f.description ? ` "${f.description}"` : ""}${f.enums ? ` enums=${f.enums}` : ""}>[${issues}]${links}`;
  });
  const red = r.red.length ? ` RED(${r.red.length}): ${r.red[0].slice(33, 190)}` : "";
  const other = r.otherInfo.length ? ` info=${JSON.stringify(r.otherInfo)}` : "";
  return `found=${r.schemaFound} ${fields.join(" ")}${red}${other}`;
}
for (const name of Object.keys(head)) {
  if (!name.startsWith(prefix)) continue;
  const h = line(name, head[name]), b = line(name, base[name]);
  console.log(`## ${name}\n  base: ${b === h ? "(same as head)" : b}\n  head: ${h}`);
}
