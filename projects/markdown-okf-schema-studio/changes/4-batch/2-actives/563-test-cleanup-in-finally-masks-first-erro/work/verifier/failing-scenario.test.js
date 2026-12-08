// Verifier probe: scenarios that fail on purpose, driving the shipped helper (compiled out/ of the
// head under test). STUDIO_ROOT is the worktree. The first two tests are meant to fail: what the
// report names as the failure is the point.
const assert = require("node:assert/strict");
const path = require("node:path");
const { test } = require("node:test");

const { withCleanup } = require(path.join(process.env.STUDIO_ROOT, "out/test/shared/finallyCleanup.js"));

const body = async () => {
  assert.equal("old text", "typed text", "VERIFIER: the scenario's own assertion");
};
const cleanup = () => new Promise((_, reject) =>
  setTimeout(() => reject(new Error("VERIFIER: timed out waiting for edit mode off\nCall log:\n  - waiting")), 50));

test("with withCleanup (expected to fail with the body's assertion)", async () => {
  await withCleanup(body, cleanup, "leave edit mode");
});

test("with a plain try/finally (expected to fail with the cleanup's timeout)", async () => {
  try {
    await body();
  } finally {
    await cleanup();
  }
});

test("the thrown object is the body's own, the cleanup ran once", async () => {
  const first = new Error("first");
  let runs = 0;
  let seen;
  try {
    await withCleanup(async () => { throw first; }, async () => { runs += 1; throw new Error("second"); }, "x");
  } catch (error) {
    seen = error;
  }
  assert.equal(seen, first);
  assert.equal(runs, 1);
});

// The shape of the performance probe's nested cleanup: three steps, the first two failing.
test("nested cleanup: every step runs, the first failing step's error is thrown after a passing body", async () => {
  const ran = [];
  const first = new Error("setEditMode failed");
  const step = (name, error) => async () => { ran.push(name); if (error) throw error; };
  let seen;
  try {
    await withCleanup(step("body"), () => withCleanup(
      step("edit mode", first),
      () => withCleanup(step("theme", new Error("theme failed")), step("close"), "close"),
      "theme and close",
    ), "all");
  } catch (error) {
    seen = error;
  }
  assert.deepEqual(ran, ["body", "edit mode", "theme", "close"]);
  assert.equal(seen, first);
});
