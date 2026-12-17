## Summary

The Graph of a batch and the Batches page of "All projects" were two separate implementations. They now share one view: one column or many, with Finished on top, In progress in the middle and Coming at the bottom, in full-width bands that line up across the columns. The view opens centred on what runs now and follows it as CRs move.

## Deliverables

- One shared view for the Batch page's Graph tab and the Batches page: three bands in every column (empty ones say so), band heights aligned across columns, one scroll for the whole row with shadows at the edges, background drag, a `‹ › − +` group, Ctrl + wheel and a "Narrow columns" button, with the chosen width kept in the browser.
- Centring on the middle of In progress, following until the user scrolls vertically, and one "Recentre" button.
- Every declared dependency is drawn; one whose first CR is finished is dashed and lighter; a ring marks where an arrow starts; hovering a card lights its own arrows and linked cards and dims the rest of its column.
- A legend of the arrows and of the states present; a closed batch shows its Finished band with its recorded dependencies dashed.
- On a narrow screen the Graph tab keeps its page-scrolling layout with the PR list below it.
- Narrow columns (400, 260, 180 and 124 px) keep a card's number, state icon and stage chip inside it: the top row wraps, the chip is cut with an ellipsis and a title takes two lines.

Batches page, before at `f3b9b2b` and after at `c568883`:

![Batches page before](https://github.com/user-attachments/assets/b576adb4-0189-4184-9b18-6db064e73b5e)
![Batches page after](https://github.com/user-attachments/assets/d9274341-a568-4492-ac1a-199218ade546)

Narrow columns at `ac7b6fe`, 180 px then 124 px:

![Narrow columns at 180 px](https://github.com/user-attachments/assets/30d1f93a-30fd-471a-9c93-8fcab9f9ae3d)
![Narrow columns at 124 px](https://github.com/user-attachments/assets/0a71a9c8-d376-438b-884c-d7940cfa5b43)

A closed batch with a recorded dependency, drawn dashed, at `ac7b6fe`:

![Closed batch with a dashed arrow](https://github.com/user-attachments/assets/a8ea8cbe-86b9-4d05-9c72-f6e23a8f925e)

## Blast radius

Grade: 2. The web client's Batches page and Graph tab change together and share the arrow and card code with the Gantt. Reverting the PR restores the previous views.

## Known gaps

- The retaken pictures open on the In progress band, as the view does, so the Finished and Coming headings are out of frame.
- Not proved in the browser: a column whose project subscription failed (the demo cannot force one), the one-project width ladder in a window wider than 2200 px, a column keeping its place after a width change, and a before picture of the Gantt (its behaviour and the diff show no change).
- Under 300px a card title in the graph takes two lines at most, with an ellipsis; a long word breaks with a hyphen.

<details>
<summary>Details</summary>

## Changes

A new `batch-graph-view.js` holds the bands, their alignment, the centring, the shadows, the drag, the width steps and the legend; `batches.js` and `batch.js` use it. The two-box drag mode, the per-column scroll boxes, the centring table and `reducedEdges` are removed. The design notes and the web documentation follow. The dashed arrows get their `met` class, and a narrow card keeps its number, icon and chip inside it (the top row wraps, the chip is cut with an ellipsis, the title takes two lines).

## Test plan

- [x] New or changed tests (they fail on the previous code): a Node probe for bands, widths, centring, met arrows and the sideways-drift rule, and the structure tests
- [x] Local gates at `ac7b6fe`: none, the PR's CI is the pre-push gate; the long gate `scenario` passed locally at `ac7b6fe`
- [x] Evidence: before at `f3b9b2b`, after at `ac7b6fe`
- [x] Review: approved at `351c21c` (code), `c568883` (pictures), `ac7b6fe` (narrow cards and arrows)
- [x] Verified at `ac7b6fe`
- [x] CI green at `ac7b6fe`

</details>

## Internal references

CR-648, batch-36.
