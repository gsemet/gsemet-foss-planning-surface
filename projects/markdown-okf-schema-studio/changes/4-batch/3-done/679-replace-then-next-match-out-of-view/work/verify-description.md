# CR-679 description pass 2, PR #802

Result: VERIFIED

Head: 8765e1edb349ccc66c6c0b821f6236525d5f8ff8

open: none

## D1: the sequence diagram now matches the diff

Judged at 8765e1ed, short pass on D1 alone.

- Posted body: `gh pr view 802 --json headRefOid,body` gives head 8765e1ed; its body equals `pr-body.md` (compared, CR and end spaces aside).
- Change since the first pass: `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` changes the diagram's messages only.
- Source changes branch: `git diff e3d70802 8765e1ed -- src/session/features/sourceEdits.ts src/page/modules/findBar.ts` shows the host applying the edits then answering; the page keeps the replacement pending and scrolls once from `showReplaced` after the restore.
- Unchanged branch: `handleFindReplace` answers `unchanged: true` and returns before `apply`; `moveOn` selects the next match and calls `showCurrent(true)` at once.
- Rendering: the `alt` / `else` / `end` syntax read from the posted source; not rendered in an image.

## Rest of the body

Carried from the first pass, same head 8765e1ed, text unchanged: no other failure.
