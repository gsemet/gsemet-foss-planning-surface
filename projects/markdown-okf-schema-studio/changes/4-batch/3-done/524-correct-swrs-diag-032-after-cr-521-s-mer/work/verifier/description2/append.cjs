// Appends section.md to ../../verify.md and labels the second pass's closing verdict as replaced.
const fs = require("node:fs");
const target = __dirname + "/../../verify.md";
const old = fs.readFileSync(target, "utf8").replace(/\s+$/, "");
if (old.includes("## Third pass")) throw new Error("third pass already appended");
if (!old.endsWith("\n\nNOT VERIFIED")) throw new Error("unexpected end of verify.md");
const labelled = old.replace(/\n\nNOT VERIFIED$/, "\n\nVerdict of the second pass: NOT VERIFIED (replaced by the third pass below).");
fs.writeFileSync(target, labelled + "\n\n" + fs.readFileSync(__dirname + "/section.md", "utf8"), "utf8");
