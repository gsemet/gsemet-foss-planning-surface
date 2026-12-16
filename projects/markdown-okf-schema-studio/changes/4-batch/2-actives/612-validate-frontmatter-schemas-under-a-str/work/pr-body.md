## Summary

A web page that embeds the Studio under a strict Content Security Policy (no `unsafe-eval`, for example `script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval'`) used to show the red row "Schema validation failed to run: Evaluating a string as JavaScript violates ... 'unsafe-eval'" for every document with a frontmatter schema. Ajv, the JSON Schema library the Studio used until now, builds each validator with `new Function`.

The frontmatter is now validated by the project's own interpreter of JSON Schema draft 2020-12, which builds no code at run time. Its keyword code derives from the MIT-licensed code of Ajv, and one helper from `@cfworker/json-schema`; the notices are in `THIRD-PARTY-NOTICES.md`. The VS Code extension and the embed share it and give the same rows, messages and badge as before.

## Deliverables

- **The embed validates under the policy.** The sample document under the desktop application's policy shows one error in the badge instead of the red "failed to run" row. The `embed` job of the heavy CI run at `e2a7c28` (run 49710215476) runs the embed rendering test of the validation under the policy ("the properties are validated against the schema under the CSP") and it passes, with no test skipped. No before/after screenshots were captured (see Known gaps).
- **One validator for both hosts.** `schemaValidator.ts` keeps its exported functions, its caches and the shape of `errors`; only the engine behind it changes.

```mermaid
flowchart LR
  OF[okfFrontmatter] --> SV[schemaValidator.ts]
  SV --> JS[jsonSchema/ interpreter]
  JS --> PG[patternGuard boundedRegExp]
  JS --> FM[ajv-formats/dist/formats]
```

- **The embed package refuses eval.** `scripts/embed-package.mjs` now scans the inputs under `src/` and `node_modules/` of the host bundle and of the render worker for `eval(`, `new Function` and `Function(`. A hit must be listed with its count and the reason it never runs in `scripts/embed-eval-allowlist.json` (5 entries, all false positives: a comment and TextMate grammar text; none on the validation path).
- **Third-party notices.** A new `THIRD-PARTY-NOTICES.md` carries the licences of the code and data the interpreter derives from. It is shipped in the VSIX and appended to the embed package's notices.

## Changes

- `src/core/frontmatter/jsonSchema/`: the interpreter, split in files of at most 800 lines. It follows Ajv's observable behaviour: flat errors in Ajv's order, all errors reported, Ajv's messages and `params.missingProperty`, `$dynamicRef`, `$async`, format limits, `nullable`, `dependencies`, Ajv's errors for invalid schemas (checked against the official 2020-12 meta-schema, committed in the folder). Patterns run only through `boundedRegExp`; formats are `ajv-formats`' table, which generates no code. Reference resolution follows Ajv's own (a port of `getSchemaRefs`, `addRef` and `json-schema-traverse`), so the resolution and its error texts are identical.
- `schemaValidator.ts` is switched to the interpreter, with its own type for a validator and its own count of live entries for `schemaValidatorCacheSizeForTests`.
- `ajv` moves to `devDependencies` (only the parity test imports it). `test/security/networkScan.ts` no longer allows `ajv/dist/runtime/`.
- The embed rendering test of the validation under the policy is turned on: no `todo`, no policy violation tolerated.
- Requirements: `SwRS-MDOKFSTUDIO-LIFE-215` (S1, S3, a new S4 for the eval check), the wording of `FMSCHEMA-023`/`-024`; `docs/embed/README.md` loses its known limit.

## Impacts

- **Embed under a strict policy:** schemas are validated; before, the properties table showed the red row; shown by the CI log of the embed rendering test, not by screenshots.
- **VS Code extension:** no visual change; the same rows and messages, proved by the parity test below.
- The one difference from Ajv, accepted: Ajv prints the console warning `unknown format "x" ignored in schema at path ...` when it builds a validator; the interpreter prints nothing.
- Performance: `just ci-perf` passes with all its KPIs within their maximums on the heavy CI run at `e2a7c28`. Bundle sizes are not measured, see Known gaps.

## Blast radius

Grade: **2**. Every frontmatter schema of the extension and the embed now runs through new code, and the embed package build gets a new check. The parity test (a corpus of the schemas of the unit tests, the repository's fixtures and one case per keyword, format and format limit, plus seeded random cases) guards the equality with Ajv. Rollback: `git revert` restores Ajv, the dependency position and the checks together.

## Known gaps

- Parity is proved on the corpus, not for every schema; a schema outside it can differ.
- The minified and gzipped sizes of the extension bundle and of the embed package chunks, before and after, are not measured in this PR.
- No before/after screenshots of the properties table under the policy were captured; the proof is the embed rendering test in CI.
- That the new tests fail on the previous code, and the corpus size, were not demonstrated in this PR.
- A rejected promise of a `$async: true` schema is not handled, as Ajv does not today.

<details>
<summary>Details</summary>

## Human decisions

- The validator is the project's own interpreter, derived mainly from the code of Ajv (and `@cfworker/json-schema` for one helper), with exact parity to Ajv, shared by the extension and the embed.
- `multipleOf` keeps Ajv's float division (`0.3` is not a multiple of `0.1`): parity is the bar.
- The VSIX gets its own `THIRD-PARTY-NOTICES.md`.
- The reference resolution stays a port of Ajv's, with the Ajv and `json-schema-traverse` MIT notices added next to the `@cfworker/json-schema` and meta-schema ones.

## Autonomous decisions

- `ajv-formats`' table is inlined by the bundler; `ALLOWED_PREFIXES` of the network check therefore keeps only `./lazy/`.
- The eval scan skips the prebuilt page runtime and engine bundles, as the scope says.

## Test plan

- [x] New or changed tests: parity (corpus, repository schemas, seeded random cases), eval-free run with `Function` and `eval` stubbed to throw, eval-check cases, no Ajv in the bundles, the embed rendering test under the policy
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one line under `## Unreleased`, naming PR #711
- [x] Local gates: `just check` and `just security-scan` pass at `8e9ea33` (unit step: 6981 pass, 0 fail, 17 skipped); at `8e37e18` the unit step hung once under machine load and passed alone; parity fuzz at 5000 for 10 seeds
- [x] Review: approved at `8e9ea33` (the licence notice text, reviewed on top of `e2a7c28`; the security-scan fix and the changelog line approved at `8e37e18` plus the diff; earlier code approved at `abe058d`, carried over the rebase)
- [x] Verified at `8e9ea33`
- [x] CI green at `8e9ea33` (light jobs; heavy run 49710215476 green at `e2a7c28`, only notice text changed since)

</details>

## Internal references

- CR-612, batch 15 (stacked after CR-597, CR-606 and CR-609, all merged).
