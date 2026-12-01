// Prints the named sections of the posted body, line endings normalised.
const fs = require("fs");
const lines = fs.readFileSync(__dirname + "/posted-body.md", "utf8").split(/\r*\n/);
const sections = {};
let name = null;
for (const line of lines) {
  const head = line.match(/^## (.+?)\s*$/);
  if (head) { name = head[1]; sections[name] = []; continue; }
  if (name && !line.startsWith("\u{1F916}")) sections[name].push(line);
}
console.log("sections:", Object.keys(sections).join(" / "));
for (const n of ["Autonomous decisions", "Known gaps", "Impacts"]) console.log(n + ":", JSON.stringify(sections[n]?.join("\n").trim() ?? "(absent)"));
console.log("last non-empty line starts with the generator mark:", lines.filter((l) => l.trim()).at(-1).startsWith("\u{1F916}"));
