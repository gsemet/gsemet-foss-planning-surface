// Coder probe, round 6: every recognised error picture of the built-in PlantUML engine (JSON, YAML,
// a syntax error banner, an unknown kind, EBNF) under what may precede or surround its message, and
// drawn diagrams that write an engine message, light and dark, judged by matcher_r6.cjs.
// node <this file> <worktree> <output folder> --match <module> [--only <regex>] [--save]
"use strict";
const fs = require("node:fs");
const path = require("node:path");
const { createRequire } = require("node:module");
const { pathToFileURL } = require("node:url");

const [worktree, outDir] = process.argv.slice(2);
const arg = (name) => { const i = process.argv.indexOf(name); return i > 0 ? process.argv[i + 1] : undefined; };
const requireWt = createRequire(path.join(worktree, "package.json"));
const { build } = requireWt("esbuild");
const { chromium } = requireWt("playwright-core");
const themesJs = fs.readFileSync(path.join(worktree, "node_modules/@plantuml/core/themes.js"), "utf8");
const THEMES = [...themesJs.matchAll(/PLANTUML_THEMES\["([^"]+)"\]/gu)].map((m) => m[1]).filter((t) => t !== "_none_");

const MSG = {
  json: "Your data does not sound like JSON data",
  yaml: "Your data does not sound like YAML data",
  banner: "[From textarea (line 3) ]",
  unsupported: "Diagram not supported by this release of PlantUML Sorry, but the following directive",
  ebnf: "Syntax error!",
};
// The failing body of each family, and its @start kind.
const FAMILIES = {
  json: ["json", ["[1, 2,, ]"]],
  yaml: ["yaml", ["\t- : : :", "  x"]],
  uml: ["uml", ["Alice -> -> Bob"]],
  umlEmpty: ["uml", []],
  gantt: ["gantt", ["[T] lasts banana"]],
  regex: ["regex", ["((a"]],
  unsupported: ["math", ["(((("]],
  unsupportedChen: ["chen", ["entity {"]],
  ebnf: ["ebnf", ['a = [ "x" ;']],
};
const OWN = { json: MSG.json, yaml: MSG.yaml, ebnf: MSG.ebnf, unsupported: MSG.unsupported, unsupportedChen: MSG.unsupported };
const PREAMBLES = {
  none: [],
  quote: ["' a comment"],
  block: ["/' a comment", "on two lines '/"],
  theme: ["!theme plain"],
  themeBlueprint: ["!theme blueprint"],
  variable: ["!$a = 1"],
  skinparam: ["skinparam backgroundColor #EEEEEE"],
  frontMatter: ["---", "title: x", "---"],
  blanks: ["", "  "],
  optionHand: ["!option handwritten true"],
  pragma: ["!pragma layout smetana"],
  all: ["' c", "/' c '/", "!$a = 1", "skinparam monochrome true", "", "!option handwritten true", "!theme blueprint"],
};
const STYLES = {
  plain: [],
  optionHand: ["!option handwritten true"],
  skinHand: ["skinparam handwritten true"],
  monochrome: ["skinparam monochrome true"],
  monoReverse: ["skinparam monochrome reverse"],
  style: ["<style>", "element { FontColor red; FontName serif; FontSize 18 }", "</style>"],
  styleDocBg: ["<style>", "document { BackGroundColor #EEEEFF }", "</style>"],
  styleRootBg: ["<style>", "root { BackGroundColor #EEEEFF; FontColor blue }", "</style>"],
  skinBg: ["skinparam backgroundColor #EEEEEE"],
  shadow: ["skinparam shadowing true"],
  maxWidth: ["<style>", "title { MaximumWidth 40 }", "legend { MaximumWidth 40 }", "element { MaximumWidth 40 }", "document { MaximumWidth 40 }", "</style>"],
  wrapWidth: ["skinparam wrapWidth 40"],
  font: ["skinparam defaultFontName monospaced"],
  scale: ["scale 2"],
  scaleSmall: ["scale 0.5"],
  comments: ["' a comment", "/' a block '/"],
  preproc: ["!$v = 1", "!if %true()", "!endif"],
  ...Object.fromEntries(THEMES.map((t) => [`theme_${t}`, [`!theme ${t}`]])),
};
const PLACES = {
  title: ["title T"],
  titleCreole: ["title <b>T</b> <color:red>x</color>"],
  header: ["header H"],
  footer: ["footer F"],
  caption: ["caption C"],
  legend: ["legend", "L", "endlegend"],
  mainframe: ["mainframe M"],
  everything: ["title T", "header H", "footer F", "caption C", "legend", "L", "endlegend", "mainframe M"],
};
const doc = (kind, pre, style, body) => [...pre, `@start${kind}`, ...style, ...body, `@end${kind}`];

const CASES = {};
for (const [f, [kind, body]] of Object.entries(FAMILIES)) {
  // 1. every family x preamble x style: fails.
  for (const [p, pre] of Object.entries(PREAMBLES)) {
    for (const [s, style] of Object.entries(STYLES)) {
      CASES[`F|${f}|${p}|${s}|none`] = ["error", doc(kind, pre, style, body)];
    }
  }
  // 2. every family x style x place: fails; and the source writes the family's own message.
  for (const [s, style] of Object.entries(STYLES)) {
    for (const [w, place] of Object.entries(PLACES)) {
      CASES[`F|${f}|none|${s}|${w}`] = ["error", doc(kind, [], style, [...place, ...body])];
    }
    const own = OWN[f] ?? MSG.banner;
    CASES[`FW|${f}|none|${s}|titleMsg`] = ["error", doc(kind, [], style, [`title ${own}`, ...body])];
    CASES[`FW|${f}|none|${s}|legendMsg`] = ["error", doc(kind, [], style, ["legend", own, "endlegend", ...body])];
  }
}
// 3. drawn diagrams that write each message, under every style.
const DRAWN = (m) => ({
  umlMessage: doc("uml", [], [], [`Alice -> Bob: ${m}`]),
  umlNote: doc("uml", [], [], ["Alice -> Bob", "note over Alice", m, "end note"]),
  umlTitle: doc("uml", [], [], [`title ${m}`, "class A"]),
  umlClass: doc("uml", [], [], [`class "${m}" as A`]),
  jsonValue: doc("json", [], [], [JSON.stringify({ a: m })]),
  jsonKey: doc("json", [], [], [JSON.stringify({ [m]: 1 })]),
  jsonTitle: doc("json", [], [], [`title ${m}`, '{"a": 1}']),
  yamlValue: doc("yaml", [], [], [`a: "${m}"`]),
  yamlTitle: doc("yaml", [], [], [`title ${m}`, "a: 1"]),
  ebnfTerminal: doc("ebnf", [], [], [`a = "${m}" ;`]),
  ebnfComment: doc("ebnf", [], [], [`(* ${m} *)`, 'a = "x" ;']),
  mindmap: doc("mindmap", [], [], [`* ${m}`, "** x"]),
  mindmapBoxless: doc("mindmap", [], [], [`*_ ${m}`]),
  wbsBoxless: doc("wbs", [], [], [`*_ ${m}`]),
  salt: doc("salt", [], [], ["{", m, "}"]),
  creole: doc("creole", [], [], [m]),
});
for (const [mName, m] of Object.entries(MSG)) {
  for (const [d, lines] of Object.entries(DRAWN(m))) {
    for (const [s, style] of Object.entries(STYLES)) {
      const [start, ...rest] = lines;
      CASES[`D|${mName}|${d}|${s}`] = ["rendered", [start, ...style, ...rest]];
    }
  }
}
// 4. residual probes, named in Known issues.
Object.assign(CASES, {
  "R|participantTwice": ["rendered", doc("uml", [], [], [`participant "${MSG.json}" as A`, "A -> B"])],
  "R|participantTwiceBanner": ["rendered", doc("uml", [], [], [`participant "${MSG.banner}" as A`, "A -> B"])],
  "R|participantTwiceUnsupported": ["rendered", doc("uml", [], [], [`participant "${MSG.unsupported}" as A`, "A -> B"])],
  "R|participantHideFootbox": ["rendered", doc("uml", [], [], ["hide footbox", `participant "${MSG.banner}" as A`, "A -> B"])],
  "R|bannerAfterErrorLine": ["error", doc("uml", [], [], ["Alice -> -> Bob", `note over Alice : ${MSG.banner}`])],
  "R|bannerBeforeErrorLine": ["error", doc("uml", [], [], [`title ${MSG.banner}`, "Alice -> -> Bob"])],
  "R|unsupportedTitleSentence": ["error", doc("math", [], [], [`title ${MSG.unsupported}`, "(((("])],
  "R|jsonMsgInBrokenData": ["error", doc("json", [], [], [`["${MSG.json}",, ]`])],
  "R|yamlMsgInBrokenData": ["error", doc("yaml", [], [], [`- ${MSG.yaml}`, "\t- : : :"])],
  "R|jsonVariableTwice": ["rendered", doc("json", [], [], [`!$m = "${MSG.json}"`, '{"a": "$m", "b": "$m"}'])],
  "R|jsonMsgLowercase": ["rendered", doc("json", [], [], [JSON.stringify({ a: MSG.json.toLowerCase() })])],
  "R|jsonUnusedVariable": ["error", doc("json", [], [], [`!$m = "${MSG.json}"`, "[1, 2,, ]"])],
  "R|jsonMsgAfterEnd": ["error", [...doc("json", [], [], ["[1, 2,, ]"]), MSG.json]],
  "R|jsonUpperStart": ["error", ["@StartJson", "[1, 2,, ]", "@endjson"]],
  "R|jsonIndentedStart": ["error", ["  @startjson", "[1, 2,, ]", "@endjson"]],
  "R|jsonEmpty": ["error", doc("json", [], [], [])],
  "R|yamlEmpty": ["error", doc("yaml", [], [], [])],
  "R|jsonOnlyTitle": ["error", doc("json", [], [], ["title T"])],
  "R|creoleEmpty": ["error", doc("creole", [], [], [])],
  "R|preprocError": ["error", doc("uml", [], [], ["!if", "Alice -> Bob"])],
  "R|errorDirective": ["error", doc("uml", [], [], ["!error boom"])],
  "R|jsonThemeStyleTitle": ["error", doc("json", ["!theme blueprint"], ["<style>", "document { BackGroundColor #EEEEFF }", "</style>"], ["title T", "[1, 2,, ]"])],
  "R|unsupportedTwoLineParticipant": ["rendered", doc("uml", [], [], ['participant "Diagram not supported by this release of PlantUML\\nSorry, but the following directive" as A', "A -> B"])],
  "R|bannerFileName": ["rendered", doc("uml", [], [], ["Alice -> Bob: [From my file.puml (line 12) ]"])],
  "R|jsonMsgSplitCreole": ["rendered", doc("uml", [], [], ["title <b>Your data</b> does not sound like JSON data", "class A"])],
  "R|jsonMsgSplitCreoleJson": ["rendered", doc("json", [], [], ["title <b>Your data</b> does not sound like JSON data", '{"a": 1}'])],
  "R|jsonEntity": ["rendered", doc("json", [], [], ["title Your data does not sound like JSON data&#46;", '{"a": 1}'])],
  "R|noStartLine": ["error", ["Alice -> -> Bob"]],
  "R|jsonNoStartLine": ["rendered", ["[1, 2,, ]"]],
});

(async () => {
  fs.mkdirSync(outDir, { recursive: true });
  const bundle = path.join(outDir, "engine.js");
  await build({
    stdin: { contents: "import { renderToString } from '@plantuml/core'; import '@plantuml/core/themes.js'; import '@plantuml/core/openiconic.js'; window.render = renderToString;", resolveDir: worktree },
    outfile: bundle, bundle: true, platform: "browser", target: "es2020", format: "iife", logLevel: "silent",
  });
  const html = path.join(outDir, "engine.html");
  fs.writeFileSync(html, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
  const matcher = require(path.resolve(arg("--match")));
  const only = arg("--only") ? new RegExp(arg("--only"), "u") : null;
  const save = process.argv.includes("--save");
  const browser = await chromium.launch({ args: ["--allow-file-access-from-files"] });
  let wrong = 0;
  let total = 0;
  let viaError = 0;
  const families = {};
  try {
    const page = await browser.newPage();
    await page.goto(pathToFileURL(html).href);
    for (const dark of [false, true]) {
      for (const [name, [expected, lines]] of Object.entries(CASES)) {
        if (only && !only.test(name)) continue;
        const result = await page.evaluate(({ lines, dark }) => new Promise((resolve) => {
          const timer = setTimeout(() => resolve({ timeout: true }), 15000);
          try {
            window.render(lines, (svg) => { clearTimeout(timer); resolve({ svg }); }, (error) => { clearTimeout(timer); resolve({ error: String(error) }); }, { dark });
          } catch (error) { resolve({ thrown: String(error) }); }
        }), { lines, dark });
        const label = `${name}${dark ? " dark" : " light"}`;
        total += 1;
        // The engine's error callback ends in the error state through the message path.
        if (!result.svg) { viaError += 1; console.log("NOSVG", label, JSON.stringify(result).slice(0, 160)); }
        const got = result.svg ? (matcher(result.svg, lines.join("\n")) ? "error" : "rendered") : "error";
        if (save && result.svg) fs.writeFileSync(path.join(outDir, `${label.replace(/[|+ ]/gu, "_")}.svg`), result.svg);
        if (got !== expected) {
          wrong += 1;
          const family = name.split("|").slice(0, 3).join("|");
          families[family] = (families[family] ?? 0) + 1;
          console.log("WRONG", label, `got ${got} expected ${expected}`, JSON.stringify(lines));
        }
      }
    }
  } finally { await browser.close(); }
  for (const [family, n] of Object.entries(families)) console.log("FAMILY", family, n);
  console.log("total:", total, "wrong:", wrong, "engine errors (onError):", viaError);
})().catch((error) => { console.error(error); process.exit(1); });
