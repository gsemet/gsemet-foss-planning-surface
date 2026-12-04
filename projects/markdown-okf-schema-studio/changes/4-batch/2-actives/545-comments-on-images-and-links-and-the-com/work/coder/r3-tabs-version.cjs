// Why a tabbed list-table in a version note offers no Comment button: what its HTML holds.
const path = require("path");
const { previewHtml } = require(path.join(process.cwd(), "out/test/core/mapping/rawCopyFrames.js"));
(async () => {
  for (const name of ["versionadded} 1.0", "versionchanged} 1.0", "deprecated} 1.0"]) {
    const html = await previewHtml(`:::::::{${name}\n:::::{tab-set}\n::::{tab-item} One\n\`\`\`{list-table}\n* - Alpha\n  - Delta words\n\`\`\`\n::::\n:::::\n:::::::\n`);
    console.log(name, html.slice(0, 1500));
  }
})();
