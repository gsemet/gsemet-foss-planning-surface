"use strict";
var __createBinding = (this && this.__createBinding) || (Object.create ? (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    var desc = Object.getOwnPropertyDescriptor(m, k);
    if (!desc || ("get" in desc ? !m.__esModule : desc.writable || desc.configurable)) {
      desc = { enumerable: true, get: function() { return m[k]; } };
    }
    Object.defineProperty(o, k2, desc);
}) : (function(o, m, k, k2) {
    if (k2 === undefined) k2 = k;
    o[k2] = m[k];
}));
var __setModuleDefault = (this && this.__setModuleDefault) || (Object.create ? (function(o, v) {
    Object.defineProperty(o, "default", { enumerable: true, value: v });
}) : function(o, v) {
    o["default"] = v;
});
var __importStar = (this && this.__importStar) || (function () {
    var ownKeys = function(o) {
        ownKeys = Object.getOwnPropertyNames || function (o) {
            var ar = [];
            for (var k in o) if (Object.prototype.hasOwnProperty.call(o, k)) ar[ar.length] = k;
            return ar;
        };
        return ownKeys(o);
    };
    return function (mod) {
        if (mod && mod.__esModule) return mod;
        var result = {};
        if (mod != null) for (var k = ownKeys(mod), i = 0; i < k.length; i++) if (k[i] !== "default") __createBinding(result, mod, k[i]);
        __setModuleDefault(result, mod);
        return result;
    };
})();
Object.defineProperty(exports, "__esModule", { value: true });
/**
 * Requirement test of the built-in PlantUML engine's error pictures, with the real engine: a source
 * the engine cannot draw comes back as a picture that says why, and the figure ends in the error
 * state with its source shown, closed, in the preview and the HTML export. A diagram that merely
 * writes the words of such a picture is drawn. Light and dark themes. Skipped, with a message, when
 * no Chromium can start here.
 */
const assert = __importStar(require("node:assert/strict"));
const path = __importStar(require("node:path"));
const node_test_1 = require("node:test");
const esbuild_1 = require("C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-613/node_modules/esbuild");
const htmlExport_1 = require("C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-613/out/src/core/export/htmlExport");
const chartPage_1 = require("C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-613/out/test/page/chartPage.js");
const uml = (...lines) => ["@startuml", ...lines, "@enduml"];
const ebnf = (...lines) => ["@startebnf", ...lines, "@endebnf"];
const json = (...lines) => ["@startjson", ...lines, "@endjson"];
const yaml = (...lines) => ["@startyaml", ...lines, "@endyaml"];
const BAD_JSON = "[1, 2,, ]";
const BAD_YAML = ["	- : : :", "  x"];
const STYLE_BACKGROUND = ["<style>", "document { BackGroundColor #EEEEFF }", "</style>"];
const JSON_MESSAGE = "Your data does not sound like JSON data";
const FAILED = [
    ["a line that is not PlantUML", uml("Alice -> Bob: hello", "this is not plantuml ((( ###")],
    ["a broken class body", uml("class A {", "  +x : int", "activate ??? !!")],
    ["JSON that does not parse", ["@startjson", "[1, 2,, ]", "@endjson"]],
    ["YAML that does not parse", ["@startyaml", "\t- : : :", "  x", "@endyaml"]],
    ["a diagram kind the engine does not support", ["@startflow", "((((", "@endflow"]],
    ["a diagram with nothing in it", uml()],
    // The engine draws each EBNF rule it cannot read as a plain "Syntax error!" line.
    ["an EBNF rule with an unclosed bracket", ebnf('a = [ "x" ;')],
    ["an EBNF rule ending in a bar", ebnf('a = "x" | ;')],
    ["an EBNF rule with two words in a row", ebnf("a = b c ;")],
    ["a drawn EBNF rule, then one that fails", ebnf("number = digit, { digit } ;", 'digit = "0" | "1" | ;;')],
    ["an EBNF rule that fails, then a drawn one", ebnf('a = ((( ;', 'b = "y" ;')],
    ["an EBNF grammar with a title, a comment and a rule that fails", ebnf("title Grammar", "(* note *)", 'a = { "x" ;')],
    // Lines before @startebnf.
    ["a ' comment before @startebnf", ["' a comment", ...ebnf('a = [ "x" ;')]],
    ["a /' '/ comment before @startebnf", ["/' a comment", "on two lines '/", ...ebnf('a = [ "x" ;')]],
    ["!theme before @startebnf", ["!theme plain", ...ebnf('a = [ "x" ;')]],
    ["a !$ variable before @startebnf", ["!$a = 1", ...ebnf('a = [ "x" ;')]],
    ["skinparam before @startebnf", ["skinparam backgroundColor #EEEEEE", ...ebnf('a = [ "x" ;')]],
    ["YAML front matter before @startebnf", ["---", "title: x", "---", ...ebnf('a = [ "x" ;')]],
    ["!option handwritten before @startebnf", ["!option handwritten true", ...ebnf('a = [ "x" ;')]],
    ["a comment that says Syntax error! before @startebnf", ["' Syntax error!", "/' Syntax error! '/", ...ebnf('a = [ "x" ;')]],
    // The source writes the words too.
    ["an EBNF title that says Syntax error!, then a rule that fails", ebnf("title Syntax error!", 'a = [ "x" ;')],
    ["an EBNF comment that says Syntax error! under sketchy-outline, then a rule that fails",
        ebnf("!theme sketchy-outline", "(* Syntax error! *)", 'a = [ "x" ;')],
    ["a line that is not PlantUML under sketchy-outline", uml("!theme sketchy-outline", "Alice -> -> Bob")],
    // The picture holds more than its message: a title, a theme's or a style's background.
    ["JSON that does not parse, with a title", json("title Data", BAD_JSON)],
    ["JSON that does not parse, under !theme blueprint", json("!theme blueprint", BAD_JSON)],
    ["JSON that does not parse, with a style document background", json(...STYLE_BACKGROUND, BAD_JSON)],
    ["JSON that does not parse, with !theme blueprint before @startjson, a title, a header and a legend",
        ["!theme blueprint", ...json("title Data", "header H", "legend", "L", "endlegend", BAD_JSON)]],
    ["JSON that does not parse, with a title that says its message", json(`title ${JSON_MESSAGE}`, BAD_JSON)],
    ["YAML that does not parse, with a title", yaml("title Data", ...BAD_YAML)],
    ["YAML that does not parse, under !theme blueprint", yaml("!theme blueprint", ...BAD_YAML)],
    ["YAML that does not parse, with a style document background", yaml(...STYLE_BACKGROUND, ...BAD_YAML)],
    ["a line that is not PlantUML, with a style document background and a title", uml(...STYLE_BACKGROUND, "title T", "Alice -> -> Bob")],
    ["a diagram kind the engine does not support, under !theme blueprint with a title", ["!theme blueprint", "@startflow", "title T", "((((", "@endflow"]],
    // The engine reads the kind from the start of the word after @start, in any case: whatever follows
    // it (a digit, a letter, `_`, another kind's name) keeps the kind. It skips characters up to U+0020
    // and a no-break space before @start.
    ["JSON that does not parse, after @startjson5", ["@startjson5", BAD_JSON, "@endjson"]],
    ["JSON that does not parse, after @startjsonc", ["@startjsonc", BAD_JSON, "@endjson"]],
    ["JSON that does not parse, after @startJSON5, with no end line", ["@startJSON5", BAD_JSON]],
    ["JSON that does not parse, after @startjsonyaml", ["@startjsonyaml", BAD_JSON, "@endjson"]],
    ["JSON that does not parse, after @startjson_x with a title", ["@startjson_x", "title Data", BAD_JSON, "@endjson"]],
    ["JSON that does not parse, after a tab and @startjson5", ["' tab", "\t@startjson5", BAD_JSON, "@endjson"]],
    ["JSON that does not parse, after a no-break space and @startjson", ["!theme blueprint", " @startjson", BAD_JSON, "@endjson"]],
    ["YAML that does not parse, after @startyaml5", ["@startyaml5", ...BAD_YAML, "@endyaml"]],
    ["YAML that does not parse, after @startyamlc under !theme blueprint", ["@startyamlc", "!theme blueprint", ...BAD_YAML, "@endyaml"]],
    ["YAML that does not parse, after @startyaml_x", ["@startyaml_x", ...BAD_YAML, "@endyaml"]],
    ["an EBNF rule that fails, after @startebnf2", ["@startebnf2", 'a = [ "x" ;', "@endebnf"]],
    ["an EBNF rule that fails, after @startebnfx", ["@startebnfx", 'a = [ "x" ;', "@endebnf"]],
    ["an EBNF rule that fails, after @startEBNF123 under !theme blueprint", ["!theme blueprint", "@startEBNF123", 'a = [ "x" ;', "@endebnf"]],
    // The engine finds the start line before it reads comments: one inside a /' '/ comment counts.
    ["JSON that does not parse, after @startjson5 inside a /' '/ comment of several lines", ["/'", "@startjson5", "'/", BAD_JSON]],
    ["YAML that does not parse, after @startyamlx inside a /' '/ comment of several lines", ["/' note", "@startyamlx", "'/", ...BAD_YAML]],
];
const DRAWN = [
    ["a message and a note that say the words", uml("Alice -> Bob: Syntax Error?", "rnote over Alice #33FF02 : <color:#000000>[From textarea (line 3) ]", "note over Bob", "Syntax Error? (Assumed diagram type: sequence)", "end note")],
    ["a title that says Syntax Error?", uml("title Syntax Error?", "class A")],
    ["a title that is the JSON message", uml("title Your data does not sound like JSON data", "Alice -> Bob")],
    ["a title that is the unsupported message", uml("title Diagram not supported by this release of PlantUML")],
    // A drawn picture that writes "Syntax error!" where an EBNF error picture writes it.
    ["an EBNF terminal that says Syntax error!", ebnf('a = "Syntax error!" ;')],
    ["an EBNF comment that says Syntax error!", ebnf("(* Syntax error! *)", 'a = "x" ;')],
    ["an EBNF comment whose second line says Syntax error!", ebnf('a = "x" ;', "(* first", "Syntax error! *)")],
    ["an EBNF title and a legend that say Syntax error!", ebnf("title Syntax error!", "legend", "Syntax error!", "endlegend", 'a = "x" ;')],
    ["a creole text that says Syntax error!", ["@startcreole", "<font:sans-serif>Syntax error!</font>", "@endcreole"]],
    ["a boxless mind map root that says Syntax error!", ["@startmindmap", "*_ Syntax error!", "@endmindmap"]],
    ["an EBNF comment that says Syntax error! under !option handwritten", ebnf("!option handwritten true", "(* Syntax error! *)", 'a = "x" ;')],
    ["an EBNF comment that says Syntax error! under !theme sketchy-outline", ebnf("!theme sketchy-outline", "(* Syntax error! *)", 'a = "x" ;')],
    ["an EBNF comment that says Syntax error! under skinparam handwritten", ebnf("skinparam handwritten true", "(* Syntax error! *)", 'a = "x" ;')],
    ["an EBNF mainframe that says Syntax error!", ebnf("mainframe Syntax error!", 'a = "x" ;')],
    ["an EBNF special sequence that says Syntax error!", ebnf("a = ? Syntax error! ? ;")],
    // A drawn picture that writes another engine message.
    ["a JSON value that is the JSON message", json(JSON.stringify({ a: JSON_MESSAGE }))],
    ["a JSON title that is the JSON message", json(`title ${JSON_MESSAGE}`, '{"a": 1}')],
    ["a salt text that is the JSON message", ["@startsalt", "{", JSON_MESSAGE, "}", "@endsalt"]],
    ["a boxless mind map root that is the JSON message", ["@startmindmap", `*_ ${JSON_MESSAGE}`, "@endmindmap"]],
    ["a boxless WBS root that is the banner", ["@startwbs", "*_ [From textarea (line 3) ]", "@endwbs"]],
    ["a creole text that is the unsupported message",
        ["@startcreole", "Diagram not supported by this release of PlantUML", "Sorry, but the following directive", "@endcreole"]],
    // Drawn diagrams under a suffixed start word.
    ["a JSON value that is the JSON message, after @startjson5", ["@startjson5", JSON.stringify({ a: JSON_MESSAGE }), "@endjson"]],
    ["a YAML title that is the YAML message, after @startyamlx", ["@startyamlx", "title Your data does not sound like YAML data", "a: 1", "@endyaml"]],
    ["an EBNF terminal that says Syntax error!, after @startebnf2", ["@startebnf2", 'a = "Syntax error!" ;', "@endebnf"]],
    ["a sequence after @startuml5", ["@startuml5", "Alice -> Bob", "@enduml"]],
    ["a salt text that is the JSON message, after @startsalt5", ["@startsalt5", "{", JSON_MESSAGE, "}", "@endsalt"]],
];
const DOCUMENT = ["# Diagrams", "", ...[...FAILED, ...DRAWN].flatMap(([, source]) => ["```plantuml", ...source, "```", ""])].join("\n");
const figures = (page) => page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map((diagram) => {
    const source = diagram.parentElement.querySelector(":scope > details.myst-plantuml-source");
    return {
        state: diagram.getAttribute("data-render-state"),
        pictures: diagram.querySelectorAll("img.myst-plantuml-image").length,
        source: getComputedStyle(source).display,
        open: source.open,
    };
}));
const EXPECTED = [
    ...FAILED.map(([name]) => ({ name, state: "error", pictures: 1, source: "block", open: false })),
    ...DRAWN.map(([name]) => ({ name, state: "rendered", pictures: 1, source: "none", open: false })),
];
const named = (rows) => rows.map((row, index) => ({ name: EXPECTED[index]?.name, ...row }));
// @tests_req SwRS-MDOKFSTUDIO-DIAG-032#S8
(0, node_test_1.test)("the built-in engine's error picture is a failed render that keeps its source, in the preview and the export", async (t) => {
    for (const themeId of ["light", "dark"]) {
        await checkTheme(t, themeId);
    }
});
async function checkTheme(t, themeId) {
    const opened = await (0, chartPage_1.openPreviewPage)(DOCUMENT, {}, themeId, undefined, "plantuml", {beforeLoad: async (p) => { await p.addInitScript(() => { window.__log = []; const o = Element.prototype.setAttribute; Element.prototype.setAttribute = function(n, v) { if (n === "data-plantuml-dark") { const i = [...document.querySelectorAll(".myst-plantuml-diagram")].indexOf(this); window.__log.push(Math.round(performance.now()) + " idx" + i + "=" + v + " bodybg=" + getComputedStyle(document.body).backgroundColor); } return o.call(this, n, v); }; }); }});
    if (!opened) {
        t.skip("no Chromium can start here (run `just dev` to install it)");
        return;
    }
    try {
        const { page, browser } = opened;
        await page.waitForFunction(({ count, dark }) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === count && [...document.querySelectorAll(".myst-plantuml-diagram")].every((d) => d.getAttribute("data-plantuml-dark") === dark), { count: EXPECTED.length, dark: String(themeId === "dark") }, { timeout: 60_000 });
        console.log(themeId, "N", EXPECTED.length, await page.evaluate(() => [...document.querySelectorAll(".myst-plantuml-diagram")].map(d => (d.getAttribute("data-plantuml-dark")||"-")[0]+(d.getAttribute("data-render-state")||"-")[0]).join(" ")));
        console.log("LOG", themeId, (await page.evaluate(() => window.__log)).filter(l => /idx(0|1)=/.test(l)).join(" | "));
        const engineDark = await page.evaluate(() => [...new Set([...document.querySelectorAll(".myst-plantuml-diagram")]
                .map((diagram) => diagram.getAttribute("data-plantuml-dark")))]);
        assert.deepEqual(engineDark, [String(themeId === "dark")], `${themeId}: the engine draws in the page's theme`);
        assert.deepEqual(named(await figures(page)), EXPECTED, `${themeId}: preview`);
        const taken = await (0, esbuild_1.build)({
            stdin: { contents: 'import { takeExportSnapshot } from "./src/page/modules/exportSnapshot"; globalThis.__snapshot = () => takeExportSnapshot(document, window);', resolveDir: "C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-15-CR-613", loader: "ts" },
            bundle: true, write: false, platform: "browser", format: "iife", logLevel: "silent",
        });
        const snapshot = await page.evaluate(`${taken.outputFiles[0].text}\n__snapshot()`);
        const { html } = (0, htmlExport_1.buildHtmlExport)(snapshot, { stem: "diagrams", maxContentWidth: 0, imageData: () => undefined });
        assert.doesNotMatch(html, /<script/iu, `${themeId}: the export carries no script`);
        const exported = await browser.newPage();
        await exported.setContent(html);
        assert.deepEqual(named(await figures(exported)), EXPECTED, `${themeId}: export`);
    }
    finally {
        await opened.close();
    }
}
//# sourceMappingURL=plantumlErrorPicture.test.js.map