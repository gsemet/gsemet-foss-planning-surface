## Summary

A comment on the first word of a block (a list item, table cell, note or card, footnote, task item, or a word of a note title) used to widen to the whole block or lose its grips. The start marker is now placed by a catalogue of places that keeps the selected word as the start; the read side resolves it back to the same word, so the highlight is exactly the selected word and both edge grips stay. A grip can also be dragged back to the first character of a block. Deleting a task-item thread keeps every space after its box.

## Deliverables

- A start resolver and a catalogue of marker places (inline after a sign, own line, list and footnote forms), used by write, delete, move and reading.
- Moving an edge to the start of any block keeps the thread a text thread with both grips.
- Card and tab titles carry hidden markers; a word of a container title keeps both grips.
- Comments written by earlier versions read right and are rewritten into the new places at the next save.
- A placement matrix (JS readers and a Sphinx/MyST-Parser Python matrix, wired into `just sphinx-check`) checks that each place leaves every reader's rendering unchanged, except the listed accepted costs.
- Requirement texts (REVIEW-045, 046, 049, 055, 064, 082, 083), the CFM specification (edited in place at 0.1), the user docs and the writing skill follow the new places.

## Blast radius

Grade: 2. The comment writer, reader and move planner in `src/core/comments` change together, and a comment's source form changes at the next save. A revert restores the old placement, and files already rewritten keep valid markers.

## Autonomous decisions

- A task item's start is written `- [x]  <start>` (two spaces after the box), so MyST-Parser and Sphinx keep the checkbox. The first design had one space. Deleting such a thread gives back every space the author wrote.
- `- **Inner** text` takes the inline form inside the bold, which reads valid in every reader, instead of the list-item form.
- In a plain reader with no footnote support a footnote marker line reads as a link reference definition, which is worse than the "one more break" first planned; the requirement wording says so.
- CFM 0.1 is edited in place rather than bumped.

## Known gaps

- In a plain reader with no footnote support (markdown-it, marked), a footnote start reads as a link reference definition: `[^1]` shows as a link and the footnote body as a code block. This is worse than the "one more break" first planned; the owner accepted it, and it is written the same way in the requirement and the user docs.
- No Chromium row selects a tab-title word, because a tab label is a page button a reader cannot select; a planner row covers it.
- `just preflight` and a whole local `just check` were not completed on the Windows machine (the `unit` step stalls on the site browser tests, `release-tests` fails on a scoop `node` shim); CI runs them.

## Test plan

- [x] Placement, reading, repair, move and session tests, the 301-case JS matrix and the 304-case Python matrix (`just sphinx-check`) pass at a7574a5 (the `just sphinx-check` matrix carried from an earlier head); the reproduction rows fail on the base and the matrix fails when a place is made unsafe.
- [x] Chromium highlight, grip and drag rows pass (34 of 34) at a7574a5.
- [x] Real Studio window (VS Code 1.151.0) at an earlier head of this branch (carried, the later change touches no case of it): the first word of a nested note, a card, a list item and a paragraph saves its start inside the block, highlights only the word and shows both grips; the base glues the start to the block before.
- [x] GitHub's renderer shows the checkbox of `- [x]  <start>`, an alert and `- **Inner** text` unchanged.
- [x] CI is green at a7574a5.
- [ ] The heavy CI run at a7574a5 (real VS Code jobs) is run after this push and is not yet green.
- [x] Verified at a7574a5.
