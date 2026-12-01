// Coder, round 7: appends the round 7 sources (suffixed start words) to
// test/page/plantuml-fixtures/syntax-error-pictures.json, captured with the installed @plantuml/core, light
// and dark. The kept entries are not recaptured. Every entry, kept or new, must end in its expected
// state under matcher_r7.cjs, or nothing is written. node <this file> <worktree> <scratch folder>
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, outDir] = process.argv.slice(2);
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
const matcher = require(path.join(__dirname, "matcher_r7.cjs"));
const fixture = path.join(worktree, "test/page/modules/plantuml-fixtures/syntax-error-pictures.json");

const J = "Your data does not sound like JSON data";
const BAD_JSON = "[1, 2,, ]";
const BAD_YAML = ["\t- : : :", "  x"];
const ADDED = [
  ["error", "JSON that does not parse, after @startjson5", ["@startjson5", BAD_JSON, "@endjson"]],
  ["error", "JSON that does not parse, after @startjsonc", ["@startjsonc", BAD_JSON, "@endjson"]],
  ["error", "JSON that does not parse, after @startJSON5, with no end line", ["@startJSON5", BAD_JSON]],
  ["error", "JSON that does not parse, after @startjsonyaml", ["@startjsonyaml", BAD_JSON, "@endjson"]],
  ["error", "JSON that does not parse, after @startjson_x with a title", ["@startjson_x", "title Data", BAD_JSON, "@endjson"]],
  ["error", "JSON that does not parse, after a tab and @startjson5", ["' tab", "\t@startjson5", BAD_JSON, "@endjson"]],
  ["error", "JSON that does not parse, after a no-break space and @startjson", ["!theme blueprint", "\u00a0@startjson", BAD_JSON, "@endjson"]],
  ["error", "YAML that does not parse, after @startyaml5", ["@startyaml5", ...BAD_YAML, "@endyaml"]],
  ["error", "YAML that does not parse, after @startyamlc under !theme blueprint", ["@startyamlc", "!theme blueprint", ...BAD_YAML, "@endyaml"]],
  ["error", "YAML that does not parse, after @startyaml_x", ["@startyaml_x", ...BAD_YAML, "@endyaml"]],
  ["error", "an EBNF rule that fails, after @startebnf2", ["@startebnf2", 'a = [ "x" ;', "@endebnf"]],
  ["error", "an EBNF rule that fails, after @startebnfx", ["@startebnfx", 'a = [ "x" ;', "@endebnf"]],
  ["error", "an EBNF rule that fails, after @startEBNF123 under !theme blueprint", ["!theme blueprint", "@startEBNF123", 'a = [ "x" ;', "@endebnf"]],
  ["error", "JSON that does not parse, after @startjson5 inside a /' '/ comment of several lines", ["/'", "@startjson5", "'/", BAD_JSON]],
  ["error", "YAML that does not parse, after @startyamlx inside a /' '/ comment of several lines", ["/' note", "@startyamlx", "'/", ...BAD_YAML]],
  ["rendered", "a JSON value that is the JSON message, after @startjson5", ["@startjson5", JSON.stringify({ a: J }), "@endjson"]],
  ["rendered", "a YAML title that is the YAML message, after @startyamlx", ["@startyamlx", "title Your data does not sound like YAML data", "a: 1", "@endyaml"]],
  ["rendered", "an EBNF terminal that says Syntax error!, after @startebnf2", ["@startebnf2", 'a = "Syntax error!" ;', "@endebnf"]],
  ["rendered", "a sequence after @startuml5", ["@startuml5", "Alice -> Bob", "@enduml"]],
  ["rendered", "a salt text that is the JSON message, after @startsalt5", ["@startsalt5", "{", J, "}", "@endsalt"]],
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
  const kept = JSON.parse(fs.readFileSync(fixture, "utf8"));
  const keptNames = new Set(kept.map((entry) => entry.name));
  const added = ADDED.filter(([, name]) => !keptNames.has(name)).map(([state, name, lines]) => ({ name, state, source: lines.join("\n") }));
  const browser = await chromium.launch();
  let wrong = 0;
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const entry of added) for (const dark of [false, true]) {
      entry[dark ? "dark" : "light"] = await page.evaluate(({ lines, dark }) => new Promise((resolve, reject) => {
        window.render(lines, resolve, (error) => reject(new Error(String(error))), { dark });
      }), { lines: entry.source.split("\n"), dark });
    }
  } finally { await browser.close(); }
  const entries = [...kept, ...added];
  for (const entry of entries) for (const dark of [false, true]) {
    const got = matcher(entry[dark ? "dark" : "light"], entry.source) ? "error" : "rendered";
    if (got !== entry.state) { wrong += 1; console.log("WRONG", entry.name, dark ? "dark" : "light", got); }
  }
  console.log("kept:", kept.length, "added:", added.length, "entries:", entries.length, "wrong:", wrong);
  if (wrong) process.exit(1);
  fs.writeFileSync(fixture, `${JSON.stringify(entries, null, 2)}\n`);
})().catch((error) => { console.error(error); process.exit(1); });
