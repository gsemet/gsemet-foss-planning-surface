# CR-762 verification (normal pass, PR #930)

Result: VERIFIED
Head: 4014151a48398b20780614cfdd71baa11667e29c
open: none
Noted, not failed: Driver decision against one spec row; head is one commit behind origin/main; one older SwRS sentence (see Notes).

## Method

All claims judged at 4014151a4, base e1b587186. The core of each tree (`src`) was bundled with esbuild (`verifier/build.cjs`) and run by `verifier/probe.cjs` on schema bundles and documents written to disk: 48 cases through `analyzeFrontmatterWithLinks` and `renderPropertiesTable`, with the real Node file adapters. `verifier/show.cjs` prints base beside head. No VS Code window, no browser, no test suite run.

Output: `verifier/evidence/probe-before-after.txt` (every case), `verifier/evidence/table-before-after.txt` (table rows), `verifier/evidence/requirements-lint.log`.

## Claims

C1 verified at 4014151a4. Cases `C1-bad`, `C1-good`, `C1-enum-link`.
- base: `extra<unknown>`, one red row "schema is invalid: data/properties/extra must be object,boolean..."
- head: `extra<number "A count.">[must be integer]`, no red row; value 3 gives no issue; an enum definition gives its allowed values; a definition with `x-okf-link` gives a link with status valid.
- rendered row: base `extra(unknown) | hello |` then the red row; head `extra(number) | hello | A count.`

C2 verified at 4014151a4. Cases `C2-whole-last`, `C2-whole-first` (two definitions, one used twice, and the whole file).
- base: red row in both orders.
- head: in both orders `a`, `c` "must be integer", `b` "must be boolean", `w` "must be integer", no red row.

C3 verified at 4014151a4. Case `C3-escapes`: base red row; head `~1`, `~0`, `%20` each select their definition ("must be integer", "must be boolean", "must be number").

C4 verified at 4014151a4. Cases `C4-*`.
- missing, `constructor`, `%zz`, each also with a main-schema definition of the same name: schema found, fields listed, one red row "can't resolve reference missing-definition:...", no exception, the main definition not used.
- a definition leading back to itself (by file name, by `#/`, directly, through a second definition): analysis ends, one red row "can't resolve reference #/$defs/x from id #".

C5 verified at 4014151a4.
- probe, head identical to base: form without slash used once, cycle, whole file twice, missing file (with and without fragment), refused reference (warning row kept), `$ref` with a sibling keyword. Several references without the slash now all work (`C5-noslash-many`: base red row, head three checked fields), as the spec row says.
- `git diff e1b587186 4014151a4 -- test`: the only removed lines belong to the one test that asserted bug 1; the "relative references" test keeps its assertions.
- they pass: CI `static-unit` and `static-windows-unit` pass at this head (`gh pr checks 930`).

C6 verified at 4014151a4. Cases `C6-all`, `C6-absent`, `C6-mapping`, listed order name, __proto__, constructor, toString.
- base: tooltip lines name, constructor, toString; excerpt `nv; cv; tv`.
- head: tooltip lines name, __proto__: pv, constructor, toString; excerpt `nv; pv; cv; tv`.
- `__proto__` absent or a mapping: left out, same as base.

C7 verified at 4014151a4. `just requirements-lint` run here (the CR changes what it checks): exit 0, "757 requirements, 0 errors, 44 warnings", none on FM-007 or FM-016; "3404 scenarios tested". Read the FM-007 and FM-016 diffs: S4 states the fixed result, S3 and S4 cover `#/` inside the other file, the JSON pointer known issue is gone, the second-reference one is limited to a whole file, the self-reference one is added, verification notes updated; FM-016 S2 has the `__proto__` row; dated log entry present. Probe rows agree, also `C7-below-id`, `C7-nested-id`, `C7-hash-and-name`.

C8 verified at 4014151a4. Gate log `work/gates/check-4014151.log`, first line "check: format passed (0.8 s)", last "check: passed"; Driver's note "before first push at 4014151: just check: pass" (`handoff CR-762`). `gh pr checks 930`: every check that ran passes (report and checks included); acceptance, integration, perf, stress, toc-loop and release jobs are skipped on a pull request.

C9 verified at 4014151a4. Cases `C9-*`: base.yaml's `y` is an integer, the main schema's own `y` a boolean.
- by definition, whole file, third file (definition and whole), root `$id`, whole file that is the whole schema; with and without a main `y`: head "must be integer" everywhere. Base: red row, or the main `y` applied ("must be boolean").
- base.yaml without `y`, main with `y`: red row for a definition, a whole file and a root `$id` file.

C10 verified at 4014151a4. Cases `C10-main-pointer`, `C10-main-pointer-whole`: head checks `m` against the main `y` ("must be boolean") and `extra` against base.yaml's `y` ("must be integer").

C11 verified at 4014151a4. `gh pr view 930 --json body`, under "Known gaps": "No limit on definitions that multiply (`src/core/frontmatter/okfFrontmatter.ts`, `resolveSchemaRefs`)."

## Notes

- Spec table row 4 ("replaced by the definition") is not met for a file that is the whole schema, or used whole with its own `$id`: the reference stays as written. Driver's decision, stated in the PR body and in FM-007 S3. Values are checked (C9); case `C9-whole-is-schema` gives the same output as base.
- origin/main is now 8ac1a7054 (Vega update), one commit past this head's base; both change `CHANGELOG.md`. C8 is judged at 4014151a4; a rebase makes the CI result stale.
- Older than this CR, not a claim: one known-issue sentence of `SwRS-MDOKFSTUDIO-FM-007` (second reference to a whole file) states an outcome the shipped validator does not give (`src/core/frontmatter/jsonSchema`, reference to the schema root). Same on base.
- PR description not judged (full pass). No images. No background task started.
