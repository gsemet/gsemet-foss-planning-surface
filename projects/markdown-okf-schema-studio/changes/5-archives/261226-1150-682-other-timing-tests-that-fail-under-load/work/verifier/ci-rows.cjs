// States, in the CI JUnit reports of one head, of the tests named in the C9 table of verify.md.
// Usage: node ci-rows.cjs <ci reports dir>
const fs = require("node:fs");
const path = require("node:path");

const names = [
  "100 000 characters of unclosed tags", "240,000 tag starts", "a comment thread beside 25,000", "a long hostile line",
  "tens of thousands of siblings", "at most 2 at once", "renders wait while the page has an inline editor",
  "displayed in the Cream theme", "body source lines stay absolute", "the leading word of the fence label",
  "a final save with a real change in a CR LF file", "Auto measures a table again", "CR-632:",
  "inside an autolink or a bare URL",
];

function xmls(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((entry) => {
    const full = path.join(dir, entry.name);
    return entry.isDirectory() ? xmls(full) : entry.name.endsWith(".xml") ? [full] : [];
  });
}

const unescape = (text) => text.replace(/&lt;/gu, "<").replace(/&gt;/gu, ">").replace(/&quot;/gu, "\"").replace(/&apos;/gu, "'").replace(/&amp;/gu, "&");
const root = process.argv[2];
for (const name of names) {
  const tallies = new Map();
  for (const file of xmls(root)) {
    const report = path.relative(root, file).split(path.sep)[0].replace(/-attempt-\d+$/u, "");
    const text = fs.readFileSync(file, "utf8");
    for (const match of text.matchAll(/<testcase name="([^"]*)"[^>]*?(\/>|>[\s\S]*?<\/testcase>)/gu)) {
      if (!unescape(match[1]).includes(name)) continue;
      const body = match[2];
      const state = body.includes("<skipped") ? "skip" : body.includes("<failure") ? "fail" : "pass";
      const key = `${report} ${state}`;
      tallies.set(key, (tallies.get(key) ?? 0) + 1);
    }
  }
  console.log(`${name}: ${[...tallies].map(([key, n]) => `${key} ${n}`).join(", ") || "not in these reports"}`);
}
