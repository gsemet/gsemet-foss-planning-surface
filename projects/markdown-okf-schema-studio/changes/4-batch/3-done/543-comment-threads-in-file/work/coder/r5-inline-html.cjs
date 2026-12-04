// Round 5: the Studio HTML of inline code, roles and inline math. Usage: node --import <patches> r5-inline-html.cjs <worktree>
"use strict";
const path = require("node:path");
const { renderMyst } = require(path.join(path.resolve(process.argv[2]), "out/src/core/render/mystRenderer.js"));
(async () => {
  for (const s of ["x `foobar` y", "x {sub}`abc` y", "x $a+b$ y", "x {math}`a+b` y", "x {abbr}`HTML (markup)` y", "x {kbd}`Ctrl` y", "x $$a+b$$ y", "x {sup}`2` y", "x {code}`f()` y", "x {term}`Thing` y"]) {
    console.log(JSON.stringify(s), "=>", (await renderMyst(s + "\n")).html.replace(/\sdata-[a-z-]+="[^"]*"/g, "").slice(0, 400));
  }
})();
