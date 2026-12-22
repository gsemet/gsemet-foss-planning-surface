import { pathToFileURL } from "node:url";
import path from "node:path";
const root = process.argv[2];
const imp = (p) => import(pathToFileURL(path.join(root, p)).href);
const { renderMyst } = await imp("out/src/core/render/mystRenderer.js");
const { sanitizeBothWays } = await imp("out/test/core/security/incrementalSanitizeSupport.js");
const { parse } = await import(pathToFileURL(path.join(root, "node_modules/parse5/dist/index.js")).href);
const lines = [
 "x --><script>alert(1)</script>", 'x --><img src="pic.png" onerror="alert(1)" alt="a">',
 'x --><iframe src="https://evil.example"></iframe>', 'x --><a href="javascript:alert(1)">y</a>',
 'x --><span hidden data-okf-comment-end="t1"></span>', "x --><textarea>", "x --><plaintext>",
 "x --!><b>y</b>", "->", ">", "x <!-", "a <!-- b", "okf-end-of-chunk", "okf-end-of-chunk--><div>"];
function walk(n, out) { if (n.tagName) out.push(n.tagName + (n.attrs||[]).map(a=>" "+a.name).join("")); if (n.nodeName==="#text"&&n.value.trim()) out.push("T:"+n.value.trim()); for (const c of n.childNodes||[]) walk(c,out); if(n.content) walk(n.content,out); return out; }
let bad = 0;
for (const l of lines) {
  const doc = `Before.\n\n% ${l}\n\nAfter.\n`;
  const r = await renderMyst(doc);
  const page = sanitizeBothWays([{ key: "k", html: r.html, startLine: 1 }], "").full.html;
  const sig = walk(parse(page), []);
  const hasP = sig.some((e,i)=>e==="T:After."&&sig[i-1]?.startsWith("p"));
  const leak = sig.filter(e=>/^(textarea|plaintext|iframe|script|img|a |a$|b$|i$|div|span)/.test(e)||/\bon\w+|data-okf-comment-end/.test(e)||e.includes("alert")||e.includes("evil"));
  const ok = hasP && leak.length===0; if(!ok) bad++;
  console.log((ok?"OK  ":"FAIL"), JSON.stringify(l), "| after-paragraph:", hasP, "| leaks:", JSON.stringify(leak));
}
console.log("cases", lines.length, "bad", bad);
