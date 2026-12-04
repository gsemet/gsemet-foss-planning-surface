// Copy a text file, with `<home>` in place of the home folder in any slash form.
"use strict";
const fs = require("node:fs");
const os = require("node:os");
const [from, to] = process.argv.slice(2);
const escape = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
const parts = os.homedir().split(/[\\/]+/).map(escape);
const home = new RegExp(parts.join("(?:\\\\\\\\|\\\\|/|%5C|%2F)"), "gi");
let text = fs.readFileSync(from, "utf8").replace(home, "<home>");
const user = os.userInfo().username;
text = text.replace(new RegExp("\\b" + escape(user) + "\\b", "gi"), "<user>");
fs.writeFileSync(to, text);
