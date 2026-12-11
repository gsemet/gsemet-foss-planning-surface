# Answers

Short name: `phone-views`

1. phone-views-Q1: **How the view takes the whole screen on a phone.** A. The page scrolls: the user scrolls down, the header leaves, the view catches the top of the screen and takes all of it. No "full screen" button for now.
2. phone-views-Q2: **How to leave the view.** B. A thin bar at the top of the view, always visible, with an arrow: a drag from it up or down scrolls the page; a tap on it returns at once to the header.
3. phone-views-Q3: **Which screens.** A. Phone and touch tablet (narrow screen) only; the desktop stays as it is.
4. phone-views-Q4: **The collapsed left column.** Collapsed by default on a phone (only "CR-xxx" stays), open elsewhere; the choice is kept in the browser. The user's words: "Réduite sur tel mais sur le tap il y a un tooltip qui s'affiche pour montrer qu'elle tâche c'était": a tap on a collapsed CR shows a tooltip naming the task (the CR's title).

Also asked by the user in the request (not a question): inside the full-screen view, one finger pans both ways, two fingers zoom, and a zoom button stays; the collapse button is for the Timeline and the Gantt.

Settled by the Chief of Staff (implementation, not asked): how the view catches the top of the screen, how a gesture is told from the page's scroll, the exact bar and button design.
- Destination: running (paused) batch batch-35 (phone-views, grilled-enough: B).
Spec critic: yes (touch gestures have traps: browser bar, scroll chaining).

Settled by the Chief of Staff after the spec-writer's open questions (implementation or plain reading of the user's words; no question to the user):
- phone-views-S1 (which screens): "phone and touch tablet" = `(max-width: 1100px) and (pointer: coarse)` for the page scroll, the bar and the gestures; the collapsed default of the CR column is 760px or less. The desktop and a narrow desktop window with a mouse stay as they are.
- phone-views-S2 (Kanban zoom): none. The user asked for zoom on the views that have it (Timeline, Gantt); the Kanban keeps no zoom.
- phone-views-S3 (collapse button on desktop): the button is offered at every width on the Timeline and the Gantt ("open elsewhere" means open by default, not without the button).
- phone-views-S4 (Timeline lanes with no CR number: the lead, the stack driver, the QA drivers): when collapsed they keep their colour square alone; a tap shows their full name in the same tooltip.
- phone-views-S5 (one choice or two): one choice, shared by the Timeline and the Gantt, kept in the browser.
- phone-views-S6 (tap on a collapsed CR): the first tap shows the tooltip (the CR's title), a second tap on the same CR opens its folder as today.
