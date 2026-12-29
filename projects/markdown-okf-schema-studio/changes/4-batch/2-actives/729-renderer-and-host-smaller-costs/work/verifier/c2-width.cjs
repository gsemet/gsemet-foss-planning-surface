// usage: node --import ./scripts/register-myst-patches.mjs c2-width.cjs <headRoot> <baseRoot> <tables...>
const path = require("node:path");
const [head, base, ...sizes] = process.argv.slice(2);
const load = (root) => require(path.resolve(root, "out/test/page/chromiumPage.js"));
const roots = { base: load(base), head: load(head) };

// Tables of 30 cells (5 columns, 6 rows), four kinds in turn: short, long identifiers, prose, medium.
const cell = (kind, t, r, c) => [
  `a${c}`,
  `\`table_${t}_long_identifier_${r}_${c}\``,
  "a few ordinary words of prose in this cell, repeated once more for width",
  `value ${r}-${c} of set ${t % 7}`,
][kind];
const table = (t) => {
  const kind = t % 4;
  const row = (f) => `| ${[0, 1, 2, 3, 4].map(f).join(" | ")} |`;
  return [row((c) => `H${c}`), row(() => "---"), ...[1, 2, 3, 4, 5].map((r) => row((c) => cell(kind, t, r, c)))].join("\n");
};

const run = async (name, pagePath, browser) => {
  const h = roots[name];
  const page = await h.openPage(browser, pagePath);
  await page.evaluate(async () => { for (let i = 0; i < 5; i += 1) await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r))); });
  const times = await page.evaluate(async () => {
    const content = document.getElementById("sphinx-myst-preview-content");
    void content.offsetHeight;
    const t0 = performance.now();
    document.querySelector("[data-sphinx-preview-width-toggle]").click();
    void content.offsetHeight;
    const sync = performance.now() - t0;
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    return { sync, drawn: performance.now() - t0 };
  });
  for (let i = 0; i < 5; i += 1) await h.drawn(page);
  const marks = await page.evaluate(() => [...document.querySelectorAll("#sphinx-myst-preview-content table")].map((t) => {
    let e = t;
    while (e.parentElement.id !== "sphinx-myst-preview-content") e = e.parentElement;
    return [e.hasAttribute("data-sphinx-preview-wide"), e.style.getPropertyValue("--sphinx-preview-breakout"),
      e.style.getPropertyValue("--sphinx-preview-breakout-shift"), e.offsetWidth,
      t.querySelectorAll("[data-sphinx-preview-token], [data-okf-token-cell]").length, t.offsetWidth, t.offsetHeight].join(" ");
  }));
  const tokenAttributes = await page.evaluate(() => {
    const counts = {};
    for (const c of document.querySelectorAll("#sphinx-myst-preview-content td, #sphinx-myst-preview-content th")) {
      for (const a of c.attributes) counts[a.name] = (counts[a.name] ?? 0) + 1;
    }
    return counts;
  });
  await page.context().close();
  return { times, marks, tokenAttributes };
};

(async () => {
  for (const size of sizes.map(Number)) {
    const markdown = `# Tables\n\n${Array.from({ length: size }, (_, t) => table(t)).join("\n\n")}\n`;
    const result = {};
    for (const name of ["head", "base"]) {
      const h = roots[name];
      const pagePath = await h.buildPage(markdown);
      const browser = await h.launch({ skip: (m) => { throw new Error(m); } });
      result[name] = await run(name, pagePath, browser);
      await browser.close();
    }
    const { head: a, base: b } = result;
    const differing = a.marks.filter((m, i) => m !== b.marks[i]).length;
    console.log(JSON.stringify({
      tables: size, cells: size * 30,
      baseMs: { sync: Math.round(b.times.sync), drawn: Math.round(b.times.drawn) },
      headMs: { sync: Math.round(a.times.sync), drawn: Math.round(a.times.drawn) },
      headOverBase: +(a.times.drawn / b.times.drawn).toFixed(3),
      measuredTables: a.marks.length, baseTables: b.marks.length,
      wide: a.marks.filter((m) => m.startsWith("true")).length,
      distinctMarks: new Set(a.marks).size, differing,
      cellAttributesHead: a.tokenAttributes, cellAttributesBase: b.tokenAttributes,
      sample: a.marks.slice(0, 4),
    }));
  }
  process.exit(0);
})().catch((error) => { console.error(error); process.exit(1); });
