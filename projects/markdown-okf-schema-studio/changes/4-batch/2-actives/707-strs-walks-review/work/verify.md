# CR-707 verification (first pass, PR 849, draft)

Result: VERIFIED
Head: a4506808b4a246ef7186601847dbe1fba80a849b
open: none

C1 to C15 hold, with the brief's amendments. C4 is proven on a sample (8 of the 14 bench walks and the REVIEW-008 skill walk).
Note for the Driver, not a failed claim: the PR body gives a range for the walk times, not the time of each walk (C14).

## Setting

- All claims are judged at `a4506808b4a246ef7186601847dbe1fba80a849b`, equal to the PR's `headRefOid`. Base `origin/main` is `1b846272f3541fd998c7fa98ca5a767a62d4823f`. `git status --short` in the CR worktree is empty at the end.
- R = `C:/Users/gaeta/Projets/markdown-okf-schema-studio.worktrees/batch-16-CR-707`; W = this work folder. Logs named below are in `W/verifier/`.
- Running `test:walks`, the breaks and the acceptance here is the card's way-out case: the CR changes what the checks cover (new walks, new acceptance shard).
- Breaks were made in a `git archive` export of the head under `W/scratch/vx` (not a second worktree, which my card forbids), with a junction to R's `node_modules`. The junction and the export are removed.
- No background task or test process of mine is left.

## Claims

C1 holds. SHA a450680, base 1b84627. `python -I W/verifier/count_markers.py R <rev>`.
  Base: review StRS paths 15, with `@tests_req` outside `test/integration/` 1, with `@accepts_req` 4; all scopes: paths 184, without "Tested by" 137, without "Accepted by" 124.
  Head: 15 / 15 / 15; without "Tested by" 123 (14 fewer), without "Accepted by" 113 (11 fewer).

C2 holds. SHA a450680. `just requirements-chunks` in R: exit 0, "Generated: out\requirements-chunks\manifest.json" (`chunks.log`). I parsed the eight `review/StRS-MDOKFSTUDIO-REVIEW-00N/index.html` pages: each of the 15 paths (2,2,2,2,3,1,2,1) lists at least one file under "Tested by" and one under "Accepted by".

C3 holds. SHA a450680. `STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- npm run test:walks` on Windows: exit 0, "tests 44, pass 44, fail 0, skipped 0", the 14 "walk REVIEW-..." tests among them (`test-walks.log`).
  CI: job `visual-3` 161420445788 of run 52200303842 lists the 14 walks, 44 pass, 0 skipped. The `justfile` runs `test:walks` in visual part 3.

C4 holds on the sample. SHA a450680. `python -I W/verifier/breaks.py W/scratch/vx <names>` rebuilds, runs the one test, restores the file (`breaks.log`).
  Control with no break: 14 walks, 14 pass (`control.log`). Each break below gives exit 1, fail 1:
  - `headBaseline.ts`, last-commit text emptied, 006 S1: "a bar on the edited and on the added paragraph, on no other block".
  - `activation.ts`, renames ignored, 003 S2: "Timed out after 30000 ms waiting for the comments file under the new name".
  - `commentCompose.ts`, button moved down, 002 S1: "the Comment button is near the selection: 0 px across and 200 px down".
  - `inlineThread.ts`, blank line kept, 005 S2: "the lines of the thread and one blank line are gone".
  - `inFileThreads.ts`, one orphan reason, 001 S2: "the reason".
  - `incomingChanges.ts`, side-by-side never off, 007 S2: "and shows no card".
  - `anchoring.ts` (first fix removed), 003 S1: "each highlight on its passage".
  - `commentPlan.ts` (second fix removed), 005 S3: "the paragraph highlighted".
  Not broken by me: 001 S1, 002 S2, 004 S1, 004 S2, 005 S1, 007 S1. The PR table names a break and an assertion for them.

C5 holds. SHA a450680. Search of `test/walks/review.test.ts` for `postMessage|acquireVsCodeApi|.send(|controller|hooks|manager.|window.__|previewComment|previewThread|dispatchEvent|__posted|executeCommand|window.run(`: one hit, line 421 `await window.run(PREVIEW);` (the user's command). The acceptance file: no hit. The PR gives the search.

C6 holds. SHA a450680. Read of the `vscodeWindow.ts` diff: the simulated Git extension's `show` runs `git show ref:path` in the walk's own repository. The comments and the PR name the real-window tests (`renameTakesTheCommentsAlong`, `scenarioIncomingChanges`).

C7 holds. SHA a450680.
  - Unit walk, `node --import ./scripts/register-myst-patches.mjs --test out/test/core/comments/reviewSkillReply.test.js`: 4 pass, printing "review skill: uv run <skill folder>/scripts/watch.py FILE..." (with `--fresh` first, without it twice), `comment.py list FILE`, `comment.py reply FILE THREAD_ID ...`.
  - The acceptance run below prints "review skill: ... watch.py --stream FILE..." with `--fresh`, then list and reply.
  - Break `skill-no-wait` (copy of SKILL.md without the stream wait command): "Error: the review skill no longer gives the command of the stream wait". Break `skill-no-oneshot`: "... of the one-shot wait". Both walks load the skill through the same `readReviewSkill`.
  - Code read: each walk asserts a save by the writer reported by the watcher after the reply.

C8 holds. SHA a450680. Code read: walk 003 S1 compares the comments file byte for byte and checks no write of it; walk 003 S2 compares the threads under the new name. `keepsThreadsOnTheirText` and `renameTakesTheCommentsAlong` assert the same in the real window.

C9 holds. Judged on heavy run 52194850498 at 182c7be (success); a450680 changes `.github/workflows/ci.yml` only.
  - `gh run view --job <id> --log`: `acceptance (review-annotations)` 161402805995: "STEP done: review-001-s1-highlight", "review-005-s1-reply", "review-005-s2-delete", "review-005-s3-discussion", "review-008-s1-agent", then "ACCEPTANCE passed: review-annotations.acceptance (trusted) in 28 s".
  - Integration (1) 161402806151: "STEP done: comment-anchors", "comment-title". Integration (2) 161402805937: "passed: real-input/table-comment-undo", "incoming-changes", "review-threads". Integration (3) 161402806313: "ci-integration: passed". Stress (1) and (2): success.
  - These step and scenario names cover the 11 added and the 2 completed acceptances.
  - The PR gives the run's link, the job times and the limits (5 minutes, test step 3). Against the base, `ci.yml` changes only the shard matrix and the comment on the limit.

C10 holds. SHA a450680. I opened `evidence/c10-popover-agent-reply.png`: a popover with "Nora: Is week 3 realistic?", "Claude: Done: week 3 holds.", Resolve, Delete and a reply box. No user name, no home folder. It is the CR's only image; the PR body embeds none.

C11 holds. SHA a450680. Read of the diffs of `commentAnchors.test.ts`, `realWindowGaps.ts`, `commentTitleWindow.ts`, `inlineThread.test.ts`, `tableCommentUndo.ts`: earlier assertions kept. Markers removed from the `commentAnchors` block are listed in the PR and exist on other tests. CI integration logs at 182c7be: "PASS real-input screenshot" for `review-annotations/r03`, `r04`, `r05`, `r06`, `r07`.

C12 holds. SHA a450680. Count at base: 92 review SwRS, 548 scenarios, 69 unmarked. Head: 549 scenarios, 0 unmarked, no dangling marker.
  `check_table.py`: the 69 unmarked rows equal the 69 rows of the PR table; 64 are borne out by test name; the 5 rows REVIEW-028 S1 to S5 name "the table of `editActions todo` cases" rather than a test, and `editActions.test.ts` holds their markers (`check_table.log`).

C13 holds. SHA a450680. Not rerun (card): chantier note "before first push at 182c7be4: just check: pass"; `gh pr checks 849` at a450680: `static`, `static-unit`, `static-windows`, `static-windows-unit` pass (they run the steps of `check`, `check-markers` and `requirements-lint` among them). `scripts/marker-baseline.json`: 0 lines added, 1 removed.

C14 holds. SHA a450680. `gh pr checks 849`: every job pass or skipped (run 52200303842).
  Times, base run 52164199037 to PR run: visual-3 303 s to 335 s (under 540 s), static-unit 358 s to 279 s, static-windows-unit 475 s to 356 s.
  The PR body gives these, and for the walks only "0.4 to 3.0 s each on Windows". CI times per walk in seconds: 001 S1 1.38, S2 0.84; 002 S1 0.78, S2 0.78; 003 S1 1.08, S2 1.69; 004 S1 0.70, S2 0.95; 005 S1 0.61, S2 0.80, S3 0.94; 006 S1 1.68; 007 S1 1.88, S2 2.13. A full pass does not judge the description.

C15 holds, as amended. SHA a450680. `git diff --name-only origin/main...HEAD -- src skills`: `src/core/comments/anchoring.ts`, `src/page/modules/commentPlan.ts`, `src/session/features/comments.ts` (the two fixes). No diff under `requirements/tiers/strs`; no `acceptance_exemption: true`.

## Amendments of the brief

- The two product fixes each have a test that fails without the fix (`breaks.log`): `anchoring.test.js` "Enter at the start of the line"; `commentDocumentThreads.test.js` "controls of edit mode between the markers" (deep-equal failure). Their walks fail too (C4).
- Acceptance on Windows, the writer's flow: `STUDIO_VIEWPORT_GUARD=strict fnm exec -- npm run test:acceptance -- --group review-annotations` in R: exit 0, five steps done (001 S1, 005 S1, S2, S3, 008 S1), "ACCEPTANCE passed ... in 32 s" (`acceptance.log`).
- StRS REVIEW-008 S1 step 3 (SwRS REVIEW-086): the StRS is unchanged by this CR; the PR's Known gaps says the walk cannot show that the agent asks in chat.

## Known gaps (checked for honesty, not failed)

- SwRS REVIEW-009 S8: confirmed. The orphaned entry is marked resolved, and `reviewCommentStyles.ts` has no resolved style for it.
- SwRS REVIEW-013 S9: confirmed. A create message with an invalid anchor is dropped by the `pageToHost.ts` validator with no answer.
- SwRS REVIEW-041 S3: confirmed. In edit mode the marker is still drawn; only its click and tooltip are disabled.
