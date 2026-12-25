// Preload: reports how many `end` listeners the runner's TestsStream ends with.
import { EventEmitter } from "node:events";
let stream;
for (const name of ["on", "addListener", "once", "prependListener", "prependOnceListener"]) {
  const original = EventEmitter.prototype[name];
  EventEmitter.prototype[name] = function (event, listener) {
    if (event === "end" && this.constructor?.name === "TestsStream") stream = this;
    return original.call(this, event, listener);
  };
}
let most = 0;
const sample = setInterval(() => { if (stream) most = Math.max(most, stream.listenerCount("end")); }, 1);
sample.unref();
process.on("exit", () => { if (stream) process.stderr.write(`end listeners on TestsStream: ${Math.max(most, stream.listenerCount("end"))}\n`); });
