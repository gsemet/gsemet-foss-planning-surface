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
