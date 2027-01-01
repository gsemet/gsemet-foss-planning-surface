// Builds only out/bundle/preview.js and preview.css of the tree in the current directory, as its
// esbuild.mjs does. Used for the base tree, whose full bundle cannot resolve node_modules from a parent.
import { mkdirSync, writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import * as path from "node:path";
import { pathToFileURL } from "node:url";

const require = createRequire(path.resolve("package.json"));
const { build } = require("esbuild");
const { pageBundleOptions } = await import(pathToFileURL(path.resolve("scripts/page-bundle.mjs")).href);

const assets = await build({
  entryPoints: ["src/core/preview/pageBuildEntry.ts"],
  bundle: true, platform: "node", target: "node20", format: "cjs", minify: true, write: false,
});
const loaded = { exports: {} };
new Function("module", "exports", "require", assets.outputFiles[0].text)(loaded, loaded.exports, require);
mkdirSync("out/bundle", { recursive: true });
writeFileSync("out/bundle/preview.css", loaded.exports.previewStylesheet(), "utf8");
await build({
  ...pageBundleOptions({ highlightLanguages: loaded.exports.highlightLanguages(), minify: true }),
  outfile: "out/bundle/preview.js",
});
console.log("preview.js built");
