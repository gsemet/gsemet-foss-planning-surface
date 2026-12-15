# Intent

The web board's PRs-to-review block misbehaves in a narrow window: the draft PRs are drawn outside the "PRs to review" item and the block has no maximum height, so it pushes the kanban columns down. The user also wants the Batch kanban to gain zoom controls and a compact-cards toggle.

Wanted:
1. Draft PRs drawn inside the "PRs to review" item, on every board page that shows the block (kanban, graph, timeline, gantt, home, overview, PRs page).
2. The block capped in height at every width, scrolling inside, so it never pushes the page or the kanban columns.
3. The Batch kanban: zoom controls, horizontal pan like the Timeline view (the kanban already has pan buttons: verify), and a toggle that shows the cards very small (CR number and a few letters of the title). Zoom and toggle are remembered per browser.
