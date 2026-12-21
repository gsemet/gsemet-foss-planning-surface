# A comment on the first word of a nested admonition lands outside it

Reported by the owner, 2026-12-21: in an admonition or a grid, a comment put on the first word of that admonition, above all when it is nested, is stored at the first (outermost) level: the thread is anchored to the outer container instead of the inner admonition the word belongs to.

Wanted:
- Reproduce first, with a core test of the placement (src/core/comments, inline placement and the source positions of nested directive blocks: admonition inside admonition, admonition inside a grid and grid card, comment on the very first word of the body or of the title) and then in a real Studio window; say which source positions are wrong.
- Fix it so the thread is placed at the block the selected word is in, at every nesting depth, in admonitions and grids, for a comment on the first word as for any other word.
- Keep the other threads and the other placements unchanged; cover LF and CRLF; update the SwRS of review comment placement that the fix touches.

Priority P1, for batch-16 (owner's word: reproduce and have it fixed).