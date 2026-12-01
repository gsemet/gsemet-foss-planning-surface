// Not the probe: draws sources with the bundled engine in headless Chromium, each source and mode in
// a fresh page, and writes one SVG per source and mode, and outside.json: what each draw showed
// outside the SVG (the callback, the new window globals, the console messages and page errors).
// Run from the worktree root:
//   node <this file> <sources.json> <out folder under out/>
// sources.json: [{ "id": "x", "source": "@startuml\n...", "modes": ["light"] }]
import * as fs from "node:fs";
import * as path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const root = process.cwd();
const require = createRequire(path.join(root, "package.json"));
const { build } = require("esbuild");
const { chromium } = require("playwright-core");

const [sourcesFile, outFolder] = process.argv.slice(2);
const work = path.join(root, "out/cr525/explore");
fs.mkdirSync(work, { recursive: true });
fs.mkdirSync(outFolder, { recursive: true });
const bundle = path.join(work, "engine.js");
if (!fs.existsSync(bundle)) {
  await build({
    stdin: {
      contents: `import { renderToString } from "@plantuml/core";
import "@plantuml/core/themes.js";
import "@plantuml/core/openiconic.js";
window.__draw = (source, dark) => new Promise((resolve) => renderToString(source.split(/\\r\\n|\\r|\\n/u),
  (svg) => resolve({ svg }), (error) => resolve({ error: String(error) }), { dark }));`,
      resolveDir: root,
    },
    bundle: true, platform: "browser", format: "iife", minify: true, outfile: bundle, logLevel: "silent",
  });
}
const page_ = path.join(work, "page.html");
fs.writeFileSync(page_, '<!doctype html><meta charset="utf-8"><body><script src="engine.js"></script></body>');
const clean = (text) => text.replace(/file:\/\/\/[^\s'")]+/gu, "<file>");
const browser = await chromium.launch();
try {
  const outside = [];
  for (const { id, source, modes = ["light"] } of JSON.parse(fs.readFileSync(sourcesFile, "utf8"))) {
    for (const mode of modes) {
      const page = await browser.newPage();
      const logs = [];
      page.on("console", (m) => logs.push(clean(`${m.type()}: ${m.text()}`)));
      page.on("pageerror", (error) => logs.push(clean(`pageerror: ${error.message}`)));
      await page.goto(pathToFileURL(page_).href);
      const result = await page.evaluate(async ([s, d]) => {
        const globals = new Set(Object.keys(window));
        const answer = await window.__draw(s, d);
        return { ...answer, newGlobals: Object.keys(window).filter((name) => !globals.has(name)).sort() };
      }, [source, mode === "dark"]);
      fs.writeFileSync(path.join(outFolder, `${id}.${mode}.svg`), result.svg ?? `ERROR ${result.error}`);
      outside.push({ id, mode, callback: "svg" in result ? "onSuccess" : "onError", newGlobals: result.newGlobals, console: logs });
      if (logs.length) console.log(id, mode, "console:", logs.join(" | ").slice(0, 300));
      await page.close();
    }
  }
  fs.writeFileSync(path.join(outFolder, "outside.json"), `${JSON.stringify(outside, null, 1)}\n`);
} finally {
  await browser.close();
}
