const path = require("path");
const { previewHtml } = require(path.join(process.cwd(), "out/test/core/mapping/rawCopyFrames.js"));
const LT = ":::{list-table}\n* - Alpha\n  - words\n:::";
(async () => {
  for (const open of ["::::{note}", "::::{topic} T"]) console.log((await previewHtml(`${open}\n${LT}\n::::\n`)).match(/<body[\s\S]*<\/body>/)?.[0].slice(0, 900));
})();
