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
