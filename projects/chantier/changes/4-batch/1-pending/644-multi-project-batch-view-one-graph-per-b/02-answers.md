# Answers

Grilled with the user in French, 2026-12-15. Answers recorded in English.

## Q1. Where the view lives

- A new page of the "All projects" views, listed in the sidebar **right below "Notifications"** (the
  sidebar's word for the `inbox` view), so between Notifications and History on "All projects".
- The user first said "I did not understand" to a question that offered three placements, then
  restated it: "add a page in the multi-project view, below notifications".
- Not an entry of a single project's sidebar, and not a tab of the Batch page: the page exists on
  "All projects" only (the registry's `overview` module, no project module).

## Q2. Which columns

- One column per batch that is **running or paused**, over every project of the surface.
- A project with no open batch has no column. Closed batches never show.
- When no project has an open batch, the page says so in one sentence (empty state).

## Q3. A column's head

- A column is named by its project and its batch (e.g. `chantier · batch-36`), with the batch's
  state (running or paused) and its key figures (CRs merged of the total, spent).
- The title is a link: a click opens that project's Batch page.

## Q4. Centring on the tasks in progress, and the user's drag

- Each column stays centred on its batch's tasks in progress (the "In progress" band of the graph)
  and re-centres by itself when they change (a CR starts, merges, a state changes).
- A drag of a column by the user suspends the re-centring of that column. A "Recentre" button on the
  column puts it back in follow mode (the exact place of the button, per column or page-wide, is the
  spec-writer's call, restated in the grill's last restatement).

## Q5. Nothing in progress

- When a batch has no CR in progress (paused, all queued, or all finished), its column centres on
  the boundary between the Finished and the Coming bands: where the finished CRs stop and the first
  queued one (the "next") begins.
- With no queued CR: the bottom of the last finished CR. With no finished CR: the top of the first
  queued CR.

## Q6. Moving around

- Each column scrolls vertically on its own (its own scroll box), so each is centred on its own
  tasks in progress; the columns' row scrolls horizontally as a whole.
- A mouse (or pen) drag on a column's background moves that column vertically and scrolls the row
  horizontally, like the other graph and board views (`ui/pan-drag.js`: not on a card, link or
  button; a drag that moved opens nothing; a finger scrolls natively).

## Q7. Many columns, narrow screen

- Each column has a fixed reading width; the row overflows and scrolls horizontally. On a phone a
  column takes the screen's width and the row snaps to it, the next columns beside it.
- The page follows the narrow-screen rules of CR-634 (merged in batch-36): no sideways scroll of the
  page itself, only of the row.

## Q8. Order and hiding

- No reorder and no hide: a fixed order, the surface's project order (the project picker's), the
  batches of one project (if a project ever runs two) in the batch number's order.
- To add later only if the use asks for it.

Destination: running batch batch-36.

Chief of Staff's decisions on the spec's four open questions (the user was not asked; the writer's proposals kept; the user may flip any of them), 2026-12-15. They replace the spec's "Questions for the Chief of Staff":
- Q9: the menu entry is "Batches" (fr "Batchs").
- Q10: the wheel, the keyboard and a finger scroll suspend a column's centring, as a drag does; the per-column "Recentre" button brings it back.
- Q11: light screenshots only (the board has no dark theme).
- Q12: the second open batch for the pictures lives in the capture script's own copy of the demo, for this page only; the published demo and the existing pictures do not change.
