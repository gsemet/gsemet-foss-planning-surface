// Round 8: no account name, home folder or absolute path in the bytes or tags of the clip's files.
// The names looked for come from the machine at run time, so this file holds none of them.
// Usage: node r8-clip-scan.cjs <repository clip folder>
"use strict";
const { spawnSync } = require("node:child_process");
const { readdirSync, readFileSync, statSync } = require("node:fs");
const os = require("node:os");
const { join, relative } = require("node:path");

const root = process.argv[2];
const walk = (dir) => readdirSync(dir).flatMap((n) => (statSync(join(dir, n)).isDirectory() ? walk(join(dir, n)) : [join(dir, n)]));
const user = os.userInfo().username.toLowerCase();
const needles = [user, "\\users\\", "/users/", "appdata", "okfclip", os.hostname().toLowerCase()];
const text = /\.(md|json|mjs)$/u;
let hits = 0;
const files = walk(root);
for (const file of files) {
  const raw = readFileSync(file).toString("latin1").toLowerCase();
  let found = needles.filter((n) => raw.includes(n));
  if (text.test(file) && /\b[a-z]:[\\/]/u.test(raw)) found.push("drive path");
  let tags = "";
  if (/\.(mp4|webm|gif|png)$/u.test(file)) {
    const probe = spawnSync("ffprobe", ["-v", "error", "-show_entries", "format_tags:stream_tags", "-of", "compact", file], { encoding: "utf8" });
    tags = probe.stdout.replaceAll(/\s+/gu, " ").trim();
    found = found.concat(needles.filter((n) => tags.toLowerCase().includes(n)).map((n) => `tag:${n}`));
  }
  if (found.length) hits++;
  const shown = found.map((n) => (n.includes(user) ? "account name" : n));
  console.log(relative(root, file).replaceAll("\\", "/"), found.length ? `HIT ${shown.join(", ")}` : "clean", /\.(mp4|webm|gif)$/u.test(file) ? `| ${tags}` : "");
}
console.log(`${files.length} files, ${hits} with a hit`);
