// usage: node roundtrip-probe.cjs <worktree> : the message the text box posts (no fieldValueFormat)
// planned with the compiled core of <worktree>, on a document without a schema, then read back.
const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const w = process.argv[2];
const { planFrontmatterSave } = require(`${w}/out/src/core/edits/frontmatterEdit.js`);
const { analyzeFrontmatter } = require(`${w}/out/src/core/frontmatter/okfFrontmatter.js`);
const { nodeSchemaFiles } = require(`${w}/out/src/node-services/schemaFiles.js`);

const typed = ["Fix for bug #12", "Step 1: install", "[draft] Ann", "2.0", "{a: 1}", "- item", "true", "null", "~",
  "123", "0x1F", "2027-01-02", "*alias", "&anchor x", "!tag x", "%dir", "@x", "`x", "| pipe", "> fold", "\"quoted\"",
  "'single'", "ends with:", "#hash first", "  padded  ", "yes", ".inf", "two\nlines", "---"];
const root = fs.mkdtempSync(path.join(process.argv[3], "rt-"));
const file = path.join(root, "doc.md");
const source = "---\ntitle: Release notes # kept?\nother: 1\n---\nBody\n";
fs.writeFileSync(file, source);
const options = { schemaFiles: nodeSchemaFiles, filePath: file, stopDir: root, strictAdditionalProperties: false };
const before = analyzeFrontmatter({ ...options, sourceText: source });
let bad = 0;
for (const value of typed) {
  const plan = planFrontmatterSave(source, before,
    { type: "previewFrontmatterSave", fieldName: "title", fieldValue: value, requestId: "1" });
  if ("error" in plan) { bad++; console.log("REFUSED", JSON.stringify(value), plan.error.split("\n")[0]); continue; }
  const after = analyzeFrontmatter({ ...options, sourceText: plan.candidateSource });
  const read = after.fields.find((f) => f.name === "title")?.value;
  const same = read === value && after.fields.find((f) => f.name === "other")?.value === 1;
  if (!same) bad++;
  console.log(same ? "same   " : "DIFFERS", JSON.stringify(value), "->",
    JSON.stringify(plan.candidateSource.slice(4, plan.candidateSource.indexOf("other:"))));
}
console.log("cases", typed.length, "not kept", bad);
fs.rmSync(root, { recursive: true, force: true });
