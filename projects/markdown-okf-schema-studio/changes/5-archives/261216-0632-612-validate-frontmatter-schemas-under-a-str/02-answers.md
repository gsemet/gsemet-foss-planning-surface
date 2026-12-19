# Answers

## Request (2026-12-12), from the Driver of CR-597 through the Foreman

- The sample application under the desktop CSP shows "Schema validation failed to run": Ajv builds its validator with `new Function`. The full finding is in `intake/request.md`.

## Settled by the Chief of Staff (2026-12-12)

- Order: after CR-597, before the release CR (CR-611). CR-597 keeps its CSP scenario as `todo:` until this CR turns it on.
- The VS Code extension must keep its behaviour: same results for every schema it accepts. The choice of an eval-free validator (or another way) is the specification's to propose with its bundle size and any difference in supported keywords; a difference that narrows what an author can write is a question for the owner, not a quiet loss.
- The "no unsafe-eval" check must also cover what the embed bundle pulls from `node_modules`.

## Settled after the spec (2026-12-12)

- One validator in both hosts: accepted. Two validators that can disagree are worse than one change, and the parity corpus against Ajv, with the stop rule (the CR lists the cases it cannot match for the owner and ships no difference), guards the extension.
- `ajv` stays a development dependency used only by the parity test: accepted.
- The extended "no eval" scan covers the package's own bundle with the `node_modules` it pulls in, not the engine bundles (Mermaid, draw.io, Excalidraw, PlantUML, Vega, KaTeX): they stay with the browser check of scenario 3, as CR-597 decided. The allowlist stays for occurrences that never run, nothing on the validation path.

## Settled after the spec critic (2026-12-12)

- Order (replaces "after CR-597" above): this CR waits for CR-609, the last CR before the release, so it comes after CR-606 and CR-609 and before CR-611. It therefore carries the pattern bound of CR-606 (SEC-08, same `schemaValidator.ts`, same FMSCHEMA-084) and the parity baseline, and it drops or updates the allowlist entry of CR-609 that names the `ajv` runtime modules (critic 5 and 6).
- Proof first (critic 1): the CR's first evidence is the parity corpus plus the eval-free run on the new validator alone; if differences appear, it stops there with the list for the owner before any other section is built.
- Meta-schema (critic 2): name the source of the 2020-12 meta-schema the validator uses and its licence line in the third-party notices, compatible with the check that no bundle input comes from `node_modules/ajv/`.
- Corpus (critic 3): add the cases the corpus never exercised: an unknown format ignored, an unknown keyword ignored, `x-okf-link` passing, a `$schema` other than 2020-12, `$id` and `$anchor`, and the older-draft keywords `definitions` and `dependencies` that `strict: false` lets through today.
- Formats (critic 4): "per format of `fullFormats`, a passing and a failing value of the format's own type"; section 1 notes that `int32`, `int64`, `float` and `double` apply to numbers.
- Readers (critic 7): `okfFrontmatter.ts` is the only reader of `errors`; `frontmatterValidate.ts` and `fileLinkAnnotations.ts` read the boolean only.
- Production tree (critic 8): `ajv` leaves the bundles (metafile check), not the production dependency tree, because `ajv-formats` declares it.

## Settled after the stop (owner, 2026-12-15)

- Option A: an own eval-free validator, derived from the MIT sources of `@cfworker/json-schema`, with exact parity to Ajv on the parity corpus. Option B (stop and list differences) and C (accept differences) are not taken.
- Decided by the Chief of Staff (routine gaps, recommended): `multipleOf` follows Ajv's float result (parity is the bar); the VSIX gets its own third-party notices file for the MIT sources it derives from.
- The specification is rewritten for option A: the stop rule stays (the parity corpus first), but the validator it tests is the own interpreter, not cfworker behind a thin layer.

## Spec critic corrections, decided by the Chief of Staff (routine, recommended), 2026-12-15

1. The "no eval" scan covers the host bundle and the render worker, each from its own build's inputs (`src/` and `node_modules/`). The page runtime and the engines stay with the browser check of scenario 3. Evidence 5 adds the browser worker build. The text of section 5 stops saying "every input" and says which builds.
2. Section 7 names the SwRS scenario (new, or added to an existing SwRS) that states the build's eval check and its allowlist, with `@implements_req` on `buildChecks` and `@tests_req` on the tests of Evidence 4.
3. The console warning `unknown format "x" ignored in schema at path ...` is not reproduced: the new validator prints nothing; it is listed as the one accepted difference and the pull request says so.
4. Add to the "References" row and to the corpus: a `$id` of `urn:x` (Ajv throws `URN without nid cannot be serialized`), an absolute-URI `$id` with a `$ref` relative to it, and a missing reference under such an `$id` (the resolved text appears in the message).
5. Section 1 and 4 say the BSD-3-Clause text is the `LICENSE` file of `json-schema-org/json-schema-spec` at a named commit of `main`; the pinned meta-schema commit carries only the README sentence "licensed under the AFL or BSD license".
