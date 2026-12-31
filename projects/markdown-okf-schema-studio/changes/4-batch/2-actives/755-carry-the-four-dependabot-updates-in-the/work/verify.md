# CR-755 verification

Result: NOT VERIFIED
Head: 8da72d76b8532e4eea5c5ee6cbd250cc1a9f21c5
failed: C1: #917 as it stands proposes vega 6.4.6 and vega-interpreter 2.3.6; the PR carries 6.4.5 and 2.3.5, not named as left out
C2, C3, C4: proven
open: C1

## C1: each bump of #915, #916, #917, #918 is in the diff or named as left out

C1 FAILED, judged at 8da72d76b8532e4eea5c5ee6cbd250cc1a9f21c5.

Command: `gh pr diff 915|916|917|918` against `git diff origin/main...HEAD`, then `python -I verifier/lockcmp.py` (lock versions of each Dependabot head against the PR head). Output in `verifier/evidence/c1-lockcmp.txt` and `verifier/evidence/c1-pr917.txt`.

- #915 (head f3f4e05): vite 8.4.6 in `examples/embed-vite/package.json`; 19 of 19 lock version changes identical. Carried.
- #916: `softprops/action-gh-release` at 4b16ca36ffa01f3b44351ceb81325d21f48602d5 (v3.1.1) in `release.yml`. Carried.
- #918 (head 3da1631): plugin-scanner 3.63.0 in `pyproject.toml`; 4 of 4 `uv.lock` version changes identical (commitizen 4.21.2 among them). Carried.
- #917 (head 79c8a19): katex 0.19.4, ajv 8.21.0, @stryker-mutator/core 10.3.0 carried. **Not carried**: 12 of 41 lock version changes are identical, 29 differ, all vega packages:

```
#917 package.json:  "vega": "6.4.6"   "vega-interpreter": "2.3.6"
PR head:            "vega": "6.4.5"   "vega-interpreter": "2.3.5"
DIFFERS node_modules/vega: base 6.4.4 dependabot 6.4.6 head 6.4.5
DIFFERS node_modules/vega-interpreter: base 2.3.4 dependabot 2.3.6 head 2.3.5
(and 27 vega-* sub-packages, each one patch behind #917)
```

Why: #917 was force-pushed at 2026-12-31T10:50:37Z, after round 1 took its lock (09:40Z to 10:04Z) and before PR #921 was opened (11:02:54Z). vega 6.4.6 and vega-interpreter 2.3.6 are on npm since 2026-12-28. Closing #917 as superseded would drop them.

To fix: carry vega 6.4.6 and vega-interpreter 2.3.6 (lock, CHANGELOG line that names 6.4.5 and 2.3.5), or name them as left out with the reason.

## C2: `just check` passes and the pull request CI is green

C2 PROVEN, CI judged at 8da72d76b8532e4eea5c5ee6cbd250cc1a9f21c5; local `just check` at a87ede4cbfba7768fb4bc50ae623a96dabd148a8 (before the rebase onto main), not repeated.

- `gh pr checks 921`: 18 pass, 10 skipping (main-only or heavy jobs), 0 fail; the run's `head_sha` is 8da72d7, conclusion success, attempt 1. Output in `verifier/evidence/c2-checks.txt`.
- Driver's note: `before first push at a87ede4: just check: pass`. The worktree's `out/reports/check/unit.log` (written before that note) reads `tests 9734, pass 9630, fail 0, skipped 103, todo 1`.
- No long gate is configured in `chantier.yaml`; none run here. No check or suite run by this pass beyond the new test file of C3.

## C3: the frontmatter fix, by the preview's own flow

C3 PROVEN, judged at 8da72d76b8532e4eea5c5ee6cbd250cc1a9f21c5.

Head compiled here (`npm run compile`, exit 0). Base: an esbuild bundle of origin/main (dc84f38) sources in scratch. `node verifier/probe.js` writes a `_schema/` YAML file and a document per row and calls `analyzeFrontmatter` (the preview's analysis), and `parseSchemaText` + `resolveSchemaRefs` + `validateWithCachedValidator`. Full output: `verifier/evidence/c3-rows.txt`.

| Row of the PR table | base (dc84f38) | head |
|---|---|---|
| `unevaluatedProperties`, field `constructor` (control `zzz`: error on both) | 0 errors | must NOT have unevaluated properties |
| `const` / `enum`, value with field `toString` | `a.toString is not a function` | equal to constant / allowed values error |
| `uniqueItems`, `__proto__` twice | 0 errors | duplicate items |
| `not` + `$dynamicRef` + `const`, value the const does not name | `b` refused | 0 errors |
| same, value the const names | refused | refused |
| `required: [constructor]`, not written | 0 errors (listed in `missing`) | Required field "constructor" is missing |
| `properties.constructor: {type: string}`, not written | `constructor: must be string` | 0 errors |
| `$ref` to missing `#/$defs/constructor` | 0 errors | can't resolve reference (as `#/$defs/nothing` on both) |
| written `__proto__` named by `properties` or a dependency | `schema is invalid` | checked like another field |
| schema key `__proto__`, field not written | `schema is invalid` | 0 errors |
| regression control: `$ref` into `allOf/0` and `$defs` | 2 errors | same 2 errors |

Every "After" of the table holds. One "Before" is imprecise: the row "written `__proto__` field ... ignored" is true for a `false` sub-schema or a schema object handed straight to the validator; a schema file with an object rule was refused as invalid on base (`verifier/evidence/c3-proto.txt`, from `verifier/probe-proto.js`). Better Before: "ignored, or the schema refused as invalid".

New tests, `node --test` on `schemaValidatorBuiltinNames.test.ts` (`verifier/evidence/c3-newtests.txt`):

```
bundled with origin/main sources: tests 8, pass 0, fail 8
compiled from the head (out/):    tests 8, pass 8, fail 0
```

## C4: no existing test removed or weakened

C4 PROVEN, judged at 8da72d76b8532e4eea5c5ee6cbd250cc1a9f21c5.

`git diff --numstat origin/main...HEAD -- test sphinx/tests tests`: `2 0 schemaParityHarness.ts`, `134 0 schemaValidatorBuiltinNames.test.ts`. No line removed, no file deleted or renamed, no `skip`, `only`, `todo` or `xfail` added; `scripts/` untouched.

The 2 harness lines set `ownProperties: true` on the reference validator. This changes what the reference answers for inherited names (the corpus holds such cases); the comparison and assertions are unchanged, and the new tests state those answers explicitly.

## Note

origin/main is still dc84f38 (`git ls-remote`). No image in this pass. No background task started. Nothing committed; the worktree's `out/` was rebuilt by the compile.
