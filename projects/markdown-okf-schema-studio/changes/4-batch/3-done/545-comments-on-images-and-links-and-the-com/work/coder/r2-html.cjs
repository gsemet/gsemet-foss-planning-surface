const root = process.cwd().split(require("path").sep).join("/");
const { renderMyst } = require(`${root}/out/src/core/render/mystRenderer.js`);
const L = (...lines) => lines.join("\n") + "\n";
(async () => {
  const cases = process.argv[2] ? require(require("path").resolve(process.argv[2])) : [];
  for (const [name, source] of cases) console.log("==", name, (await renderMyst(source)).html);
})();
