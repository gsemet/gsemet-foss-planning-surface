# Validate frontmatter schemas under a strict CSP in the embed

## Goal

A web application that embeds the Studio under a strict Content Security Policy (no
`unsafe-eval`, for example the desktop application's
`script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'`) sees the document's frontmatter validated
against its schema, with the same rows, messages and badge as the VS Code extension shows today.

Today it sees the red row "Schema validation failed to run: Evaluating a string as JavaScript
violates ... 'unsafe-eval'", because Ajv builds each validator with `new Function`. The VS Code
extension keeps its behaviour: the same results for every schema it accepts. The check that the
embed package holds no `eval` also covers what its host bundle and its render worker pull from
`node_modules`, so this cannot come back unseen.

**Base.** `main` after release 1.17.0. The answers ask for this CR to come after CR-597, CR-606
and CR-609; all three are merged and released, and so is the release CR they name (CR-611), so
nothing is left to wait for. The base therefore holds CR-606's bounded patterns
(`src/core/frontmatter/patternGuard.ts`), CR-609's network check of the host bundles
(`test/security/networkScan.ts`, `test/security/builtPackage.test.ts`) and the `todo:` scenario of
CR-597 (`test/embed/rendering.test.ts`).

## Decision: an own eval-free validator, with exact parity to Ajv

Decided by the owner (02-answers.md, "Settled after the stop", option A): the run-time validator
is the project's own interpreter in `src/core/frontmatter/`, derived from the MIT sources of
`@cfworker/json-schema`, with exact parity to Ajv on the parity corpus. It serves both the VS Code
extension and the embed: one validator in both hosts, because two that can disagree are worse than
one change.

Not taken: option B (stop and list the differences), option C (accept differences), and the first
version of this specification (the `@cfworker/json-schema` package behind a thin layer). The
investigation (`work/investigator/investigation.md`) measured that the package cannot reach parity
from outside: it ignores `$dynamicRef`, has a closed table of formats and runs its own unbounded
regular expressions.

Also set aside: Ajv standalone (schemas are workspace files read at run time, so nothing can be
precompiled), `@exodus/schemasafe` (also compiles with `new Function`), `@hyperjump/json-schema`
(asynchronous), `jsonschema` (no draft 2020-12) and `json-schema-library` (3.2 MB, 6
dependencies).

## Proof first, and the stop rule

1. **First**: the interpreter, the parity corpus (Evidence 1) and the eval-free run (Evidence 2).
   The parity test calls the interpreter directly. `schemaValidator.ts` still uses Ajv, and nothing
   of sections 2 to 7 is built.
2. A difference from Ajv is closed in the interpreter. If one cannot be closed, the CR stops
   there: the coder lists each case (schema, value, Ajv's result, the interpreter's result) for the
   owner, ships no difference and builds no other section until the owner has answered.
3. **Then**, with the whole corpus green: `schemaValidator.ts` is switched, and sections 2 to 7
   follow.

A difference is any of: valid or not; the ordered list of errors
(`instancePath`, `keyword`, `message`, `params.missingProperty`); throwing or not, at the same
moment (compile or validation), with the same message. No case is removed from the corpus to make
it pass.

**The one accepted difference** (decided): Ajv prints the console warning `unknown format "x"
ignored in schema at path ...` when it builds a validator; the interpreter prints nothing. The pull
request says so.

## What changes

### 1. The interpreter (`src/core/frontmatter/`)

Start from cfworker 4.1.8's `src/validate.ts`, `dereference.ts`, `deep-compare-strict.ts`,
`ucs2-length.ts` and `pointer.ts` (the unpacked sources are in `work/scratch/cfw/package/src/`).
Its `format.ts` is not used. The code is split into several files from the start (at most 800
lines each; names are the coder's). Each derived file carries a header naming the source package,
its version, its repository and the MIT licence. No code is copied from Ajv. `src/core` imports no
new layer, and `just check-browser` still builds it for a browser.

The differences to close, each measured against Ajv 8.20.0 configured as at the base:

| Area | What the interpreter does, as Ajv does today |
| --- | --- |
| Error shape | one flat error per failing keyword; `instancePath` is a JSON pointer with `~0`/`~1` escapes (`/a~1b~0c`), no `#`; no wrapper error for `properties`, `items`, `$ref` or `patternProperties` |
| Order | Ajv's order, not the schema's. For an object: `minProperties`, `required`, `additionalProperties`, then the errors of `properties`. For a string: `enum` before `minLength`. The errors of the branches of `anyOf`, `oneOf`, `contains` and `if` come before the error of the keyword itself |
| All errors | every violation is reported, none is skipped after the first (`allErrors: true`): `{type: "string", minimum: 3}` on `1` gives both errors |
| Wording | Ajv's messages, for example `must be <= 5`, `must NOT have fewer than 3 characters`, `must match format "uuid"`, `must match "then" schema`, `must have property b when property a is present`, and `should be >= 2020-01-01` (not "must") for the format limits |
| Parameters | `params.missingProperty` on `required` |
| `unevaluatedProperties`, `unevaluatedItems` | Ajv's number of errors (one per unevaluated property, each at the parent's path) and Ajv's message |
| `$dynamicRef`, `$dynamicAnchor` | implemented; cfworker ignores them |
| References | local `$ref`, `$defs`, `$id`, `$anchor`, and `definitions`; resolved when the validator is built, so a missing one throws at once even if no value reaches it: `can't resolve reference #/$defs/m from id #`. `$ref: "#"` works at any depth when the root has an `$id`, and throws `can't resolve reference # from id #` when it has none, as today; recursion through `#/$defs/<name>` works in both cases. A `$ref` relative to an absolute-URI `$id` resolves against it (`item.json` under `https://e.org/s/root.json` finds the sub-schema whose `$id` is `item.json`); a missing one names the reference as written and the resolved base: `can't resolve reference item.json from id https://e.org/s/root.json`, and `... from id https://e.org/s/sub/x.json` under a nested `$id` of `sub/x.json`. A `$id` of `urn:x` throws `URN without nid cannot be serialized` |
| `multipleOf` | Ajv's float division: `0.3` is not a multiple of `0.1` (decided: parity is the bar) |
| `pattern`, `patternProperties` | run only through `boundedRegExp(pattern, "u")` of `patternGuard.ts`, never an unbounded `RegExp`. A refused pattern or a value over 2048 characters counts as matching and is recorded for `takeUncheckedPatterns`, value by value; an invalid pattern throws when the validator is built |
| Formats | `fullFormats` of `ajv-formats/dist/formats` (regular expressions and functions, no code generation). `int32`, `int64`, `float` and `double` apply to numbers, the others to strings; a value of another type passes |
| Format limits | `formatMinimum`, `formatMaximum`, `formatExclusiveMinimum`, `formatExclusiveMaximum`, with the `compare` function of the same table. Ajv's errors when the validator is built are kept: no `format` beside it, a format without `compare`, a limit that is not a string |
| Ajv's own keywords | `nullable` (with `type`), and its error without `type`; `id` refused with `NOT SUPPORTED: keyword "id", use "$id" for schema ID`; `dependencies` applied; `x-okf-link` always passes |
| `$async: true` | the result is not `true`, as `schemaValidator.holes.test.ts` asserts today |
| Unknown keyword, unknown format | ignored, as with `strict: false`; nothing is printed (the accepted difference of "Proof first") |
| JavaScript values | Ajv's answers for `NaN` and infinity against `type: number`, for a `Date` object (YAML dates), for inherited names in `required` (`toString`) and for string length in code points |

**Invalid schemas.** Before a schema is used, the interpreter validates it against the 2020-12
meta-schema and throws Ajv's text: `schema is invalid: ` followed by each error as
`data<instancePath> <message>`, joined by `, `, with Ajv's number of repeats (a property that is not
an object or a boolean repeats `data/properties/a must be object,boolean`). This text reaches the
user in the row "Schema validation failed to run: ..." (SwRS-MDOKFSTUDIO-FMSCHEMA-023 S8, 024, 026;
visual scenarios `frontmatter-schema/v08-*` and `v09-*`). A `$schema` of another draft throws
`no schema with key or ref "http://json-schema.org/draft-07/schema#"`. A retry on the same schema
fails with the same message.

**The meta-schema.** It is the official one: `schema.json` and the seven files of `meta/`
(`core`, `applicator`, `unevaluated`, `validation`, `meta-data`, `format-annotation`, `content`)
of the repository `json-schema-org/json-schema-spec`, at commit
`add836e705c9a07434c467b6b90946ba45258a73` (tag `draft-bhutton-json-schema-01`). They are copied
into a committed file of `src/core/frontmatter/` whose header names that source and the licence.
That commit has no licence file: its README only says "licensed under the AFL or BSD license". The
project takes the BSD-3-Clause text of the `LICENSE` file of the same repository at commit
`51326f80900357fe3069beb4f5f575db24c1b9a7` of `main` ("Copyright (c) 2022 JSON Schema
Specification Authors"), and the header names both commits. The key order is kept, since it sets
the order of the errors. Nothing is read from `node_modules/ajv/`.

### 2. `schemaValidator.ts` switched to the interpreter

- The exported functions keep their names and meaning: `getCachedValidator`,
  `getCachedBranchValidator`, `validateWithCachedValidator`, `releaseSchemaValidators`,
  `schemaValidatorCacheSizeForTests`. A validator is still a function that returns `true` or
  `false` and exposes `errors`; its type becomes the project's own, not Ajv's `ValidateFunction`.
- Readers do not change. `okfFrontmatter.ts` (`completeAnalysis`) is the only reader of `errors`;
  `frontmatterValidate.ts` and `fileLinkAnnotations.ts` read the boolean only. The comments and
  the variable `ajvError` that name Ajv in `okfFrontmatter.ts`, `patternGuard.ts` and
  `schemaRegistry.ts` name the validator instead.
- The two `WeakMap` caches and the release of every validator of a root stay. The shared Ajv
  instance and its strong `_cache` go. `schemaValidatorCacheSizeForTests` reports the live entries
  the module itself counts, so `schemaValidator.holes.test.ts` and `schemaRegistry.test.ts` keep
  their intent: a release frees what it built, and a failed build leaves nothing. The PR says how
  it counts them.
- The markers stay with the behaviour: `@implements_req SwRS-MDOKFSTUDIO-FMSCHEMA-084` on the
  interpreter, and `SwRS-MDOKFSTUDIO-FMSCHEMA-093` where it calls `boundedRegExp`.

### 3. Dependencies (`package.json`, `package-lock.json`)

Allowed by this CR (constitution, section 5):

- `ajv` moves from `dependencies` to `devDependencies`: only the parity test imports it.
- `ajv-formats` stays in `dependencies`, imported in `src/` only as `ajv-formats/dist/formats`,
  which requires nothing.
- `@cfworker/json-schema` is not added: its sources are derived, not installed.

`ajv` leaves the bundles, not the production dependency tree, because `ajv-formats` declares it.

In `test/security/networkScan.ts`, `ALLOWED_PREFIXES` loses `"ajv/dist/runtime/"`, and loses
`"ajv-formats/dist/formats"` too if no host bundle names it any more. `networkScan.test.ts` uses
another allowed module as its example (today `require("ajv/dist/runtime/equal")`).

### 4. Third-party notices

- **VSIX** (decided: it gets its own file): a new `THIRD-PARTY-NOTICES.md` at the repository root
  holds the MIT text of `@cfworker/json-schema` ("Copyright (c) 2020 Jeremy Danyow", from
  `LICENSE.md` of the `cfworker/cfworker` repository, since the npm package ships none) and the
  BSD-3-Clause text of the meta-schema: the `LICENSE` file of `json-schema-org/json-schema-spec` at
  commit `51326f80900357fe3069beb4f5f575db24c1b9a7` of `main`, since the pinned meta-schema commit
  carries only the README sentence. `scripts/package-content-allowlist.txt` gains
  `extension/THIRD-PARTY-NOTICES.md`; `.vscodeignore` does not exclude a root file of that name.
- **Embed package**: `scripts/embed-package.mjs` already writes a `THIRD-PARTY-NOTICES.md` from
  the bundled npm packages. Derived code and the meta-schema are not npm packages, so
  `thirdPartyNotices` adds the two notices by reading the root file, and the build fails if it is
  missing.

### 5. The "no eval" check of the embed package covers `node_modules`

- `buildChecks` in `scripts/embed-package.mjs` scans only the inputs under `src/` of the host
  bundle today (`ownSources`). It scans the inputs under `src/` and `node_modules/` of two builds,
  each from its own build's inputs: the host bundle (`webHostBundleOptions()`) and the render worker
  (`src/host-memory/browserRenderWorker.ts`, built by `renderWorkerAsset` in
  `scripts/embed-page-assets.mjs`). In the host bundle the worker is only a text module of
  `out/embed/page/`, so the host's metafile does not name the worker's inputs: the worker's build
  gives them to the package step.
- Patterns: `eval(`, `new Function`, and `Function(` called without `new`.
- An occurrence that never runs under the CSP (for example a `Function("return this")` fallback
  behind a `globalThis` test) is listed in a new committed file,
  `scripts/embed-eval-allowlist.json`: input path, pattern, number of occurrences, and the reason
  it never runs. An unlisted hit, a wrong count, or an entry that matches nothing fails the
  package build, one line each. Nothing on the validation path may be listed: not the interpreter,
  its formats or the code that calls it.
- The printed line says what was scanned, for example `embed-package: 1234 inputs of the host
  bundle and 567 of the render worker scanned for eval and new Function (3 listed in
  scripts/embed-eval-allowlist.json)`.
- The page runtime and the engine bundles (Mermaid, draw.io, Excalidraw, PlantUML, Vega, KaTeX) are
  not scanned: the browser check of scenario 3 covers them.

### 6. CR-597's scenario turned on (`test/embed/rendering.test.ts`)

- "scenario 3 (open): the properties are validated against the schema under the CSP" loses its
  `todo:` option, its "Open:" comment and the word "(open)" in its name: it now fails
  `just ci-embed` when the badge does not read one error or the page shows "Schema validation
  failed to run".
- The other "scenario 3" test loses `AJV_EVAL` and its filter: no policy violation is accepted in
  the console.

### 7. Requirements and documentation

- `SwRS-MDOKFSTUDIO-LIFE-215`: the description, the normative sentence and S1 lose "other than
  the known schema validator"; S3, today "Known issue: the schema validator evaluates a string as
  JavaScript", becomes the working behaviour (the properties are validated under the policy and
  the badge counts the errors); the verification note on the `todo` test goes. The turned-on test
  carries `@tests_req SwRS-MDOKFSTUDIO-LIFE-215#S3`.
- `SwRS-MDOKFSTUDIO-LIFE-215` also gains a scenario S4 (refusal), "The build refuses code that
  evaluates a string": given an input under `src/` or `node_modules/` of the host bundle or of the
  render worker that holds `eval(`, `new Function` or `Function(`, when the package build checks it,
  then the build fails and names the input, unless `scripts/embed-eval-allowlist.json` lists it with
  the right count and the reason it never runs; a wrong count or an entry that matches nothing also
  fails. The normative sentence and the verification note name this check. `buildChecks` gains
  `@implements_req SwRS-MDOKFSTUDIO-LIFE-215` beside its LIFE-214 marker, and the tests of
  Evidence 4 carry `@tests_req SwRS-MDOKFSTUDIO-LIFE-215#S4`.
- `SwRS-MDOKFSTUDIO-FMSCHEMA-084` and `-093` keep their text: the behaviour does not change. In
  the "Known issue" of `-023` and `-024`, "Ajv refuses" becomes "the validator refuses".
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `docs/embed/README.md`: the paragraph "Known limit: schema validation under a policy without
  `'unsafe-eval'`" goes.
- `CHANGELOG.md`, under "Unreleased", one line naming the pull request: the frontmatter schema is
  validated without evaluating code, so it works in a page whose policy refuses `eval`.
- `docs/embed/api.d.ts` and the writing skill do not change.

## Out of scope

- Any change to what a schema accepts or to a message, Ajv's oddities included (`multipleOf`,
  inherited names in `required`).
- A change to the pattern bound: its limits, its means or its warning.
- The Known issue of FMSCHEMA-023 and 024 itself (the `#/defs/s` fragment).
- Notices in the VSIX for the other packages `extension.js` bundles.
- A static eval scan of the page runtime and the engine bundles.
- Removing `ajv` from the production dependency tree.
- Performance work beyond keeping the performance KPIs under their maximums.

## Evidence

The baseline is Ajv configured as `schemaValidator.ts` configures it at the base:
`ajv/dist/2020.js`, `allErrors: true`, `addUsedSchema: false`, `strict: false`,
`code.regExp: boundedRegExp`, `addFormats`, and the keyword `x-okf-link`. Evidence 1 and 2 come
first.

1. **Parity test** (new, for example `test/core/frontmatter/schemaValidatorParity.test.ts`): each
   schema and value pair goes through Ajv and through the new validator, and the results are equal
   as "Proof first" defines. The unchecked patterns recorded are equal too. It calls the
   interpreter first, then `schemaValidator.ts` once switched. The corpus holds:
   - every schema of `test/core/frontmatter/`, of the test fixtures and of the writing skill's
     examples, with the values those tests use;
   - a passing and a failing value for each keyword of Ajv's 2020 class: `prefixItems`, `items`,
     `contains` with `minContains`/`maxContains`, `dependentRequired`, `dependentSchemas`,
     `propertyNames`, `patternProperties`, `additionalProperties`, `unevaluatedProperties`,
     `unevaluatedItems`, `if`/`then`/`else`, `allOf`, `anyOf`, `oneOf`, `not`, `const`, `enum`,
     `type` (one and several), `required`, `uniqueItems`, `multipleOf` (`0.3` against `0.1`
     included), the number, length and count limits, `$ref`, `$defs`, `$dynamicRef`;
   - a passing and a failing value for each format of `fullFormats`, of the format's own type (a
     number for `int32`, `int64`, `float`, `double`), and for each format limit. A format that
     accepts every value of its type has no failing value: the test names it;
   - the cases the first corpus missed: an unknown format, an unknown keyword, `x-okf-link`, a
     `$schema` other than 2020-12, `$id` (with a recursive `$ref: "#"`, and the same schema without
     `$id`), a `$id` of `urn:x`, an absolute-URI `$id` with a `$ref` relative to it, a missing
     reference under such an `$id` (at the root and under a nested `$id`), `$anchor`, `definitions`
     with a `$ref` into it, and `dependencies`;
   - every other row of the table of section 1, with several keywords failing at once on one value
     so that the order is tested;
   - the pattern bound: `^(a+)+$` against thirty `a` and `!`, a value of 2049 characters, and a
     refused key of `patternProperties`;
   - invalid schemas: `type: nope`, a property that is the number 3, a nested `minLength: -1`, a
     `$ref` that resolves to nothing, an invalid `pattern`.

   This test guards parity; it does not show the fix. The PR body shows one run where a message is
   deliberately wrong and the test fails (not committed).
2. **Eval-free in Node** (new unit test): building and running the validator on the whole corpus
   succeeds while `globalThis.Function` and `globalThis.eval` are stubs that throw. On the previous
   code it fails.
3. **Existing tests**: `okfFrontmatter`, `propertiesTable`, `schemaRegistry`, `schemaValidator`,
   `schemaValidator.holes`, `patternGuard`, `fileLinks` and the visual scenarios
   `frontmatter-schema/v08-*` and `v09-*` pass, screenshots unchanged. An assertion that changes
   says why in the PR.
4. **Eval check** (`test/build/embedPackageChecks.test.ts`): on prepared inputs, because the
   shipped package cannot hold the refused cases, an unlisted `new Function` in a `node_modules/`
   input fails; listed with the right count it passes; a wrong count fails; an entry that matches
   nothing fails. An unlisted hit among the render worker's inputs fails too. Paired with the
   shipped package: `npm run package:embed` passes at the head under test and prints the inputs
   scanned for each of the two builds. With the new check on the previous validator, it fails on
   `node_modules/ajv/`.
5. **No Ajv in the bundles** (new test): `esbuild.mjs` writes no metafile for the extension
   bundle, so the test runs its own builds with `metafile: true, write: false`, from the options
   the project ships: `extensionBundleOptions()` for the extension and the render worker,
   `webHostBundleOptions()` for the embed's host bundle, and the options of `renderWorkerAsset`
   (exported for this) for the embed's browser render worker. No input is under
   `node_modules/ajv/`.
   `builtPackage.test.ts` passes with the shorter `ALLOWED_PREFIXES`.
6. **Notices**: the VSIX built by `just package` and the embed package, both at the head under
   test, hold the MIT text of cfworker and the BSD-3-Clause text of the meta-schema.
7. **`just ci-embed`** at the head under test: both scenario 3 tests pass with no policy violation
   accepted, and scenario 13 (no CSP) renders the same. The PR shows the properties table under the
   CSP before (red row) and after (one error).
8. **Sizes**, reported in the PR body, not enforced: the minified and gzipped size of the
   extension bundle and of the embed package's host and worker chunks, before and after.
9. **Performance**: `just ci-perf enforce` stays under its maximums, on a heavy CI run of the
   branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
10. `just preflight` passes.

Host matrix:

| Host | Policy | Before | After |
| --- | --- | --- | --- |
| VS Code extension | none (Node) | validated by Ajv | validated by the interpreter, same rows and messages |
| Embed, desktop CSP | `script-src` without `unsafe-eval` | "Schema validation failed to run" | validated, one error on the sample document |
| Embed, no CSP | none | validated by Ajv | validated by the interpreter, same rows and messages |

What the evidence cannot show: parity for a schema outside the corpus.

## Questions for the Chief of Staff

None.
