// Verifier probe of CR-608: a code block in containers the Coder's test does not use. Is the cover the
// colour of the block, and does the margin hold at both ends? Also the claims on line highlights and
// file names. Run with cwd = a compiled worktree:
//   node --import ./scripts/register-myst-patches.mjs <this file> <base|head>
"use strict";
const path = require("node:path");
const fs = require("node:fs");
const root = process.cwd();
const label = process.argv[2];
const load = (p) => require(path.join(root, p));
const { chromium } = load("node_modules/playwright-core");
const { readPng, colourAt, sameColour } = load("out/test/page/pngPixels");
// openPage, settle and setMode of probe.js, taken from its source so that both probes open the same page.
const source = fs.readFileSync(path.join(__dirname, "probe.js"), "utf8");
const helpers = source.slice(source.indexOf("const load = "), source.indexOf("const PRE = ")).replace(/const evidence = .*\n.*mkdirSync\(evidence.*\n/, "");
const { openPage, settle, setMode } = new Function("require", "path", "fs", "os", "root", "pathToFileURL",
  `${helpers}\nreturn { openPage, settle, setMode };`)(require, path, fs, require("node:os"), root, require("node:url").pathToFileURL);

const fence = (indent = "") => ["```text", "c_start", "```"].map((l) => indent + l);
const CONTEXTS = {
  plain: [...fence()],
  quote: ["> quoted", ">", ...fence("> ")],
  "tab-set": ["`````{tab-set}", "````{tab-item} One", ...fence(), "````", "`````"],
  dropdown: ["````{dropdown} More", ":open:", ...fence(), "````"],
  card: ["````{card} Title", ...fence(), "````"],
  "grid card": ["`````{grid} 1", "````{grid-item-card} Title", ...fence(), "````", "`````"],
  sidebar: ["````{sidebar} Side", ...fence(), "````"],
  margin: ["````{margin}", ...fence(), "````"],
  topic: ["````{topic} Subject", ...fence(), "````"],
  "list-table row": ["````{list-table}", ":header-rows: 1", "", "* - head", "* - first", "* - ```text", "    c_start", "    ```", "````"],
  "list-table header": ["````{list-table}", ":header-rows: 1", "", "* - ```text", "    c_start", "    ```", "* - body", "````"],
  "definition list": ["Term", ": Definition", "", ...fence("  ")],
  "versionadded": ["````{versionadded} 1.0", ...fence(), "````"],
  "seealso": ["````{seealso}", ...fence(), "````"],
  "warning": ["````{warning}", ...fence(), "````"],
  "admonition title": ["````{admonition} Own title", ":class: tip", ...fence(), "````"],
  "colon note": [":::{note}", ...fence(), ":::"],
  "github alert": ["> [!NOTE]", "> text", ">", ...fence("> ")],
  "html details": ["<details open>", "<summary>S</summary>", "", ...fence(), "", "</details>"],
  "html div": ["<div>", "", ...fence(), "", "</div>"],
  "code-cell": ["```{code-cell} python", "c_start = 1", "```"],
  "code directive": ["```{code} python", "c_start = 1", "```"],
  "indented": ["Paragraph.", "", "    c_start"],
};

const PRE = "#sphinx-myst-preview-content pre";
async function colours(page, hover) {
  const count = await page.locator(PRE).count();
  const found = [];
  for (let at = 0; at < count; at += 1) {
    await page.evaluate(({ at, PRE }) => document.querySelectorAll(PRE)[at].scrollIntoView({ block: "center" }), { at, PRE });
    await settle(page);
    const g = await page.evaluate(({ at, PRE }) => {
      const pre = document.querySelectorAll(PRE)[at];
      const box = pre.getBoundingClientRect();
      const code = pre.querySelector("code");
      const r = code && code.getBoundingClientRect();
      return {
        left: box.left, top: box.top, innerRight: box.left + pre.clientLeft + pre.clientWidth, width: box.width, y: r && r.top + 6,
        em: parseFloat(getComputedStyle(pre).fontSize), display: getComputedStyle(pre).display,
        cover: getComputedStyle(pre, "::after").content,
      };
    }, { at, PRE });
    if (g.width === 0 || !g.y) { found.push({ at, hidden: true }); continue; }
    if (hover) await page.mouse.move(g.left + 10, g.y); else await page.mouse.move(0, 0);
    await settle(page);
    // The Copy button shows on hover over the top right of these one-line blocks: hide it to sample the block.
    await page.evaluate(() => document.querySelectorAll("[data-sphinx-preview-code-copy]").forEach((b) => { b.style.visibility = "hidden"; }));
    await settle(page);
    const x = Math.floor(g.innerRight - g.em - 4);
    const png = readPng(await page.screenshot({ clip: { x, y: Math.round(g.y), width: Math.floor(g.innerRight) - x, height: 1 } }));
    const own = colourAt(readPng(await page.screenshot({ clip: { x: x + 4 + Math.floor(g.em / 2), y: Math.round(g.top) + 3, width: 1, height: 1 } })), 0, 0);
    const margin = colourAt(png, 4 + Math.floor(g.em / 2), 0);
    found.push({
      at, display: g.display, cover: g.cover !== "none", same: sameColour(own, margin, 2),
      own: `${own.red},${own.green},${own.blue}`, margin: `${margin.red},${margin.green},${margin.blue}`,
    });
  }
  return found;
}

(async () => {
  const browser = await chromium.launch({ ignoreDefaultArgs: ["--hide-scrollbars"] });
  console.log(`== ${label}: cover colour against the block's colour, by container (dark background off unless said)`);
  for (const [name, lines] of Object.entries(CONTEXTS)) {
    const out = [];
    for (const [theme, dark] of [["current", false], ["white", false], ["cream", false], ["dark", false], ["dark", true]]) {
      const { page, close } = await openPage(browser, ["# C", "", "P1.", "", "P2.", "", "P3.", "", "P4.", "", ...lines, ""].join("\n"), { theme, dark, pane: 700 });
      for (const hover of [false, true]) {
        const rows = await colours(page, hover);
        if (rows.length === 0) out.push(`${theme}${dark ? "+dark" : ""}: no code block`);
        for (const r of rows) {
          if (r.hidden) out.push(`${theme}${hover ? " hover" : ""}: hidden`);
          else if (!r.same) out.push(`${theme}${dark ? "+dark" : ""}${hover ? " hover" : ""}: DIFFERS block ${r.own} margin ${r.margin}`);
          else if (theme === "current" && !hover) out.push(`ok (display ${r.display}, cover ${r.cover})`);
        }
      }
      await close();
    }
    console.log(`${name}: ${out.join("; ")}`);
  }

  console.log(`\n== ${label}: emphasized line highlight and file names, 460 px, Margin width`);
  const long = "abcdefghi ".repeat(10);
  const doc = ["# H", "", "P1.", "", "P2.", "",
    "```{code-block} python", ":emphasize-lines: 1", "", long, "x", "```", "",
    "```{code-block} text", `:filename: ${"a long module name ".repeat(5)}.py`, "", long, "```", "",
    "```{code-block} text", `:filename: ${"a long module name ".repeat(5)}.py`, "", "short", "```", ""].join("\n");
  const { page, close } = await openPage(browser, doc);
  console.log(JSON.stringify(await page.evaluate((PRE) => [...document.querySelectorAll(PRE)].map((pre) => {
    const line = pre.querySelector(".myst-code-line-emphasized");
    const name = pre.querySelector(".myst-code-filename");
    return {
      clientWidth: pre.clientWidth, scrollWidth: pre.scrollWidth, height: Math.round(pre.getBoundingClientRect().height),
      highlightWidth: line ? Math.round(line.getBoundingClientRect().width) : undefined,
      nameHeight: name ? Math.round(name.getBoundingClientRect().height) : undefined,
      nameLineHeight: name ? getComputedStyle(name).lineHeight : undefined,
    };
  }), PRE)));
  await close();
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
