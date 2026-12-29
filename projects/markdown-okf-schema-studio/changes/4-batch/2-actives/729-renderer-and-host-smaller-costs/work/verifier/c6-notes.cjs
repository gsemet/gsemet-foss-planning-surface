// usage: node --import <root>/scripts/register-myst-patches.mjs c6-notes.cjs <root> <label>
const [root, label] = process.argv.slice(2);
const { render, hash } = require("./render.cjs")(root);
const notes = (n) => Array.from({ length: n }, (_, i) => `Text ${i}[^n${i}].\n\n[^n${i}]: Note ${i}.\n`).join("\n");
// Hostile footnote texts: repeated and unused labels, case, lists, quotes, inline notes, notes in notes.
const pieces = ["Text[^a].\n", "Again[^A] and[^b].\n", "[^a]: First a.\n", "[^A]: Second a.\n", "[^b]: B with[^c].\n", "[^c]: C.\n",
  "- item[^d]\n\n  [^d]: In a list.\n", "> quote[^e]\n>\n> [^e]: In a quote.\n", "Inline^[an *inline* note].\n", "[^unused]: Nobody.\n",
  "   [^f]: Indented.\n\n       More of f.\n", "See[^f].\n", "[^Straße]: S.\n", "Ref[^STRASSE] and[^straße].\n", "```\n[^a]: in code\n```\n",
  ":::{note}\nDirective[^g].\n\n[^g]: G in a directive.\n:::\n", "| h |\n| - |\n| cell[^b] |\n", "# Title[^c]\n", "[^İ]: dotted.\n", "x[^i̇] y[^İ]\n"];
(async () => {
  await render(notes(50));
  const times = {};
  const hashes = {};
  for (const n of [2000, 4000, 8000, 16000]) {
    const runs = [];
    let out;
    for (let r = 0; r < 3; r += 1) {
      const a = performance.now();
      out = await render(notes(n));
      runs.push(Math.round(performance.now() - a));
    }
    times[n] = runs.sort((a, b) => a - b)[1];
    hashes[n] = `${hash(out.html)} ${out.html.length}b diag:${hash(out.diagnostics)}`;
  }
  let state = 42;
  const below = (k) => { state = (state * 48271) % 2147483647; return state % k; };
  const all = [];
  for (let run = 0; run < 1500; run += 1) {
    const text = Array.from({ length: 1 + below(10) }, () => pieces[below(pieces.length)]).join("\n");
    const out = await render(text);
    all.push([out.html, out.diagnostics]);
  }
  console.log(label, JSON.stringify({ medianMs: times, ratio16000over8000: +(times[16000] / times[8000]).toFixed(2) }));
  console.log(label, JSON.stringify(hashes));
  console.log(label, "1500 random footnote texts:", hash(all));
})();
