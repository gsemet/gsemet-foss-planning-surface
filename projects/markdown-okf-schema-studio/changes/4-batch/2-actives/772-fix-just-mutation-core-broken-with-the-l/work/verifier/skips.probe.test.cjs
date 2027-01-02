// Verifier probe (CR-772): where the todo skip and the processor-time skip apply.
// PROBE_WORKTREE = the CR worktree, compiled (out/test/shared/hostileInputs.js).
const path = require("node:path");
const test = require("node:test");
const { within } = require(path.join(process.env.PROBE_WORKTREE, "out/test/shared/hostileInputs.js"));

const burn = (ms) => () => {
  const start = process.threadCpuUsage();
  let used = 0;
  while (used < ms * 1000) {
    const { user, system } = process.threadCpuUsage(start);
    used = user + system;
  }
};

test("60 ms of processor time under a 5 ms limit", () => within(5, burn(60), "probe"));

test("a todo test that fails", { todo: "probe" }, () => {
  process.stderr.write("PROBE: the todo body ran\n");
  throw new Error("todo failure");
});
