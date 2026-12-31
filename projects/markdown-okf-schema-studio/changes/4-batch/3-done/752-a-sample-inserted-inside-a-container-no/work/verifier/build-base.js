// Transpiles the base's src/ (git archive of 9108e58b3 in scratch/verify-base/tree) to CommonJS in scratch/verify-base/out.
// Run: node build-base.js <worktree> <work folder>
const path = require("path"), fs = require("fs");
const [W, K] = process.argv.slice(2);
const esbuild = require(path.join(W, "node_modules/esbuild"));
const root = path.join(K, "scratch/verify-base/tree"), out = path.join(K, "scratch/verify-base/out");
const files = [];
(function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) walk(p);
    else if (/\.tsx?$/.test(e.name) && !e.name.endsWith(".d.ts")) files.push(p);
    else if (/\.(json|js|cjs)$/.test(e.name)) {
      const to = path.join(out, path.relative(root, p));
      fs.mkdirSync(path.dirname(to), { recursive: true });
      fs.copyFileSync(p, to);
    }
  }
})(path.join(root, "src"));
esbuild.build({ entryPoints: files, outdir: out, outbase: root, format: "cjs", platform: "node", bundle: false, logLevel: "warning" })
  .then(() => console.log("base transpiled:", files.length, "files"));
