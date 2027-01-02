// usage: node desc-probe.cjs <worktree> <scratch dir> : the types the table gets, and what a typed
// mapping over a string in a `type: object` field is answered, with the compiled core of <worktree>.
const fs = require("node:fs");
const path = require("node:path");
const w = process.argv[2];
const { planFrontmatterSave, checkFrontmatterCandidate } = require(`${w}/out/src/core/edits/frontmatterEdit.js`);
const { analyzeFrontmatter } = require(`${w}/out/src/core/frontmatter/okfFrontmatter.js`);
const { nodeSchemaFiles } = require(`${w}/out/src/node-services/schemaFiles.js`);

const root = fs.mkdtempSync(path.join(process.argv[3], "desc-"));
fs.mkdirSync(path.join(root, "_schema"));
fs.writeFileSync(path.join(root, "_schema", "note.schema.yaml"), [
  "type: object", "properties:", "  type: { const: note }", "  meta: { type: object }",
  "  mix: { oneOf: [ { type: string }, { type: number } ] }", "  pair: { type: [string, number] }", ""].join("\n"));
const file = path.join(root, "doc.md");
const options = { schemaFiles: nodeSchemaFiles, filePath: file, stopDir: root, strictAdditionalProperties: false };
const read = (source) => { fs.writeFileSync(file, source); return analyzeFrontmatter({ ...options, sourceText: source }); };
const show = (label, result) => console.log(label, "schemaFound", result.schemaFound,
  result.fields.map((f) => `${f.name}=${f.fieldType ?? "unknown"}/${typeof f.value}`).join(" "));

const typedSource = "---\ntype: note\nmeta: hello\nmix: x\npair: y\nother: z\n---\nBody\n";
const typed = read(typedSource);
show("schema   ", typed);
const plan = planFrontmatterSave(typedSource, typed,
  { type: "previewFrontmatterSave", fieldName: "meta", fieldValue: "a: 1", requestId: "1" });
console.log("meta 'a: 1' ->", "error" in plan ? `refused: ${plan.error}` : JSON.stringify(plan.candidateSource));
if (!("error" in plan)) console.log("needsSchemaCheck", plan.needsSchemaCheck, "check:", JSON.stringify(checkFrontmatterCandidate(plan, read(plan.candidateSource), typed) ?? null));
show("no schema", read("---\ntitle: t\nflag: true\ncount: 3\nday: 2027-01-02\n---\nBody\n"));
fs.rmSync(root, { recursive: true, force: true });
