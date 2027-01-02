# CR-744 verification, third pass (delta, stack move)

Result: VERIFIED
Head: b5d1943dbab206ab6ad260c102ef884fbe6c87be
Failed: none
Passed: C1 to C6, C9, case 3, case 4 at b5d1943; C7, C8, C10 local half carried
Open: C10, CI half: **UNVERIFIED** (most checks still pending when read)
Wording: 1 (log entry), no claim fails on it

## Method

Judged: b5d1943dbab206ab6ad260c102ef884fbe6c87be. Base: fd79289163f0a402931036377d5a7f430778c0b7.
Previous pass: 5ef96afbfc2098dfdaef252120b7d95f2da2c0e7 on base fa2bc1ad7b5e923bad5e2a89faa6e22fef3cc4f5.

- `git range-diff` of the two ranges: one commit on each side; only context lines of `CHANGELOG.md`, `CONTRIBUTING.md` and `requirements/tiers/log.md` differ.
- `git rev-parse <commit>:<file>` on every file of the change: the source, test, patch and requirement files are byte-identical; only those three documents differ. Commit messages: `diff` gives no difference.
- The new base changes `src/core/render/renderPipeline.ts` and `src/core/comments/inFileSource.ts` (new comment readers). So the private probes of C1 to C5 and the repository set of C6 were run again.
- Both trees extracted with `git archive`, transpiled, run in Node one process at a time, then removed. Probes and outputs are private, under `out/private/verifier/` of the worktree. No suite, fast gate or `just check` was run. No image.

## Claims

C1: pass at b5d1943. `bash run2.sh`, `node sum2.cjs` on the private input of case 1: renders without error, a code block and a warning on its own line for every opening line, heading and following text shown, no nesting marker. On the new base: fails.

C2: pass at b5d1943. Same scripts: with the open fences doubled, the other fence kinds included, every render stays within the limit of the claim. The kinds that get no warning give the same codes, markers, code block counts and shown text as in the first pass (`head-kinds.txt`); `sum2.cjs` lists them as content mismatches, which is the same expected result as before.

C3: pass at b5d1943. Same scripts on the private input of case 2: renders without error, the sanitized page holds the marker and `truncated-depth`. On the new base: fails.

C4: pass at b5d1943. Same scripts with the input doubled: no error, within the limit of the claim.

C5: pass at b5d1943. `run2.sh` (readers), with the reading that the new base adds (`readWrittenDiagrams` as shown, also on the text with a comment): every reader of `inFileSource.ts` probed answers without error on the private inputs (`sum2.cjs`: ok for cases 1 to 4).

C6: pass at b5d1943. Repository set: `node gen.cjs ... repo`, `renderset.cjs` on base and head, `compare.cjs`: 1243 documents, no error, no difference. Generated small documents and deeply nested pages: carried from 5ef96af: the sources of the change are byte-identical, and they stand on both sides of the comparison.

C7: pass, carried from 5968eef: the test files and source files of the change are byte-identical at b5d1943. CI runs them at this head (pending).

C8: pass, carried from 5968eef: the patch, the build scripts it goes through and its test are byte-identical; `git diff fa2bc1ad7 fd7928916 -- esbuild.mjs package-lock.json scripts/myst-patches.mjs scripts/register-myst-patches.mjs` is empty.

C9: pass at b5d1943. Commit message identical to 5ef96af. `git diff fd7928916 b5d1943db` on the three moved documents: the CR's own lines only, naming the cases; `git diff --check` clean. PR 903 title and body read (no comment, no review), and the notes of this folder newer than the previous pass: no input, case size or working reproduction.

C10: local half carried from 5968eef: "before first push at 5968eef: just check: pass"; `work/gates/check.log`, first line `check: format passed (0.3 s)`, ends `check: passed`. Not run at b5d1943. CI half: **UNVERIFIED**: `gh pr checks 903` at b5d1943 showed `embed`, `security` and `visual-scope` passed; `static`, `static-unit`, `static-windows`, `static-windows-unit`, the four `equality`, the four `visual` and `viewer-graph` pending. None failed.

Case 3: pass at b5d1943. `run2.sh`, `sum2.cjs`, also doubled: renders without error, marker and `truncated-depth`. On the new base: fails.

Case 4: pass at b5d1943. Same scripts, both inputs: render without error. On the new base: fail.

## Not judged

The PR's description (not part of this pass). Seen while reading it for C9: its test plan and Review line still name 5ef96af, and "CI green" is checked for that head, not for b5d1943.

## Wording

Wording: requirements/tiers/log.md: "when a block break already stands before the open fences" -> "when a block break already stands before one of the open fences"
