// Debugger probe (CR-732): gives the 20 ms waits of the test's `idle()` the precision they have on
// Linux (Windows timers make them ~31 ms), and logs when each 150 ms comment debounce is set and fires.
"use strict";
const { isMainThread } = require("node:worker_threads");
if (isMainThread) {
  const fs = require("node:fs");
  const { beforeEach } = require("node:test");
  let current = "(before)";
  const real = global.setTimeout;
  // PROBE_CLOSE_BETWEEN_TESTS=1 emulates the proposed fix: no comment debounce outlives its test.
  const pending = new Set();
  beforeEach((t) => {
    current = t.name.slice(0, 60);
    if (process.env.PROBE_CLOSE_BETWEEN_TESTS) pending.forEach(clearTimeout);
    pending.clear();
  });
  let count = 0;
  global.setTimeout = (callback, ms, ...args) => {
    if (ms === 20) {
      const end = performance.now() + 20;
      const poll = () => (performance.now() >= end ? callback(...args) : setImmediate(poll));
      return setImmediate(poll);
    }
    if (ms !== 150) return real(callback, ms, ...args);
    const id = ++count;
    const set = current;
    const timer = real(() => {
      if (current !== set) fs.writeSync(2, `PROBE debounce ${id} set during [${set}] fired during [${current}]\n`);
      callback(...args);
    }, ms);
    pending.add(timer);
    return timer;
  };
}
