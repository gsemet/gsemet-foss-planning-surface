# Answers

Destination: running batch (batch-36), as the owner asked on 2026-12-15 before the grill.

| Q | Question | Answer |
| --- | --- | --- |
| Q1 | Where exactly does the mouse drag fail on the Gantt? | The owner does not know: "align the behaviour with the Timeline." |
| Q2 | Scope, after the Griller's own try on the running board (drag from empty background, from a bar, at zoom 1 and at 3.4x: all pan the Gantt; a press on a CR row of the left column does not drag, on the Timeline neither)? | Reproduce first, then fix. Criterion: the Gantt drags wherever the Timeline drags, with a test. If nothing is found broken, the Coder says so and hands back with no code change. |

Notes from the Griller's try (not answers): the Gantt already binds `bindPan` and so `ui/pan-drag.js`,
like the Timeline. At zoom 1 the Gantt's content (640 px) overflows a 566 px box, so the box pans.
A window wide enough that the Gantt fits at zoom 1 makes `fits(box)` in `pan-drag.js` true: no drag, no
grab cursor. This is a lead for the Coder, not a finding.
