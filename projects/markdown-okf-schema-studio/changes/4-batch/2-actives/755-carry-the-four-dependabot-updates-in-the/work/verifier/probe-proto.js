"use strict";
// Row 8 of the PR body table, "ignored" before: where the base answers that, and where it did not.
// usage: node probe-proto.js <base-bundle.cjs> <worktree> <schema scratch dir>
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
const value = JSON.parse('{"__proto__":1}');
const answer = (f) => {
  try {
    return `valid=${f()}`;
  } catch (e) {
    return `THROWS ${e.message.slice(0, 90)}`;
  }
};
for (const [label, impl] of [["base", base], ["head", head]]) {
  console.log(`${label} schema object handed to the validator, properties.__proto__ {type: string}: ${answer(() =>
    impl.validateWithCachedValidator(JSON.parse('{"properties":{"__proto__":{"type":"string"}}}'), value))}`);
  for (const rule of ['{"properties":{"__proto__":false}}', '{"properties":{"__proto__":{"type":"string"}}}']) {
    console.log(`${label} schema file text through resolveSchemaRefs, ${rule}: ${answer(() =>
      impl.validateWithCachedValidator(impl.resolveSchemaRefs(impl.nodeSchemaFiles, impl.parseSchemaText(rule, ".json"), dir), value))}`);
  }
}
