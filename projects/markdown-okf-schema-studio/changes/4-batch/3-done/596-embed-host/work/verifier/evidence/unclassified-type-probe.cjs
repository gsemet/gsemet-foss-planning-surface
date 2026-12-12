// Probe: add one page message type that nobody classified to the protocol registry, then run the
// classification assertion of test/session/modeGate.test.ts (first test) against the shipped build.
const assert = require("node:assert/strict");
const root = process.argv[2].replace(/\\/g, "/");
const { PAGE_TO_HOST_VALIDATORS } = require(root + "/out/src/core/protocol/pageToHost.js");
const { PAGE_MESSAGE_MODE_CLASSES } = require(root + "/out/src/session/modeGate.js");
const check = () => {
  const types = Object.keys(PAGE_TO_HOST_VALIDATORS);
  assert.deepEqual(Object.keys(PAGE_MESSAGE_MODE_CLASSES).sort(), [...types].sort(), "one class per validator");
};
check();
console.log("before: every registered type is classified: pass");
PAGE_TO_HOST_VALIDATORS.previewBrandNewThing = () => undefined;
try { check(); console.log("after adding an unclassified type: pass (BAD)"); process.exit(1); }
catch (e) { console.log("after adding an unclassified type: FAIL as intended:", e.message.split("\n")[0]); }
