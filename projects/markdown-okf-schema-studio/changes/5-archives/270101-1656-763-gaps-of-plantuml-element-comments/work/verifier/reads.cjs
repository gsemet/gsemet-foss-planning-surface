/*
 * Which files the host reads for a JAR drawing, and what it refuses: run once on the base and once on
 * the head (the worktree as first argument), on the same workspace layout, and compare the two.
 * Prints one line per diagram source: status, refusal, every file call, and the rows in doubt.
 */
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");

const [root, out] = process.argv.slice(2);
const { renderPlantUmlDiagrams } = require(path.join(root, "out/src/core/render/plantUmlRenderer.js"));
const { exited, fakeRunner, hostOf } = require(path.join(root, "out/test/core/render/plantUmlFakes.js"));

async function main() {
  const base = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "reads-probe-")));
  const workspace = path.join(base, "workspace");
  const write = (name, text) => {
    fs.mkdirSync(path.dirname(path.join(workspace, name)), { recursive: true });
    fs.writeFileSync(path.join(workspace, name), text);
  };
  write("inc.puml", "' shapes\n\nclass Foo\n");
  write("nested.puml", "!include sub/leaf.puml\n");
  write("sub/leaf.puml", "class Leaf\n");
  write("broken.puml", "!include gone.puml\nclass Kept\n");
  write("cycle.puml", "!include cycle.puml\nclass Again\n");
  write("parts.puml", "!startsub S\nclass Part\n!endsub\n");
  fs.writeFileSync(path.join(base, "secret.puml"), "class Secret\n");

  const cases = [
    ["plain", []],
    ["one file", ["!include inc.puml"]],
    ["nested", ["!include nested.puml"]],
    ["nested missing", ["!include broken.puml"]],
    ["cycle", ["!include cycle.puml"]],
    ["includesub", ["!includesub parts.puml!S"]],
    ["include once and many", ["!include_once inc.puml", "!include_many inc.puml"]],
    ["definition then include", ["!define WHERE sub", "!include WHERE/leaf.puml"]],
    ["missing", ["!include gone.puml"]],
    ["standard library", ["!include <C4/C4_Context>"]],
    ["url", ["!include https://example.test/x.puml"]],
    ["outside", ["!include ../secret.puml"]],
    ["outside after inside", ["!include inc.puml", "!include ../secret.puml"]],
    ["computed", ["!include %getenv(\"HOME\")/x.puml"]],
    ["in a false branch", ["!if 0", "!include gone.puml", "!endif", "!include inc.puml"]],
    ["after newpage", ["A -> B", "newpage", "!include inc.puml", "participant C"]],
  ];
  const shown = (value) => (typeof value === "string" ? value.split(base).join("<tmp>").replaceAll("\\", "/") : value);
  const lines = [];
  for (const [name, directives] of cases) {
    const calls = [];
    const runner = fakeRunner(() => exited());
    const host = hostOf(runner);
    const files = new Proxy(host.files, {
      get: (target, key) => (typeof target[key] === "function"
        ? (...args) => { calls.push(`${String(key)}(${shown(args[0]?.fsPath ?? args[0])})`); return target[key](...args); }
        : target[key]),
    });
    const source = ["@startuml", ...directives, "Foo --> Bar", "@enduml"].join("\n");
    const page = `<div class="myst-diagram myst-plantuml-diagram" data-line="1">${source.replaceAll("<", "&lt;")}</div>`;
    const { diagrams } = await renderPlantUmlDiagrams(page, { workspaceRoot: workspace, trusted: true, processes: host.processes, files });
    const [diagram] = diagrams;
    lines.push({
      name,
      reads: `${diagram.status} | ${shown(diagram.message ?? "")} | runs=${runner.calls.length} | ${calls.join(" ")}`,
      doubtedRows: diagram.doubtedRows,
    });
  }
  fs.rmSync(base, { recursive: true, force: true });
  fs.writeFileSync(out, JSON.stringify(lines, null, 1));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
