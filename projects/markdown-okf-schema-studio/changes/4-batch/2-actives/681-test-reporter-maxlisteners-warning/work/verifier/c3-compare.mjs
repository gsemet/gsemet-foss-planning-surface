// Runs the runner of the base and of the head on the same files and compares their outputs.
// usage: node c3-compare.mjs <folder holding before/scripts and after/scripts> <project folder> <evidence folder>
import { spawn } from "node:child_process";
import * as fs from "node:fs";
import * as path from "node:path";

const [runners, project, evidence] = process.argv.slice(2);

const T = 'import { test, describe, it } from "node:test";\nimport assert from "node:assert/strict";\n';
const sets = {
  // The four kinds the specification names.
  spec: {
    "a-passing.test.mjs": T + 'test("passes", () => {});\n',
    "b-failing.test.mjs": T + 'test("fails", () => assert.deepEqual({ a: 1 }, { a: 2 }));\n',
    "c-skipped.test.mjs": T + 'test("skipped", { skip: "why" }, () => {});\n',
    "d-diagnostic.test.mjs": T + 'test("diagnostic", (t) => t.diagnostic("a note from the test"));\n',
  },
  // More shapes a piped spec report could print differently.
  edge: {
    "a-nested.test.mjs": T + 'describe("outer", () => { describe("inner", () => { it("ok", () => {}); it("ko", () => { throw new Error("deep"); }); }); });\ntest("parent", async (t) => { await t.test("child", () => {}); await t.test("bad child", () => assert.equal(1, 2)); });\n',
    "b-todo.test.mjs": T + 'test("todo passes", { todo: true }, () => {});\ntest("todo fails", { todo: "later" }, () => { throw new Error("not yet"); });\n',
    "c-load.test.mjs": 'throw new Error("this file does not load");\n',
    "d-exit.test.mjs": T + 'test("leaves with a code", () => process.exit(3));\n',
  },
  // One file, so that the order of what it writes does not depend on the machine.
  console: {
    "a-console.test.mjs": T + 'test("writes", () => { console.log("to stdout"); console.error("to stderr"); process.stdout.write("no newline"); });\n',
  },
  // A large report with its final list: nothing may be cut at the end.
  large: Object.fromEntries([1, 2, 3, 4].map((n) => [
    `f${n}.test.mjs`,
    T + `for (let i = 0; i < 1500; i++) test("file ${n} case " + i, () => { if (i % 5 === 0) throw new Error("x".repeat(200)); });\n`,
  ])),
};

const run = (version, cwd, variables) => new Promise((resolve) => {
  const env = { ...process.env, ...variables };
  delete env.NODE_TEST_CONTEXT;
  delete env.NODE_OPTIONS;
  delete env.NODE_NO_WARNINGS;
  const child = spawn(process.execPath, [path.join(runners, version, "scripts", "node-test.mjs"), "unit", "*.test.mjs"], { cwd, env });
  let out = "";
  child.stdout.on("data", (chunk) => { out += chunk; });
  child.stderr.on("data", (chunk) => { out += chunk; });
  child.on("close", (status) => resolve({ status, out }));
});

const warning = /^\(node:\d+\) MaxListenersExceededWarning.*\n\(Use `node --trace-warnings.*\n/mu;
const times = (text) => text
  .replace(/\(\d+(\.\d+)?ms\)/gu, "(Nms)")
  .replace(/duration_ms:? \d+(\.\d+)?/gu, "duration_ms N")
  .replace(/time="\d+(\.\d+)?"/gu, 'time="N"')
  .replace(/timestamp="[^"]+"/gu, 'timestamp="N"')
  .replace(/\(node:\d+\)/gu, "(node:N)");

let different = 0;
for (const [set, files] of Object.entries(sets)) {
  for (const [colour, variables] of [["plain", { FORCE_COLOR: undefined }], ["colour", { FORCE_COLOR: "1" }]]) {
    const cwd = path.join(project, `${set}-${colour}`);
    fs.mkdirSync(path.join(cwd, "scripts"), { recursive: true });
    fs.writeFileSync(path.join(cwd, "scripts", "register-myst-patches.mjs"), "");
    for (const [name, text] of Object.entries(files)) fs.writeFileSync(path.join(cwd, name), text);
    const result = {};
    for (const version of ["before", "after"]) {
      const { status, out } = await run(version, cwd, variables);
      const junit = fs.readFileSync(path.join(cwd, "out", "reports", "unit", "tests-unit.xml"), "utf8");
      fs.writeFileSync(path.join(evidence, `c3-${set}-${colour}-${version}.log`), out);
      if (set !== "large") fs.writeFileSync(path.join(evidence, `c3-${set}-${colour}-${version}.xml`), junit);
      result[version] = { status, out, junit, warned: warning.test(out) };
    }
    const { before, after } = result;
    const sameOut = times(before.out.replace(warning, "")) === times(after.out);
    const sameJunit = times(before.junit) === times(after.junit);
    const sameStatus = before.status === after.status;
    if (!sameOut || !sameJunit || !sameStatus) different += 1;
    console.log(`${set} ${colour}: status ${before.status}/${after.status}; warning ${before.warned}/${after.warned}; ` +
      `output same but warning and times: ${sameOut}; JUnit same but times: ${sameJunit}; ` +
      `lines ${before.out.split("\n").length}/${after.out.split("\n").length}; ` +
      `totals ${after.out.match(/tests \d+/u)?.[0]}, ${after.out.match(/fail \d+/u)?.[0]}; testcases ${after.junit.split("<testcase ").length - 1}`);
  }
}

// The signal line, through the reporter of the head, with a made event (Windows has no signals).
const { default: reporter } = await import(new URL(`file:///${path.resolve(runners, "after", "scripts", "node-test-spec.mjs").replaceAll("\\", "/")}`).href);
async function* events() {
  yield { type: "test:pass", data: { name: "passes", nesting: 0, testNumber: 1, details: { duration_ms: 1 } } };
  yield { type: "test:fail", data: { name: "killed.test.mjs", nesting: 0, testNumber: 2, file: "killed.test.mjs", line: 1, column: 1, details: { duration_ms: 1, error: Object.assign(new Error("test failed"), { signal: "SIGKILL", exitCode: null }) } } };
}
let said = "";
for await (const chunk of reporter(events())) said += chunk;
fs.writeFileSync(path.join(evidence, "c3-signal-event.log"), said);
console.log("made signal event through node-test-spec.mjs:");
console.log(said);
console.log(`sets that differ beyond warning and times: ${different}`);
