# Answers

Short name: kanban-scroll-shadow

1. kanban-scroll-shadow-Q1: **What is wanted.** A small shadow that shows where a column can still scroll (user, 2026-12-16).
2. kanban-scroll-shadow-Q2: **Details, not asked.** The user said "ok, lance" to start the spec-writer directly (2026-12-16). The Chief of Staff's defaults, which the user may flip: a shadow on the top edge and on the bottom edge, each only while content is hidden on that side; also while a card is dragged or the zoom changes; it never blocks a click; the compact-cards mode and the narrow screen behave the same; light theme only (the board has no dark theme); a screenshot of a scrolled column in the PR.
3. kanban-scroll-shadow-Q3: **Destination.** The running batch (batch-36), user, 2026-12-16 (factory mode). Overlap: the Graph view CR (`batch-graph-view-upcoming-in-progress-pa`) also draws shadows; its drag and shadow code may be shared, the second one rebases.
4. kanban-scroll-shadow-Q4: **Writer's three questions.** The "dragged" of Q2 means the board's background drag, not a card; the shadow is for the Batch kanban only, not the Triage; the size is chosen by the Coder and judged by the user on screenshots. User, 2026-12-16, "oui, les 3".
