// Coder probe, round 5: the built-in PlantUML engine's EBNF "Syntax error!" pictures across preambles,
// styles, themes and places a source writes text, light and dark.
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

const W = "Syntax error!";
// Lines that may come before @startebnf.
const PREAMBLES = {
  none: [],
  quote: ["' a comment"],
  quoteWords: [`' ${W}`],
  block: ["/' a comment '/"],
  blockWords: [`/' ${W} '/`],
  blockMulti: ["/' first", `${W}`, "'/"],
  theme: ["!theme plain"],
  themeSketchy: ["!theme sketchy-outline"],
  variable: ["!$a = 1"],
  variableWords: [`!$w = "x"`],
  skinparam: ["skinparam backgroundColor #EEEEEE"],
  skinHand: ["skinparam handwritten true"],
  frontMatter: ["---", "title: x", "---"],
  blanks: ["", "  ", ""],
  optionHand: ["!option handwritten true"],
  pragma: ["!pragma layout smetana"],
  all: ["' c", "/' c '/", "!$a = 1", "skinparam monochrome true", "", "!option handwritten true"],
};
// Lines right after @startebnf.
const STYLES = {
  plain: [],
  optionHand: ["!option handwritten true"],
  skinHand: ["skinparam handwritten true"],
  monochrome: ["skinparam monochrome true"],
  monoReverse: ["skinparam monochrome reverse"],
  style: ["<style>", "element { FontColor red; FontName serif; FontSize 18 }", "note { FontStyle bold }", "</style>"],
  styleTitle: ["<style>", "title { FontStyle plain }", "</style>"],
  shadow: ["skinparam shadowing true"],
  maxWidth: ["<style>", "note { MaximumWidth 40 }", "title { MaximumWidth 40 }", "legend { MaximumWidth 40 }", "element { MaximumWidth 40 }", "</style>"],
  wrapWidth: ["skinparam wrapWidth 40"],
  font: ["skinparam defaultFontName monospaced"],
  ...Object.fromEntries(THEMES.map((t) => [`theme_${t}`, [`!theme ${t}`]])),
};
// Places a source writes the words, each with a drawn grammar.
const PLACES = {
  mainframe: [`mainframe ${W}`],
  title: [`title ${W}`],
  titleCreole: [`title <b>${W}</b>`],
  titleTwo: [`title first\\n${W}`],
  header: [`header ${W}`],
  footer: [`footer ${W}`],
  legend: ["legend", W, "endlegend"],
  caption: [`caption ${W}`],
  comment: [`(* ${W} *)`],
  commentTwo: ["(* first", `${W} *)`],
  terminal: [`t = "${W}" ;`],
  terminalChoice: [`t = "y" | "${W}" ;`],
  special: [`t = ? ${W} ? ;`],
  ruleName: [`Syntax_error = "x" ;`, `t = Syntax_error ;`],
  creoleFont: [`t = "<font:sans-serif>${W}</font>" ;`],
  variableUse: [`!$w = "${W}"`, 't = "$w" ;'],
  twice: [`title ${W}`, `(* ${W} *)`],
};
const GOOD = ['a = "x", { "y" } ;'];
const FAILS = {
  bracket: ['a = [ "x" ;'],
  noComma: ["a = b c ;"],
  goodBad: ['a = "x" ;', 'b = [ "y" ;'],
  badGood: ['a = [ "x" ;', 'b = "y" ;'],
  barEnd: ["bar = digit, { digit } ;", 'digit = "0" | "1" | ;;'],
};
const doc = (pre, style, body) => [...pre, "@startebnf", ...style, ...body, "@endebnf"];

const CASES = {};
// 1. every preamble x every style: a failing grammar ends error, a drawn one with comment words stays rendered.
for (const [p, pre] of Object.entries(PREAMBLES)) {
  for (const [s, style] of Object.entries(STYLES)) {
    CASES[`F|${p}|${s}|bracket`] = ["error", doc(pre, style, FAILS.bracket)];
    CASES[`D|${p}|${s}|comment+mainframe`] = ["rendered", doc(pre, style, [...PLACES.mainframe, ...PLACES.comment, ...GOOD])];
  }
}
// 2. every style x every place: drawn with the words; and failing with the words.
for (const [s, style] of Object.entries(STYLES)) {
  for (const [w, place] of Object.entries(PLACES)) {
    CASES[`D|none|${s}|${w}`] = ["rendered", doc([], style, [...place, ...GOOD])];
    CASES[`FW|none|${s}|${w}+bracket`] = ["error", doc([], style, [...place, ...FAILS.bracket])];
  }
  for (const [f, fail] of Object.entries(FAILS)) {
    CASES[`F|none|${s}|${f}`] = ["error", doc([], style, fail)];
  }
}
// 3. extras: the words inside a failing rule, after it, in a rule the failure swallows.
Object.assign(CASES, {
  "X|inFailingRule": ["error", doc([], [], [`a = [ "${W}" ;`])],
  "X|afterFailing": ["error", doc([], [], ['a = [ "x" ;', `b = "${W}" ;`])],
  "X|beforeFailing": ["error", doc([], [], [`b = "${W}" ;`, 'a = [ "x" ;'])],
  "X|variableTwice": ["rendered", doc([], [], [`!$w = "${W}"`, 't = "$w", "$w" ;'])],
  "X|lowercase": ["rendered", doc([], [], ['t = "syntax error!" ;'])],
  "X|empty": ["error", doc([], [], [])],
  "X|titleOnly": ["error", doc([], [], ["title Grammar"])],
  "X|wordsOnlyTitle": ["error", doc([], [], [`title ${W}`])],
  "X|upperStart": ["error", ["@StartEbnf", ...FAILS.bracket, "@endebnf"]],
  "X|indentedStart": ["error", ["  @startebnf", ...FAILS.bracket, "@endebnf"]],
  "X|unclosedBlockBefore": ["error", ["/' never closed", "@startebnf", ...FAILS.bracket, "@endebnf"]],
  "X|quotedRuleName": ["error", doc([], [], [`"${W}" = "x" ;`])],
  "X|quotedRuleNameHand": ["error", doc([], ["!option handwritten true"], [`"${W}" = "x" ;`])],
  "X|unclosedBlockInside": ["error", doc([], ["/' never closed"], [`t = "${W}" ;`, ...FAILS.bracket])],
  "X|unclosedBlockInsideDrawn": ["error", doc([], ["/' never closed"], [`t = "${W}" ;`, ...GOOD])],
  "X|inlineBlock": ["error", doc([], [], [`t = "x" /' ${W} '/ ;`, ...FAILS.bracket])],
  "X|inlineBlockDrawn": ["error", doc([], [], [`t = "x" /' ${W} '/ ;`, ...GOOD])],
  "X|quoteInString": ["rendered", doc([], [], [`t = "it's" ;`, `u = "${W}" ;`])],
  "X|concat": ["rendered", doc([], [], ['!$w = "Syntax " + "error!"', 't = "$w" ;'])],
  "X|twiceInOneTerminal": ["rendered", doc([], [], [`t = "${W} ${W}" ;`])],
  "X|wordsAndTwoFails": ["error", doc([], [], [`title ${W}`, 'a = [ "x" ;', 'b = ( "y" ;'])],
  "X|umlHandBanner": ["error", ["!option handwritten true", "@startuml", "Alice -> -> Bob", "@enduml"]],
  "X|umlSkinHandBanner": ["error", ["@startuml", "skinparam handwritten true", "Alice -> -> Bob", "@enduml"]],
  "X|umlSketchyBanner": ["error", ["@startuml", "!theme sketchy-outline", "Alice -> -> Bob", "@enduml"]],
  // words written where nothing draws them, with a failing rule
  "R|unusedVar": ["error", doc([], [], [`!$u = "${W}"`, ...FAILS.bracket])],
  "R|ifFalse": ["error", doc([], [], ["!if 1 == 0", `t = "${W}" ;`, "!endif", ...FAILS.bracket])],
  "R|secondDiagram": ["error", [...doc([], [], FAILS.bracket), ...doc([], [], [`t = "${W}" ;`])]],
  "R|textBeforeStart": ["error", [`title ${W}`, ...doc([], [], FAILS.bracket)]],
  "R|linkTooltip": ["error", doc([], [], [`title [[http://example.com{${W}} t]]`, ...FAILS.bracket])],
  "R|unusedFunction": ["error", doc([], [], ["!function $f()", `!return "${W}"`, "!endfunction", ...FAILS.bracket])],
  // words the engine draws in another form than the source writes them
  "R|unicodeEscape": ["rendered", doc([], [], ["title Syntax error<U+0021>", ...GOOD])],
  "R|tildeEscape": ["rendered", doc([], [], ["title Syntax error~!", ...GOOD])],
  "R|entity": ["rendered", doc([], [], ["title Syntax error&#33;", ...GOOD])],
  "R|function": ["rendered", doc([], [], ["!function $f()", `!return "${W}"`, "!endfunction", 't = "$f()", "$f()" ;'])],
  "R|splitTerminals": ["rendered", doc([], [], ['t = "Syntax", "error!" ;'])],
  "R|commentMarkInString": ["rendered", doc([], [], [`t = "a /' b" ;`, `u = "${W}" ;`, `v = "c '/ d" ;`])],
  "R|commentMarkInStringFail": ["error", doc([], [], [`t = "a /' b" ;`, `u = "${W}" ;`, `v = "c '/ d" ;`, ...FAILS.bracket])],
  "R|wordsOnStartLine": ["error", ["@startebnf Syntax error!", ...FAILS.bracket, "@endebnf"]],
  "R|tabInside": ["rendered", doc([], [], ["title Syntax\terror!", ...GOOD])],
  "X|uml":["rendered", ["@startuml", `Alice -> Bob: ${W}`, "@enduml"]],
  "X|creole": ["rendered", ["@startcreole", W, "@endcreole"]],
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
        if (!result.svg) { console.log("NOSVG", label, JSON.stringify(result).slice(0, 200)); continue; }
        const got = matcher(result.svg, lines.join("\n")) ? "error" : "rendered";
        const drawn = (result.svg.match(/<text\b[^>]*>Syntax error!<\/text>/gu) ?? []).length;
        if (save) fs.writeFileSync(path.join(outDir, `${label.replace(/[|+ ]/gu, "_")}.svg`), result.svg);
        if (got !== expected) {
          wrong += 1;
          console.log("WRONG", label, `got ${got} expected ${expected}`, "drawnWords", drawn, JSON.stringify(lines));
        }
      }
    }
  } finally { await browser.close(); }
  console.log("total:", total, "wrong:", wrong);
})().catch((error) => { console.error(error); process.exit(1); });
