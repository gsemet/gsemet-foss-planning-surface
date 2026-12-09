// Verifier probe: usage node probe-includes.cjs <worktree>. Escaping constructs must be refused, the same inside must pass.
const path = require("node:path"), fs = require("node:fs"), os = require("node:os");
const wt = process.argv[2];
const { findEscapingPlantUmlInclude } = require(path.join(wt, "out/src/core/render/plantUmlIncludes.js"));
const { createNodeFileSystem } = require(path.join(wt, "out/src/node-services/nodeFileSystem.js"));
(async () => {
  const parent = fs.realpathSync(fs.mkdtempSync(path.join(os.tmpdir(), "vprobe-")));
  const root = path.join(parent, "ws"); fs.mkdirSync(path.join(root, "sub", ".hid"), { recursive: true });
  fs.writeFileSync(path.join(root, "inside.puml"), "A -> B\n");
  fs.writeFileSync(path.join(root, "sub", ".hid", "h.puml"), "A -> B\n");
  fs.writeFileSync(path.join(parent, "outside.puml"), "O -> P\n");
  fs.writeFileSync(path.join(parent, "outside.json"), "{}");
  fs.writeFileSync(path.join(root, "inside.json"), "{}");
  fs.writeFileSync(path.join(parent, "puml-theme-evil.puml"), "A -> B\n");
  fs.mkdirSync(path.join(root, "themes")); fs.writeFileSync(path.join(root, "themes", "puml-theme-ok.puml"), "A -> B\n");
  const cases = [
    ["plain escape (control)", "!include ../outside.puml", true],
    ["plain inside (control)", "!include inside.puml", false],
    ["block comment before include", "/' c '/ !include ../outside.puml", true],
    ["multi-line block comment", "/' a\nb '/ !include ../outside.puml", true],
    ["comment splitting include path (inside)", "!include in/' x '/side.puml", "any"],
    ["backslash continuation escape", "!include ..\\\n/outside.puml", "any"],
    ["backslash continuation: !inc\\ lude", "!include ../out\\\nside.puml", true],
    ["lone CR before escape", "A -> B\r!include ../outside.puml", true],
    ["lone CR inside", "A -> B\r!include inside.puml", false],
    ["# in folder name escape", "!include dummy#1/../../outside.puml", true],
    ["include name cut at last !: a!../../outside.puml", "!include inside.puml!../../outside.puml", "any"],
    ["define object-like escape", "!define P ../outside.puml\n!include P", true],
    ["define object-like inside", "!define P inside.puml\n!include P", false],
    ["define with params", "!define P(x) x\n!include P(inside.puml)", true],
    ["definelong", "!definelong P\ninside.puml\n!enddefinelong\n!include P", true],
    ["redefined word", "!define P inside.puml\n!define P inside.puml\n!include P", true],
    ["load_json escape", "!$d = %load_json(\"../outside.json\")", true],
    ["load_json single quote escape", "!$d = %load_json('../outside.json')", true],
    ["load_json inside", "!$d = %load_json(\"inside.json\")", false],
    ["theme from escape", "!theme evil from ..", true],
    ["theme from inside", "!theme ok from themes", false],
    ["img escape", "A -> B : <img:../outside.json>", true],
    ["img with scale escape", "A -> B : <img:../outside.json{scale=2}>", true],
    ["img inside", "A -> B : <img:inside.json>", false],
    ["url passes", "!include https://example.test/x.puml", false],
    ["stdlib passes", "!include <C4/C4_Context>", false],
  ];
  const fsx = createNodeFileSystem();
  for (const [name, body, expectRefusal] of cases) {
    const r = await findEscapingPlantUmlInclude(fsx, "@startuml\n" + body + "\n@enduml", root);
    const refused = r !== undefined;
    const verdict = expectRefusal === "any" ? "info" : refused === expectRefusal ? "ok" : "UNEXPECTED";
    console.log(`${verdict.padEnd(10)} ${name.padEnd(50)} ${refused ? "REFUSED: " + JSON.stringify(r).slice(0, 110) : "passed"}`);
  }
  // hostile limits
  fs.writeFileSync(path.join(root, "d0.puml"), "!include d1.puml\n");
  for (let i = 1; i <= 9; i++) fs.writeFileSync(path.join(root, `d${i}.puml`), i < 9 ? `!include d${i + 1}.puml\n` : "A -> B\n");
  console.log("depth chain d0..d9 (10 files, 9 includes deep):", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include d0.puml", root)));
  fs.writeFileSync(path.join(root, "big.puml"), "x".repeat(5 * 1024 * 1024 + 10));
  console.log("5MiB+ include:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include big.puml", root)));
  let many = ""; for (let i = 0; i < 65; i++) { fs.writeFileSync(path.join(root, `m${i}.puml`), "A->B\n"); many += `!include m${i}.puml\n`; }
  console.log("65 files:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, many, root)));
  console.log("missing:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include nope.puml", root)));
  // restricted reads
  console.log("restricted dot-folder:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include sub/.hid/h.puml", root, true)));
  console.log("unrestricted dot-folder:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include sub/.hid/h.puml", root)));
  console.log("restricted home folder as root:", JSON.stringify(await findEscapingPlantUmlInclude(fsx, "!include x.puml", os.homedir() === "" ? root : os.homedir().replace(/\\/g, "/"), true)).replace(/Users[\\/]+[^\\/"]+/g, "Users/<redacted>"));
  fs.rmSync(parent, { recursive: true, force: true });
})();
