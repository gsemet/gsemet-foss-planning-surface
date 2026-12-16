# Intent

Goal: on a batch's Timeline (Chantier Web), the user can always read the hours, and can keep one or several runs marked to see when each started and ended.

Agreed with the user on 2026-12-16; the approved look is `work/prototype-timeline.html` (its page controls apart).

1. The hours and the lead's line stay at the top while the view scrolls down.
2. A click on a block selects its run only (not the whole lane): its blocks are outlined, its start and end lines stay lit, and the hour ruler takes a light tint of the lane's colour from its start to its end.
3. Ctrl or Cmd+click adds or removes a run.
4. The selection stays when the pointer leaves, when the view is dragged and when the live view redraws. It ends with a page reload or a change of batch.
5. Deselect: click the only selected run again, click the empty background, or press Escape.
6. With no selection, hovering lights a lane as today. With one, hovering lights nothing more; the read-out still follows the pointer.
7. The mouse drags the view in every direction, from a block or a lane's head too. A press that does not move is a click; a drag never changes the selection.
8. A run still open has no end line, and its tint stops at now.
9. The vertical lines at rest are slightly paler (0.42 in the prototype, 0.55 today).
10. Keyboard: Enter on a block selects, Ctrl or Cmd+Enter adds or removes.

Out of scope: the Gantt, the kanban and the other views; pills, text or frames on the ruler.

Overlaps in batch-36, to come after: CR-638 (slot lines above the lead's line, so the fixed band's height changes), CR-643 (the shared drag code), CR-649 (each CR once on the live Timeline: lanes and their keys change).
