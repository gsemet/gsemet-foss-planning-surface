// Prints Studio's rendered HTML of a source (argv[3], JSON string). Reads only.
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const { renderMyst } = require(path.join(WT, "out/src/core/render/mystRenderer.js"));
renderMyst(JSON.parse(process.argv[3])).then(({ html }) => console.log(html));
