# CR-744 verification

Result: NOT VERIFIED
Head: 5968eef1aba03c780f2ee073d43fc0b7d6daa633
Failed: C10 (forge checks red; head conflicts with origin/main)
Failed: PR body, remaining difference (overstated)
Passed: C1 to C9, case 3, case 4, PR body "no visual change"

## Method

Judged: 5968eef1aba03c780f2ee073d43fc0b7d6daa633 (head). Base: 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5 (merge base).
Real flow: the renderer in Node on the main thread, base against head, each extracted with `git archive`,
with `scripts/register-myst-patches.mjs` loaded. No real VS Code window, no image. Probes are private,
under `out/private/verifier/` of the worktree (git-ignored); only pass or fail is given here.
No suite, fast gate or CI job was run. The test files this change adds or changes were run one at a
time, on head and base, to prove C7.

## Claims

C1: pass at 5968eef. `case.cjs head render case1` (private input, then the page sanitizer): the render ends without error; every opening line has its code block and its warning; the heading and the text after it are shown; no nesting marker. On the base: fails.

C2: pass at 5968eef. `case.cjs head render case1[:kind] 1|2`, the other fence kinds included: doubling the open fences stays within the limit of the claim.

C3: pass at 5968eef. `case.cjs head render case2`: renders without error; the sanitized page holds the marker and `truncated-depth`. On the base: fails.

C4: pass at 5968eef. `case.cjs head render case2 2`: ends without error, within the limit of the claim.

C5: pass at 5968eef. `case.cjs head readers` on the private inputs: every reader of `src/core/comments/inFileSource.ts` answers without error.

C6: pass at 5968eef, with the one difference the pull request declares. `renderset.cjs` and `compare.cjs` on base and head: HTML and diagnostics equal on every `.md` file of the repository; on generated documents mixing closed and unclosed fences, the only differences are of the block break kind (see below). `pagecmp.cjs`: sanitized pages of deeply nested documents equal.

C7: pass at 5968eef. `node --test` on the new and changed test files, one at a time: all pass on the head; with the head's tests on the base's code, the tests of the fixes fail. The tests that pin an unchanged page pass on both, by design.

C8: pass at 5968eef. `node esbuild.mjs`, `scripts/web-host-bundle.mjs`, `scripts/copilot-canvas.mjs` in a private copy: every built file that holds the parser's tree builder holds the bound. `test/build/mystSourcePatches.test.ts` passes, with its refusal of another version and of another content of `myst-parser`.

C9: pass at 5968eef. Read and searched: the diff; `git log --format=%B` of the branch (one pushed commit, no force push in the PR timeline); PR 903's title and body (no comment, no review); this folder and its history. No private input, no case size, no working reproduction added. The intake and the specification describe the cases in one prose phrase each, written before this change.

C10: FAIL at 5968eef.
- `just check`: pass, per `handoff CR-744` ("before first push at 5968eef: just check: pass"); `work/gates/check.log`, first line `check: format passed (0.3 s)`, ends `check: passed`. Not re-run.
- `gh pr checks 903`: `visual-3` fail and `checks` fail; the others pass or are skipped. The one failing test is a walk test that origin/main (ee3c6bb3f) has since rewritten; not run here after a rebase.
- `gh pr view 903 --json mergeable,mergeStateStatus`: `CONFLICTING`, `DIRTY`. `git merge-tree` with origin/main (two commits ahead): conflict in `CHANGELOG.md`.

Case 3: pass at 5968eef. `case.cjs head render case3`, also doubled: renders without error, marker and `truncated-depth`. On the base: fails.

Case 4: pass at 5968eef. `case.cjs head render case4a` and `case4b`: render without error. On the base: fail.

PR body, "no visual change": pass at 5968eef (proof of C6).

PR body, remaining difference: FAIL at 5968eef. "Always shown as text" is not what the head does. `breaks.cjs`, `minimize.cjs`: with no earlier block break before the open fences, a block break after several of them is still a break, as on the base. The difference appears only when a block break already stands before the open fences. No other difference was found. The sentences on fixed limits were judged by reading the code only. `requirements/tiers/log.md`, in the diff, holds the same sentence.

## Wording

Wording: Autonomous decisions: "A block break written after several open fences is now always shown as text, as the requirement on that syntax states; the previous code turned some into breaks." -> "When a block break already stands before the open fences, a block break written after several of them is now shown as text, as after a single one; the previous code turned some into breaks."

Wording: requirements/tiers/log.md: "One difference from the previous render: a block break written after several open fences is now always shown as text, as SwRS-MDOKFSTUDIO-MYST-030 states." -> "One difference from the previous render: when a block break already stands before the open fences, a block break written after several of them is now shown as text, as SwRS-MDOKFSTUDIO-MYST-030 states."
