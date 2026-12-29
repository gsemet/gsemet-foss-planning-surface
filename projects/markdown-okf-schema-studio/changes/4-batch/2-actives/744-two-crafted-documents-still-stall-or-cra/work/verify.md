# CR-744 verification, second pass (delta)

Result: VERIFIED
Head: 5ef96afbfc2098dfdaef252120b7d95f2da2c0e7
Failed: none
Passed: C1 to C9, C10 local half, case 3, case 4, PR body sentence, PR body "no visual change"
Open: C10, CI half: **UNVERIFIED** here (checks still pending when read), read by the Driver
Wording: 2 (PR body and log entry), no claim fails on it

## Method

Judged: 5ef96afbfc2098dfdaef252120b7d95f2da2c0e7. Base: fa2bc1ad7b5e923bad5e2a89faa6e22fef3cc4f5 (origin/main).
Previous pass: 5968eef1aba03c780f2ee073d43fc0b7d6daa633 on base 27cd6f626c59abdf3e01f7a5a0ffd6a9869b0dc5.
Interdiff: every file of the change has the same content at 5968eef and 5ef96af, except `CHANGELOG.md` and
`requirements/tiers/log.md`; the commit message is the same. Upstream changed no file under `scripts/`.
Both trees were extracted again with `git archive` and run in Node, one process at a time. Probes and
outputs are private, under `out/private/verifier/` of the worktree. No suite, fast gate or `just check`
was run. No image.

## Claims

C1: pass at 5ef96af. `run2.sh`, `sum2.cjs` on the private input of case 1: renders without error, a code block and a warning on its own line for every opening line, heading and following text shown, no nesting marker. On the new base: fails.

C2: pass at 5ef96af. `run2.sh`, `sum2.cjs`: with the open fences doubled, the other fence kinds included, the render stays within the limit of the claim. Where a kind gets no warning, the results equal those of the previous pass.

C3: pass at 5ef96af. Same scripts on the private input of case 2: renders without error, the sanitized page holds the marker and `truncated-depth`. On the new base: fails.

C4: pass at 5ef96af. Same scripts with the input doubled: no error, within the limit of the claim.

C5: pass at 5ef96af. `run2.sh` (readers): every reader of `src/core/comments/inFileSource.ts` answers without error on the private inputs.

C6: pass at 5ef96af. `c6.sh` (`renderset.cjs`, `compare.cjs`, `pagecmp.cjs`), new base against head: HTML and diagnostics equal on every `.md` file of the repository (1241 files); the sanitized pages of the deeply nested documents are equal; on the generated documents, 15 differences, all of the declared block break kind, with the same warnings.

C7: pass at 5968eef, carried from 5968eef: the test files and the source files of the change are byte-identical at 5ef96af.

C8: pass at 5968eef, carried from 5968eef: the patch, the build scripts and their test are byte-identical at 5ef96af, and upstream changed no file under `scripts/`.

C9: pass at 5ef96af. Source diff carried from 5968eef (same content). Read for this pass: the commit messages of 5968eef, 976f69fda and 5ef96af (identical); the log entry and changelog line; PR 903's title and posted body (no comment, no review); the new tracked notes of this folder. No input, case size or working reproduction.

C10: pass for the local half, carried from 5968eef: `handoff CR-744`, "before first push at 5968eef: just check: pass"; `work/gates/check.log`, first line `check: format passed (0.3 s)`, ends `check: passed`. Not re-run. CI half: not judged; `gh pr checks 903` at 5ef96af showed `security`, `viewer-graph` and `visual-scope` passed, the static, visual, equality and embed jobs pending. `gh pr view 903`: `MERGEABLE`.

Note on C10: the later `just check` at 976f69fda (`work/conflict-resolver/conflicts.md`) failed its security step on copies of the trees that my first pass had left under `out/private/verifier/`. Those copies, and this pass's, are now removed. Its other failed step, a time limit in the release tests, is not mine and was not judged.

Case 3: pass at 5ef96af. `run2.sh`, `sum2.cjs`, also doubled: renders without error, marker and `truncated-depth`. On the new base: fails.

Case 4: pass at 5ef96af. Same scripts, both inputs: render without error. On the new base: fail.

PR body, "no visual change": pass at 5ef96af (proof of C6).

PR body sentence on block breaks: pass at 5ef96af. It is now true, and the same in `work/pr-body.md`, the posted body and `requirements/tiers/log.md`. `sentence.cjs`, `place.cjs`, `minimize2.cjs`: with a block break before the open fences, a later break is shown as text at the head in every shape tried, after one fence as after several; the base made a break of some. With no earlier break, no difference was found.
It is narrower than what the head does: the difference also appears when the earlier break stands only between two of the open fences (inside a closed directive). 5 of the 15 differences of C6 are of that shape. My first pass read the same documents and missed it, and the sentence I proposed then carries the gap.

## Wording

Wording: Autonomous decisions: "When a block break already stands before the open fences" -> "When a block break already stands before one of the open fences"

Wording: requirements/tiers/log.md: "when a block break already stands before the open fences" -> "when a block break already stands before one of the open fences"
