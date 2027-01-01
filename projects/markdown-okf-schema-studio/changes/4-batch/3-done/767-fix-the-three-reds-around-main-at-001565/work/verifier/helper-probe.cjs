// Runs assertLinearTime of a compiled tree (argument: its root) on a clock this script drives: a core
// shared with two others, for several slice lengths and reading costs. The base helper reads
// process.hrtime.bigint, which is replaced; the head helper takes the clock as its third argument.
const path = require("node:path");

const { assertLinearTime } = require(path.resolve(process.argv[2], "out/test/shared/readingGrowth.js"));

function sharedCore(msPerUnit, SLICE) {
  let clock = 0;
  let used = 0;
  const read = (size) => {
    let left = size * msPerUnit(size);
    while (left > 0) {
      const run = Math.min(left, SLICE - used);
      clock += run;
      used += run;
      left -= run;
      if (used >= SLICE) {
        clock += 2 * SLICE;
        used = 0;
      }
    }
  };
  return { read, now: () => clock };
}

function verdict(msPerUnit, slice) {
  const { read, now } = sharedCore(msPerUnit, slice);
  const real = process.hrtime.bigint;
  process.hrtime.bigint = () => BigInt(Math.round(now() * 1e6));
  try {
    assertLinearTime((size) => size, read, now);
    return "accepted";
  } catch (error) {
    return `refused (${error.message})`;
  } finally {
    process.hrtime.bigint = real;
  }
}

for (const slice of [4, 10, 20, 50]) {
  for (const rate of [0.001, 0.002, 0.003, 0.005]) {
    console.log(`slice ${slice} linear ${rate}: ${verdict(() => rate, slice)}`);
  }
  for (const rate of [5e-8, 2e-7, 1e-6]) {
    console.log(`slice ${slice} quadratic ${rate}: ${verdict((size) => size * rate, slice)}`);
  }
}
