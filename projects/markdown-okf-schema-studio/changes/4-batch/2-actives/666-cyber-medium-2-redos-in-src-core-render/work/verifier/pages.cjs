// Verifier: every Markdown file of docs/, test/ (fixtures included), skills/ and requirements/, plus the
// root ones, through renderPreviewSource with the Node file system, base build against head build,
// with and without the syntax check (enabledMystExtensions).
// From the worktree: node --import ./scripts/register-myst-patches.mjs <this file> <base out> <head out>
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const builds = process.argv.slice(2).map((f) => ({
  render: require(path.resolve(f, "src/core/render/renderPipeline")).renderPreviewSource,
  files: require(path.resolve(f, "src/node-services/nodeFileSystem")).createNodeFileSystem(),
}));
const root = process.cwd();
const found = [];
const walk = (folder) => {
  for (const e of fs.readdirSync(folder, { withFileTypes: true })) {
    if (["node_modules", "out", ".git", ".venv", "__pycache__"].includes(e.name)) continue;
    const full = path.join(folder, e.name);
    if (e.isDirectory()) walk(full);
    else if (/\.(md|markdown|myst)$/iu.test(e.name)) found.push(full);
  }
};
for (const folder of ["docs", "test", "skills", "requirements"]) walk(path.join(root, folder));
for (const e of fs.readdirSync(root)) if (/\.md$/iu.test(e)) found.push(path.join(root, e));
(async () => {
  const per = {};
  for (const enabled of [undefined, []]) {
    let different = 0, threw = 0, bytes = 0, toctrees = 0;
    const total = crypto.createHash("sha256");
    for (const file of found.sort()) {
      const input = { text: fs.readFileSync(file, "utf8"), documentPath: file, workspaceRoot: root, requestId: 1, ...(enabled ? { enabledMystExtensions: enabled } : {}) };
      const [a, b] = await Promise.all(builds.map(async (s) => {
        try { const o = await s.render(input, s.files); return JSON.stringify([o.html, o.diagnostics, o.dependencies, o.plantUmlBases]); }
        catch (error) { return `threw ${error.message}`; }
      }));
      if (a !== b) { different += 1; console.log("DIFF", path.relative(root, file)); }
      if (a.startsWith("threw")) { threw += 1; console.log("threw", path.relative(root, file), a.slice(0, 200)); }
      if (a.includes("myst-toctree")) toctrees += 1;
      bytes += Buffer.byteLength(b);
      total.update(b);
      if (!enabled) { const k = path.relative(root, file).split(path.sep); const key = k.length > 1 ? k[0] : "root"; per[key] = (per[key] ?? 0) + 1; }
    }
    console.log(`syntax check ${enabled ? "on" : "off"}: documents ${found.length} ${JSON.stringify(per)}, different ${different}, threw ${threw}, with a toctree ${toctrees}, bytes compared ${bytes}`);
  }
})();
