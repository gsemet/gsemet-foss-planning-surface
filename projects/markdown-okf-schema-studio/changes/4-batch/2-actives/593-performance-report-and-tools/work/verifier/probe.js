"use strict";
// Verifier probe, read-only. Usage: node probe.js <worktree> <study experiments folder>
const path = require("node:path");

const [worktree, experiments] = process.argv.slice(2);
const built = (file) => require(path.join(worktree, "out", "test", file));

(async () => {
  // 1. The repository generator against the study's, file by file.
  const mine = built("probe/perfComplexDocument.js");
  // The study's file ends with a CommonJS "require.main" block: transpile it in memory, writing nothing.
  const esbuild = require(require.resolve("esbuild", { paths: [worktree] }));
  const sourceFile = path.join(experiments, "01-perfComplexDocument.ts");
  const compiled = esbuild.transformSync(require("node:fs").readFileSync(sourceFile, "utf8"),
    { loader: "ts", format: "cjs", target: "node22" }).code;
  const Module = require("node:module");
  const loaded = new Module(sourceFile.replace(/\.ts$/, ".js"));
  loaded.paths = Module._nodeModulePaths(worktree);
  loaded._compile(compiled, loaded.id);
  const study = loaded.exports;
  for (const [name, { size, variant }] of Object.entries(mine.PERF_COMPLEX_DOCUMENTS)) {
    const a = mine.perfComplexDocument(size, variant).files;
    const b = study.perfComplexDocument(size, variant).files;
    const keys = Object.keys(a).sort();
    const sameNames = JSON.stringify(keys) === JSON.stringify(Object.keys(b).sort());
    const different = keys.filter((key) => String(a[key]) !== String(b[key]));
    console.log(`generator ${name}: ${keys.length} files, same names ${sameNames}, differing files ${different.length}, `
      + `digest ${mine.perfComplexDigest(a).slice(0, 8)}`);
  }

  // 2. The link of CONTRIBUTING.md to the report, as the site builder rewrites it.
  const { renderedMarkdownFiles } = built("site/buildSite.js");
  const { rewriteLinkTarget } = built("site/siteLinks.js");
  const pages = renderedMarkdownFiles().map((file) => path.relative(worktree, file).split(path.sep).join("/"));
  console.log(`rendered pages under docs/performance/: ${pages.filter((page) => page.startsWith("docs/performance/")).length}`);
  console.log("link:", rewriteLinkTarget("docs/performance/2026-12-11-performance-analysis.md", "CONTRIBUTING.md",
    "contributing.html", new Set(pages)));

  // 3. The files of the VSIX, as the packaging tool lists them.
  const { listFiles, PackageManager } = require(require.resolve("@vscode/vsce", { paths: [worktree] }));
  const shipped = (await listFiles({ cwd: worktree, packageManager: PackageManager.None })).map((f) => f.replace(/\\/g, "/"));
  console.log(`VSIX list: ${shipped.length} files; under docs/performance/: ${shipped.filter((f) => f.startsWith("docs/performance/")).length}; `
    + `holds docs/user/settings.md: ${shipped.includes("docs/user/settings.md")}`);
})().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
