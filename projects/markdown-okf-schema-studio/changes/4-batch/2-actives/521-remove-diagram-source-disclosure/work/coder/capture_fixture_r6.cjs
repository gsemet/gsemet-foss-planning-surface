// Coder, round 6: captures test/page/modules/plantuml-fixtures/syntax-error-pictures.json again with the
// installed @plantuml/core, light and dark: the round 4 sources plus the round 6 ones. Each picture must
// end in its expected state under matcher_r6.cjs, or nothing is written.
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
const matcher = require(path.join(__dirname, "matcher_r6.cjs"));
const fixture = path.join(worktree, "test/page/modules/plantuml-fixtures/syntax-error-pictures.json");

const J = "Your data does not sound like JSON data";
const json = (...lines) => ["@startjson", ...lines, "@endjson"];
const yaml = (...lines) => ["@startyaml", ...lines, "@endyaml"];
const BAD_JSON = "[1, 2,, ]";
const BAD_YAML = ["\t- : : :", "  x"];
const STYLE_BG = ["<style>", "document { BackGroundColor #EEEEFF }", "</style>"];
const ADDED = [
  // JSON or YAML that does not parse, with what the picture draws around its message.
  ["error", "JSON that does not parse, with a title", json("title Data", BAD_JSON)],
  ["error", "JSON that does not parse, under !theme blueprint", json("!theme blueprint", BAD_JSON)],
  ["error", "JSON that does not parse, with a style document background", json(...STYLE_BG, BAD_JSON)],
  ["error", "JSON that does not parse, with skinparam backgroundColor", json("skinparam backgroundColor #EEEEEE", BAD_JSON)],
  ["error", "JSON that does not parse, with !theme blueprint before @startjson, a title, a header and a legend", ["!theme blueprint", ...json("title Data", "header H", "legend", "L", "endlegend", BAD_JSON)]],
  ["error", "JSON that does not parse, with a title that says its message", json(`title ${J}`, BAD_JSON)],
  ["error", "YAML that does not parse, with a title", yaml("title Data", ...BAD_YAML)],
  ["error", "YAML that does not parse, under !theme blueprint", yaml("!theme blueprint", ...BAD_YAML)],
  ["error", "YAML that does not parse, with a style document background", yaml(...STYLE_BG, ...BAD_YAML)],
  // The other pictures, with a background or a title.
  ["error", "a line that is not PlantUML, with a style document background and a title", ["@startuml", ...STYLE_BG, "title T", "Alice -> -> Bob", "@enduml"]],
  ["error", "a diagram kind the engine does not support, under !theme blueprint with a title", ["!theme blueprint", "@startmath", "title T", "((((", "@endmath"]],
  // Drawn diagrams that write an engine message.
  ["rendered", "a JSON value that is the JSON message", json(JSON.stringify({ a: J }))],
  ["rendered", "a JSON title that is the JSON message", json(`title ${J}`, '{"a": 1}')],
  ["rendered", "a salt text that is the JSON message", ["@startsalt", "{", J, "}", "@endsalt"]],
  ["rendered", "a boxless mind map root that is the JSON message", ["@startmindmap", `*_ ${J}`, "@endmindmap"]],
  ["rendered", "a boxless WBS root that is the banner", ["@startwbs", "*_ [From textarea (line 3) ]", "@endwbs"]],
  ["rendered", "a creole text that is the unsupported message", ["@startcreole", "Diagram not supported by this release of PlantUML", "Sorry, but the following directive", "@endcreole"]],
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
