// Round 8: SSIM of each picture of the real take against the same picture of the approved trial.
// Usage: node r8-clip-ssim.cjs <trial clip folder> <repository clip folder>
"use strict";
const { spawnSync } = require("node:child_process");
const { readdirSync } = require("node:fs");
const { join } = require("node:path");

const [trial, real] = process.argv.slice(2);
const names = ["poster.png", "contact-sheet.png", "first-last.png", ...readdirSync(join(real, "frames")).map((n) => `frames/${n}`)];
for (const name of names) {
  const run = spawnSync("ffmpeg", ["-v", "info", "-i", join(trial, name), "-i", join(real, name), "-lavfi", "ssim", "-f", "null", "-"], { encoding: "utf8" });
  const match = /All:([\d.]+)/u.exec(run.stderr);
  console.log(name, match ? match[1] : "no value (size differs?)");
}
console.log("trial frames:", readdirSync(join(trial, "frames")).join(" "));
console.log("real frames: ", readdirSync(join(real, "frames")).join(" "));
