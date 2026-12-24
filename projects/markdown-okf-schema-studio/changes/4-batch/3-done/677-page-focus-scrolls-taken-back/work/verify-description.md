# CR-677 description pass 2, PR 800 (batch-16)

Result: VERIFIED. The two failed items are fixed in the posted body; one wording line is left, which does not change the verdict.
Head: a5db4e55e4b0d6f50fa705dd29d338fbbafb5664
open: none
The code claims C1 to C10 stay as judged in verify.md.

Body judged: as posted on the forge (`gh pr view 800 --json body`), kept in `scratch/pr-body.posted.md`; `diff` with `pr-body.md` shows one trailing empty line only. `headRefOid` and the worktree `HEAD` are a5db4e55, `git status --short` is empty.

## Judged again

D2 VERIFIED (a5db4e5). Deliverables, row "Enter for a new item in a list field taller than the window, during a height change | focused input above the window | focused input in the window".
- Before: `verifier/probe-all.md` line 37, base, Enter in item 5 with a height change: 1500 -> 1154, input at -838..-806, OUT (above the window), not reported; verify.md C5 has the same on base.
- After: `verifier/probe-all.md` line 41, head: 1500 -> 32, input at 284..316, in window, reported.
- The test behind it (`test/page/ownScrollInChromium.test.ts:236-248`) presses Enter while the `summary` row is hidden and asserts that the new item has the focus and that the focus is kept.

D5 VERIFIED (a5db4e5). `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` removes the "Autonomous decisions" heading and its bullet, and the posted body has neither. The owner's decision stays under Human decisions.

D1 VERIFIED (a5db4e5). The changed body renders: `gh api markdown` (gfm) gives 9 `h2` (10 before, less the removed section) and 2 tables.

The same diff also has the earlier wording line applied ("Reply pressed with an empty reply box"). It has no other change.

## Carried

D3, D4, D6, D7, D8, D9 carried from a5db4e5: judged in the first description pass at this same head; the diff of the text does not touch them.

## Wording

The new row now covers Enter for a new item, so "Enter" in the list of "other" moves reads as the same one, and that list leaves out opening the editor and the Add item button (verify.md C3).

Wording: Deliverables: "the other list field moves (handle, drag and drop, remove, Backspace, Enter)" -> "the other list field moves (opening the editor, Add item, handle, drag and drop, remove, Backspace)"
