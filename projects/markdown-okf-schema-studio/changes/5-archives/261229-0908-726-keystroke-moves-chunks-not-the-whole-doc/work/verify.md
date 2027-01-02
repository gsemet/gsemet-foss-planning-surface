# CR-726 verification (delta pass after the stack restack)

Result: VERIFIED
Head: 7589786f34f5328377fc01b059decf840cf030b6
open: none (the PR's description was not judged in this pass).
C1 to C9 as under "Claims"; C10 and C11 do not apply (part 4 not built).
Judged before: head b3efc3de, base 9f2810ef. Now: head 7589786f, base a847d01a (CR-737).

## Setting

- `<worktree>` is the CR's worktree, `<work>` this work folder. `git rev-parse HEAD`: `7589786f34f5328377fc01b059decf840cf030b6`; `git status --short`: empty. PR 885 head is the same SHA, open, draft, mergeable.
- Not run by me: the suite, `just check`, `tsc`, VS Code, the web and desktop flows. No long gate is configured.

## The restack (judged 7589786f)

- `git range-diff 9f2810ef..b3efc3de a847d01a..7589786f` (`<work>/verifier/evidence/range-diff-7589786.txt`): two commits for two.
- Added and removed lines of `git diff 9f2810ef b3efc3de` against those of `git diff a847d01a 7589786f`: same 26 files, one difference only, the `## 2026-12-29` heading of `requirements/tiers/log.md`, which the base now holds. `grep -c '^## 2026-12-29'`: 1.
- Files changed by both the base and the CR: `CHANGELOG.md`, `requirements/tiers/log.md`, `test/node-services/renderWorker.test.ts`. No source file. `git grep` for conflict markers: none. CHANGELOG: the CR's `perf:` and `fix:` lines once each under `## Unreleased`.
- Base changes read for a silent conflict: `html-sanitizer.ts` with the new `textDirection.ts` (the direction added depends on the parent list item and its children only, so a chunk's sanitized HTML does not depend on other chunks); `previewRenderer.ts`, `renderWorker.ts`, `previewManager.ts`, `sessionFactory.ts` (preview visibility and idle thread; nothing reads the render output the CR changed).

## CI at the head (judged 7589786f)

- `gh run view 52477078320 --json status,conclusion,headSha`: completed, success, head `7589786f...`. `gh pr checks 885`: 18 pass, 10 skipping, none failed or pending (`<work>/verifier/evidence/ci-checks-7589786.txt`). Skipped: the heavy jobs a pull request does not run.
- Unit report of job `static-unit` (artifact `reports-static-unit-attempt-1`): tests 9407, pass 8853, fail 0, skipped 553; the 12 tests the CR adds are each listed as passed (`<work>/verifier/evidence/ci-unit-tests-7589786.txt`).

## Claims

C1: met. carried from 5b10ba5: campaign, profile and per-step times at base 9f2810ef; the CR's lines are unchanged. Not measured again on the new base.

C2: met (7589786f). "CR-726 C2: after a one-word edit the resource scan and the tag check read the changed chunk only" passes in CI. Its failure on base 9f2810ef: carried from 5b10ba5.

C3: met (7589786f). "CR-726 C3: the requests found chunk by chunk are those found in the whole HTML" passes in CI.

C4: met (7589786f). "CR-726 C4" and the two tests of the fixes (delta on a file added or removed; refusal reported once) pass in CI. Web and desktop flows: carried from b3efc3d: the CR's source lines are unchanged.

C5: met (7589786f). The five "CR-726 C5" tests pass in CI. Renderer paths read at first: carried from 5b10ba5.

C6: met (7589786f). The three "CR-726 C6" tests pass in CI. Security probe: carried from b3efc3d: the sanitizer change of the base is chunk-local (see "The restack").

C7: met (7589786f). The CR's test lines are the same as at b3efc3d, so no further assertion changed; CI unit, equality and visual jobs pass.

C8: met. carried from 5b10ba5: campaign and step times; not measured again.

C9: met (7589786f). Every run CI job passes at the head, run 52477078320.

C10: not applicable. carried from 5b10ba5: part 4 is not built.

C11: not applicable. carried from 5b10ba5: part 4 is not built.

## What must not change

Page after an edit equals a full render: equality shards 1 to 4 and visual jobs pass (7589786f); the two flows carried from b3efc3d: the CR's source lines are unchanged. Diagnostics, Copy as Markdown, dependencies: carried from b3efc3d: same reason.

## PR 885 body

Not judged in this pass (restack check, not the closing's description check). The body was last judged at b3efc3d.
