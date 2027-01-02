const [root, label] = process.argv.slice(2);
const { render } = require("./render.cjs")(root);
const notes = (n) => Array.from({ length: n }, (_, i) => `Text ${i}[^n${i}].\n\n[^n${i}]: Note ${i}.\n`).join("\n");
(async () => {
  for (let i = 0; i < 5; i += 1) await render(notes(500));
  const out = {};
  for (const n of [500, 2000]) {
    const runs = [];
    for (let r = 0; r < 11; r += 1) { const a = performance.now(); await render(notes(n)); runs.push(Math.round(performance.now() - a)); }
    out[n] = { median: [...runs].sort((a, b) => a - b)[5], min: Math.min(...runs) };
  }
  console.log(label, JSON.stringify(out));
})();
