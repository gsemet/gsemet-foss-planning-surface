// Transpiles scratch/<name>/tree/src (a git archive of one commit) to CommonJS in scratch/<name>/out.
// Run: node build-at.js <worktree> <work folder> <name>
const path = require("path"), fs = require("fs");
const [W, K, name] = process.argv.slice(2);
const esbuild = require(path.join(W, "node_modules/esbuild"));
const root = path.join(K, "scratch", name, "tree"), out = path.join(K, "scratch", name, "out");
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
  .then(() => console.log(name, "transpiled:", files.length, "files"));
