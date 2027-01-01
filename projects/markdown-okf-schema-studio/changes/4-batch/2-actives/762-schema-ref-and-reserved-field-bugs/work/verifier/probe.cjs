// Real flow on the built core: schema bundle and document on disk, analysis, rendered properties table.
// node probe.cjs <bundle.cjs> <fixtures dir> <out.json>
const fs = require("node:fs");
const path = require("node:path");
const [bundlePath, fxRoot, outPath] = process.argv.slice(2);
const core = require(path.resolve(bundlePath));

const RED = "Schema validation failed to run: ";
const yml = (o) => JSON.stringify(o, null, 1); // JSON is YAML
const main = (properties, extra = {}) =>
  yml({ type: "object", properties: { type: { const: "finding" }, ...properties }, ...extra });
const ref = (r) => ({ $ref: r });
const doc = (fields) => `---\ntype: finding\n${fields}---\nBody.\n`;
const rm = (d) => fs.rmSync(d, { recursive: true, force: true });

async function run(name, schemas, docFields, extraFiles = {}) {
  const bundle = path.join(fxRoot, name);
  rm(bundle);
  const all = { "findings/F-1.md": doc(docFields), ...extraFiles };
  for (const [f, c] of Object.entries(schemas)) all["_schema/" + f] = c;
  for (const [f, c] of Object.entries(all)) {
    const target = path.join(bundle, f);
    fs.mkdirSync(path.dirname(target), { recursive: true });
    fs.writeFileSync(target, c);
  }
  const filePath = path.join(bundle, "findings", "F-1.md");
  const options = {
    schemaFiles: core.nodeSchemaFiles, files: core.createNodeFileSystem(), filePath,
    sourceText: fs.readFileSync(filePath, "utf8"), stopDir: bundle, workspaceRoots: [bundle],
    strictAdditionalProperties: false, inspectLinks: true,
  };
  try {
    const result = await core.analyzeFrontmatterWithLinks(options);
    const html = core.renderPropertiesTable(result, true);
    const fields = {};
    for (const f of result.fields) {
      if (f.name === "type") continue;
      fields[f.name] = {
        type: f.fieldType, description: f.doc?.description ?? "", enums: f.enums,
        issues: f.issues.map((i) => `${i.severity}: ${i.message}`),
        links: f.linkResults?.map((l) => ({ status: l.status, target: l.normalizedTarget })),
      };
    }
    return {
      schemaFound: result.schemaFound, fields,
      red: result.info.filter((i) => i.message.startsWith(RED)).map((i) => i.message.replaceAll(bundle, "<bundle>")),
      otherInfo: result.info.filter((i) => !i.message.startsWith(RED)).map((i) => `${i.severity}: ${i.message}`),
      summary: result.summary, html,
    };
  } catch (error) {
    return { threw: String(error && error.stack ? error.message : error) };
  }
}

const cases = {};
const add = (name, schemas, docFields, extraFiles) => (cases[name] = { schemas, docFields, extraFiles });
const S = (properties, others = {}) => ({ "finding.schema.yaml": main(properties), ...others });

// C1
const countDef = yml({ $defs: { x: { type: "integer", description: "A count." } } });
add("C1-bad", S({ extra: ref("base.yaml#/$defs/x") }, { "base.yaml": countDef }), "extra: hello\n");
add("C1-good", S({ extra: ref("base.yaml#/$defs/x") }, { "base.yaml": countDef }), "extra: 3\n");
add("C1-enum-link", S({ pick: ref("base.yaml#/$defs/e"), go: ref("base.yaml#/$defs/l") }, {
  "base.yaml": yml({ $defs: {
    e: { type: "string", enum: ["red", "blue"] },
    l: { type: "string", "x-okf-link": { resolution: "document-relative", syntax: "plain" } },
  } }),
}), "pick: green\ngo: t.md\n", { "findings/t.md": "x\n" });

// C2
const whole = yml({
  type: "object", required: ["k"], properties: { k: { type: "integer" } },
  $defs: { x: { type: "integer" }, y: { type: "boolean" } },
});
const c2Doc = "a: s\nb: s\nc: s\nw:\n  k: s\n";
const a = ref("base.yaml#/$defs/x"), b = ref("base.yaml#/$defs/y"), w = ref("base.yaml");
add("C2-whole-last", S({ a, b, c: a, w }, { "base.yaml": whole }), c2Doc);
add("C2-whole-first", S({ w, a, b, c: a }, { "base.yaml": whole }), c2Doc);

// C3
const escaped = yml({ $defs: { "a/b": { type: "integer" }, "c~d": { type: "boolean" }, "e f": { type: "number" } } });
add("C3-escapes", S({ p: ref("base.yaml#/$defs/a~1b"), q: ref("base.yaml#/$defs/c~0d"), r: ref("base.yaml#/$defs/e%20f") },
  { "base.yaml": escaped }), "p: s\nq: s\nr: s\n");

// C4
for (const [n, r] of [["missing", "base.yaml#/$defs/nope"], ["constructor", "base.yaml#/$defs/constructor"], ["percent", "base.yaml#/$defs/%zz"]]) {
  add("C4-" + n, S({ extra: ref(r), other: { type: "string" } }, { "base.yaml": countDef }), "extra: s\nother: o\n");
  const key = n === "missing" ? "nope" : n === "constructor" ? "constructor" : "%zz";
  add("C4-" + n + "-main-has-same", {
    "finding.schema.yaml": main({ extra: ref(r) }, { $defs: { [key]: { type: "string" } } }), "base.yaml": countDef,
  }, "extra: s\n");
}
const selfCase = (n, defs) => add("C4-self-" + n, S({ extra: ref("base.yaml#/$defs/x") }, { "base.yaml": yml({ $defs: defs }) }), "extra:\n  next:\n    next: 1\n");
const obj = (p) => ({ type: "object", properties: { next: p } });
selfCase("by-file", { x: obj(ref("base.yaml#/$defs/x")) });
selfCase("by-pointer", { x: obj(ref("#/$defs/x")) });
selfCase("direct", { x: ref("#/$defs/x") });
selfCase("mutual", { x: obj(ref("#/$defs/z")), z: obj(ref("base.yaml#/$defs/x")) });

// C9: `checked` is what the y of base.yaml (integer) must reject; main's own y is boolean
const yInt = { type: "integer" };
const withMain = (properties, mainY) => main(properties, mainY ? { $defs: { y: { type: "boolean" } } } : {});
for (const mainY of [false, true]) {
  const t = mainY ? "main-other-y" : "main-no-y";
  add(`C9-def-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml#/$defs/x") }, mainY),
    "base.yaml": yml({ $defs: { x: ref("#/$defs/y"), y: yInt } }) }, "extra: hello\n");
  add(`C9-def-nested-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml#/$defs/x") }, mainY),
    "base.yaml": yml({ $defs: { x: { type: "object", properties: { v: ref("#/$defs/y") } }, y: yInt } }) }, "extra:\n  v: hello\n");
  const wholeBase = yml({ type: "object", properties: { v: ref("#/$defs/y") }, $defs: { y: yInt } });
  add(`C9-whole-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml") }, mainY), "base.yaml": wholeBase }, "extra:\n  v: hello\n");
  add(`C9-third-def-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml#/$defs/x") }, mainY),
    "base.yaml": yml({ $defs: { x: ref("third.yaml#/$defs/t"), y: { type: "string" } } }),
    "third.yaml": yml({ $defs: { t: ref("#/$defs/y"), y: yInt } }) }, "extra: hello\n");
  add(`C9-third-whole-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml") }, mainY),
    "base.yaml": yml({ type: "object", properties: { v: ref("third.yaml") }, $defs: { y: { type: "string" } } }),
    "third.yaml": yml({ type: "object", properties: { z: ref("#/$defs/y") }, $defs: { y: yInt } }) }, "extra:\n  v:\n    z: hello\n");
  add(`C9-whole-rootid-${t}`, { "finding.schema.yaml": withMain({ extra: ref("base.yaml") }, mainY),
    "base.yaml": yml({ $id: "urn:probe:base", type: "object", properties: { v: ref("#/$defs/y") }, $defs: { y: yInt } }) }, "extra:\n  v: hello\n");
}
add("C9-whole-is-schema", { "finding.schema.yaml": yml(ref("base.yaml")),
  "base.yaml": yml({ type: "object", properties: { type: { const: "finding" }, v: ref("#/$defs/y") }, $defs: { y: { type: "integer", description: "Why." } } }) }, "v: hello\n");
add("C9-missing-def-main-has-y", { "finding.schema.yaml": withMain({ extra: ref("base.yaml#/$defs/x") }, true),
  "base.yaml": yml({ $defs: { x: ref("#/$defs/y") } }) }, "extra: hello\n");
add("C9-missing-whole-main-has-y", { "finding.schema.yaml": withMain({ extra: ref("base.yaml") }, true),
  "base.yaml": yml({ type: "object", properties: { v: ref("#/$defs/y") } }) }, "extra:\n  v: hello\n");
add("C9-missing-rootid-main-has-y", { "finding.schema.yaml": withMain({ extra: ref("base.yaml") }, true),
  "base.yaml": yml({ $id: "urn:probe:base", type: "object", properties: { v: ref("#/$defs/y") } }) }, "extra:\n  v: hello\n");

// C10
add("C10-main-pointer", { "finding.schema.yaml": main({ m: ref("#/$defs/y"), extra: ref("base.yaml#/$defs/y"), n: ref("#/$defs/y") }, { $defs: { y: { type: "boolean" } } }),
  "base.yaml": yml({ $defs: { y: yInt } }) }, "m: hello\nextra: hello\nn: true\n");
add("C10-main-pointer-whole", { "finding.schema.yaml": main({ extra: ref("base.yaml"), m: ref("#/$defs/y") }, { $defs: { y: { type: "boolean" } } }),
  "base.yaml": yml({ type: "object", properties: { v: ref("#/$defs/y") }, $defs: { y: yInt } }) }, "m: hello\nextra:\n  v: hello\n");

// C5: forms that stay as before
const plain = yml({ defs: { type: "number" }, $defs: { x: { type: "integer" }, y: { type: "boolean" } } });
add("C5-noslash-one", S({ a: ref("base.yaml#defs") }, { "base.yaml": plain }), "a: s\n");
add("C5-noslash-many", S({ a: ref("base.yaml#$defs/x"), b: ref("base.yaml#$defs/y"), c: ref("base.yaml#defs") }, { "base.yaml": plain }), "a: s\nb: s\nc: s\n");
add("C5-cycle", S({ a: ref("one.yaml") }, { "one.yaml": yml({ type: "object", properties: { n: ref("two.yaml") } }), "two.yaml": yml({ type: "object", properties: { n: ref("one.yaml") } }) }), "a:\n  n:\n    n: 1\n");
add("C5-whole-twice", S({ a: ref("base.yaml"), b: ref("base.yaml") }, { "base.yaml": yml({ type: "integer" }) }), "a: s\nb: s\n");
add("C5-missing-file", S({ a: ref("nope.yaml") }), "a: s\n");
add("C5-missing-file-fragment", S({ a: ref("nope.yaml#/$defs/x") }), "a: s\n");
add("C5-refused", S({ a: ref("../x.yaml#/$defs/x") }), "a: s\n", { "x.yaml": countDef });
add("C5-sibling-keyword", S({ a: { $ref: "base.yaml#/$defs/x", description: "d" } }, { "base.yaml": plain }), "a: s\n");

// C6
const listed = ["name", "__proto__", "constructor", "toString"];
const linkSchema = S({ target: { type: "string", "x-okf-link": {
  resolution: "document-relative", syntax: "plain", tooltip_shows_fields: listed, preview_shows_fields: listed } } });
add("C6-all", linkSchema, "target: t.md\n", { "findings/t.md": "---\n__proto__: pv\nconstructor: cv\ntoString: tv\nname: nv\n---\n" });
add("C6-absent", linkSchema, "target: t.md\n", { "findings/t.md": "---\nconstructor: cv\ntoString: tv\nname: nv\n---\n" });
add("C6-mapping", linkSchema, "target: t.md\n", { "findings/t.md": "---\n__proto__:\n  deep: 1\nconstructor: cv\ntoString: tv\nname: nv\n---\n" });

// C7: rows of FM-007 not covered above
const holder = yml({ $defs: { holder: { $id: "urn:probe:holder", $defs: { y: { type: "integer" } }, properties: { p: ref("#/$defs/y") } }, y: { type: "boolean" } } });
add("C7-below-id", S({ extra: ref("base.yaml#/$defs/holder/properties/p") }, { "base.yaml": holder }), "extra: hello\n");
add("C7-nested-id", S({ extra: ref("base.yaml") }, { "base.yaml": yml({ type: "object", properties: { h: { $id: "urn:probe:h", type: "object", $defs: { y: { type: "integer" } }, properties: { p: ref("#/$defs/y") } } } }) }), "extra:\n  h:\n    p: hello\n");
add("C7-hash-and-name", S({ extra: ref("base.yaml") }, { "base.yaml": yml({ type: "object", properties: { self: ref("#"), named: ref("#nm") }, $defs: { n: { $anchor: "nm", type: "integer" } } }) }), "extra:\n  named: hello\n");

(async () => {
  const out = {};
  for (const [name, c] of Object.entries(cases)) out[name] = await run(name, c.schemas, c.docFields, c.extraFiles);
  fs.writeFileSync(outPath, JSON.stringify(out, null, 1));
  console.log("cases", Object.keys(out).length);
})();
