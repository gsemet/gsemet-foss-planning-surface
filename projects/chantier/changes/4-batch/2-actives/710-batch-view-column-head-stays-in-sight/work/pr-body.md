## Summary

In a narrow window, scrolling a project's Batch view (Graph or DAG) left only the line of buttons in sight: the title and figures were gone and there was no column head at all. The whole top block now stays, as on the multi-project Batches page, and only what is under it scrolls.

## Deliverables

- On a narrow Graph or DAG, the title row, figures, banners, tabs, line of buttons and a new column head (project, batch, state, merged of total, spend) stay in sight. The legend and the pull requests stay under the drawing; on a narrow touch screen wider than 960px the pull requests stay beside it.
- When less than 200px would be left under that block, the title and figures scroll away and the line of buttons and the head stay.
- The wide page and the Batches page are meant to look as before.

## Blast radius

The layout and scrolling of one page of the web client change, with a few shared helpers. Nothing is stored; a plain `git revert` restores the previous behaviour.

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 1

## Autonomous decisions

- The narrow page now works like the Batches page: the view fills the window and only the part under the head scrolls.
- The tabs stay with the block, since they sit between the figures and the line of buttons.
- The project mark in this head is smaller (22px), which keeps the head at 60px on a phone instead of 72px.
- With a mouse, the page keeps room for its scrollbar on these two tabs so that the low-window switch cannot flip back and forth.

## Known gaps

- **UNVERIFIED:** not tried on a real phone, Safari or Firefox; the browser checks ran on Playwright's Chromium.
- With a mouse, an empty strip about 10px wide shows at the right of a narrow window.
- On the narrow Graph, the `−` button does not shrink the column below the width of its box, as before this change.

<details>
<summary>Details</summary>

## Changes

- `js/views/batch-stay.js` and `css/views/batch-stay.css` (new): the block that stays and the low-window switch.
- `js/views/batches.js`: the column head's markup is now shared by both pages.
- `js/views/batch.js`, `batch-graph-view.js`, `batch-dag.js`: the narrow Graph and DAG draw the head.
- `js/views/batch-graph-layout.js`: centring and **Recentre** count the block.
- `DESIGN.md`, `docs/chantier-web.md` and one docs picture follow.

## Human decisions

- The whole top block stays in sight, as on the multi-project Batches page: title, figures, line of buttons and column head.
- No column head on a wide window, where the page does not scroll.

## Impacts

Users of a narrow window or a phone keep the context of the batch while they read its CRs. Less height is left for the drawing.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `f484a69`: `just check-changed origin/main`: pass, run on the same tree before its commit
- [x] Evidence: before at `4b79d1d`, after at `f484a69`
- [x] Review: approved at `f484a69`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-710, batch-38.
