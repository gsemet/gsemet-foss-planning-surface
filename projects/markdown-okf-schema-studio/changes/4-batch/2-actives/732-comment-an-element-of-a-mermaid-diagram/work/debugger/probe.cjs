// Debugger probe (CR-732): logs each parse or MyST render made on the main thread, with the test
// running then and the test that started the async chain the call belongs to.
// Run from the worktree root:
//   node --import ./scripts/register-myst-patches.mjs --import file:///<this file> --test-reporter=spec \
//     out/test/session/commentWorkerHosts.test.js
// PROBE_DELAY_MS=<n>: holds the thread for n ms when the counting test starts, as a loaded runner does.
"use strict";
const { isMainThread } = require("node:worker_threads");
if (isMainThread) {
  const path = require("node:path");
  const fs = require("node:fs");
  const asyncHooks = require("node:async_hooks");
  const out = (file) => require(path.join(process.cwd(), "out", "src", file));
  const { beforeEach, before } = require("node:test");

  let current = "(before the tests)";
  const origin = new Map();
  asyncHooks.createHook({
    init(id) {
      origin.set(id, origin.get(asyncHooks.executionAsyncId()) ?? current);
    },
  }).enable();

  const log = (what) => {
    const from = origin.get(asyncHooks.executionAsyncId()) ?? current;
    const stack = new Error().stack.split("\n").slice(3, 14)
      .map((line) => line.trim().replace(/\(.*[\\/]out[\\/]/u, "(").replace(/\(.*node_modules[\\/]/u, "(nm/"));
    fs.writeSync(2, `PROBE ${what} during=[${current}] startedBy=[${from}]\n${stack.map((s) => `PROBE     ${s}`).join("\n")}\n`);
  };

  const renderer = out("core/render/mystRenderer");
  const render = renderer.renderMyst;
  renderer.renderMyst = (...args) => { log("renderMyst"); return render(...args); };

  before(async () => {
    const engine = await out("core/render/mystEngine").loadEngine();
    const parse = engine.mystParse;
    engine.mystParse = (...args) => { log("mystParse"); return parse(...args); };
  });
  beforeEach((t) => {
    current = t.name.slice(0, 70);
    const delay = Number(process.env.PROBE_DELAY_MS ?? 0);
    // The counting test has loaded the engine and mocked nothing yet: the hold lets a pending timer come due.
    if (delay && /with the worker no comment action/u.test(t.name)) {
      const end = Date.now() + delay;
      while (Date.now() < end);
    }
  });
}
