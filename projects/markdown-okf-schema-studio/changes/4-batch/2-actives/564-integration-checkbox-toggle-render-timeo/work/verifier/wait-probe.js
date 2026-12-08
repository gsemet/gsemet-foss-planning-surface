"use strict";
// Runs the compiled waitForCheckboxRender of the step, with the real harness waitFor and the real
// previewState, against a fake host. Only `vscode` and the extension's test API are stubbed.
// usage: node wait-probe.js <detached worktree, compiled>
const Module = require("node:module");
const fs = require("node:fs");
const path = require("node:path");

const root = path.resolve(process.argv[2]);
const dir = path.join(root, "out", "test", "integration");

let preview;
const anything = new Proxy(function () {}, {
  get: (_t, key) => (key === "then" ? undefined : key === Symbol.toPrimitive ? () => "stub" : anything),
  apply: () => anything,
  construct: () => anything,
});
const load = Module._load;
Module._load = function (request, parent, isMain) {
  if (request === "vscode") return anything;
  if (/(^|\/)extensionApi$/u.test(request)) {
    return { getActivePreviewForTests: () => preview, COMMAND_ID: "stub", disposeActivePreviewForTests() {} };
  }
  return load.call(this, request, parent, isMain);
};

const file = path.join(dir, "checkboxToggle.test.js");
const step = new Module(file, module);
step.filename = file;
step.paths = Module._nodeModulePaths(dir);
step._compile(`${fs.readFileSync(file, "utf8")}\nexports.probe = waitForCheckboxRender;\n`, file);
const wait = step.exports.probe;
const harness = require(path.join(dir, "realInput", "harness.js"));

const document = { uri: { toString: () => "file:///w/tasks.md" }, version: 1 };
const ready = {
  documentUri: "file:///w/tasks.md", phase: "ready", status: "success", documentVersion: 1,
  html: "<input class='myst-checkbox'>", requestId: 2, shownRequestId: 2, webviewReady: true,
  deferredWorkPending: false, htmlAssignments: 4, contentPatches: 0, panelActive: true,
};

async function run(name, state, call) {
  preview = state;
  const start = Date.now();
  try {
    await call();
    console.log(`${name}: RESOLVED after ${Date.now() - start} ms`);
  } catch (error) {
    console.log(`${name}: REJECTED after ${Date.now() - start} ms\n    ${error.message}`);
  }
}

(async () => {
  const loading = { ...ready, webviewReady: false };
  await run("A host-only harness waitForRender (base's wait), page not ready", loading,
    () => harness.waitForRender(document, (html) => html.includes("myst-checkbox")));
  await run("B step wait, page not ready (webviewReady false), 500 ms", loading, () => wait(document, 500));
  await run("C step wait, page told of an older request, 500 ms", { ...ready, shownRequestId: 1 },
    () => wait(document, 500));
  await run("D step wait, no requestId, 500 ms", { ...ready, requestId: undefined, shownRequestId: undefined },
    () => wait(document, 500));
  await run("E step wait, host and page ready", ready, () => wait(document, 500));
  await run("F step wait, no active preview, 500 ms", undefined, () => wait(document, 500));
  await run("G later-call bound (no timeout argument), page never ready", loading, () => wait(document));
  const slow = { ...loading };
  setTimeout(() => { slow.webviewReady = true; }, 12_000);
  await run("H first-call bound (30000), page ready after 12 s", slow, () => wait(document, 30_000));
})();
