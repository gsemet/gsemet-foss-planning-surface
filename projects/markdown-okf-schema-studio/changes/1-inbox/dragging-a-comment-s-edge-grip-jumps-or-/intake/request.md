# Dragging a comment's edge grip jumps or flickers under the mouse

Reported by the owner, 2026-12-21: the new feature that moves the edges of a comment on text (edge grips, 1.18.0) works, but while dragging with the mouse the highlight jumps or flickers.

Wanted:
- Reproduce first in a real Studio window (record the drag, say what changes from one frame to the next: re-render of the page, highlight rebuilt, grip repositioned, selection reset) and find the cause in the page code of the edge grips, then pin it with a test where the layer allows.
- Fix it so a drag is smooth: no jump, no flicker, the highlight follows the pointer, on the first drag and on later ones, in a plain paragraph, a list, a table cell, a nested admonition and a code block.
- Keep the committed edge, the undo and the thread unchanged; update the SwRS of the edge grips if the fix touches it; if a performance figure is relevant, say it.

Priority P1, for batch-16 (owner's word: reproduce and have it fixed).