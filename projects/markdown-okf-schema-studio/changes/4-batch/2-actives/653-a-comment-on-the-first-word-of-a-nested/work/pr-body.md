## Summary

A comment on the first word of a block (a list item, a table cell, a note or card title, a footnote, a task item) used to start on the block's first character instead of the word the reader selected. The start marker is now placed by a catalogue of places that keeps the selected word as the start, and the read side resolves it back to the same word.

## Deliverables

- A start resolver and a catalogue of marker places (blocks, table rows, container titles, own-line and footnote forms).
- Delete and move keep the start on the selected word, including a move to the start of a block.
- Card and tab titles carry hidden markers; a placement matrix tests 25 block kinds, three words each, LF and CRLF, against several Markdown readers.

## Blast radius

Grade: 2. The comment writer and reader in `src/core/comments` change together; a revert restores the old placement.

## Known gaps

- **UNVERIFIED:** nothing is proven yet at a pushed head.
- The repair of old marker forms, the Python and Chromium rows, the requirement texts, the CFM version, the documentation and the real-window check are not done yet.
