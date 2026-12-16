## Summary

The Graph of a batch and the Batches page of "All projects" were two separate implementations. They now share one view: one column or many, with Finished on top, In progress in the middle and Coming at the bottom, in full-width bands that line up across the columns. The view opens centred on what runs now and follows it as CRs move.

## Deliverables

- One shared view for the Batch page's Graph tab and the Batches page: three bands in every column (empty ones say so), band heights aligned across columns, one scroll for the whole row with shadows at the edges, background drag, a `‹ › − +` group, Ctrl + wheel and a "Narrow columns" button, with the chosen width kept in the browser.
- Centring on the middle of In progress, following until the user scrolls vertically, and one "Recentre" button.
- Every declared dependency is drawn; one whose first CR is finished is dashed and lighter; a ring marks where an arrow starts; hovering a card lights its own arrows and linked cards and dims the rest of its column.
- A legend of the arrows and of the states present; a closed batch shows its Finished band with its recorded dependencies dashed.
- On a narrow screen the Graph tab keeps its page-scrolling layout with the PR list below it.
- No screenshot yet: the screenshots are attached at the closing.

## Blast radius

Grade: 2. The web client's Batches page and Graph tab change together and share the arrow and card code with the Gantt. Reverting the PR restores the previous views.

## Known gaps

- The retaken pictures open on the In progress band, as the view does, so the Finished and Coming headings are out of frame.
- Under 240px a card title wraps without a two-line clamp, because a design test forbids `line-clamp` on the card title.

<details>
<summary>Details</summary>

## Changes

A new `batch-graph-view.js` holds the bands, their alignment, the centring, the shadows, the drag, the width steps and the legend; `batches.js` and `batch.js` use it. The two-box drag mode, the per-column scroll boxes, the centring table and `reducedEdges` are removed. The design notes and the web documentation follow.

## Test plan

- [x] New or changed tests (they fail on the previous code): a Node probe for bands, widths, centring, met arrows and the sideways-drift rule, and the structure tests
- [ ] Local gates at `c568883`: None: the PR's CI is the pre-push gate
- [ ] Evidence: before at `<sha7>`, after at `<sha7>`
- [x] Review: approved at `351c21c` (code), `c568883` (pictures)
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-648, batch-36.
