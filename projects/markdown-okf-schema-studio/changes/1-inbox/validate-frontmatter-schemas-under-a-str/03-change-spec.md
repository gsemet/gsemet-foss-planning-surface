# Validate frontmatter schemas under a strict CSP in the embed

## Goal

A web application that embeds the Studio under a strict Content Security Policy (no
`unsafe-eval`, for example the desktop application's
`script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'`) sees the document's frontmatter validated
against its schema, with the same rows, messages and badge as the VS Code extension shows today.
Today it sees the red row "Schema validation failed to run: Evaluating a string as JavaScript
violates ... 'unsafe-eval'", because Ajv builds each validator with `new Function`. The VS Code
extension keeps its behaviour: the same results for every schema it accepts. The check that the
embed package holds no `eval` also covers what the package's own bundle pulls from
`node_modules`, so this cannot come back unseen.

Order: after CR-597 (embeddable Studio 4/4), before the release CR (CR-611). The branch stacks on
CR-597's, because it turns on the `todo:` scenario CR-597 leaves in `test/embed/rendering.test.ts`.

## Why Ajv cannot stay as it is

- Ajv 8 (`ajv/dist/2020.js`, used in `src/core/frontmatter/schemaValidator.ts`) has no interpreter:
  `compile` generates JavaScript source and runs it through `new Function`. Under a `script-src`
  without `unsafe-eval` the browser refuses it, and `okfFrontmatter.ts` (the `catch` around
  `getCachedValidator`, about line 653) turns the refusal into the red row.
- A precompiled (standalone) Ajv validator does not solve it: schemas are files of the user's
  workspace, read and `$ref`-inlined at run time (`schemaRegistry.ts`), so there is nothing to
  precompile at build time.
- `@exodus/schemasafe` also compiles with `new Function`.

## Decision: one eval-free validator, Ajv's results kept

Accepted by the Chief of Staff (02-answers.md, "Settled after the spec"): one validator in both
hosts, because two validators that can disagree are worse than one change; the differential test
against Ajv and the stop rule of "If parity is not reached" guard the extension.

The run-time validator becomes `@cfworker/json-schema` (MIT, no dependency, draft 2020-12, built
for runtimes without `eval` or `new Function`, checked by its authors against the JSON Schema Test
Suite), in both the VS Code extension and the embed, behind the existing functions of
`schemaValidator.ts`. One validator for both hosts, so the embed and the extension cannot drift.
Ajv's results are kept by a thin layer around it, and proved by a differential test against Ajv
itself.

Candidates set aside, and why:

| Candidate | Why not |
| --- | --- |
| Ajv standalone (precompiled) | schemas are known only at run time |
| Ajv kept in the extension, an eval-free validator in the embed only | two validators to keep in step; a schema could pass in one host and fail in the other |
| `@exodus/schemasafe` 1.3.0 | compiles with `new Function` too |
| `@hyperjump/json-schema` 1.18.1 | asynchronous API (the analysis is synchronous today), 7 dependencies |
| `jsonschema` 1.5.0 | no draft 2020-12 (`prefixItems`, `$defs`, `dependentSchemas`, `unevaluated*`) |
| `json-schema-library` 11.6.16 | 3.2 MB unpacked and 6 dependencies |

Sizes from the npm registry (unpacked, every build format and source map included):
`@cfworker/json-schema` 4.1.8: 398 kB, no dependency; today `ajv` 8.20.0: 1 033 kB plus
`fast-deep-equal`, `fast-uri`, `json-schema-traverse`, `require-from-string`. The CR measures and
reports the real figures (see Evidence).

## What changes

### 1. The validator (`src/core/frontmatter/`)

- `schemaValidator.ts` keeps its exported functions and their meaning: `getCachedValidator`,
  `getCachedBranchValidator`, `validateWithCachedValidator`, `releaseSchemaValidators`,
  `schemaValidatorCacheSizeForTests`. A validator still returns `true` or `false` and exposes
  `errors`, each with the four fields its callers read today: `instancePath`, `keyword`,
  `message`, `params.missingProperty` (`okfFrontmatter.ts`, `frontmatterValidate.ts`,
  `fileLinkAnnotations.ts`). Callers do not change, except the type import from `ajv`.
- Validation runs `@cfworker/json-schema`'s `Validator` with draft `2020-12` and all errors
  (`shortCircuit` false), the equivalent of today's `allErrors: true`.
- **Formats.** The formats are the ones Ajv uses today, taken from `ajv-formats/dist/formats`
  (`fullFormats`: plain regular expressions and functions, no code generation, no `require`),
  registered for the new validator: `date`, `time`, `date-time`, `iso-time`, `iso-date-time`,
  `duration`, `uri`, `uri-reference`, `uri-template`, `url`, `email`, `hostname`, `ipv4`, `ipv6`,
  `regex`, `uuid`, `json-pointer`, `json-pointer-uri-fragment`, `relative-json-pointer`, `byte`,
  `int32`, `int64`, `float`, `double`, `password`, `binary`. A format unknown to both stays
  ignored, as with `strict: false` today.
- **Keywords Ajv adds today and the new validator does not have.** `formatMinimum`,
  `formatMaximum`, `formatExclusiveMinimum`, `formatExclusiveMaximum` (added by `addFormats`, whose
  `keywords` option is on by default) are checked by the layer, with the compare functions of the
  same `fullFormats`. `x-okf-link` stays an annotation that always passes; other unknown keywords
  stay ignored (today's `strict: false`).
- **Errors in Ajv's shape and wording.** The layer turns the new validator's output into Ajv's:
  one error per failing keyword at the same `instancePath` (JSON pointer of the value), the same
  `keyword`, the same `message` text (for example `must be <= 5`, `must match format "date-time"`,
  `must NOT have additional properties`, `must NOT have fewer than 3 properties`,
  `must be number`), `params.missingProperty` for `required`, in the same order. The wrapper
  errors the new validator adds for a parent keyword whose child failed (for example on
  `properties` or `items`) are dropped when Ajv reports none. Where Ajv reports a combinator error
  (`must match a schema in anyOf`, `must match exactly one schema in oneOf`, `must match "then"
  schema`), it is kept with the branch errors Ajv reports with it.
- **Invalid schema.** Ajv validates a schema against the 2020-12 meta-schema when it compiles, and
  its message reaches the user as "Schema validation failed to run: schema is invalid: ..."
  (SwRS-MDOKFSTUDIO-FMSCHEMA-023 S8, 024, 026 and the visual scenarios
  `frontmatter-schema/v08-schema-compile-error-*` and `v09-...`). The layer does the same: it
  validates the schema against the 2020-12 meta-schema (with the new validator) before using it,
  and throws `schema is invalid: ` followed by Ajv's `errorsText` form: each error as
  `data<instancePath> <message>`, joined by `, `. A `$ref` that resolves to nothing throws as Ajv
  does (`can't resolve reference <ref> from id <id>`). The same error on every attempt, as
  `compileOrForget` guarantees today (`schemaRegistry.test.ts`, "an invalid schema reports the
  same compile error on every analysis").
- **Caches.** The two `WeakMap` caches and the release of every validator of a resolved root
  (`releaseSchemaValidators`, `expandedBranchesByRoot`) keep their behaviour. The shared Ajv
  instance and its strong-reference `_cache` go away; `schemaValidatorCacheSizeForTests` reports
  the number of live entries the module itself holds, so the assertions of
  `schemaValidator.holes.test.ts` and `schemaRegistry.test.ts` keep their intent (a release frees
  what it compiled, a failed compile leaves nothing behind).
- File split, within the 800-line ratchet: `schemaValidator.ts` (caches and the exported
  functions), plus new files for the Ajv-wording layer and for the formats and format-limit
  keywords (names are the coder's). Each carries `@implements_req SwRS-MDOKFSTUDIO-FMSCHEMA-084`
  where it produces the behaviour; the marker stays on the validator. `src/core` imports no new
  layer; `just check-browser` still builds the core for a browser.

### 2. Dependencies (`package.json`, `package-lock.json`)

Allowed by this CR (constitution, section 5):

- add `@cfworker/json-schema` (current release, 4.1.8 at the time of writing) to `dependencies`;
- move `ajv` from `dependencies` to `devDependencies` (accepted, 02-answers.md): it stays only
  for the differential test below and no longer reaches any bundle;
- keep `ajv-formats` in `dependencies`, imported only as `ajv-formats/dist/formats` (that file
  requires nothing, so Ajv is not bundled through it).

A bundle check proves it: the esbuild metafiles of the extension bundle and of the embed package
list no input under `node_modules/ajv/`.

### 3. The "no eval" check of the embed package covers `node_modules`

- `scripts/embed-package.mjs`, `buildChecks`: the scan for `eval(` and `new Function` today reads
  only the inputs that come from `src/` (`ownSources`). It reads every input of the package's own
  bundle (host, session, core, worker), its `node_modules/` inputs included.
- The engine bundles of the page assets (runtime, KaTeX, Mermaid, Vega, PlantUML, draw.io,
  Excalidraw) are not scanned (02-answers.md, "Settled after the spec"): they stay with the
  browser check of scenario 3 of `just ci-embed`, as CR-597 decided. `scripts/embed-page-assets.mjs`
  does not change.
- The patterns: `eval(`, `new Function`, and `Function(` called without `new` (it evaluates a
  string too).
- An occurrence that is never run under the CSP (for example a global-object fallback such as
  `Function("return this")` behind a `globalThis` test) is listed in a new committed file,
  `scripts/embed-eval-allowlist.json`: one entry per input path and pattern, with the number of
  occurrences and the reason it is never run. A hit not listed, or a count that differs from its
  entry, fails the package build with one line per input. An entry that no longer matches anything
  fails too, so the list cannot rot. Nothing on the schema validation path may be listed: no
  entry for the validator, its formats or the code that calls it.
- The runtime backstop stays scenario 3 of `just ci-embed` (below): no CSP violation at all in the
  console while every engine draws and the schema is validated.
- The line the script prints says what it scanned, for example
  `embed-package: 1234 inputs of the package bundle scanned for eval and new Function (3 listed in
  scripts/embed-eval-allowlist.json)`.

### 4. CR-597's scenario turned on (`test/embed/rendering.test.ts`)

- The test "scenario 3 (open): the properties are validated against the schema under the CSP"
  loses its `todo:` option and its "Open:" comment: it runs and fails `just ci-embed` when the
  properties table shows "Schema validation failed to run" or when the badge does not read one
  error.
- The active "scenario 3" test no longer tolerates the schema validator's violation: `AJV_EVAL`
  and its filter go, and the assertion becomes "no policy violation in the console", with none
  excepted.

### 5. Requirements

- SwRS-MDOKFSTUDIO-FMSCHEMA-084 (keywords of 2020-12 with formats, every violation reported) and
  the SwRS whose scenarios quote Ajv's messages (FMSCHEMA-023, 024, 026, 035, 041) keep their text:
  the behaviour does not change. Where a "Known issue" names Ajv by name (FMSCHEMA-023, 024), the
  wording names "the validator" instead, with the same quoted message.
- The embed behaviour "the frontmatter is validated under a CSP without `unsafe-eval`" gets a
  scenario in the SwRS that CR-597 ties to its CSP proof, or a new SwRS with `okfreq new` in the
  `trust-security` scope if none covers it, per `requirements/guidelines/project.guidelines.md`
  ("During a change"); the turned-on scenario 3 test carries its `@tests_req` marker.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 6. Documentation

- The embedding documentation that CR-597 adds (the CSP the Studio works under) needs no
  exception for schema validation; if it states one, the line goes.
- `CHANGELOG.md`: one line under the unreleased version, naming the pull request: the frontmatter
  schema is validated without evaluating code, so it works in a page whose policy refuses `eval`.
- `docs/embed/api.d.ts` does not change (no API change), so no "Embedding API" section is needed
  for this CR.
- The writing skill does not change: no rendered syntax changes.

## Out of scope

- Any change to what the schema accepts or to the messages: a difference found is a stop and a
  question, not a fix in this CR (see "If parity is not reached").
- `.comments.json` threads in the embed, and every other gap of CR-594 to CR-597.
- Performance tuning of validation beyond keeping today's performance KPIs green.
- The Known issues of FMSCHEMA-023 and 024 (the `#/defs/s` fragment): they stay as they are.
- A static eval scan of the engine bundles (Mermaid, draw.io, Excalidraw, PlantUML, Vega, KaTeX):
  scenario 3 of `just ci-embed` checks them in the browser, as CR-597 decided.

## If parity is not reached

The answers say a difference that narrows what an author can write is a question for the owner,
not a quiet loss. So: when the differential test shows a case where the new validator's result
(valid or not, or the error list) differs from Ajv's and the layer cannot close it, or when a
keyword Ajv supports is in `@cfworker/json-schema`'s list of unsupported cases, the coder does not
ship the difference. The CR stops and reports each case (schema, value, Ajv's errors, the new
errors) for the owner's decision.

## Evidence

- **Differential test** (new, `test/core/frontmatter/`, for example
  `schemaValidatorParity.test.ts`): a corpus of schema and value pairs run through Ajv configured
  exactly as today (`ajv/dist/2020.js`, `allErrors: true`, `addUsedSchema: false`,
  `strict: false`, `addFormats`, `x-okf-link`) and through the new `schemaValidator.ts`; for each
  pair, the same valid or not, and the same ordered list of
  `(instancePath, keyword, message, params.missingProperty)`. For an invalid schema, the same
  thrown message. The corpus holds:
  - every schema of `test/core/frontmatter/`, of the test fixtures and of the writing skill's
    examples, each with the values those tests use;
  - per keyword of draft 2020-12 that Ajv's 2020 class supports, a passing and a failing value
    (including `prefixItems`, `items`, `contains`/`minContains`/`maxContains`,
    `dependentRequired`, `dependentSchemas`, `propertyNames`, `patternProperties`,
    `additionalProperties`, `unevaluatedProperties`, `unevaluatedItems`, `if`/`then`/`else`,
    `allOf`/`anyOf`/`oneOf`/`not`, `const`, `enum`, `multipleOf`, the numeric, length and count
    limits, local `$ref` and `$defs`, `$dynamicRef`);
  - per format of `fullFormats`, a passing and a failing string, and each format-limit keyword;
  - invalid schemas: an unknown `type` (`type: nope`), a property that is not an object or a
    boolean, a `$ref` that resolves to nothing.
  It guards parity, not the fix: it passes on today's code by construction. The tests that fail
  on the previous code are the eval-free test below and scenario 3 of `just ci-embed`. To show
  the parity test bites, the PR body shows one run where a deliberately wrong message mapping
  fails it (not committed).
- **Eval-free in Node** (new unit test): validating every schema of the corpus with
  `globalThis.Function` and `globalThis.eval` replaced by throwing stubs succeeds; on the previous
  code it fails (Ajv calls `new Function`).
- **Existing tests unchanged in intent**: `okfFrontmatter.test.ts`, `propertiesTable.test.ts`
  (`must match format "uuid"`), `schemaRegistry.test.ts`, `schemaValidator.holes.test.ts`,
  `frontmatterValidate` and `fileLinkAnnotations` tests, the visual scenarios
  `frontmatter-schema/v08-*` and `v09-*` (screenshots unchanged). An assertion that changes says
  why in the PR.
- **Eval check** (new test in `test/build/`): `buildChecks` on prepared metafiles and inputs (a
  prepared text, because no shipped file holds the refused case): an unlisted `new Function` in a
  `node_modules/` input fails with its line; the same input listed with the right count passes;
  a wrong count fails; an entry that matches nothing fails. Paired with the real check on the
  shipped package: `npm run package:embed` on the head under test passes, and its output line
  names the inputs of the package bundle scanned. On the previous code (Ajv in the bundle) the real check
  fails on `node_modules/ajv/...`.
- **No Ajv in the bundles**: the metafile check of section 2, on the extension bundle and the embed
  package built at the head under test.
- **`just ci-embed`** at the head under test: scenario 3 passes with no CSP violation excepted,
  and "scenario 3 (open)" runs without `todo` and passes (badge `data-okf-errors="1"`, no
  "Schema validation failed to run"). Scenario 13 (no CSP) still renders the same.
- **Sizes**, reported in the PR body, measured, not enforced: the minified and gzipped size of the
  extension bundle and of the embed package's host and worker chunks before and after (from the
  build output and `out/reports/embed/size.json`).
- **Performance**: the performance KPI jobs (`just ci-perf enforce`, run on a heavy CI run of the
  branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`) stay under their maximums.
- `just preflight` passes.

Host matrix:

| Host | Policy | Before | After |
| --- | --- | --- | --- |
| VS Code extension | validation in the extension host (Node), no CSP | validated (Ajv) | validated, same rows and messages (differential test) |
| Embed, desktop CSP (no `unsafe-eval`) | `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'` | "Schema validation failed to run" | validated, one error badge (scenario 3) |
| Embed, no CSP (web version) | none | validated (Ajv) | validated, same (scenario 13) |

## Questions for the Chief of Staff

None: the three questions of the first version are settled in 02-answers.md ("Settled after the
spec", 2026-12-12).
