# Answers

Destination: the running batch (batch-36, factory mode) — proposed in the request, to be confirmed at "grilled enough".

## Q1 — What a plain click does

A plain click selects that CR and replaces the previous selection; Ctrl+click (Cmd+click on macOS) adds or removes one CR. The block's present click behaviour (it announces/reads the block) stays as well.

## Q2 — Range marks on the ruler

The user asked for a mockup, then rejected its three variants (`work/mockup-range-marks.html`, not a target): the Timeline is good but already very loaded, and the mockup's selection (frames, band, pills) was not understood. User's words (2026-12-16): "je veux juste que les items que je clic soit selectionnee comme elles le sont actuellement, que la barre du haut avec les heures soit sticky". So: no frame, band, bar or pill added; a clicked item keeps the look the view already gives it today. This replaces the request's range marks on the ruler, unless Q4 says otherwise.

## Q3 — Vertical lines (added by the user)

The vertical lines "peut etre un tout petit peu moins prononcees": slightly less pronounced at rest.

Fact found (2026-12-16): today hovering or focusing a block lights its lane's curves (`light()` in `js/views/batch-timeline.js`: opacity 1, others 0.18, 0.55 at rest) and shows its read-out; it goes out when the pointer leaves the lane. The curves meet the lead's line at the start and the return, so lit curves already show where the work starts and ends.

## Q4 — What stays stuck at the top

The hours and the lead's (Foreman's) line with its points, about 80px. The lit lines of a selected item therefore always show its start and end on that line; this is the request's "see where it starts and ends", with no range mark added.

## Q5 — What a click keeps lit

The run (one passage of one agent) the clicked block belongs to: its start line and its return line only, not the whole lane as hover does, and not every lane of the CR. This refines Q1: the unit selected is the run, not the CR.

## Q6 — Grilled enough? (open)

Full restatement sent 2026-12-16; the user answered "montre moi". An interactive prototype made from the real Timeline of batch-36 is in `work/prototype-timeline.html` (stuck band, click, Ctrl/Cmd+click, Escape, three strengths for the lines at rest: 0.55 today, 0.42, 0.35). Awaiting the user's verdict on it, the strength chosen and the destination.

User's verdict on the first prototype (2026-12-16): "c est bien", with two remarks.

## Q7 — Moving by hand in every direction (added by the user)

The user wants to drag the Timeline with the mouse in all directions, down included, not only sideways. Fact: the prototype's drag was sideways only (its own defect); the board's `js/ui/pan-drag.js` already moves both axes, but refuses a drag that starts on a block or a lane head. Proposed: on the Timeline a drag may start anywhere, a block or a lane head included; under 5px of movement it is a click. Prototype v2 does it for blocks and background.

## Q8 — The selection must be seen at once (reported by the user)

"je n ai pas la selection de l item quand je clique": the hover had already lit the whole lane, so the click changed nothing visible while the pointer stayed on it. Proposed, in prototype v2, not yet confirmed: the selected run's blocks take a 2px outline in their own lane colour, and while something is selected, hovering no longer lights a lane (the read-out still follows the pointer). The outline amends Q2's "no frame added" on the clicked blocks only.

Still open: the strength of the lines at rest (0.42 proposed) and the destination.

## Q9 — A small highlight on the top bar (added by the user, amends Q2)

The user, 2026-12-16: the selection is now seen; "il faudrait un petit highlight en haut sur la barre du haut". So each selected run also marks its span on the hour ruler. Proposed in prototype v3: a light tint (opacity 0.2) of the run's lane colour behind the hours, from its start to its end; no pill, no text, no frame; two spans that overlap both show. An open run's tint stops at its last block, at now. Awaiting the user's verdict on its look.

## Verdict on prototype v3 (2026-12-16)

The user: "Oui, c'est bon". `work/prototype-timeline.html` is the target for: the outline of the selected run (Q8), no hover lighting while something is selected (Q8), the tint on the hour ruler (Q9), dragging in every direction, from a block too (Q7), and the lines at rest at 0.42 (Q3, the prototype's default). Its page controls are not part of the change.

## Restatement and destination (2026-12-16): grilled enough

Restated to the user in ten points (they are in `01-intent.md`); answer: "Complet, batch en cours". Destination: batch-36, after CR-638, CR-643 and CR-649, which touch the same view.

Destination: running batch batch-36.
Spec critic: none. The user approved a working prototype, the change is one view's look and mouse handling, and it is cheap to undo.

## Q10 — CR-638's slot lines in the fixed band (spec question 1)

The user, 2026-12-16: "Oui, fixées aussi". The band holds everything from the hours down to the lead's line: 124px high with one slot line, 166px with two.

## Q11 — Escape with something open over the Timeline (spec question 2)

Decided by the Griller, told to the user and not an answer of theirs: the page's present order, innermost first; Escape closes what is open, the next one clears the selection.
