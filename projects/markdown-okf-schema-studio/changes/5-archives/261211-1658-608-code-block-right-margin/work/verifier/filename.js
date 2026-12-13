// Verifier probe of CR-608: the reason given for a one-line file name. Is the cover the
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


(async () => {
  const browser = await chromium.launch({ ignoreDefaultArgs: ["--hide-scrollbars"] });
  const doc = "```{code-block} text\n:filename: a.py\n\nx\n```\n";
  const { page, close } = await openPage(browser, doc, { dark: true });
  const rows = await page.evaluate(() => {
    const content = document.querySelector("#sphinx-myst-preview-content");
    const source = content.querySelector("pre");
    const contexts = {
      "table cell": (pre) => { const t = document.createElement("table"); const r = t.insertRow(); r.insertCell().textContent = "A"; r.insertCell().append(pre); return t; },
      "flex item": (pre) => { const f = document.createElement("div"); f.style.display = "flex"; f.appendChild(document.createElement("div")).append(pre); return f; },
    };
    const found = [];
    for (const [context, wrap] of Object.entries(contexts)) {
      for (const name of ["a_module_name_of_some_len.py", "a module name with spaces in it.py"]) {
        for (const line of ["x = 1", "abcdefghi abcdefghi abcdefghi abcde"]) {
          const pre = source.cloneNode(true);
          pre.querySelector(".myst-code-filename").textContent = name;
          pre.querySelector("code").textContent = `${line}\n`;
          const host = wrap(pre);
          content.append(host);
          const width = () => Math.round(pre.getBoundingClientRect().width * 10) / 10;
          const shipped = width();
          pre.querySelector(".myst-code-filename").style.gridColumn = "1";
          const heldInFirstColumn = width();
          pre.querySelector(".myst-code-filename").style.gridColumn = "";
          pre.style.display = "block";
          const blockLayout = width();
          found.push({ context, name, line, blockLayout, shipped, heldInFirstColumn });
          host.remove();
        }
      }
    }
    return found;
  });
  for (const row of rows) console.log(JSON.stringify(row));
  await close();
  await browser.close();
})().catch((error) => { console.error(error); process.exit(1); });
