// Prints the MyST tree the renderer's parser makes of a source (argv[3], JSON string). Reads only.
"use strict";
const path = require("node:path");
const WT = path.resolve(process.argv[2]);
const { loadEngine, MYST_PARSE_OPTIONS } = require(path.join(WT, "out/src/core/render/mystEngine.js"));
const strip = (n) => ({ type: n.type, ...(n.value !== undefined ? { value: n.value } : {}), ...(n.spread !== undefined ? { spread: n.spread } : {}), ...(n.children ? { children: n.children.map(strip) } : {}) });
loadEngine().then(({ mystParse }) => console.log(JSON.stringify(strip(mystParse(JSON.parse(process.argv[3]), MYST_PARSE_OPTIONS)), null, 1)));
