// Read-only probe: which row the built-in engine writes on a drawn element. Run: node probe-rows.mjs <worktree>
import { createRequire } from "node:module";
import path from "node:path";

const root = path.resolve(process.argv[2]);
const need = createRequire(path.join(root, "package.json"));
const { build } = need("esbuild");
const { chromium } = need("playwright-core");

const ENTRY = `
import { renderToString } from "@plantuml/core";
globalThis.draw = (source) => new Promise((done) => renderToString(source.split("\\n"),
  (svg) => done(svg), (error) => done("ERR " + error), { dark: false }));
`;
const SOURCES = {
  declared: "@startuml\nclass Foo\nclass Bar\nFoo <|-- Bar\nFoo --> Bar : x\n@enduml",
  specTrue: "@startuml\nclass C\n!if (1)\nA --> B\n!endif\n@enduml",
  component: "@startuml\n[Web] --> [Api] : calls\n@enduml",
  usecase: "@startuml\nactor U\nU --> (Read)\n@enduml",
  state: "@startuml\n[*] --> On\nOn --> Off : stop\n@enduml",
  object: "@startuml\nobject a\nobject b\na --> b\n@enduml",
  deployment: "@startuml\nnode n1\nnode n2\nn1 --> n2\n@enduml",
  sequenceBranch: "@startuml\n!if (0)\nA -> B : off\n!endif\nA -> B : on\nnewpage\nB -> C : later\n@enduml",
  classBranch: "@startuml\n!if (0)\nFoo --> Bar\n!endif\n!define LINK Foo --> Bar\nLINK\nclass Baz\nFoo --> Baz\n@enduml",
  boxPages: "@startuml\nbox One\nparticipant A\nend box\nA -> A\nnewpage\nbox Two\nparticipant C\nend box\nC -> A\n@enduml",
};

const bundle = await build({ stdin: { contents: ENTRY, resolveDir: root, loader: "js" }, bundle: true, write: false,
  platform: "browser", format: "iife", logLevel: "silent" });
const browser = await chromium.launch();
try {
  const page = await browser.newPage();
  await page.setContent("<!doctype html><body></body>");
  await page.addScriptTag({ content: bundle.outputFiles[0].text });
  for (const [name, source] of Object.entries(SOURCES)) {
    const found = await page.evaluate(async (text) => {
      const svg = await globalThis.draw(text);
      const doc = new DOMParser().parseFromString(svg, "image/svg+xml");
      return {
        marked: Array.from(doc.querySelectorAll("g[class]")).map((g) => [g.getAttribute("class"),
          g.getAttribute("data-qualified-name"), g.getAttribute("data-source-line")].join(" ")),
        sourceLines: (svg.match(/<[a-zA-Z]+[^>]*data-source-line=[^>]{0,60}/g) || []).map((t) => t.slice(0, 40) + " ... " + t.slice(-30)),
      };
    }, source);
    console.log(name, JSON.stringify(found));
  }
} finally {
  await browser.close();
}
