# CR-707 verification (delta pass after restacks, PR 849)

Result: VERIFIED
Head: 94a634157d5c614e6dfcf875c8ee91dab110c81c
open: none

C1 to C15 hold. Move 3c92ed2..94a6341 (base 1b84627 to 1cf6fe2), judged with the interdiff. PR CI is green at 94a6341.

## Setting

- `git rev-parse HEAD`, `git ls-remote origin <branch>` and `gh pr view 849` (headRefOid) all give 94a634157d5c614e6dfcf875c8ee91dab110c81c; `git status --porcelain` empty; PR base `chantier/batch-16/cr-706-...`, mergeable.
- The CR changes the same 108 files before and after (`diff` of the two `--name-only` lists: same). Its own added and removed lines differ by conflict resolution only, in `ci.yml`, `docs/how-we-test.md`, `project.guidelines.md`, `log.md`, `CHANGELOG.md` and `test/walks/bench.ts` (range-diff). `git grep` for conflict markers in them: none (exit 1).
- `bench.ts`: the CR no longer adds its own `undoInEditor`, it reuses the base's (spec section 1, "reused, not doubled"); it still adds `saveInEditor` and the `line` argument of `typeInEditor`.
- Carried claims keep their SHA; logs are in `verifier/`. Targeted runs of this pass: compile and bundle, the review walk file, the REVIEW-008 unit walk, one acceptance group, the marker count. No suite was run. My processes ended with their commands; none left running.

## Claims

C1 holds. SHA 94a6341. `python -I W/verifier/count_markers.py R <rev>` (`count-94a6341.log`).
  Base 1cf6fe2: review StRS paths 15, with `@tests_req` outside `test/integration/` 1, with `@accepts_req` 4; all scopes: paths 184, without "Tested by" 66, without "Accepted by" 64.
  Head: 15 / 15 / 15; without "Tested by" 52 (14 fewer), without "Accepted by" 53 (11 fewer).

C2 holds. SHA a450680, carried from a450680: the move changes no review requirement and no review marker of the CR (C1 recounted at 94a6341: 15 paths in both columns). Built site then: each of the 15 paths lists a file under "Tested by" and one under "Accepted by" (`chunks.log`).

C3 holds. SHA 94a6341 (the merged `bench.ts` could have changed it).
  - Windows: `env STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node scripts/node-test.mjs walks "out/test/walks/review.test.js"`, after `npm run compile` and `npm run bundle`: exit 0, 14 walks, "pass 14, fail 0, skipped 0" (`walks-review-94a6341.log`).
  - CI: job `visual-3` 161694541406 of run 52283019045: the 14 "walk REVIEW-..." tests pass; 114 pass, 0 fail, 0 skipped.

C4 holds on the sample. SHA a450680, carried from a450680: the eight broken files of `src/` and `test/walks/review.test.ts` are unchanged by the move (`git diff --stat 1b84627 1cf6fe2 -- src` names none of them). Each of the eight breaks then failed its walk (006 S1, 003 S2, 002 S1, 005 S2, 001 S2, 007 S2, 003 S1, 005 S3; `breaks.log`, control 14 pass). The 14 walks pass with no break at 94a6341 (C3).

C5 holds. SHA a450680, carried from a450680: `test/walks/review.test.ts` and the acceptance file are identical at 94a6341. One hit of the search: `await window.run(PREVIEW);`, the user's command.

C6 holds. SHA a450680, carried from a450680: the move changes `vscodeWindow.ts` only by the base's `Editor.edit` (read at 94a6341 in `git diff 3c92ed2 94a6341`); the simulated Git extension and the rename are untouched. The 006, 007 and 003 S2 walks pass at 94a6341 (C3).

C7 holds. SHA 94a6341. `fnm exec -- node --import ./scripts/register-myst-patches.mjs --test out/test/core/comments/reviewSkillReply.test.js`: 4 pass, printing the `watch.py` (with `--fresh` first, then twice without), `comment.py list` and `comment.py reply` commands (`skill-94a6341.log`). The acceptance walk passes too (C9). The two "skill without the wait command" breaks are carried from a450680: `skills/` and both walks are unchanged.

C8 holds. SHA a450680, carried from a450680: both REVIEW-003 walks and `commentAnchors.test.ts` are identical; the two walks pass at 94a6341 (C3).

C9 holds. SHA 182c7be for the heavy run 52194850498 (success; `acceptance (review-annotations)`, the three `integration` parts, the two `stress`), carried from a450680: the move changes what the CR did not write. `ci.yml` had a conflict, judged at 94a6341:
  - `git diff 1cf6fe2 94a6341 -- .github/workflows/ci.yml`: only the matrix gains `review-annotations` and the comment gains the rendering-core measure. Its place is that of `e2eGroups.ts` (after `table-editing`). Limits: job 5, test step 3 (the 12 and 7 are the base's, `diagrams` only).
  - `static` 161687844010 at 94a6341: "check: release-tests passed (111.3 s)", the recipe that runs `test/build/test_workflows.py` (`justfile`, `release-tests`), the check of the matrix.
  - Windows, at 94a6341: `env STUDIO_VIEWPORT_GUARD=strict fnm exec -- npm run test:acceptance -- --group review-annotations`: exit 0, five "STEP done" (001 S1, 005 S1, S2, S3, 008 S1), "ACCEPTANCE passed ... (trusted) in 59 s" (`acceptance-94a6341.log`).
  - Not run at 94a6341: `integration` and `stress` (not run on a pull request).

C10 holds. SHA a450680, carried from a450680: the screenshot `evidence/c10-popover-agent-reply.png` is unchanged (popover with the agent's reply; no user name, no home folder).

C11 holds. SHA a450680, carried from a450680: `commentAnchors.test.ts`, `realWindowGaps.ts`, `commentTitleWindow.ts`, `inlineThread.test.ts` and `tableCommentUndo.ts` are identical at 94a6341.

C12 holds. SHA 94a6341. `count-94a6341.log`: 549 review SwRS scenarios on 92 SwRS, 0 with no test marker (base: 548, 69 unmarked; the one more is REVIEW-019 S9); no marker names a missing scenario or path. `static` (`check-markers`, `requirements-lint`) passes. The PR's table of the 69 is carried from a450680.

C13 holds. SHA 94a6341. `static` 161687844010: "check: check-markers passed", "check: requirements-lint passed", "check: passed", "ci-static: passed". `static-unit` 161687844524: "check: unit passed (296.6 s)". `static-windows` and `static-windows-unit` pass. `git diff --numstat 1cf6fe2 94a6341 -- scripts/marker-baseline.json`: 0 added, 1 removed.

C14 holds. SHA 94a6341. `gh run watch 52283019045 --exit-status`: exit 0; `gh pr checks 849`: every check passes or is skipped. `visual-3` 6m12s (under 540 s), `static-unit` 5m48s, `static-windows-unit` 7m40s. The PR body is not judged.

C15 holds, as amended. SHA 94a6341. `git diff --numstat 1cf6fe2 94a6341 -- src skills requirements/tiers/strs`: only `anchoring.ts`, `commentPlan.ts` and `session/features/comments.ts` (the two approved fixes, as before); no StRS; `acceptance_exemption: true` on none.

## Amendments of the brief (carried from a450680)

- The two product fixes each have a test that fails without the fix (`breaks.log`).
- StRS REVIEW-008 S1 step 3 (SwRS REVIEW-086): the StRS is unchanged by this CR; the PR's Known gaps says the walk cannot show that the agent asks in chat.

## Not judged here

- The PR's description: the `ship` event at 94a6341 reports `pr-body.md` lines 68 to 84 naming 182c7be and 3c92ed2, which are not in this head's history. A closing or description pass owes it.
