// Time to list the elements of hostile sources at one size and at four times that size.
// Linear gives a ratio near 4, quadratic near 16. Usage: node cost.js <worktree>
const path = require("path");
const { readDiagram } = require(path.join(process.argv[2], "out/src/core/comments/readDiagram.js"));

const rep = (s, n) => s.repeat(n);
const each = (n, line) => Array.from({ length: n }, (_, i) => line(i)).join("\n");
const SHAPES = {
  // sequence
  "seq percent comments": (n) => `sequenceDiagram\n${rep("%% x\n", n)}`,
  "seq unclosed init directive": (n) => `sequenceDiagram\n${rep("%%{init: ", n)}`,
  "seq unclosed front matter": (n) => `---\n${rep("a: b\n", n)}`,
  "seq semicolons": (n) => `sequenceDiagram\n${rep(";", n * 5)}`,
  "seq hashes": (n) => `sequenceDiagram\n  a->>b: ${rep("#a", n * 2)}`,
  "seq colons in one line": (n) => `sequenceDiagram\n  a->>b${rep(":", n * 5)}`,
  "seq long as": (n) => `sequenceDiagram\n  participant a as ${rep("as ", n * 2)}`,
  "seq spaces": (n) => `sequenceDiagram\n  participant a${rep(" ", n * 5)}x`,
  "seq arrows chain": (n) => `sequenceDiagram\n  a${rep("->>", n * 2)}b: x`,
  "seq @{ unclosed": (n) => `sequenceDiagram\n${rep("participant a@{ ", n)}`,
  // class
  "cls unclosed bracket": (n) => `classDiagram\n${rep("class a[\"", n)}`,
  "cls class list": (n) => `classDiagram\n  cssClass "${rep("a,", n * 2)}" x\n`,
  "cls generics": (n) => `classDiagram\n  class a${rep("~", n * 5)}`,
  "cls backticks": (n) => `classDiagram\n  ${rep("`a` --> `b`\n", n)}`,
  "cls members": (n) => `classDiagram\n${each(n, (i) => `  A : +m${i}()`)}`,
  "cls many ids": (n) => `classDiagram\n${each(n, (i) => `  class C${i}`)}`,
  "cls spaces relation": (n) => `classDiagram\n  a${rep(" ", n * 5)}<|-- b`,
  "cls less-than": (n) => `classDiagram\n  ${rep("<<", n * 3)}`,
  // state
  "sta colons": (n) => `stateDiagram-v2\n  a${rep(":", n * 5)}`,
  "sta class list": (n) => `stateDiagram-v2\n  class ${rep("a,", n * 2)} x`,
  "sta directions": (n) => `stateDiagram-v2\n${rep("direction\n", n)}`,
  "sta blank lines after state": (n) => `stateDiagram-v2\n  a${rep("\n", n * 5)}--> b`,
  "sta unclosed composite": (n) => `stateDiagram-v2\n${each(n, (i) => `state s${i} {`)}`,
  "sta nested composite": (n) => `stateDiagram-v2\n${each(n, (i) => `state s${i} {`)}\n${rep("}\n", n)}`,
  "sta many states": (n) => `stateDiagram-v2\n${each(n, (i) => `  s${i} : d`)}`,
  "sta style": (n) => `stateDiagram-v2\n${rep("style a\n", n)}`,
  // er
  "er unclosed attrs": (n) => `erDiagram\n${rep("a { ", n)}`,
  "er many attributes": (n) => `erDiagram\n  A {\n${rep("  string x PK \"c\"\n", n)}  }`,
  "er nested subgraphs": (n) => `erDiagram\n${each(n, (i) => `subgraph g${i}`)}\n${rep("end\n", n)}`,
  "er words one to": (n) => `erDiagram\n  a ${rep("one ", n * 2)}`,
  "er to to": (n) => `erDiagram\n  a to${rep(" to", n * 2)} b : x`,
  "er u run": (n) => `erDiagram\n  a ${rep("u ", n * 3)}`,
  "er pipes": (n) => `erDiagram\n  a ${rep("|o", n * 3)}`,
  "er class list": (n) => `erDiagram\n  class ${rep("a,", n * 2)} x`,
  "er quoted unclosed": (n) => `erDiagram\n  "${rep("a ", n * 3)}`,
};

const time = (source) => {
  let best = Infinity;
  for (let i = 0; i < 3; i++) {
    const from = process.hrtime.bigint();
    readDiagram(source);
    best = Math.min(best, Number(process.hrtime.bigint() - from) / 1e6);
    if (best > 2000) break;
  }
  return best;
};

let worst = [];
for (const [name, shape] of Object.entries(SHAPES)) {
  const small = shape(2000);
  const large = shape(8000);
  const a = time(small);
  const b = time(large);
  const flag = b > 40 && b / a > 8 ? "  <-- grows faster than the source" : "";
  console.log(`${name}: ${small.length} chars ${a.toFixed(1)} ms; ${large.length} chars ${b.toFixed(1)} ms; listed ${readDiagram(large)?.elements.length ?? "none"}${flag}`);
}
