// usage: node --import ./scripts/register-myst-patches.mjs c2b-width.cjs <headRoot> <baseRoot> <tables> <cols> <rows including header> <runs>
// First Auto measure, alternating head and base, with and without the shipped style sheet (the specification's method).
const path = require("node:path");
const [head, base, size, cols, rows, runs] = process.argv.slice(2);
const load = (root) => require(path.resolve(root, "out/test/page/chromiumPage.js"));
const roots = { base: load(base), head: load(head) };
const cell = (kind, t, r, c) => [
  `a${c}`, `\`table_${t}_long_identifier_${r}_${c}\``,
  "a few ordinary words of prose in this cell, repeated once more for width", `value ${r}-${c} of set ${t % 7}`,
][kind];
const table = (t) => {
  const row = (f) => `| ${Array.from({ length: +cols }, (_, c) => f(c)).join(" | ")} |`;
  return [row((c) => `H${c}`), row(() => "---"), ...Array.from({ length: +rows - 1 }, (_, r) => row((c) => cell(t % 4, t, r + 1, c)))].join("\n");
};
(async () => {
  const small = (i) => `| Name ${i} | Value | Description |\n| --- | --- | --- |\n| \`id_${i}\` | ${i} | A short sentence about row ${i} of this table. |\n` + (i % 3 === 0 ? `| \`long_identifier_number_${i}_${"x".repeat(60)}\` | ${i} | ${"Many more words here. ".repeat(6)} |\n` : ""); const markdown = Array.from({ length: +size }, (_, i) => small(i)).join("\nText between.\n\n");
  const pages = {};
  for (const name of ["base", "head"]) pages[name] = await roots[name].buildPage(markdown);
  const browser = await roots.head.launch({ skip: (m) => { throw new Error(m); } });
  for (const styles of ["shipped style sheet", "no style sheet"]) {
    const times = { base: [], head: [] };
    const marks = {};
    for (let run = 0; run < +runs; run += 1) {
      for (const name of ["base", "head"]) {
        const h = roots[name];
        const page = await h.openPage(browser, pages[name]);
        if (styles === "no style sheet") await page.evaluate(() => document.querySelectorAll("style, link[rel=stylesheet]").forEach((s) => s.remove()));
        for (let i = 0; i < 5; i += 1) await h.drawn(page);
        times[name].push(Math.round(await page.evaluate(() => {
          void document.body.offsetHeight;
          const t0 = performance.now();
          document.querySelector("[data-sphinx-preview-width-toggle]").click();
          void document.body.offsetHeight;
          return performance.now() - t0;
        })));
        for (let i = 0; i < 5; i += 1) await h.drawn(page);
        marks[name] = await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content table")].map((t) => {
          let e = t;
          while (e.parentElement.id !== "sphinx-myst-preview-content") e = e.parentElement;
          return [e.hasAttribute("data-sphinx-preview-wide"), e.style.getPropertyValue("--sphinx-preview-breakout"),
            e.style.getPropertyValue("--sphinx-preview-breakout-shift"), e.offsetWidth, t.querySelectorAll("[data-sphinx-preview-token]").length].join(" ");
        }));
        await page.context().close();
      }
    }
    const median = (a) => [...a].sort((x, y) => x - y)[Math.floor(a.length / 2)];
    console.log(JSON.stringify({ tables: +size, shape: "PR body tables, 3 columns, 2 or 3 rows", styles, baseMs: times.base, headMs: times.head,
      medianRatio: +(median(times.head) / median(times.base)).toFixed(3), wide: marks.head.filter((m) => m.startsWith("true")).length,
      differing: marks.head.filter((m, i) => m !== marks.base[i]).length, tablesMarked: marks.head.length }));
  }
  await browser.close();
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
