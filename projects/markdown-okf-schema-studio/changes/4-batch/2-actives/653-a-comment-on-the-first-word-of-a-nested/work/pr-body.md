## Summary

A comment on the first word of a block (a list item, table cell, note or card, footnote, task item, or a word of a note title) used to widen to the whole block or lose its grips. The start marker is now placed by a catalogue of places that keeps the selected word as the start; the read side resolves it back to the same word, so the highlight is exactly the selected word and both edge grips stay. A grip can also be dragged back to the first character of a block.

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

- A task item's start is written `- [x]  <start>` (two spaces after the box), so MyST-Parser and Sphinx keep the checkbox. The first spec text had one space. Deleting such a thread removes one space of an author's own multi-space gap.
- `- **Inner** text` takes the inline form inside the bold, which reads valid in every reader, instead of the list-item form.
- In a plain reader with no footnote support a footnote marker line reads as a link reference definition, which is worse than the "one more break" the specification stated; the requirement wording says so.
- CFM 0.1 is edited in place rather than bumped.

## Known gaps

- **UNVERIFIED:** nothing is verified at a pushed head yet; CI and the real-window run are pending.
- No Chromium row selects a tab-title word, because a tab label is a page button a reader cannot select; a planner row covers it.
- GitHub's renderer on the task-item form is not measured yet.
- `just check` was run at the pushed head: its `unit` step stalled on the site browser tests of a loaded machine with no failure, and `release-tests` fails locally on a scoop `node` shim, not on this change.
