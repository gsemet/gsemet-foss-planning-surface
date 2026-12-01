// Coder probe, round 6: sorts the WRONG lines of a probe_r6.cjs log. Each one is drawn again by the
// real engine in its mode, and put in one class:
// - "engine error": the engine's error callback answered (the page shows its message, state error);
// - "no error picture": expected error, but the picture writes no engine message at all (the engine
//   drew the source, so the probe's expectation was wrong);
// - "miss": expected error, the picture writes an engine message, the matcher says rendered;
// - "false alarm": expected rendered, the matcher says error.
// node <this file> <worktree> <probe log> <output folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, logFile, outDir] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
const MESSAGE = /\[From [^<]*\(line \d+\)[^<]*\]|Your data does not sound like (?:JSON|YAML) data|Diagram not supported by this release of PlantUML|Syntax error!/u;

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const bundle = path.join(outDir, "engine.js");
  await build({
    stdin: { contents: "import { renderToString } from '@plantuml/core'; import '@plantuml/core/themes.js'; import '@plantuml/core/openiconic.js'; window.render = renderToString;", resolveDir: worktree },
    outfile: bundle, bundle: true, platform: "browser", target: "es2020", format: "iife", logLevel: "silent",
  });
  const html = path.join(outDir, "engine.html");
  fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const rows = fs.readFileSync(logFile, "utf8").split(/\r?\n/u).filter((line) => line.startsWith("WRONG "))
    .map((line) => {
      const match = /^WRONG (\S+) (light|dark) got (\w+) expected (\w+) (\[.*\])$/u.exec(line);
      return { name: match[1], dark: match[2] === "dark", got: match[3], expected: match[4], lines: JSON.parse(match[5]) };
    });
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  const classes = {};
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const row of rows) {
      const result = await page.evaluate(({ lines, dark }) => new Promise((resolve) => {
        const timer = setTimeout(() => resolve({ timeout: true }), 15000);
        try {
          window.render(lines, (svg) => { clearTimeout(timer); resolve({ svg }); }, (error) => { clearTimeout(timer); resolve({ error: String(error) }); }, { dark });
        } catch (error) { resolve({ thrown: String(error) }); }
      }), { lines: row.lines, dark: row.dark });
      let kind;
      if (!result.svg) kind = "engine error";
      else if (row.expected === "error") kind = MESSAGE.test(result.svg) ? "miss" : "no error picture";
      else kind = "false alarm";
      // A family drops the preamble and the style: F|family|place, D|message|diagram, R|name.
      const parts = row.name.split("|");
      const short = parts[0] === "D" ? parts.slice(0, 3) : parts[0] === "R" ? parts : [parts[0], parts[1], parts[4]];
      const family = `${kind} | ${short.join("|")}`;
      classes[kind] = (classes[kind] ?? 0) + 1;
      console.log("CLASS", kind, "|", row.name, row.dark ? "dark" : "light", JSON.stringify(row.lines));
      classes[`  ${family}`] = (classes[`  ${family}`] ?? 0) + 1;
    }
  } finally { await browser.close(); }
  console.log("rows:", rows.length);
  for (const [name, n] of Object.entries(classes).sort()) console.log("COUNT", name, n);
})().catch((error) => { console.error(error); process.exit(1); });
