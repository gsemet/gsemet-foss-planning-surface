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

Settled by the Chief of Staff after the spec critic (no question to the user):
- phone-views-S7 (touch tablet, 761 to 1100px, sidebar still shown): the view takes the main area's whole height beside the sidebar, with no bar height subtracted and the breadcrumb bar scrolled away. The phone (760px or less) takes the whole screen.
- phone-views-S8 (column collapsed by default in a narrow desktop window with a mouse): yes, at 760px or less whatever the pointer, the board's phone breakpoint; the spec's "unchanged on the desktop" sentences name this exception.
- phone-views-S9 (how the phone behaviour is accepted): the Verifier proves it on a touch emulation and the PR says "not tried on a real phone"; the user tries it on their phone before their yes to merge.
- phone-views-S10 (details for the writer, not behaviour): add `scripts/docs_screenshots.py` (phone variants of the three tabs) to what changes; the move to another view or project resets the scroll on the phone's scroller too (`js/main.js`); a mouse's hover on a collapsed head shows the title (the existing `title` is on elements the collapsed column drops); the section 3 bullet on lane heads says "but for a collapsed head (section 4)"; the media query is the same text in the views' sheet and in one JS constant, with a test that the two are equal; the bar's minimum height is a figure in the spec and in `DESIGN.md`.

phone-views-Q5: **One CR or two.** A. Two CRs. This CR keeps points 1 to 3 of the intent (the whole-screen view, the way out, the gestures) and the touch-tablet rules S1 and S7 and the acceptance S9. Point 4 (the collapsible CR column: Q4, S3 to S6 and S8) moved to the new CR `column-collapse` (`1-inbox/timeline-and-gantt-a-button-collapses-th`), which goes first in batch-35; this one comes after it. The spec must drop the column's section, its tests, screenshots and DESIGN lines, and say it comes after `column-collapse`.
