// Probe: wraps parse5's parse and the fragment parser in a scratch copy of the bundle to log each call.
const fs = require("fs");
const file = process.argv[2];
let s = fs.readFileSync(file, "utf8");
const log = `globalThis.__P5LOG=globalThis.__P5LOG||function(kind,e,t){try{if(typeof e!=="string"||e.length<20000)return;require("fs").appendFileSync(process.env.P5LOG_FILE||"p5log.txt",JSON.stringify({t:Date.now(),kind,len:e.length,loc:!!(t&&t.sourceCodeLocationInfo),stack:new Error().stack.split("\\n").slice(2,9).map(x=>x.trim().replace(/\\(.*[\\\\\\/]/,"(").slice(0,110))})+"\\n")}catch(x){}};`;
const a = "function yr(e,t){return ec.parse(e,t)}";
if (!s.includes(a)) throw new Error("yr not found");
s = s.replace(a, log + "function yr(e,t){__P5LOG('parse',e,t);return ec.parse(e,t)}");
const b = "function Ze(e,t,n){typeof e==\"string\"&&(n=t,t=e,e=null);";
if (!s.includes(b)) throw new Error("Ze not found");
s = s.replace(b, "function Ze(e,t,n){__P5LOG('fragment',typeof e==\"string\"?e:t,typeof e==\"string\"?t:n);typeof e==\"string\"&&(n=t,t=e,e=null);");
fs.writeFileSync(file, s);
console.log("patched");
