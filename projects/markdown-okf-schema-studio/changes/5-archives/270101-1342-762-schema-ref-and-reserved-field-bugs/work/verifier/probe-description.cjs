// Facts of the posted body that the full probe did not cover: base beside head.
// node probe-description.cjs <base bundle> <head bundle> <fixtures dir>
const fs = require("node:fs");
const path = require("node:path");
const [baseBundle, headBundle, fxRoot] = process.argv.slice(2);

const ref = (r) => ({ $ref: r });
const yml = (o) => JSON.stringify(o); // JSON is YAML
const main = (properties, more = {}) =>
  yml({ type: "object", properties: { type: { const: "finding" }, ...properties }, ...more });
const self = yml({ $defs: { x: { type: "object", properties: { next: ref("#/$defs/x") } } } });
const anchored = yml({ $defs: { x: { $anchor: "nm", type: "integer" } } });

const cases = {
  // a definition that refers to itself, the main schema holding the same pointer (a string)
  "self-main-has-x": [
    { "finding.schema.yaml": main({ extra: ref("base.yaml#/$defs/x") }, { $defs: { x: { type: "string" } } }), "base.yaml": self },
    "extra:\n  next:\n    next:\n      next: 1\n",
  ],
  // "a form that compiled before": a definition without the slash, then its file used whole
  "anchor-noslash-then-whole": [
    { "finding.schema.yaml": main({ a: ref("base.yaml#$defs/x"), b: ref("base.yaml") }), "base.yaml": anchored },
    "a: s\nb: s\n",
  ],
  // the same sentence: a `#/` reference to it inside a file used whole, the main schema holding the pointer
  "anchor-in-whole-file-main-has-x": [
    { "finding.schema.yaml": main({ a: ref("base.yaml") }, { $defs: { x: { type: "string" } } }),
      "base.yaml": yml({ type: "object", properties: { p: ref("#/$defs/x") }, $defs: { x: { $anchor: "nm", type: "integer" } } }) },
    "a:\n  p: s\n",
  ],
};

(async () => {
  for (const [name, [schemas, fields]] of Object.entries(cases)) {
    console.log("## " + name);
    for (const [label, file] of [["base", baseBundle], ["head", headBundle]]) {
      const core = require(path.resolve(file));
      const bundle = path.join(fxRoot, label, name);
      fs.mkdirSync(path.join(bundle, "_schema"), { recursive: true });
      fs.mkdirSync(path.join(bundle, "findings"), { recursive: true });
      for (const [f, c] of Object.entries(schemas)) fs.writeFileSync(path.join(bundle, "_schema", f), c);
      const filePath = path.join(bundle, "findings", "F-1.md");
      fs.writeFileSync(filePath, `---\ntype: finding\n${fields}---\nBody.\n`);
      const result = await core.analyzeFrontmatterWithLinks({
        schemaFiles: core.nodeSchemaFiles, files: core.createNodeFileSystem(), filePath,
        sourceText: fs.readFileSync(filePath, "utf8"), stopDir: bundle, workspaceRoots: [bundle],
        strictAdditionalProperties: false, inspectLinks: true,
      });
      const red = result.info.filter((i) => i.message.startsWith("Schema validation failed to run: "))
        .map((i) => i.message.replaceAll(bundle, "<bundle>"));
      const issues = result.fields.filter((f) => f.name !== "type")
        .map((f) => `${f.name}[${f.issues.map((i) => i.message).join("; ")}]`);
      console.log(`  ${label}: ${issues.join(" ")} red=${red.length ? red.join(" | ") : "none"}`);
    }
  }
})();
