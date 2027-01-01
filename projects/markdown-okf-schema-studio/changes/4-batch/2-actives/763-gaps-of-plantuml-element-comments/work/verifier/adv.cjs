/*
 * Adversarial cases of the branch rules of CR-763, on the real preview page in Chromium with the
 * built-in engine. For each diagram: the links and messages that are offered, with the source line a
 * comment would quote. A line of a false branch (marked "F" in its label) offered is a wrong line.
 *
 * Run with the worktree as the current directory, after compile and bundle:
 * node --import ./scripts/register-myst-patches.mjs adv.cjs <worktree root>
 */
const path = require("node:path");

const [root] = process.argv.slice(2);
const req = require("node:module").createRequire(path.join(root, "package.json"));
const { build } = req("esbuild");
const { openPreviewPage } = require(path.join(root, "out/test/page/chartPage.js"));
const { answerIncludes } = require(path.join(root, "out/test/page/diagramPickPage.js"));

const PROBE = `
import { createDrawings, diagramsIn } from "./src/page/modules/diagramElements";
import { diagramSourceText, layOut } from "./src/page/modules/diagramLayout";
import { readPlantUmlDrawn } from "./src/page/modules/plantUmlDrawn";
import { readDiagram } from "./src/core/comments/readDiagram";

globalThis.__offered = () => {
  const drawings = createDrawings(document, window);
  return diagramsIn(document.body).map((diagram) => {
    const image = diagram.querySelector("img");
    const source = diagramSourceText(diagram);
    const listed = (source === undefined ? undefined : readDiagram(source, "plantuml"))?.elements ?? [];
    const drawing = image ? drawings(diagram, image) : undefined;
    const drawn = image ? layOut(document, window, image.getAttribute("src"), readPlantUmlDrawn)?.read : undefined;
    return {
      state: diagram.getAttribute("data-render-state"),
      family: drawn?.family,
      drawnArrows: drawn ? drawn.links.length + drawn.messages.length : 0,
      listedArrows: listed.filter((one) => one.element === "arrow").length,
      offered: listed.filter((one) => one.element === "arrow" && drawing?.find(one.element, one.name))
        .map((one) => one.from + ">" + one.to + " " + (one.text ?? "")),
    };
  });
};
`;

const uml = (...all) => ["@startuml", ...all, "@enduml"].join("\n");
const no = (...all) => ["!if 0", ...all, "!endif"];
const two = ["class A", "class B"];

const CASES = [
  // control: a false branch alone draws nothing
  ["control true branch", uml(...two, "!if 1", "A --> B : T", "!endif")],
  ["loop draws it", uml(...two, ...no("A --> B : F"), "!foreach $i in [\"x\"]", "A --> B", "!endfor")],
  ["while draws it", uml(...two, ...no("A --> B : F"), "!$i = 0", "!while $i < 1", "A --> B", "!$i = $i + 1", "!endwhile")],
  ["variable line draws it", uml("!$x = \"A\"", "!$y = \"B\"", ...two, ...no("A --> B : F"), "$x --> $y")],
  ["define in the line draws it", uml("!define FROM A", ...two, ...no("A --> B : F"), "FROM --> B")],
  ["unquoted procedure draws it", uml("!unquoted procedure mk(x)", "A --> x", "!endprocedure", ...two, ...no("A --> B : F"), "mk(B)")],
  ["final procedure draws it", uml("!final procedure $mk()", "A --> B", "!endprocedure", ...two, ...no("A --> B : F"), "$mk()")],
  ["call with a space draws it", uml("!procedure mk()", "A --> B", "!endprocedure", ...two, ...no("A --> B : F"), "mk ()")],
  ["invoke_procedure draws it", uml("!procedure $mk()", "A --> B", "!endprocedure", ...two, ...no("A --> B : F"), "%invoke_procedure(\"$mk\")")],
  ["extends draws it", uml("class A", ...no("A <|-- B : F"), "class B extends A")],
  ["implements draws it", uml("interface A", ...no("A <|.. B : F"), "class B implements A")],
  ["association class draws it", uml(...two, "class C", ...no("A -- B : F"), "(A, B) .. C", "A -- B")],
  ["map entry draws it", uml("object B", ...no("M --> B : F"), "map M {", "  key *--> B", "}")],
  ["map entry, same arrow", uml("object B", ...no("M::key *--> B : F"), "map M {", "  key *--> B", "}")],
  ["quoted name after an alias", uml("class \"Long\" as L", "class B", ...no("L --> B : F"), "\"Long\" --> B")],
  ["full name in a namespace", uml("namespace N {", "class A", "class B", "}", ...no("A --> B : F"), "N.A --> N.B")],
  ["short name in a package", uml("package P {", "class A", "class B", "}", ...no("A --> B : F"), "P.A --> P.B")],
  ["colon actor and plain name", uml("actor U", "usecase P", ...no("U --> P : F"), ":U: --> (P)")],
  ["component brackets", uml("component A", "component B", ...no("A --> B : F"), "[A] --> [B]")],
  ["reversed arrow outside", uml(...two, ...no("A --> B : F"), "B <-- A")],
  ["outside and false", uml(...two, ...no("A --> B : F"), "A --> B : T")],
  ["elseif and else parts", uml(...two, "!if 0", "A --> B : F", "!elseif 0", "A --> B : F2", "!else", "A --> B : T", "!endif")],
  ["ifdef false", uml(...two, "!ifdef NOPE", "A --> B : F", "!endif", "!ifndef NOPE", "A --> B : T", "!endif")],
  ["include after newpage, class", uml(...two, ...no("A --> B : F"), "newpage", "!include link.puml")],
  // sequence messages: rows exist on the drawing
  ["message, procedure draws it", uml("!procedure $mk()", "A -> B : F", "!endprocedure", ...no("A -> B : F"), "$mk()")],
  ["message, loop draws it", uml(...no("A -> B : F"), "!foreach $i in [\"x\"]", "A -> B : F", "!endfor")],
  ["message, include draws it on another row", uml(...no("A -> B : F"), "!include message.puml")],
  ["message, include draws it on the same row", uml("!include row2.puml", ...no("A -> B : F"))],
  ["message, include computed on the same row", uml("!include computed.puml", ...no("A -> B : F"))],
  ["message true, include elsewhere", uml("!include other.puml", "!if 1", "A -> B : T", "!endif")],
];

const FILES = {
  "link.puml": "A --> B",
  "message.puml": "A -> B : F",
  "row2.puml": "\n\nA -> B : F",
  "computed.puml": "!$f = \"A\"\n!$t = \"B\"\n$f -> $t : F",
  "other.puml": "participant Z",
};

async function main() {
  const script = (await build({
    stdin: { contents: PROBE, resolveDir: root, loader: "ts" },
    bundle: true, write: false, platform: "browser", format: "iife", logLevel: "silent",
  })).outputFiles[0].text;
  const document_ = CASES.map(([, source]) => "```plantuml\n" + source + "\n```").join("\n\n");
  const opened = await openPreviewPage(document_, FILES, "light", undefined, "plantuml", { beforeLoad: answerIncludes(FILES) });
  if (!opened) throw new Error("no Chromium");
  try {
    await opened.page.waitForFunction((count) => document.querySelectorAll(".myst-plantuml-diagram[data-render-state]").length === count,
      CASES.length, { timeout: 120_000 });
    await opened.page.evaluate(script);
    const results = await opened.page.evaluate(() => globalThis.__offered());
    CASES.forEach(([name], index) => console.log(JSON.stringify({ name, ...results[index] })));
  } finally {
    await opened.close();
  }
}

main().then(() => process.exit(0), (error) => { console.error(error.message.split("\n")[0]); process.exit(1); });
