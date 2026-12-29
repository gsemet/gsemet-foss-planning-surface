// usage: node c1-dollars.cjs <headRoot> <baseRoot>   (roots hold out/src)
const fs = require("node:fs");
const path = require("node:path");
const [head, base] = process.argv.slice(2);
const load = (root) => require(path.resolve(root, "out/src/core/render/mystInlineTransforms.js")).prepareDollarAmounts;
const h = load(head);
const b = load(base);
const fill = (unit, size) => unit.repeat(Math.ceil(size / unit.length)).slice(0, size);
const inputs = [
  ["backtick space $ space", (n) => fill("` $ ", n)],
  ["$ backtick space", (n) => fill("$` ", n)],
  ["<a $", (n) => fill("<a $", n)],
  ["<a after one $", (n) => "$ " + fill("<a", n)],
  ["(PR body) one backtick run", (n) => "a $ " + "`".repeat(n)],
];
const time = (f, s, runs) => {
  const t = [];
  for (let i = 0; i < runs; i += 1) {
    const a = process.hrtime.bigint();
    f(s);
    t.push(Number(process.hrtime.bigint() - a) / 1e6);
  }
  return t.sort((x, y) => x - y)[Math.floor(t.length / 2)];
};
const KB = 1024;
for (const [name, make] of inputs) {
  const row = { input: name };
  const slow = name.startsWith("(PR");
  for (const kb of [50, 100, 200]) {
    const s = make(kb * KB);
    h(s);
    row[`head${kb}`] = +time(h, s, 7).toFixed(2);
    if (!(slow && kb === 200)) {
      row[`base${kb}`] = +time(b, s, slow || kb === 200 ? 1 : 3).toFixed(1);
      if (h(s) !== b(s)) row[`DIFF${kb}`] = true;
      else row[`equal${kb}`] = true;
    }
  }
  row.ratio200over100 = +(row.head200 / row.head100).toFixed(2);
  console.log(JSON.stringify(row));
}
// equality on random hostile texts and on the repository's Markdown files
const pieces = ["$", "$", "$$", "`", "`", "``", "```", "````", "~", "~~~", "<", "<a", "</a", "<!--", "--", "-->", ">", "<!", "<?", "<=",
  "\\", " ", " ", "   ", "    ", "\n", "\n", "\r\n", "\t", "x", "5", ".", "price ", "é", "$5 and $6"];
let state = 12345;
const below = (n) => { state = (state * 48271) % 2147483647; return state % n; };
let diffs = 0;
let changed = 0;
const N = 300000;
for (let run = 0; run < N; run += 1) {
  const s = Array.from({ length: 1 + below(40) }, () => pieces[below(pieces.length)]).join("");
  const e = b(s);
  if (h(s) !== e) { diffs += 1; if (diffs < 4) console.log("DIFF", JSON.stringify(s)); }
  if (e !== s) changed += 1;
}
console.log(`random texts ${N}, rewritten by the former code ${changed}, differences ${diffs}`);
let files = 0;
let withDollar = 0;
let fileDiffs = 0;
const walk = (dir) => {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (["node_modules", "out", ".git", "vendor"].includes(entry.name)) continue;
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(p);
    else if (entry.name.endsWith(".md")) {
      const s = fs.readFileSync(p, "utf8");
      files += 1;
      if (s.includes("$")) withDollar += 1;
      if (h(s) !== b(s)) { fileDiffs += 1; console.log("FILEDIFF", p); }
    }
  }
};
walk(head);
console.log(`repository Markdown files ${files}, with a $ ${withDollar}, differences ${fileDiffs}`);
