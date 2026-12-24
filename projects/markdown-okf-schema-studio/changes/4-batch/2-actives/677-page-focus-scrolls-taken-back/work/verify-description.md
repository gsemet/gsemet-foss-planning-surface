# CR-677 description pass, PR 800 (batch-16)

Result: NOT VERIFIED. Two items of the posted body are wrong: one "Before" fact and one invented autonomous decision.
Head: a5db4e55e4b0d6f50fa705dd29d338fbbafb5664
Failed: D2 (Deliverables, list field row), D5 (Autonomous decisions)
The code claims C1 to C10 stay as judged in verify.md; no code change is needed.

Body judged: as posted on the forge (`gh pr view 800 --json body`), kept in `scratch/pr-body.posted.md`; it equals `scratch/pr-body.checked-1.md` but for the last newline. `headRefOid` is a5db4e55; `git rev-parse origin/main` is 2ad92058.

## Failed

D2 FAILED (a5db4e5). Deliverables, row "Item added to a list field taller than the window | focused input above the window | focused input in the window". It gives no condition, and before the change the item stayed in the window unless the page also lost height in the same frame.
- `verifier/probe-all.md`, base: "Enter in item 5, no other change" 1500 -> 379, input in window, reported; "Add item button, no other change" 300 -> 1623, input in window.
- `../evidence/c1-focus-run-raw.md` line 25, base: 1500 -> 379, "379; reported"; only with the height change it rests at 1154.
- The Chromium test behind the row hides the `summary` row in the frame of Enter (`test/page/ownScrollInChromium.test.ts:240`).
- Replacement row: "| Enter for a new item in a list field taller than the window, during a height change | focused input above the window | focused input in the window |" (the Add item button leaves the input below, not above, so the row names Enter).

D5 FAILED (a5db4e5). Autonomous decisions: "Which focus calls changed was decided by a browser run on the previous code: a call that does not move the page was left alone." This is the owner's decision (specification, Decisions, 2026-12-23: "start with a run that shows which focus calls move the page; change only those"), and the body already lists it under Human decisions. No agent took it. Fix: remove the section "Autonomous decisions" with its bullet.

## Checked and right

D1 (a5db4e5) Renders: `gh api markdown` (gfm) gives 10 `h2`, 2 tables, 8 task boxes, 0 images.
D3 (a5db4e5) Other rows and the Summary: find bar 1543 -> 41 before, 1543 -> 1543 after; dialog 1500 -> 41, then 1500 -> 1500; radio during a height change, option out before and in after (verify.md C8, C9, C5 and table). The other moves named are the C3 cases.
D4 (a5db4e5) Changes against `git diff 2ad92058..HEAD`: `ownScroll` passed to checkboxes, tabs, codeCopy, inlineThread (`runtime.ts`), used by the list editor through `rt`; `preventScroll: true` in `findBar.ts` close and `hostDialogs.ts` closeDialog; requirements, `docs/scroll-anchoring.md`, `CHANGELOG.md`. "Embedded page only": `git grep previewConfirm|previewPickerListing src` finds the one sender in `src/host-web/webUi.ts`, none in `src/host-vscode`.
D6 (a5db4e5) Human decisions match `02-answers.md` and the specification. Known gaps: the browser's own scrolls (specification, Out of scope) and ArrowUp on the handle (`evidence/c1-focus-run.md`, base; `verifier/focus-run-head.md`, head). verify.md has no UNVERIFIED claim; all four image pairs were captured. No `issue:` line, no `STALE` mark.
D7 (a5db4e5) Requirements table: the 8 requirement files of `git diff --stat` are the 8 rows; source and test files match the diff.
D8 (a5db4e5) Boxes: tests (`verifier/new-tests-on-base.log`: 20 fail on base; the 2 new ones that pass are the two controls named); `just requirements-update` (`coder/r1.md`, `coder/r2.md`); changelog (diff); `just check` (`check-a5db4e5.log`, `check: passed`; Driver's note "before first push at a5db4e5"); Review (log: "r2 inspector approved at 2ad92058", "r2 approved, committed as a5db4e5"); evidence (`verifier/evidence/before-after.md`); Verified (log: verdict VERIFIED at a5db4e55); CI (`gh pr checks 800`: all run checks pass, real VS Code jobs skipped).
D9 (a5db4e5) Impacts holds "No visual change" with its reason; the body carries no image, so no look. Title matches the change. Internal references last, before the Claude Code line.

## Wording

Wording: Deliverables: "and Reply pressed on an empty comment." -> "and Reply pressed with an empty reply box."
