# Investigation, CR-612 (read only; worktree untouched)

Probes (kept for the coder): `work/scratch/probe1.cjs`, `probe2.cjs`, `probe3.cjs`; the unpacked
`@cfworker/json-schema@4.1.8` is in `work/scratch/cfw/`. They load Ajv 8.20.0 and ajv-formats 3.0.1 from the main
checkout's `node_modules` and cfworker's CommonJS build, and print both results side by side.

## 1. Headline: the "thin layer" premise does not hold, the stop rule will fire

I ran about 40 schema/value pairs through Ajv (as configured at the base) and through cfworker 4.1.8
(`Validator(schema, "2020-12", false)`). cfworker is eval-free and sound, but it cannot be made to give Ajv's
results by post-processing its output. Measured, not guessed:

| Gap | Evidence | Can a layer over the unmodified library close it? |
| --- | --- | --- |
| `$dynamicRef` / `$dynamicAnchor` not implemented (grep of the sources: only `$anchor`, `$recursiveRef`) | `{$dynamicAnchor,items:{$dynamicRef}}` with `c:[{v:"bad"}]`: Ajv `/c/0/v type`, cfworker valid | No: it is silently ignored, so a schema that fails in Ajv passes |
| The 2020-12 meta-schema itself relies on `$dynamicRef`, so the "schema is invalid" check does not recurse | probe3: `{properties:{a:{type:"foo"}}}`, `{properties:{a:3}}` and `{items:{items:{minLength:-1}}}` are all reported valid against the official meta-schema; only a top-level `type:"foo"` is caught | No: the nested invalid schemas SwRS FMSCHEMA-023 S8, 024, 026 and visual `v08`/`v09` rely on would no longer fail |
| Formats are a closed built-in table (`format.ts`), no registry | `int32` (99999999999), `int64`, `float`, `double`, `byte`, `password`, `iso-time`, `iso-date-time`, `binary`: cfworker accepts them all, Ajv rejects the bad ones | No: nothing to register `fullFormats` into |
| `formatMinimum`, `formatMaximum`, `formatExclusive*` unknown | `{format:"date",formatMinimum:"2020-01-01"}` with `2019-01-01`: Ajv `formatMinimum`, cfworker valid | Only by walking schema and value in step with the library (see below) |
| `multipleOf: 0.1` with `0.3` | Ajv invalid (float division), cfworker valid (exact decimal arithmetic via BigInt) | No. A real behaviour difference where Ajv is the odd one; widening, not narrowing, but still a difference for the owner |
| `pattern`/`patternProperties` run `new RegExp(p, "u")` inside `validate.ts` (lines 721, 1183), not injectable | CR-606's `boundedRegExp` (`code.regExp` of Ajv) cannot be plugged in | Only by swapping `globalThis.RegExp` for the duration of one synchronous `validate` call, or by a copy of the library |
| Error shape | Ajv: one flat error per failing keyword, no wrapper, Ajv's order (e.g. `required`, `additionalProperties`, then `properties`; `contains` branch errors before `contains`; `anyOf` branch errors before `anyOf`; `if` error after `then` errors). cfworker: `properties`/`items`/`$ref`/`patternProperties` wrapper errors, its own order, `anyOf` first | Reorderable if the layer reproduces Ajv's keyword order per schema node; no `params` (`missingProperty` has to be re-derived from the schema) |
| Wording | `must NOT have fewer than 3 characters`, `must be <= 5`, `must match pattern "..."`, `must match "then" schema`, `must contain at least 2 and no more than 3 valid item(s)`, `must have property y when property x is present`, `must be string,null`, `must NOT have more than 2 items` (cfworker reports `items:false` as `false` at `#/2`) ... | The message needs the schema value: read from `keywordLocation`, which goes **through** `$ref` segments (`#/properties/a/$ref/type`), so the layer needs its own `$ref` resolution. Doable, but not thin |
| Invalid-schema messages | Ajv: `schema is invalid: data/properties/a must be object,boolean` repeated 8 times for `{properties:{a:3}}`; `can't resolve reference #/$defs/missing from id #` at compile, even for a ref no value reaches; a `$schema` of draft-07 or draft-04: `no schema with key or ref "http://json-schema.org/draft-07/schema#"`; a `$id` of `urn:x`: `URN without nid cannot be serialized`. cfworker: no meta check, `$ref` error thrown lazily and in other words, draft-07/04 `$schema` accepted and applied | Needs a bespoke meta-validator with Ajv's exact error multiplicity (the 8 copies come from Ajv's `$dynamicRef` + `anyOf` structure): not obtainable from cfworker's output |
| Unknown `format` | both accept the value; Ajv prints `unknown format "zzz" ignored in schema at path ...` with `console.warn` (twice in the probe, `strict:false` does not silence it); cfworker prints nothing | n/a: the console noise of today stays only if the layer reproduces it; the coder decides, the parity test cannot see it |

So the CR's own section 1 ("a thin layer around it") cannot meet its own parity bar. Three keyword families
(formats, `formatMin*`, regex engine) need a hook inside the walk; `$dynamicRef`, the meta-check and `multipleOf`
need the library to change. The spec's stop rule ("a keyword Ajv supports that is in cfworker's list of unsupported
cases", "the layer cannot close it") is met on the first parity run.

### Options for the owner (the question only the owner can answer)

- **A. Own interpreter in `src/core/frontmatter/`**, started from cfworker's MIT `validate.ts`/`dereference.ts`
  (about 1 450 lines in total, MIT, one third-party notice), edited to emit Ajv-shaped errors in Ajv's order
  directly, with the injectable regex engine, the `fullFormats` table, `formatMin*`, `$dynamicRef`, Ajv's `multipleOf`
  test and a meta-schema check written to give Ajv's messages. Exact parity is reachable and checked by the parity
  test; costs several files (to stay under 800 lines each) and a bigger review. No `@cfworker/json-schema`
  dependency then (package.json section 2 of the spec changes).
- **B. Keep the spec as written**: the coder runs the proof-first corpus, stops, and lists the differences above
  for the owner. Cheap, certain to stop, and the owner then picks A or C.
- **C. Accept a documented list of differences** (no `$dynamicRef`, no format `int32`... , `multipleOf` exact,
  shallower invalid-schema check). Narrows what an author can write (the meta-check and `$dynamicRef` in
  particular), which the Chief of Staff's rule sends back to the owner: not recommended.

My recommendation: A, or B immediately followed by A. Whichever is chosen, the order of work in the spec stands:
corpus and eval-free run first, switch `schemaValidator.ts` only when green.

## 2. Files and entry points

- `src/core/frontmatter/schemaValidator.ts` (98 lines): the whole Ajv surface (shared instance, two `WeakMap`
  caches, `compileOrForget`, `releaseSchemaValidators`, `schemaValidatorCacheSizeForTests` reading Ajv's private
  `_cache`). Only importer of `ajv` and `ajv-formats` (`import addFormats from "ajv-formats"` is the whole
  package; the CR wants `ajv-formats/dist/formats`, which has no `exports` field and no `require`, so the subpath
  works).
- Readers: `okfFrontmatter.ts` ~632-690 (`errors`: `instancePath`, `keyword`, `message`, `params.missingProperty`;
  catch around `getCachedValidator` writes "Schema validation failed to run: ..."), `frontmatterValidate.ts` and
  `fileLinkAnnotations.ts` (boolean only), `schemaRegistry.ts` (release). `instancePath` is a JSON pointer
  (`/a/b`), cfworker's `instanceLocation` is `#/a/b`: the layer must convert and unescape.
- `src/core/frontmatter/patternGuard.ts`: `boundedRegExp(pattern, flags)` (flags `"u"`, as Ajv's default),
  `takeUncheckedPatterns`, `unsafePatternReason`, `MAX_PATTERN_VALUE_LENGTH`; `okfFrontmatter.ts` calls
  `takeUncheckedPatterns()` around `validate(...)` and shows the warning. A refused `patternProperties` key matches
  every property (so its sub-schema applies to all), a refused or over-long `pattern` passes; a pre-pass rewrite of
  the schema cannot reproduce the lazy, per-value recording of the warning.
- Ajv compile-time vs run-time: Ajv throws at `compile`; the new validator must throw at `getCachedValidator` too
  (eager meta-check and eager `$ref` resolution), because `compileOrForget` and `okfFrontmatter.ts` depend on it.
- `scripts/embed-package.mjs`: `ownSources` (line 245, `src/` only), `buildChecks` (251, patterns `eval(` and
  `new Function`), print line at 327, `bundledPackages`/`thirdPartyNotices` (THIRD-PARTY-NOTICES.md). New
  `scripts/embed-eval-allowlist.json`. `test/build/embedPackageChecks.test.ts` is the home of Evidence 4
  (it already `require`s `buildChecks`; its `noInputs` metafile helper and `folderWith` fit).
- `test/security/networkScan.ts` line 28 `ALLOWED_PREFIXES` (`"ajv/dist/runtime/"`) and
  `test/security/networkScan.test.ts` line 52 (uses `require("ajv/dist/runtime/equal")` as the allowed example):
  drop the Ajv prefix and change that example (keep `"ajv-formats/dist/formats"` only if a bundle still requires it,
  which esbuild inlines: check). `test/security/builtPackage.test.ts` has no Ajv entry of its own.
- `test/embed/rendering.test.ts`: `AJV_EVAL` (line 17), its filter (73-74), and the `todo:` test (83-90); both
  tests carry `@tests_req` markers to keep or add (TRUST-101, DIAG-144, LIFE-213/214/215, CORE-102, MYST-103).
- Docs: `docs/embed/README.md` ~127-134 "Known limit: schema validation under a policy without `'unsafe-eval'`" (the
  whole paragraph goes); `CHANGELOG.md` (Unreleased, one `fix`/`feature` line naming the PR); requirements
  `FMSCHEMA-023` and `-024` "Known issue" lines (replace "Ajv refuses" by "the validator refuses"), `FMSCHEMA-084`
  (`implemented_in_files` and the new files), `LIFE-215` (CR-597's SwRS "render every engine without unsafe-eval")
  is the natural place for the new scenario, else `okfreq new` in `trust-security`; `requirements/tiers/log.md`.
  `docs/demo-video/clips/okf-schema-bundle-frontmatter/clip.md:112` says "ajv validation" in prose (leave, or say
  "schema validation").
- Tests that pin Ajv internals: `schemaRegistry.test.ts` (comment line 15, name of test 54, "pre-loads its 2020-12
  meta-schemas" baseline), `schemaValidator.holes.test.ts` (`base + 2`, `base + 1`, `base` after release and after a
  failed compile). With `WeakMap`s there is no size: `schemaValidatorCacheSizeForTests` needs a counter or a
  strongly held `Set` of entries that `releaseSchemaValidators` and a failed compile update. A strong `Set` would
  keep today's leak shape; a counter does not show a collected entry. State the choice in the PR.
- `package.json` line 499-500 (`ajv` to `devDependencies`, add the new dependency if A is not chosen), lock file,
  `.vscodeignore` (a root `THIRD-PARTY-NOTICES.md` for the VSIX needs an un-ignore line and a line
  `extension/THIRD-PARTY-NOTICES.md` in `scripts/package-content-allowlist.txt`, which today holds
  `extension/LICENSE.txt` only).

## 3. Smallest change, and corrections to the spec

Smallest change that meets the specification as written = section 1 to 6 of the spec, but only after the owner's
choice in section 1 above. Corrections found while reading the code:

- Spec says the package ships no third-party notices for its own bundle: **it does**.
  `scripts/embed-package.mjs` writes `THIRD-PARTY-NOTICES.md` from `bundledPackages([result.metafile])` and
  fails when a bundled package has no licence text, so `@cfworker/json-schema` (if kept) lands there by itself. What
  is missing is only the BSD-3-Clause text of the meta-schema (not an npm package, so not in that list) and the
  same notice for the VSIX, which carries nothing but `LICENSE.txt` although `extension.js` bundles many
  dependencies. Adding a VSIX notices file is scope growth the spec already accepts; keep it to what the CR adds.
- "No Ajv input in the extension bundle" cannot be read from a metafile today: `esbuild.mjs` builds the extension
  and render worker without `metafile: true`. The test of Evidence 5 must run its own `build({...extensionBundleOptions(), metafile: true, write: false})`
  (`scripts/page-bundle.mjs`) and the web host build of `scripts/web-host-bundle.mjs`; `check-browser-build.mjs`
  also bundles the core for a browser, which is the cheap way to see the inputs.
- The 800-line ratchet applies to `src/` (constitution 1): own-interpreter option A needs the split from the start.
- `ajv` stays reachable through `ajv-formats` in the production tree (spec point 8, accepted); `ajv-formats/dist/formats`
  does not import it, but its types do (`import type` only; check `tsc` and `just check-browser`).

## 4. Risks

- Global `RegExp` swap (if cfworker is kept): synchronous only, restore in `finally`, use the saved original inside
  the replacement; the extension host is shared with other extensions, but JavaScript is single-threaded and no
  other code runs inside the swap. Still a global patch: name it and test that `RegExp` is restored after a throw.
- Flags: `boundedRegExp(pattern, "u")`; cfworker also calls `new RegExp(str, "u")` for `format: "regex"` (construction
  only, no match): keep it working through the swap.
- Eval-free scan false positives: `Function(` without `new` matches `.Function(` in many libraries, `eval(` in
  comments, `Function("return this")` in `js-yaml`-class shims; expect the allowlist to have entries from the real
  inputs (js-yaml, myst, unified, the vendored shim `scripts/js-yaml-shim.mjs`). The coder must run
  `npm run package:embed` early to list them; "no entry for the validator" is the rule.
- Performance KPIs (`just ci-perf`): cfworker has no code generation, validation is an interpretation walk with an
  `evaluated` object per node; the current analysis runs on every edit. Measure on a large frontmatter.
- `$ref` handling: cfworker resolves against a fake base `https://github.com/cfworker` and throws late; `schemaRegistry.ts`
  already inlines file references, but `#/$defs/...` and `#/definitions/...` (older draft keyword, Ajv resolves it)
  must keep working (probe: both work in cfworker, with `definitions` passing the probe).
- `unevaluatedProperties`/`Items` messages differ in count (Ajv: `must NOT have unevaluated properties` once; cfworker
  one error per property).

## 5. Search for derived values (old value = "Ajv", `ajv`, `_cache`, `AJV_EVAL`, `new Function`)

Hits to update or deliberately leave: listed in section 2 (`patternGuard.ts` header comments, `okfFrontmatter.ts:659`
comment and variable name `ajvError`, `schemaRegistry.test.ts`, `networkScan.*`, `rendering.test.ts`, `embed/README.md`,
FMSCHEMA-023/024, `clip.md`). No other file measures from Ajv's size; `docs/embed/api.d.ts` untouched. The `src/page/`
bundles (preview runtime) do not import `schemaValidator`: checked by search, only `src/core/frontmatter` does.

## 6. Questions only the owner can answer

1. A, B or C of section 1 (an own interpreter derived from cfworker, or stop and list, or accept the differences).
2. If `multipleOf` stays exact (cfworker) or follows Ajv's float result (`0.3` against `0.1` is invalid in Ajv today).
3. Whether the VSIX should get its own third-party notices file in this CR, or only the embed package.

## 7. Evidence plan

Kind: internal replacement of a validator, with one visible effect in the embed under a CSP.

- Before/after of the red row: `just ci-embed` (job `embed`) saves `session.shot("properties table validated")`
  (`test/embed/sampleHarness`); capture it at the base (row "Schema validation failed to run: ... 'unsafe-eval'",
  console violation) and at the head (one error, badge `data-okf-errors="1"`). Technique: the project's e2e
  environment (Playwright Chromium via the sample application), per the PR guideline "Screenshots in the PR"
  (raw images pushed to the `-assets` branch). Screenshots must show no username or home folder (floor 8).
- Parity: output of the parity test (counts of pairs, per keyword, per format), plus the one deliberate failure run
  required by the spec (message mapping broken, not committed), as a log.
- Eval-free in Node: the unit test run at the base (fails on `new Function`) and at the head (passes), as logs.
- Eval check: `npm run package:embed` output line at the head (inputs scanned, entries listed) and the failing run
  at the base on `node_modules/ajv/...`; `buildChecks` unit test output.
- No Ajv in the bundles: the metafile test output for the extension bundle and the embed package.
- Sizes: before/after table from the build output and `out/reports/embed/size.json` (minified and gzipped).
- Existing visual scenarios `frontmatter-schema/v08-*` and `v09-*`: screenshots unchanged (compare, do not
  re-record).
- Heavy CI run of the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`) for `perf` and `embed`.
- Cannot be shown: the extension's behaviour for every schema users may write (only the corpus is proved);
  performance outside the KPI jobs.
