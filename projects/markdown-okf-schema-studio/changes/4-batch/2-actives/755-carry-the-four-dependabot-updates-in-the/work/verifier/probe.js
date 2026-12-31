"use strict";
// Each row of the PR body table through the preview's own analysis (analyzeFrontmatter: schema file
// discovery, resolveSchemaRefs, the cached validator), on the base bundle and on the compiled head.
// usage: node probe.js <base-bundle.cjs> <worktree> <schema scratch dir>
const fs = require("node:fs");
const path = require("node:path");

const [baseBundle, worktree, dir] = process.argv.slice(2);
const out = path.join(worktree, "out", "src");
const api = (m) => require(path.join(out, m));
const head = {
  ...api("core/frontmatter/okfFrontmatter"),
  ...api("core/frontmatter/schemaValidator"),
  ...api("node-services/schemaFiles"),
};
const base = require(path.resolve(baseBundle));

// [row, schema YAML (the text of the schema file), frontmatter YAML lines]
const rows = [
  ["1 unevaluatedProperties, undeclared constructor",
    "anyOf: [{properties: {type: {}, a: {}}}]\nunevaluatedProperties: false", "constructor: 1"],
  ["1 control: undeclared field zzz",
    "anyOf: [{properties: {type: {}, a: {}}}]\nunevaluatedProperties: false", "zzz: 1"],
  ["2 const, value with a field toString", "properties: {v: {const: {a: 1}}}", "v: {toString: 1}"],
  ["2 enum, value with a field toString", "properties: {v: {enum: [{a: 1}]}}", "v: {toString: 1}"],
  ["3 uniqueItems, __proto__ twice",
    "properties: {v: {type: array, items: {type: string}, uniqueItems: true}}", "v: [__proto__, __proto__]"],
  ["4 not + $dynamicRef + const, value the const does not name",
    "$id: http://example.test/dyn\nproperties:\n  a: {$dynamicAnchor: node, type: string}\n  b: {not: {$dynamicRef: '#node', const: refused}}",
    "a: x\nb: allowed"],
  ["4 not + $dynamicRef + const, value the const names",
    "$id: http://example.test/dyn\nproperties:\n  a: {$dynamicAnchor: node, type: string}\n  b: {not: {$dynamicRef: '#node', const: refused}}",
    "a: x\nb: refused"],
  ["5 required: [constructor], not written", "required: [constructor]", "a: 1"],
  ["6 properties.constructor {type: string}, not written", "properties: {constructor: {type: string}}", "a: 1"],
  ["7 $ref to a missing definition constructor", "$defs: {}\nproperties: {a: {$ref: '#/$defs/constructor'}}", "a: 1"],
  ["7 control: $ref to a missing definition nothing", "$defs: {}\nproperties: {a: {$ref: '#/$defs/nothing'}}", "a: 1"],
  ["8 written __proto__ named by properties", "properties: {__proto__: {type: string}}", "__proto__: 1"],
  ["8 written __proto__ named by dependentRequired", "dependentRequired: {__proto__: [a]}", "__proto__: 1"],
  ["8 written __proto__ named by dependencies", "dependencies: {__proto__: [a]}", "__proto__: 1"],
  ["9 schema key __proto__ under dependencies", "dependencies: {__proto__: [a]}", "a: 1"],
  ["9 schema key __proto__ holding a schema, under properties",
    "properties: {__proto__: {type: string}}", "a: 1"],
  ["regression: $ref into allOf/0 and a $defs name",
    "$defs: {s: {type: string}}\nallOf: [{properties: {a: {$ref: '#/$defs/s'}}}]\nproperties: {b: {$ref: '#/allOf/0/properties/a'}}",
    "a: 1\nb: 2"],
];

function shown(result) {
  const notes = [];
  for (const f of result.fields) {
    for (const i of f.issues ?? []) notes.push(`${f.name}: ${i.severity ?? ""} ${i.message ?? i.code}`.trim());
  }
  for (const i of result.info ?? []) notes.push(`doc: ${i.severity ?? ""} ${i.message ?? i.code}`.trim());
  if (result.missingRequiredFields?.length) notes.push(`missing: ${result.missingRequiredFields.join(",")}`);
  if (result.error) notes.push(`error: ${result.error.message ?? result.error}`);
  const s = result.summary;
  return `schema=${result.schemaFound} errors=${s?.errors} warnings=${s?.warnings} ${JSON.stringify(notes)}`;
}

function analyze(api, file, source) {
  try {
    return shown(api.analyzeFrontmatter({
      schemaFiles: api.nodeSchemaFiles, filePath: file, sourceText: source,
      strictAdditionalProperties: false, schemaDirOverride: path.join(path.dirname(file), "_schema"),
      stopDir: dir,
    }));
  } catch (e) {
    return `THROWS ${e.message}`;
  }
}

/** The bare flow: parse the schema file text, resolveSchemaRefs, the cached validator. */
function validate(api, schemaText, doc) {
  try {
    const schema = api.resolveSchemaRefs(api.nodeSchemaFiles, api.parseSchemaText(schemaText, ".yaml"), dir);
    const value = api.extractFrontmatter(`---\n${doc}\n---\n`).frontmatter;
    return `valid=${api.validateWithCachedValidator(schema, value)}`;
  } catch (e) {
    return `THROWS ${e.message}`;
  }
}

rows.forEach(([name, schema, doc], index) => {
  const root = path.join(dir, `row${index}`);
  fs.mkdirSync(path.join(root, "_schema"), { recursive: true });
  fs.writeFileSync(path.join(root, "_schema", `row${index}.schema.yaml`), `${schema}\n`);
  const source = `---\ntype: row${index}\n${doc}\n---\nbody\n`;
  const file = path.join(root, "doc.md");
  console.log(`\n## ${name}\n  schema: ${JSON.stringify(schema)}  frontmatter: ${JSON.stringify(doc)}`);
  for (const [label, impl] of [["base", base], ["head", head]]) {
    console.log(`  ${label} validator: ${validate(impl, schema, doc)}`);
    console.log(`  ${label} preview  : ${analyze(impl, file, source)}`);
  }
});
