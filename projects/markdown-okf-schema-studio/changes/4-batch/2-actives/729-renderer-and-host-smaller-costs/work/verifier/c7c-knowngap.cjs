// usage: node --import <root>/scripts/register-myst-patches.mjs c7c-knowngap.cjs <root>
// The known gap "a heading after unclosed :::{note} lines": is it slow at the base too?
const root = process.argv[2];
const { render } = require("./render.cjs")(root);
(async () => {
  for (const n of [100, 200, 400]) {
    const text = `${Array.from({ length: n }, () => ":::{note}").join("\n")}\n\n# Heading\n\nafter\n`;
    const start = performance.now();
    let result = "rendered";
    try { await render(text); } catch (error) { result = `ERROR ${String(error.message).slice(0, 50)}`; }
    console.log(root, "notes", n, "then a heading:", Math.round(performance.now() - start), "ms", result);
  }
  process.exit(0);
})();
