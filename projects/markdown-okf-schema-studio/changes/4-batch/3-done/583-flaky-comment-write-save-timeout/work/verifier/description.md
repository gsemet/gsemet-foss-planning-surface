# CR-583 description pass (PR #665)

Head: 2cd8bfddcdc9a265a869493f7d087b3a98655942

Closing pass on the posted body only. The full verification is `../verify.md` (VERIFIED at this SHA).
All claims below are judged at 2cd8bfd. Paths are relative to `work/`, or to the worktree for `test/`, `src/`, `out/`.

## Forge state

`gh pr view 665 --json headRefOid,baseRefName,isDraft,state,body,title`: head 2cd8bfdd, base
`chantier/batch-13/cr-581-...` (6c926a7a), OPEN, draft, title "test: stop the comment save step from failing at random".
`git rev-parse HEAD`: 2cd8bfdd, `git status --short`: empty.

## Renders: PASS

`gh api .../pulls/665 -H "Accept: application/vnd.github.full+json"`: `body_html` has the 7 sections
(Summary, Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps), one mermaid container,
6 task items (1 unchecked, 5 checked), no image.
`mermaid.parse` of the posted block (repo's mermaid, DOMPurify stubbed): `{"diagramType":"sequence","config":{}}`.

## Matches the diff: PASS

`git diff origin/<base>...HEAD`: `CHANGELOG.md` +3 (one "Test-only:" entry), `test/integration/commentWrite.test.ts`
+5 (import, two comment lines, `disposeActivePreviewForTests()`, `await previewGroupUnlocksSettledForTests()`
before `repairOnSave`), 0 deletions. "Changes", "Impacts" and the diagram's "After" order match it; no product file.

## Claims and their proof: PASS

- Failure message and cause (Summary, "Before"): CI logs and `scratch/repro/probe-events.log` runs 5 and 53, `../verify.md` claim 1.
- "4 save timeouts in 168 ... none in 127 completed loops": `grep -ci "timed out"` gives 2 (`probe-baseline.log`),
  2 (`probe-events.log`), 0 (`probe-fix.log`); `investigator/investigation.md`: 2/80 + 2/88, 127 of 127 completed.
- "Requirements: no behaviour change": the diff touches no `src/` or `requirements/` file.
- "Local gates: `just check` on Windows at 2cd8bfd": `conflict-resolver/conflicts.md` ("Head after: 2cd8bfdd",
  "`just check`: passed (exit 0, all 15 steps passed, ...)"); 15 logs in `out/reports/check/`, dated 2026-12-10 00:23 to 00:26.
- "Review: approved": `chantier log CR-583`, 23:27:20Z "move 50bdf82..2cd8bfd (conflict) inspector approved at 2cd8bfdd...".
- "CI green": `gh run list --branch <branch>`: 48430642176 (pull_request), 48430647370 and 48430652194
  (workflow_dispatch) completed success at 2cd8bfdd; `comment-write` done in both heavy runs (`../verify.md` claim 3).
  `gh pr checks 665` still lists `visual-scope pending`: job 148756007765 has `conclusion: success`,
  `completed_at: 2026-12-09T23:27:44Z` with a stale `status: in_progress`; its run is completed success.

## Known gaps: PASS

- Race not forced, focus path inferred: `investigator/investigation.md`.
- Undo with the preview open: `test/integration/commentWrite.test.ts` `showSource()` then `executeCommand("undo")`, lines 143-144, unchanged.
- "no real-window check saves a repaired document while a preview is open": `git grep -nE
  "REVIEW-235|COMMENT:t_1a2b3c4d|repairOnSave|planMarkerRepair|marker repair" -- test tests ':!test/unit'`: the only
  hits under `test/integration/` are in `commentWrite.test.ts` (`repairOnSave`).
- Registered at activation, no preview needed: `src/host-vscode/activation.ts:188`, `src/session/hostEvents.ts` `onDocumentWillSave`.
- Earlier step failed once: `ci-48424221920.log:142` `STEP failed: stock-coexistence`;
  `ci-48424221920-int1-rerun.log:954` `STEP done: stock-coexistence`.
- No `**UNVERIFIED:**` claim, no accepted failed claim, no `before-after.md` pair (nothing visual).

## Decisions and tickets: PASS

`02-answers.md` holds one answer (destination batch), no product decision. `01-intent.md` has no `issue:` line.

Wording: none.

VERIFIED
