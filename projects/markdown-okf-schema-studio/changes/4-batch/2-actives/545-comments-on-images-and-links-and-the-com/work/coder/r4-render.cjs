// The page HTML of the named cases of a cases file. Run from the worktree root:
// node --import ./scripts/register-myst-patches.mjs <this> <cases.cjs> <name filter>
const path = require("path");
const { renderMyst } = require(path.join(process.cwd(), "out", "src/core/render/mystRenderer.js"));
(async () => {
  const filter = new RegExp(process.argv[3]);
  for (const [name, source] of require(path.resolve(process.argv[2]))) {
    if (filter.test(name)) console.log(`## ${name}\n${(await renderMyst(source)).html}`);
  }
})().catch((error) => { console.error(error); process.exit(1); });
