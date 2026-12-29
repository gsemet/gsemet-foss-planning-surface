// usage: node --import <root>/scripts/register-myst-patches.mjs desc-gaps.cjs <root>
// The two figures of the PR body's "Known gaps": emphasis nested on one line, and a heading after unclosed notes.
const root = process.argv[2];
const { render } = require("./render.cjs")(root);
const notes = (n) => `${Array.from({ length: n }, () => ":::{note}").join("\n")}\n\n# Heading\n\nafter\n`;
const cases = [
  ["emphasis 16000 openers and closers, one line", `${"*a ".repeat(16000)}b${" a*".repeat(16000)}\n`],
  ["notes 800 then a heading", notes(800)],
  ["notes 2000 then a heading", notes(2000)],
];
(async () => {
  for (const [name, text] of cases) {
    const start = performance.now();
    let result = "rendered";
    try { await render(text); } catch (error) {
      const at = String(error.stack).split("\n").find((line) => line.trim().startsWith("at ")) ?? "";
      result = `ERROR ${String(error.message).slice(0, 60)} | ${at.trim().replace(/\(.*node_modules/, "(node_modules")}`;
    }
    console.log(`${name}: ${Math.round(performance.now() - start)} ms ${result}`);
  }
  process.exit(0);
})();
