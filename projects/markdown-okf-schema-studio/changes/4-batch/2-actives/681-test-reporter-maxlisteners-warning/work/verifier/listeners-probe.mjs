// A test reporter (so that the runner process loads it before it connects the reporters): prints the `end` listeners of TestsStream.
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
export default async function* probe(events) { for await (const e of events) void e; }
