// Replaces the home folder by <home> in every text file under the Verifier's notes (argv[2]), so that no
// account name stays in the CR folder. A script rerun later needs <home> filled in again.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const root = path.resolve(process.argv[2]);
const user = path.basename(os.homedir()).replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const home = new RegExp(`(?:[A-Za-z]:|/[a-z])(?:\\\\\\\\|\\\\|/)Users(?:\\\\\\\\|\\\\|/)${user}`, "gi");
let files = 0;
const left = [];
const walk = (dir) => {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, e.name);
    if (e.isDirectory()) { walk(p); continue; }
    if (/\.(png|jpg|gif|webm|mp4)$/i.test(e.name)) continue;
    const text = fs.readFileSync(p, "utf8");
    const next = text.replace(home, "<home>");
    if (next !== text) { fs.writeFileSync(p, next); files += 1; }
    if (new RegExp(user, "i").test(next)) left.push(path.relative(root, p));
  }
};
walk(root);
console.log(`rewrote ${files} files; the account name is still in: ${left.join(", ") || "none"}`);
