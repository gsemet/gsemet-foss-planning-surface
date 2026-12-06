// Coder, round 5: captures test/page/modules/plantuml-fixtures/syntax-error-pictures.json again with the
// installed @plantuml/core, light and dark: the round 4 sources plus the round 5 ones. Each picture must
// end in its expected state under ebnf_matcher_r5.cjs, or nothing is written.
// node <this file> <worktree> <scratch folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, outDir] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
const matcher = require(path.join(__dirname, "ebnf_matcher_r5.cjs"));
const fixture = path.join(worktree, "test/page/modules/plantuml-fixtures/syntax-error-pictures.json");

const W = "Syntax error!";
const BAD = 'a = [ "x" ;';
const GOOD = 'a = "x" ;';
const ebnf = (...lines) => ["@startebnf", ...lines, "@endebnf"];
const ADDED = [
  // A line before @startebnf, then a rule that fails.
  ["error", "a ' comment before @startebnf, then a rule that fails", ["' a comment", ...ebnf(BAD)]],
  ["error", "a /' '/ comment before @startebnf, then a rule that fails", ["/' a comment", "on two lines '/", ...ebnf(BAD)]],
  ["error", "!theme before @startebnf, then a rule that fails", ["!theme plain", ...ebnf(BAD)]],
  ["error", "a !$ variable before @startebnf, then a rule that fails", ["!$a = 1", ...ebnf(BAD)]],
  ["error", "skinparam before @startebnf, then a rule that fails", ["skinparam backgroundColor #EEEEEE", ...ebnf(BAD)]],
  ["error", "YAML front matter before @startebnf, then a rule that fails", ["---", "title: x", "---", ...ebnf(BAD)]],
  ["error", "blank lines before @startebnf, then a rule that fails", ["", "  ", ...ebnf(BAD)]],
  ["error", "!option handwritten before @startebnf, then a rule that fails", ["!option handwritten true", ...ebnf(BAD)]],
  ["error", "a comment that says Syntax error! before @startebnf, then a rule that fails", [`' ${W}`, `/' ${W} '/`, ...ebnf(BAD)]],
  // The words written by the source too, and a rule that fails.
  ["error", "an EBNF title that says Syntax error!, then a rule that fails", ebnf(`title ${W}`, BAD)],
  ["error", "an EBNF comment that says Syntax error! under sketchy-outline, then a rule that fails", ebnf("!theme sketchy-outline", `(* ${W} *)`, BAD)],
  ["error", "an EBNF comment that says Syntax error! wrapped by sunlust, then a rule that fails", ebnf("!theme sunlust", `(* ${W} *)`, BAD)],
  ["error", "an EBNF comment that says Syntax error! wrapped by MaximumWidth, then a rule that fails", ebnf("<style>", "note { MaximumWidth 40 }", "</style>", `(* ${W} *)`, BAD)],
  // The banner picture drawn by hand.
  ["error", "a PlantUML line that is not PlantUML under sketchy-outline", ["@startuml", "!theme sketchy-outline", "Alice -> -> Bob", "@enduml"]],
  // Drawn grammars that write the words.
  ["rendered", "an EBNF comment that says Syntax error! under !option handwritten", ebnf("!option handwritten true", `(* ${W} *)`, GOOD)],
  ["rendered", "an EBNF comment that says Syntax error! under !theme sketchy-outline", ebnf("!theme sketchy-outline", `(* ${W} *)`, GOOD)],
  ["rendered", "an EBNF comment that says Syntax error! under skinparam handwritten", ebnf("skinparam handwritten true", `(* ${W} *)`, GOOD)],
  ["rendered", "an EBNF mainframe that says Syntax error!", ebnf(`mainframe ${W}`, GOOD)],
  ["rendered", "an EBNF comment that says Syntax error! wrapped by sunlust", ebnf("!theme sunlust", `(* ${W} *)`, GOOD)],
  ["rendered", "an EBNF special sequence that says Syntax error!", ebnf(`a = ? ${W} ? ;`)],
  ["rendered", "a comment before @startebnf and a terminal that says Syntax error!", ["' a comment", ...ebnf(`a = "${W}" ;`)]],
];

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const bundle = path.join(outDir, "engine.js");
  await build({
    stdin: { contents: "import { renderToString } from '@plantuml/core'; import '@plantuml/core/themes.js'; import '@plantuml/core/openiconic.js'; window.render = renderToString;", resolveDir: worktree },
    outfile: bundle, bundle: true, platform: "browser", target: "es2020", format: "iife", logLevel: "silent",
  });
  const html = path.join(outDir, "engine.html");
  fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const kept = JSON.parse(fs.readFileSync(fixture, "utf8")).map(({ name, state, source }) => ({ name, state, source }));
  const keptNames = new Set(kept.map((entry) => entry.name));
  const entries = [...kept, ...ADDED.filter(([, name]) => !keptNames.has(name)).map(([state, name, lines]) => ({ name, state, source: lines.join("\n") }))];
  const browser = await chromium.launch();
  let wrong = 0;
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const entry of entries) {
      for (const dark of [false, true]) {
        const svg = await page.evaluate(({ lines, dark }) => new Promise((resolve, reject) => {
          window.render(lines, resolve, (error) => reject(new Error(String(error))), { dark });
        }), { lines: entry.source.split("\n"), dark });
        entry[dark ? "dark" : "light"] = svg;
        const got = matcher(svg, entry.source) ? "error" : "rendered";
        if (got !== entry.state) { wrong += 1; console.log("WRONG", entry.name, dark ? "dark" : "light", got); }
      }
    }
  } finally { await browser.close(); }
  console.log("entries:", entries.length, "wrong:", wrong);
  if (wrong) process.exit(1);
  fs.writeFileSync(fixture, `${JSON.stringify(entries, null, 2)}\n`);
})().catch((error) => { console.error(error); process.exit(1); });
