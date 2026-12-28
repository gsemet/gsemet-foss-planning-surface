# CR-707 verification (delta pass, PR 849)

Result: VERIFIED
Head: 3c92ed25b0002eb9a23b8cadeabd6ad04010685b
open: none

C1 to C15 hold. The delta (three rows, their tests, log, CHANGELOG, TRUST-016#S7 marker) is judged below.

## Setting

- Delta a4506808..3c92ed25 (one commit, 13 files, no `src/`). Base `origin/main` 1b84627. `gh pr view 849`: headRefOid 3c92ed25b0002eb9a23b8cadeabd6ad04010685b. `git status --short` in the worktree is empty.
- Carried claims keep their SHA; their logs are in `verifier/`. No background task or process was started in this pass; no test suite was run (card).

## The delta (judged at 3c92ed2; code read in src, tests read, CI for the runs)

- REVIEW-009 S8, true. `commentPlacements.ts`: `paintResolved` sets `data-okf-comment-resolved` only for a resolved thread, on the orphan entry too, and the entry text ends ", resolved". `reviewCommentStyles.ts` has resolved rules for mark, image, code block, frame, outline, diagram element and badge, none for the orphan entry. Marked test `a resolved thread is drawn resolved on its highlight, badge and orphan entry; an open one is not` asserts both rows, open badge and open orphan included.
- REVIEW-013 S9, true. `pageToHost.ts` `isCommentBody` passes a body of 1 to 10000 characters, for create and reply; `comments.ts` `handleCreate`/`handleReply` answer a blank one "the comment|reply is empty or too long." and write nothing. Marked tests: `pageToHost.test.ts` T43 (create and reply with 0 and 10001 dropped; blank and 10000 pass), `documentComments.requirements.test.ts` (both answers, no write, no warning). The removed invalid-anchor row is stated by REVIEW-015 S10.
- REVIEW-041 normative statement and S3, true. `incomingChangeStyles.ts`: in edit mode the layer's spans get `pointer-events: none` and `::after` is not displayed (these selectors are more specific than the tooltip ones), nothing hides them; `incomingChanges.ts` ignores a click while editing. Diff off: `commentStyles.ts` hides the layer. `setRanges` keeps only whole numbers from 1 with `baseEnd >= baseStart`. Marked tests: `incomingChanges.test.ts` (marker kept, click ignored, nine malformed entries), `changeBarTooltipStyles.test.ts` (edit-mode and Diff-off rules), `runtimePageControls.test.ts` T17 (the button sets `data-sphinx-preview-incoming="off"`).
- Log entry and CHANGELOG line agree with the rows. No other SwRS or StRS found still saying the old behaviour (grep for "resolved style", "no marker while", "marker ... edit mode").
- These marked tests ran in the unit jobs of run 52218356303, all pass at 3c92ed2.
- The three rows were the three "Known gaps" of the a450680 pass: now closed. The PR's description may still list them; not judged here.

## Claims

C1 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges, base 1b84627. `python -I W/verifier/count_markers.py R <rev>`.
  Base: review StRS paths 15, with `@tests_req` outside `test/integration/` 1, with `@accepts_req` 4; all scopes: paths 184, without "Tested by" 137, without "Accepted by" 124.
  Head: 15 / 15 / 15; without "Tested by" 123 (14 fewer), without "Accepted by" 113 (11 fewer).

C2 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. `just requirements-chunks` in R: exit 0, "Generated: out\requirements-chunks\manifest.json" (`chunks.log`). I parsed the eight `review/StRS-MDOKFSTUDIO-REVIEW-00N/index.html` pages: each of the 15 paths (2,2,2,2,3,1,2,1) lists at least one file under "Tested by" and one under "Accepted by".

C3 holds. SHA 3c92ed2. `gh run view --job 161478276402 --log` (visual-3, run 52218356303): the 14 "walk REVIEW-..." tests pass; 44 pass, 0 fail, 0 skipped.

C4 holds on the sample. SHA a450680, carried from a450680: the interdiff does not touch what it judges. `python -I W/verifier/breaks.py W/scratch/vx <names>` rebuilds, runs the one test, restores the file (`breaks.log`).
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

C5 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. Search of `test/walks/review.test.ts` for `postMessage|acquireVsCodeApi|.send(|controller|hooks|manager.|window.__|previewComment|previewThread|dispatchEvent|__posted|executeCommand|window.run(`: one hit, line 421 `await window.run(PREVIEW);` (the user's command). The acceptance file: no hit. The PR gives the search.

C6 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. Read of the `vscodeWindow.ts` diff: the simulated Git extension's `show` runs `git show ref:path` in the walk's own repository. The comments and the PR name the real-window tests (`renameTakesTheCommentsAlong`, `scenarioIncomingChanges`).

C7 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges.
  - Unit walk, `node --import ./scripts/register-myst-patches.mjs --test out/test/core/comments/reviewSkillReply.test.js`: 4 pass, printing "review skill: uv run <skill folder>/scripts/watch.py FILE..." (with `--fresh` first, without it twice), `comment.py list FILE`, `comment.py reply FILE THREAD_ID ...`.
  - The acceptance run below prints "review skill: ... watch.py --stream FILE..." with `--fresh`, then list and reply.
  - Break `skill-no-wait` (copy of SKILL.md without the stream wait command): "Error: the review skill no longer gives the command of the stream wait". Break `skill-no-oneshot`: "... of the one-shot wait". Both walks load the skill through the same `readReviewSkill`.
  - Code read: each walk asserts a save by the writer reported by the watcher after the reply.

C8 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. Code read: walk 003 S1 compares the comments file byte for byte and checks no write of it; walk 003 S2 compares the threads under the new name. `keepsThreadsOnTheirText` and `renameTakesTheCommentsAlong` assert the same in the real window.

C9 holds. Judged on heavy run 52194850498 at 182c7be (success); a450680 changes `.github/workflows/ci.yml` only. Carried from a450680: the interdiff does not touch what it judges.
  - `gh run view --job <id> --log`: `acceptance (review-annotations)` 161402805995: "STEP done: review-001-s1-highlight", "review-005-s1-reply", "review-005-s2-delete", "review-005-s3-discussion", "review-008-s1-agent", then "ACCEPTANCE passed: review-annotations.acceptance (trusted) in 28 s".
  - Integration (1) 161402806151: "STEP done: comment-anchors", "comment-title". Integration (2) 161402805937: "passed: real-input/table-comment-undo", "incoming-changes", "review-threads". Integration (3) 161402806313: "ci-integration: passed". Stress (1) and (2): success.
  - These step and scenario names cover the 11 added and the 2 completed acceptances.
  - The PR gives the run's link, the job times and the limits (5 minutes, test step 3). Against the base, `ci.yml` changes only the shard matrix and the comment on the limit.

C10 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. I opened `evidence/c10-popover-agent-reply.png`: a popover with "Nora: Is week 3 realistic?", "Claude: Done: week 3 holds.", Resolve, Delete and a reply box. No user name, no home folder. It is the CR's only image; the PR body embeds none.

C11 holds. SHA a450680, carried from a450680: the interdiff does not touch what it judges. Read of the diffs of `commentAnchors.test.ts`, `realWindowGaps.ts`, `commentTitleWindow.ts`, `inlineThread.test.ts`, `tableCommentUndo.ts`: earlier assertions kept. Markers removed from the `commentAnchors` block are listed in the PR and exist on other tests. CI integration logs at 182c7be: "PASS real-input screenshot" for `review-annotations/r03`, `r04`, `r05`, `r06`, `r07`.

C12 holds. SHA 3c92ed2. The interdiff removes no scenario and no marker (`git diff a4506808 3c92ed25`); it adds markers for REVIEW-013#S9 and 041#S3 and moves TRUST-016#S7 to the test `a comment save waits 15 seconds for the host's answer`, which asserts the 15000 ms delay. `requirements-lint` and `check-markers` run in the static jobs, pass at 3c92ed2. The count of 549 scenarios, 0 unmarked, and the PR table are carried from a450680.

C13 holds. SHA 3c92ed2. `gh pr checks 849`: `static`, `static-unit`, `static-windows`, `static-windows-unit` pass. `git diff --stat origin/main...HEAD -- scripts/marker-baseline.json`: 1 line removed, 0 added. Not rerun (card).

C14 holds. SHA 3c92ed2. Run 52218356303: conclusion success, headSha 3c92ed2; every check of PR 849 passes or is skipped. visual-3 5m25s (under 540 s), static-unit 5m5s, static-windows-unit 7m28s. The PR body is not judged.

C15 holds, as amended. SHA 3c92ed2. The interdiff touches no `src/` or `skills/` file and nothing under `requirements/tiers/strs` (`git diff --stat a4506808 3c92ed25`). The three `src` files of the two fixes are carried from a450680.

## Amendments of the brief (carried from a450680)

- The two product fixes each have a test that fails without the fix (`breaks.log`): `anchoring.test.js` "Enter at the start of the line"; `commentDocumentThreads.test.js` "controls of edit mode between the markers" (deep-equal failure). Their walks fail too (C4).
- Acceptance on Windows, the writer's flow: `STUDIO_VIEWPORT_GUARD=strict fnm exec -- npm run test:acceptance -- --group review-annotations` in R: exit 0, five steps done (001 S1, 005 S1, S2, S3, 008 S1), "ACCEPTANCE passed ... in 32 s" (`acceptance.log`).
- StRS REVIEW-008 S1 step 3 (SwRS REVIEW-086): the StRS is unchanged by this CR; the PR's Known gaps says the walk cannot show that the agent asks in chat.
