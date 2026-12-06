const root = process.cwd().split(require("path").sep).join("/");
const { loadEngine, MYST_PARSE_OPTIONS } = require(`${root}/out/src/core/render/mystEngine.js`);
const L = (...lines) => lines.join("\n") + "\n";
const slim = (n) => ({ t: n.type, ...(n.value ? { v: n.value } : {}), ...(n.name ? { n: n.name } : {}), ...(n.position ? { l: n.position.start.line } : {}), ...(n.children ? { c: n.children.map(slim) } : {}) });
(async () => {
  const engine = await loadEngine();
  const cases = require(require("path").resolve(process.argv[2]));
  for (const [name, source] of cases) console.log(name, JSON.stringify(slim(engine.mystParse(source, MYST_PARSE_OPTIONS))));
})();
