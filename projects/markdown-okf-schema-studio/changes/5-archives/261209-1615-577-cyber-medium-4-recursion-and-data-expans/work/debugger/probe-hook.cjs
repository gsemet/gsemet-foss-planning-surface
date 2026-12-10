// Preload: prints the real stack of the first RangeError that the pipeline tests with `instanceof Error`.
Error.stackTraceLimit = 40;
const orig = Function.prototype[Symbol.hasInstance]; let done = false;
Object.defineProperty(Error, Symbol.hasInstance, { value(x) {
  if (!done && x && Object.prototype.toString.call(x) === "[object Error]" && x.name === "RangeError") {
    done = true; const lines = String(x.stack).split("\n"); const counts = {};
    for (const l of lines.slice(1)) counts[l.trim().replace(/:\d+\)$/, ")")] = (counts[l.trim().replace(/:\d+\)$/, ")")] || 0) + 1;
    process.stderr.write("RangeError top frames:\n" + lines.slice(0, 40).join("\n") + "\n");
  }
  return orig.call(this, x);
} });
