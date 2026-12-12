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

Order (02-answers.md, "Settled after the spec critic"): this CR waits for CR-609, the last CR
before the release, so it comes after CR-606 and CR-609 and before the release CR (CR-611). Its
branch stacks on CR-609's. It therefore starts from a `schemaValidator.ts` that already carries
CR-606's bounded `pattern` check (SEC-08, under the same SwRS-MDOKFSTUDIO-FMSCHEMA-084) and from
CR-609's network check of the host bundles (`test/security/builtPackage.test.ts`), whose module
allowlist names the `ajv` runtime modules. It also turns on the `todo:` scenario CR-597 left in
`test/embed/rendering.test.ts`.

## Why Ajv cannot stay as it is

- Ajv 8 (`ajv/dist/2020.js`, used in `src/core/frontmatter/schemaValidator.ts`) has no interpreter:
  `compile` generates JavaScript source and runs it through `new Function`. Under a `script-src`
  without `unsafe-eval` the browser refuses it, and `okfFrontmatter.ts` (the `catch` around
  `getCachedValidator`, about line 632) turns the refusal into the red row.
- A precompiled (standalone) Ajv validator does not solve it: schemas are files of the user's
  workspace, read and `$ref`-inlined at run time (`schemaRegistry.ts`), so there is nothing to
  precompile at build time.
- `@exodus/schemasafe` also compiles with `new Function`.

## Decision: one eval-free validator, Ajv's results kept

Accepted by the Chief of Staff (02-answers.md, "Settled after the spec"): one validator in both
hosts, because two validators that can disagree are worse than one change; the parity test
against Ajv and the stop rule of "Proof first, and the stop rule" guard the extension.

The run-time validator becomes `@cfworker/json-schema` (MIT, no dependency, draft 2020-12, built
for runtimes without `eval` or `new Function`, checked by its authors against the JSON Schema Test
Suite), in both the VS Code extension and the embed, behind the existing functions of
`schemaValidator.ts`. One validator for both hosts, so the embed and the extension cannot drift.
Ajv's results are kept by a thin layer around it, and proved by a parity test against Ajv itself.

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

## Proof first, and the stop rule

02-answers.md ("Settled after the spec critic"): the CR's first evidence is the parity corpus
(Evidence 1) plus the eval-free run (Evidence 2), both on the new validator alone: the new
validator, its Ajv-wording layer, its formats and its meta-schema check run from the parity test,
before `schemaValidator.ts` is switched to it and before sections 2 to 6 are built.

If that first run shows a difference, the CR stops there. A difference is a case where the new
validator's result (valid or not, the ordered error list, or the thrown message of an invalid
schema) differs from Ajv's and the layer cannot close it, or a keyword Ajv supports that is in
`@cfworker/json-schema`'s list of unsupported cases. A difference that narrows what an author can
write is a question for the owner, not a quiet loss: the coder ships no difference and reports each
case (schema, value, Ajv's result, the new result) for the owner's decision. No other section is
built until the owner has answered.

## What changes

### 1. The validator (`src/core/frontmatter/`)

- `schemaValidator.ts` keeps its exported functions and their meaning: `getCachedValidator`,
  `getCachedBranchValidator`, `validateWithCachedValidator`, `releaseSchemaValidators`,
  `schemaValidatorCacheSizeForTests`. A validator still returns `true` or `false` and exposes
  `errors`. `okfFrontmatter.ts` is the only reader of `errors` (about line 634): it reads
  `instancePath`, `keyword`, `message` and `params.missingProperty`, and those four fields keep
  their values. `frontmatterValidate.ts` (`validateWithCachedValidator`, for `if` conditions) and
  `fileLinkAnnotations.ts` (`getCachedBranchValidator(...)(value) === true`) read the boolean only.
  Callers do not change, except the type import from `ajv`.
- Validation runs `@cfworker/json-schema`'s `Validator` with draft `2020-12` and all errors
  (`shortCircuit` false), the equivalent of today's `allErrors: true`.
- **Bounded patterns (CR-606, SEC-08).** The bound CR-606 puts on `pattern` and
  `patternProperties` stays, with the same bound and the same "not checked" warning on the field:
  the new validator runs a schema pattern only through the bounded check CR-606 introduced, never
  through an unbounded `RegExp` of its own. CR-606's SEC-08 test stays green unchanged.
- **Formats.** The formats are the ones Ajv uses today, taken from `ajv-formats/dist/formats`
  (`fullFormats`: plain regular expressions and functions, no code generation, no `require`),
  registered for the new validator: `date`, `time`, `date-time`, `iso-time`, `iso-date-time`,
  `duration`, `uri`, `uri-reference`, `uri-template`, `url`, `email`, `hostname`, `ipv4`, `ipv6`,
  `regex`, `uuid`, `json-pointer`, `json-pointer-uri-fragment`, `relative-json-pointer`, `byte`,
  `int32`, `int64`, `float`, `double`, `password`, `binary`. Each applies to values of its own
  type, as in Ajv: `int32`, `int64`, `float` and `double` apply to numbers, the others to strings;
  a value of another type passes the format. A format unknown to both stays ignored, as with
  `strict: false` today.
- **Keywords Ajv adds today and the new validator does not have.** `formatMinimum`,
  `formatMaximum`, `formatExclusiveMinimum`, `formatExclusiveMaximum` (added by `addFormats`, whose
  `keywords` option is on by default) are checked by the layer, with the compare functions of the
  same `fullFormats`. `x-okf-link` stays an annotation that always passes; other unknown keywords
  stay ignored (today's `strict: false`), and so do the older-draft keywords `definitions` and
  `dependencies` that `strict: false` lets through today, with exactly Ajv's result for each.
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
  same compile error on every analysis"). A `$schema` other than 2020-12 gets exactly Ajv's result
  today (Evidence 1).
- **The meta-schema's source and licence** (02-answers.md, critic 2). The meta-schema the layer
  uses is the official draft 2020-12 meta-schema and its vocabulary meta-schemas (`schema`,
  `meta/core`, `meta/applicator`, `meta/unevaluated`, `meta/validation`, `meta/meta-data`,
  `meta/format-annotation`, `meta/content`), copied from the `json-schema-org/json-schema-spec`
  repository at its `2020-12` release into a committed file of `src/core/frontmatter/` (name the
  coder's), whose header names the source URL, the release and the licence. That repository's
  licence is BSD-3-Clause ("Copyright (c) 2022 JSON Schema Specification Authors"). It is not read
  from `node_modules/ajv/` (Ajv's own copy under `lib/refs/json-schema-2020-12`), so the check of
  section 2 that no bundle input comes from `node_modules/ajv/` holds. Its licence line goes in
  the third-party notices: the package ships none for its own bundle today (only `LICENSE.txt`;
  the notices `scripts/embed-page-assets.mjs` writes cover the engine bundles), so the CR adds one
  third-party notices file for the package's own bundle, with the BSD-3-Clause text of the
  meta-schema, shipped in the VSIX (with its line in `scripts/package-content-allowlist.txt`) and
  in the embed package.
- **Caches.** The two `WeakMap` caches and the release of every validator of a resolved root
  (`releaseSchemaValidators`, `expandedBranchesByRoot`) keep their behaviour. The shared Ajv
  instance and its strong-reference `_cache` go away; `schemaValidatorCacheSizeForTests` reports
  the number of live entries the module itself holds, so the assertions of
  `schemaValidator.holes.test.ts` and `schemaRegistry.test.ts` keep their intent (a release frees
  what it compiled, a failed compile leaves nothing behind).
- File split, within the 800-line ratchet: `schemaValidator.ts` (caches and the exported
  functions), plus new files for the Ajv-wording layer, for the formats and format-limit keywords
  and for the meta-schema (names are the coder's). Each carries
  `@implements_req SwRS-MDOKFSTUDIO-FMSCHEMA-084` where it produces the behaviour; the marker stays
  on the validator. `src/core` imports no new layer; `just check-browser` still builds the core for
  a browser.

### 2. Dependencies (`package.json`, `package-lock.json`)

Allowed by this CR (constitution, section 5):

- add `@cfworker/json-schema` (current release, 4.1.8 at the time of writing) to `dependencies`;
- move `ajv` from `dependencies` to `devDependencies` (accepted, 02-answers.md): the source no
  longer imports it outside the parity test, and no bundle holds it;
- keep `ajv-formats` in `dependencies`, imported only as `ajv-formats/dist/formats` (that file
  requires nothing, so Ajv is not bundled through it).

`ajv` stays in the production dependency tree, because `ajv-formats` declares it as a dependency
(02-answers.md, critic 8): the claim is that `ajv` leaves the bundles, not the tree. A bundle check
proves it: the esbuild metafiles of the extension bundle and of the embed package list no input
under `node_modules/ajv/`.

CR-609's module allowlist in `test/security/builtPackage.test.ts` loses its entry for the `ajv`
runtime modules, since no host bundle requires them any more; if the new validator makes a host
bundle require a module, that module is named there with its reason, under CR-609's rules (never a
network module).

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

- SwRS-MDOKFSTUDIO-FMSCHEMA-084 (keywords of 2020-12 with formats, every violation reported, and
  the bounded pattern CR-606 adds) and the SwRS whose scenarios quote Ajv's messages
  (FMSCHEMA-023, 024, 026, 035, 041) keep their text: the behaviour does not change. Where a
  "Known issue" names Ajv by name (FMSCHEMA-023, 024), the wording names "the validator" instead,
  with the same quoted message. The SwRS CR-606 adds for the bounded pattern check keeps its text.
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
  question, not a fix in this CR (see "Proof first, and the stop rule").
- A change to CR-606's pattern bound (its value, its means or its warning).
- `.comments.json` threads in the embed, and every other gap of CR-594 to CR-597.
- Performance tuning of validation beyond keeping today's performance KPIs green.
- The Known issues of FMSCHEMA-023 and 024 (the `#/defs/s` fragment): they stay as they are.
- A static eval scan of the engine bundles (Mermaid, draw.io, Excalidraw, PlantUML, Vega, KaTeX):
  scenario 3 of `just ci-embed` checks them in the browser, as CR-597 decided.
- Removing `ajv` from the production dependency tree: `ajv-formats` declares it.

## Evidence

The parity baseline is Ajv as configured at this CR's base, that is after CR-606 and CR-609: the
same options as today plus CR-606's bounded pattern check. Evidence 1 and 2 come first, on the new
validator alone (see "Proof first, and the stop rule").

1. **Parity test** (new, `test/core/frontmatter/`, for example
   `schemaValidatorParity.test.ts`): a corpus of schema and value pairs run through Ajv configured
   exactly as at the base (`ajv/dist/2020.js`, `allErrors: true`, `addUsedSchema: false`,
   `strict: false`, `addFormats`, `x-okf-link`, and CR-606's pattern bound) and through the new
   validator; for each pair, the same valid or not, and the same ordered list of
   `(instancePath, keyword, message, params.missingProperty)`. For an invalid schema, the same
   thrown message. The first run is on the new validator alone; once `schemaValidator.ts` is
   switched, the same test runs through it. The corpus holds:
   - every schema of `test/core/frontmatter/`, of the test fixtures and of the writing skill's
     examples, each with the values those tests use;
   - per keyword of draft 2020-12 that Ajv's 2020 class supports, a passing and a failing value
     (including `prefixItems`, `items`, `contains`/`minContains`/`maxContains`,
     `dependentRequired`, `dependentSchemas`, `propertyNames`, `patternProperties`,
     `additionalProperties`, `unevaluatedProperties`, `unevaluatedItems`, `if`/`then`/`else`,
     `allOf`/`anyOf`/`oneOf`/`not`, `const`, `enum`, `multipleOf`, the numeric, length and count
     limits, local `$ref` and `$defs`, `$dynamicRef`);
   - per format of `fullFormats`, a passing and a failing value of the format's own type (a
     number for `int32`, `int64`, `float` and `double`, a string for the others), and each
     format-limit keyword;
   - the cases the corpus never exercised (02-answers.md, critic 3): a format unknown to both,
     ignored; an unknown keyword, ignored; `x-okf-link`, passing; a `$schema` other than 2020-12;
     `$id` and `$anchor` (a `$ref` to an anchor); the older-draft keywords `definitions` (with a
     `$ref` into it) and `dependencies`, which `strict: false` lets through today;
   - a pattern past CR-606's bound (`^(a+)+$` against a long run of `a` followed by `!`): the same
     "not checked" result on both sides, and the other fields still validated;
   - invalid schemas: an unknown `type` (`type: nope`), a property that is not an object or a
     boolean, a `$ref` that resolves to nothing.
   It guards parity, not the fix: it passes on the base's code by construction. The tests that
   fail on the previous code are the eval-free test below and scenario 3 of `just ci-embed`. To
   show the parity test bites, the PR body shows one run where a deliberately wrong message
   mapping fails it (not committed).
2. **Eval-free in Node** (new unit test): validating every schema of the corpus with
   `globalThis.Function` and `globalThis.eval` replaced by throwing stubs succeeds; on the previous
   code it fails (Ajv calls `new Function`).
3. **Existing tests unchanged in intent**: `okfFrontmatter.test.ts`, `propertiesTable.test.ts`
   (`must match format "uuid"`), `schemaRegistry.test.ts`, `schemaValidator.holes.test.ts`,
   `frontmatterValidate` and `fileLinkAnnotations` tests, CR-606's SEC-08 test, the visual
   scenarios `frontmatter-schema/v08-*` and `v09-*` (screenshots unchanged). An assertion that
   changes says why in the PR.
4. **Eval check** (new test in `test/build/`): `buildChecks` on prepared metafiles and inputs (a
   prepared text, because no shipped file holds the refused case): an unlisted `new Function` in a
   `node_modules/` input fails with its line; the same input listed with the right count passes;
   a wrong count fails; an entry that matches nothing fails. Paired with the real check on the
   shipped package: `npm run package:embed` on the head under test passes, and its output line
   names the inputs of the package bundle scanned. On the previous code (Ajv in the bundle) the
   real check fails on `node_modules/ajv/...`.
5. **No Ajv in the bundles**: the metafile check of section 2, on the extension bundle and the
   embed package built at the head under test; CR-609's `builtPackage.test.ts` passes at the head
   under test without its `ajv` entry.
6. **Meta-schema notices**: the third-party notices file of section 1 is in the VSIX list
   (`just package` content check) and in the embed package built at the head under test, and holds
   the meta-schema's BSD-3-Clause text.
7. **`just ci-embed`** at the head under test: scenario 3 passes with no CSP violation excepted,
   and "scenario 3 (open)" runs without `todo` and passes (badge `data-okf-errors="1"`, no
   "Schema validation failed to run"). Scenario 13 (no CSP) still renders the same.
8. **Sizes**, reported in the PR body, measured, not enforced: the minified and gzipped size of
   the extension bundle and of the embed package's host and worker chunks before and after (from
   the build output and `out/reports/embed/size.json`).
9. **Performance**: the performance KPI jobs (`just ci-perf enforce`, run on a heavy CI run of the
   branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`) stay under their maximums.
10. `just preflight` passes.

Host matrix:

| Host | Policy | Before | After |
| --- | --- | --- | --- |
| VS Code extension | validation in the extension host (Node), no CSP | validated (Ajv, CR-606's pattern bound) | validated, same rows and messages, same pattern bound (parity test) |
| Embed, desktop CSP (no `unsafe-eval`) | `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'` | "Schema validation failed to run" | validated, one error badge (scenario 3) |
| Embed, no CSP (web version) | none | validated (Ajv) | validated, same (scenario 13) |

## Questions for the Chief of Staff

None: the questions of the first version are settled in 02-answers.md ("Settled after the spec",
2026-12-12), and the eight points of the spec critic in "Settled after the spec critic"
(2026-12-12).
