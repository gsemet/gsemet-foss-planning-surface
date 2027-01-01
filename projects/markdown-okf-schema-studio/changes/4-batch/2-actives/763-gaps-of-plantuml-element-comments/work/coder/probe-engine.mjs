// Read-only probe of the built-in engine in Chromium (CR-763). Run: node probe-engine.mjs <worktree>
import { createRequire } from "node:module";
import path from "node:path";

const root = path.resolve(process.argv[2]);
const need = createRequire(path.join(root, "package.json"));
const { build } = need("esbuild");
const { chromium } = need("playwright-core");

const ENTRY = `
import { renderToString } from "@plantuml/core";
globalThis.FILES = {};
globalThis.PLANTUML_FILE_LOADER = (name, from, ok, err) => (name in globalThis.FILES ? ok(name, globalThis.FILES[name]) : err("no " + name));
globalThis.draw = (source) => new Promise((done) => renderToString(source.split("\\n"),
  (svg) => done(svg), (error) => done("ERR " + error), { dark: false }));
`;
const uml = (...all) => ["@startuml", ...all, "@enduml"].join("\n");
const arrows = Array.from({ length: 12 }, (_, i) => `A${i} -> B${i} : m${i}`);
const FILES = { "ab.puml": "' one\nA --> B", "msg.puml": "' one\nA -> B : x", "twelve.puml": arrows.join("\n") };
const ROWS = {
  classTrue: uml("class C", "!if (1)", "A --> B", "!endif"),
  classPlain: uml("class Foo", "Foo --> Bar : x", "Foo <|-- Baz"),
  component: uml("[Web] --> [Api] : calls"),
  state: uml("[*] --> On", "On --> Off : stop"),
  usecase: uml("actor U", "U --> (Read)"),
  falseMacro: uml("class C", "!if (0)", "A --> B", "!endif", "!define LINK A --> B", "LINK"),
  falseLoop: uml("class C", "!if (0)", "A --> B", "!endif", "!foreach $i in [\"x\"]", "A --> B", "!endfor"),
  seqMacro: uml("!if (0)", "A -> B : x", "!endif", "!define M A -> B : x", "M"),
  seqProc: uml("!if (0)", "A -> B : x", "!endif", "!procedure $p()", "A -> B : x", "!endprocedure", "$p()"),
  seqInclude: uml("!if (0)", "A -> B : x", "!endif", "!include msg.puml"),
  pages: uml("A -> B : one", "newpage", "note over C", "text", "end note", "ref over D : r", "activate E", "F -> A : later",
    "participant \"Gee\" as G", "note left of H : n", "newpage", "participant I"),
  pagesBox: uml("box One", "participant A", "end box", "A -> A", "newpage", "box Two", "participant C", "end box", "C -> A"),
  pagesGroup: uml("A -> B : one", "alt x", "newpage", "C -> D", "end"),
  pagesClass: uml("class A", "newpage", "class B"),
  pagesInclude: uml("A -> B : one", "newpage", "!include msg.puml", "participant C"),
};
const TYPES = {
  class: uml("class Z", "class Y", "Z --> Y"),
  state: uml("[*] --> On", "On --> Off"),
  component: uml("[Web] --> [Api]"),
};
const TARGETS = { long: uml(...arrows), short: uml("!include twelve.puml", "X -> Y : z") };
const WARM = "@startjson\n{}\n@enduml".replace("@enduml", "@endjson");

const bundle = await build({ stdin: { contents: ENTRY, resolveDir: root, loader: "js" }, bundle: true, write: false,
  platform: "browser", format: "iife", logLevel: "silent" });
const browser = await chromium.launch();
const read = (page, source) => page.evaluate(async (text) => {
  const svg = await globalThis.draw(text);
  if (svg.startsWith("ERR")) return svg;
  const doc = new DOMParser().parseFromString(svg, "image/svg+xml");
  return Array.from(doc.querySelectorAll("g.entity, g.link, g.message, g.participant-head"))
    .filter((g) => g.firstElementChild)
    .map((g) => [g.getAttribute("class").replace("participant-", ""), g.getAttribute("data-qualified-name") ?? "",
      g.getAttribute("data-source-line") ?? "-"].join(":")).join("  ");
}, source);
const fresh = async () => {
  const page = await browser.newPage();
  await page.setContent("<!doctype html><body></body>");
  await page.addScriptTag({ content: bundle.outputFiles[0].text });
  await page.evaluate((files) => { globalThis.FILES = files; }, FILES);
  return page;
};
try {
  for (const [name, source] of Object.entries(ROWS)) {
    const page = await fresh();
    console.log(name, "|", await read(page, source));
    await page.close();
  }
  for (const [before, first] of Object.entries(TYPES)) {
    for (const [after, second] of Object.entries(TARGETS)) {
      for (const warm of [false, true]) {
        const page = await fresh();
        await read(page, first);
        let ms = 0;
        if (warm) {
          ms = await page.evaluate(async (text) => { const at = performance.now(); await globalThis.draw(text); return performance.now() - at; }, WARM);
        }
        const drawn = await read(page, second);
        console.log(before, "then", after, warm ? `warm(${ms.toFixed(0)}ms)` : "cold", "|",
          drawn.startsWith("head") ? "sequence" : drawn.slice(0, 60));
        await page.close();
      }
    }
  }
} finally {
  await browser.close();
}
