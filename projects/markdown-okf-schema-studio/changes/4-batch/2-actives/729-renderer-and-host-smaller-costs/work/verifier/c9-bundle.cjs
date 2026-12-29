// usage: node c9-bundle.cjs <repoRoot> <scratchDir>
// C9: (a) the footnote code of every built bundle that holds the package is the patched (append) form;
// (b) the build fails on another version or content of markdown-it-footnote (a copy of the package in
// the scratch folder, never node_modules of the worktree).
const fs = require("node:fs");
const path = require("node:path");
const { pathToFileURL } = require("node:url");
const { createRequire } = require("node:module");
const [root, scratch] = process.argv.slice(2);

const files = [
  "out/bundle/extension.js", "out/bundle/renderWorker.js", "out/test/bundle/mystRenderer.js",
  "out/embed/page/render-worker.js",
  ...fs.readdirSync(path.join(root, "out/embed/host")).filter((f) => f.endsWith(".js")).map((f) => `out/embed/host/${f}`),
  "com.github.copilot/extensions/markdown-studio/build/host.cjs",
  ...fs.readdirSync(path.join(root, "com.github.copilot/extensions/markdown-studio/build/assets")).filter((f) => f.endsWith(".js"))
    .map((f) => `com.github.copilot/extensions/markdown-studio/build/assets/${f}`),
];
// The end of the core rule of the footnote plugin: the collected tokens joined to state.tokens.
const copy = /state\.tokens\s*=\s*state\.tokens\.concat\(|\b(\w+)\.tokens\s*=\s*\1\.tokens\.concat\(/g;
const append = /for\s*\(\s*(?:const|let|var)\s+(\w+)\s+of\s+(\w+)\s*\)\s*(\w+)\.tokens\.push\(\1\)/g;
for (const file of files) {
  const text = fs.readFileSync(path.join(root, file), "utf8");
  if (!text.includes("footnote_reference_open")) continue;
  console.log(`${file}: copy form ${(text.match(copy) || []).length}, append form ${(text.match(append) || []).length}: ${(text.match(append) || []).join(" | ")}`);
}

(async () => {
  const { build } = createRequire(path.join(root, "package.json"))("esbuild");
  const { mystPatchPlugin } = await import(pathToFileURL(path.join(root, "scripts/myst-patches.mjs")));
  const source = path.join(root, "node_modules/markdown-it-footnote");
  const manifest = JSON.parse(fs.readFileSync(path.join(source, "package.json"), "utf8"));
  const code = fs.readFileSync(path.join(source, "index.mjs"), "utf8");
  const cases = [
    ["reviewed package", manifest.version, code],
    ["already patched content", manifest.version, code.replace("state.tokens = state.tokens.concat(tokens)", "for (const token of tokens) state.tokens.push(token)")],
    ["other version", "4.0.1", code],
    ["other content", manifest.version, code.replace("state.tokens = state.tokens.concat(tokens)", "state.tokens = [...state.tokens, ...tokens]")],
  ];
  for (const [i, [name, version, content]] of cases.entries()) {
    const dir = path.join(scratch, `case${i}`);
    const pkg = path.join(dir, "node_modules/markdown-it-footnote");
    fs.rmSync(dir, { recursive: true, force: true });
    fs.mkdirSync(pkg, { recursive: true });
    fs.writeFileSync(path.join(pkg, "package.json"), JSON.stringify({ ...manifest, version }));
    fs.writeFileSync(path.join(pkg, "index.mjs"), content);
    fs.writeFileSync(path.join(dir, "entry.mjs"), 'import plugin from "markdown-it-footnote";\nconsole.log(plugin);\n');
    try {
      const out = await build({ absWorkingDir: dir, entryPoints: ["entry.mjs"], bundle: true, write: false, format: "esm", plugins: [mystPatchPlugin], logLevel: "silent" });
      const text = out.outputFiles[0].text;
      console.log(`${name}: build passes; copy form ${(text.match(copy) || []).length}, append form ${(text.match(append) || []).length}`);
    } catch (error) {
      console.log(`${name}: build fails: ${error.errors?.map((e) => e.text).join(" ; ") ?? error.message}`);
    }
  }
})();
