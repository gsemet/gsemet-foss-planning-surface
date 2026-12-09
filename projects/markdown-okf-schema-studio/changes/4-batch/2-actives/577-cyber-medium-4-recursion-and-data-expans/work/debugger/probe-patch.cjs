// Preload: replaces containsRawTable by an iterative copy (probe only) to expose the next recursion.
const path = require("node:path");
const m = require(path.join(process.cwd(), "out/src/core/render/mystNode"));
m.containsRawTable = (root) => { const s = [root]; while (s.length) { const n = s.pop(); if (n.tagName?.toLowerCase() === "table") return true; for (const c of n.childNodes ?? []) s.push(c); } return false; };
