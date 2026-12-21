# An edge grip cannot go back to the start of its block

Reported by the owner, 2026-12-21: when the edge of a comment on text is taken with its grip (edge grips, 1.18.0), it cannot be brought back to the start of the block it is in: the drop is refused with the error "The comment cannot be placed here".

Wanted:
- Reproduce first with a core test of the edge move (src/core/comments, the placement of a moved start or end edge) and then in a real Studio window: say for which blocks (paragraph, list item, table cell, heading, admonition, quote, code block) and which edge (start or end) the move to the very first character of the block is refused, and which check refuses it.
- Fix it so an edge can be moved to the first character of its block, and to the last, as to any other position, for the start grip as for the end grip; a move that would really make the comment invalid (empty, crossing, outside the document) keeps its message.
- Keep the thread, its messages and the other threads unchanged; cover LF and CRLF; update the SwRS of the edge grips that the fix touches.

Priority P1, for batch-16 (owner's word: fix it too).