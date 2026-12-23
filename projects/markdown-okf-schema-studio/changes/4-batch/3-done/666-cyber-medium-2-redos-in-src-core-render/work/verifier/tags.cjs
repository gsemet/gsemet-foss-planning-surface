// Verifier: seeded documents of opening and closing tag blocks only (nested, crossed, left open),
// whole renderMyst, base build against head build.
//   node --import ./scripts/register-myst-patches.mjs <this file> <base out> <head out>
const path = require("node:path");
const [base, head] = process.argv.slice(2).map((f) => require(path.resolve(f, "src/core/render/mystRenderer")).renderMyst);
let seed = 0x7a65;
const rnd = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 2 ** 32);
const pick = (a) => a[Math.floor(rnd() * a.length)];
const pieces = ["<details>", "<details open>\n<summary>s</summary>", "</details>", "</details>", "<kbd>", "</kbd>", "<span>", '<span style="color:red">', "<span style='background-color:blue'>", '<span class="c">', "</span>", "</span>", "t", "> <details>\n>\n> q\n>\n> </details>", "- <kbd>\n\n  k\n\n  </kbd>"];
(async () => {
  let different = 0;
  const seen = { details: 0, kbd: 0, colour: 0, nested: 0 };
  for (let i = 0; i < 20000; i += 1) {
    const source = `${Array.from({ length: 2 + Math.floor(rnd() * 14) }, () => pick(pieces)).join("\n\n")}\n`;
    const context = { resolveInclude: () => undefined };
    const run = async (render) => { try { const o = await render(source, context); return `${o.html}\u0000${JSON.stringify(o.diagnostics)}`; } catch (error) { return `threw ${error.message}`; } };
    const a = await run(base), b = await run(head);
    if (a !== b) { different += 1; if (different < 4) console.log("DIFF", JSON.stringify(source)); }
    if (/<details[^>]*data-line[\s\S]*<summary/u.test(a)) seen.details += 1;
    if (/<kbd[^>]*>\s*<p/u.test(a)) seen.kbd += 1;
    if (/<span style="(?:background-)?color:[a-z]+">\s*</u.test(a)) seen.colour += 1;
    if (/<details[^>]*>(?:(?!<\/details>)[\s\S])*<details/u.test(a)) seen.nested += 1;
  }
  console.log(`tag documents 20000, different ${different}, in base output: ${JSON.stringify(seen)}`);
})();
