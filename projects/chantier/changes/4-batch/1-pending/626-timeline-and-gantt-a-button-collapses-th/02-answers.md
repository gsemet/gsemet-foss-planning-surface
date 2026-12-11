# Answers

Short name: `column-collapse`

Answers taken from the grill of `phone-views` (the user, 2026-12-11), which this CR was split from:

1. column-collapse-Q1 (from phone-views-Q4): **The collapsed column.** Collapsed by default on a phone (only "CR-xxx" stays), open elsewhere; the choice is kept in the browser. The user's words: "Réduite sur tel mais sur le tap il y a un tooltip qui s'affiche pour montrer qu'elle tâche c'était": a tap on a collapsed CR shows a tooltip naming the task (the CR's title).
2. column-collapse-Q2 (from phone-views-Q5): **One CR or two.** A. Two CRs: this one (the collapse) first, the whole-screen view with its gestures after.

Settled by the Chief of Staff (the same reading as in phone-views, no question to the user):
- The button is offered at every width on the Timeline and the Gantt; "open elsewhere" means open by default.
- Collapsed by default at 760px or less whatever the pointer (the board's phone breakpoint), open above; on a desktop window narrowed with a mouse this is the one change beside the button.
- Timeline lanes with no CR number (the lead, the stack driver, the QA drivers): collapsed, they keep their colour square alone; a tap shows their full name in the same tooltip.
- One choice, shared by the Timeline and the Gantt, kept in the browser.
- A tap on a collapsed CR: the first tap shows the tooltip (the CR's title) and opens nothing; a second tap on the same CR opens its folder as today; a tap on another CR moves the tooltip there; on an open column a tap opens the folder at once, as today. Enter on a focused CR and a mouse click still open the folder; a mouse's hover on a collapsed head shows the title.
- The Kanban has no left column and no change.
- Acceptance: the Verifier proves it on a touch emulation and the PR says "not tried on a real phone"; the user tries it on their phone before their yes to merge.
- Destination: running (paused) batch batch-35, first of the two (before phone-views).
Spec critic: no (small, no touch gesture).

Settled by the Chief of Staff after the spec-writer's open questions (no question to the user; the spec already reads them this way):
- column-collapse-S1: with no kept choice, the default follows the window and is read each time the view is drawn (a phone turned to landscape, a window dragged across 760px).
- column-collapse-S2: once the button is pressed, the kept choice applies at every width in that browser.
- column-collapse-S3: collapsed, a Gantt row drops its PR link ("only CR-xxx stays").
