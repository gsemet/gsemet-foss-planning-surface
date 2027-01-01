# CR-762 verification (second pass, delta, PR #930)

Result: VERIFIED
Head: fe1e83b4c1535e2049c0e9287f02f5bb4625c478
open: none
Noted, not failed: Driver decision against one spec row; one older SwRS sentence (see Notes).

## Delta

Judged before: 4014151a4 on base e1b587186. Then 2aaaba2a1 on 41a11a320, then GitHub's rebase to fe1e83b4c on 5b312bdee, during this pass.

- `git range-diff e1b587186..4014151a4 41a11a320..2aaaba2a1`: context only (`CHANGELOG.md`, `requirements/tiers/log.md`). `git diff 4014151a4 2aaaba2a1 -- src` is empty, and so is `git diff e1b587186 41a11a320 -- src`.
- `git rev-parse 'HEAD^{tree}' '2aaaba2a1^{tree}'`: both 8bf4934bd, so fe1e83b4c and 2aaaba2a1 have the same tree. `git range-diff` between them: `=`.
- The new base changes dependencies (Vega, KaTeX, minimatch, okf-schema 0.23.2), not `src`.
- `CHANGELOG.md` after the conflict: under `## Unreleased` the base's two `chore:` lines and this change's two `fix:` lines; `## 1.19.0` follows.

## Claims

C1 verified at 2aaaba2a1. `node verifier/probe.cjs` on base (`src` of 41a11a320) and head, 48 cases, `node_modules` of the worktree: `diff verifier/evidence/probe-before-after.txt verifier/evidence/probe-before-after-2aaaba2.txt` exit 0, no line differs. `C1-*`: head `extra<number "A count.">[must be integer]`, base red row "schema is invalid".
C2 verified at 2aaaba2a1. Same run, `C2-whole-last`, `C2-whole-first`: every field checked in both orders, no red row; base red row.
C3 verified at 2aaaba2a1. Same run, `C3-escapes`: `~1`, `~0`, `%20` each select their definition.
C4 verified at 2aaaba2a1. Same run, `C4-*`: one red row for a missing or self-leading definition, no exception, the main definition not used.
C5 verified at 2aaaba2a1. Same run: cases that worked on base give the same output. `static-unit` and `static-windows-unit` pass at fe1e83b4c. The base's test edits touch only packaging and release tests (`git diff --stat 4014151a4 fe1e83b4c -- test`).
C6 verified at 2aaaba2a1. Same run, `C6-*`: a listed `__proto__` is in the tooltip and excerpt; base leaves it out; absent or mapping left out.
C7 verified at 2aaaba2a1. `just requirements-lint` rerun with okf-schema 0.23.2 (the base changes the checker): exit 0, "757 requirements, 0 errors, 44 warnings", none naming FM-007 or FM-016, "3404 scenarios tested"; log `verifier/evidence/requirements-lint-2aaaba2.log`. Text of FM-007 and FM-016 carried from 4014151a4: unchanged by the rebase.
C8 verified at fe1e83b4c. `gh pr checks 930 --watch` until exit 0, head confirmed by `gh pr view 930 --json headRefOid`: checks, report, security, static, static-unit, static-windows, static-windows-unit, embed, viewer-graph, visual 1 to 4 and equality 1 to 4 pass; acceptance, integration, perf, stress, toc-loop and release jobs are skipped. Copy: `verifier/evidence/pr-checks-fe1e83b.txt`. Local gate carried from 4014151a4: Driver's note "before first push at 4014151: just check: pass", log `work/gates/check-4014151.log` (not rerun).
C9 verified at 2aaaba2a1. Same run, `C9-*`: base.yaml's integer `y` applies in every form, never the main `y`; red row when base.yaml has no `y`.
C10 verified at 2aaaba2a1. Same run, `C10-*`: `m` checked against the main `y`, `extra` against base.yaml's `y`.
C11 verified at 4014151a4. carried from 4014151: the code it names is unchanged; the body as posted now is left to the description pass.

The claims judged at 2aaaba2a1 hold at fe1e83b4c: same tree.

## Notes

- Spec table row 4 ("replaced by the definition") is not met for a file that is the whole schema, or used whole with its own `$id`: the reference stays as written. Driver's decision, stated in FM-007 S3. Values are checked (C9).
- Older than this CR, not a claim: one known-issue sentence of `SwRS-MDOKFSTUDIO-FM-007` (second reference to a whole file) states an outcome the shipped validator does not give (`src/core/frontmatter/jsonSchema`). Same on base.
- PR description not judged. No images. No VS Code, no browser, no test suite. No background task started; probe outputs under `work/scratch/pass2`.
