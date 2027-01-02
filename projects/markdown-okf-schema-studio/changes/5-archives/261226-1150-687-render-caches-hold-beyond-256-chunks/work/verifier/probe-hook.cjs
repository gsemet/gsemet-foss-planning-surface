// Preload of probe.cjs (--require; it also runs in the render worker): counts the computed cache entries.
// An entry is a `{ value, cost }` object stored in a Map (BoundedCache.set). A hit stores the same
// object again; a computed one is a new object.
"use strict";
const fs = require("node:fs");
const { isMainThread, parentPort } = require("node:worker_threads");

const counts = (globalThis.__counts = { chunk: 0, sanitize: 0, highlight: 0 });
{
  const seen = new WeakSet();
  const set = Map.prototype.set;
  Map.prototype.set = function (key, entry) {
    if (entry !== null && typeof entry === "object" && "cost" in entry && "value" in entry && !seen.has(entry)) {
      seen.add(entry);
      const value = entry.value;
      if (Array.isArray(value)) counts.highlight += 1;
      else if (value && typeof value === "object" && "sanitizedHtml" in value) counts.sanitize += 1;
      else if (value && typeof value === "object" && "targetCounts" in value) counts.chunk += 1;
    }
    return set.call(this, key, entry);
  };
  if (!isMainThread && parentPort && process.env.PROBE_LOG) {
    const post = parentPort.postMessage.bind(parentPort);
    parentPort.postMessage = (message, ...rest) => {
      if (message?.type === "done") {
        fs.appendFileSync(process.env.PROBE_LOG, `${JSON.stringify({ chunk: counts.chunk, highlight: counts.highlight })}\n`);
        counts.chunk = 0;
        counts.highlight = 0;
      }
      return post(message, ...rest);
    };
  }
}

