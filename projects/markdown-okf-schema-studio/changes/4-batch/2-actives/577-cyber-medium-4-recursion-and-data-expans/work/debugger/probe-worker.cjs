// Worker: connects to the main thread's inspector, pauses on the first RangeError, prints the stack.
const inspector = require("node:inspector"); const path = require("node:path");
const session = new inspector.Session(); session.connectToMainThread();
let done = false;
let n=0;
session.on("Debugger.paused", (m) => {
  n++; if(n<4) console.log("paused",m.params.reason,(m.params.data&&m.params.data.description||"").slice(0,60));
  const ex = m.params.data;
  if (!done && ex && /RangeError/.test(ex.description ?? ex.className ?? "")) {
    done = true;
    const f = m.params.callFrames; const counts = {};
    for (const x of f) { const k = `${x.functionName||"<anon>"} ${path.basename(x.url)}:${x.location.lineNumber+1}`; counts[k]=(counts[k]||0)+1; }
    console.log("RangeError paused; frames:", f.length);
    console.log("top 15:"); f.slice(0,15).forEach(x=>console.log("  ",x.functionName||"<anon>",path.basename(x.url)+":"+(x.location.lineNumber+1)));
    console.log("most frequent:"); Object.entries(counts).sort((a,b)=>b[1]-a[1]).slice(0,10).forEach(([k,v])=>console.log("  ",v,k));
    console.log("bottom 8:"); f.slice(-8).forEach(x=>console.log("  ",x.functionName||"<anon>",path.basename(x.url)+":"+(x.location.lineNumber+1)));
  }
  session.post("Debugger.resume");
});
session.post("Debugger.enable", () => session.post("Debugger.setPauseOnExceptions", { state: "all" }));
