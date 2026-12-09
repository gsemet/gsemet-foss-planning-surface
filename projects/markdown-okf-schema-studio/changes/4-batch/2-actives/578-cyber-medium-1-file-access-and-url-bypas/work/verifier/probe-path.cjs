// Verifier probe on the real Windows host: node probe-path.cjs <worktree>
const path = require("node:path"), fs = require("node:fs"), os = require("node:os");
const wt = process.argv[2];
const { resolveCommandOnPath } = require(path.join(wt, "out/src/core/render/plantUmlRenderer.js"));
const { createNodeFileSystem } = require(path.join(wt, "out/src/node-services/nodeFileSystem.js"));
(async () => {
  const base = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "vpath-")));
  const doc = path.join(base, "doc"), onpath = path.join(base, "bin"), cmdonly = path.join(base, "cmdonly");
  for (const d of [doc, onpath, cmdonly]) fs.mkdirSync(d);
  fs.writeFileSync(path.join(doc, "java.exe"), "x"); fs.writeFileSync(path.join(doc, "plantuml.exe"), "x");
  fs.writeFileSync(path.join(onpath, "java.exe"), "x"); fs.writeFileSync(path.join(cmdonly, "plantuml.cmd"), "x");
  const files = createNodeFileSystem();
  const show = (v) => v === undefined ? "undefined" : v.replace(base, "<tmp>");
  const env = (p) => ({ Path: p });
  console.log("java, doc folder first in PATH as relative '.' then bin:", show(await resolveCommandOnPath(files, "java", env(`.;${onpath}`), "win32")));
  console.log("java, quoted entry:", show(await resolveCommandOnPath(files, "java", env(`"${onpath}"`), "win32")));
  console.log("java, only doc folder exists (not on PATH):", show(await resolveCommandOnPath(files, "java", env(`C:\\nonexistent`), "win32")));
  console.log("plantuml (exe only in doc folder):", show(await resolveCommandOnPath(files, "plantuml", env(`${cmdonly}`), "win32")));
  console.log("plantuml with .cmd shim on PATH:", show(await resolveCommandOnPath(files, "plantuml", env(`${cmdonly}`), "win32")));
  console.log("java.exe written with ext:", show(await resolveCommandOnPath(files, "java.exe", env(`${onpath}`), "win32")));
  console.log("empty PATH:", show(await resolveCommandOnPath(files, "java", {}, "win32")));
  fs.rmSync(base, { recursive: true, force: true });
})();
