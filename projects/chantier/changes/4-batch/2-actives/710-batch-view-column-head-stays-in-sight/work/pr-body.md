## Summary

In a narrow window, scrolling a project's Batch view (Graph or DAG) left only the line of buttons in sight: the title and figures were gone and there was no column head at all. The whole top block now stays, as on the multi-project Batches page, and only what is under it scrolls.

## Deliverables

- On a narrow Graph or DAG, the title row, figures, banners, tabs, line of buttons and a new column head (project, batch, state, merged of total, spend) stay in sight. The legend and the pull requests stay under the drawing; on a narrow touch screen wider than 960px the pull requests stay beside it.
- When less than 200px would be left under that block, the title and figures scroll away and the line of buttons and the head stay.
- The wide page and the Batches page are meant to look as before.

Graph, phone (375x812), scrolled: before `4b79d1d`, after `f484a69` (same web files as the current head).

| Before | After |
| --- | --- |
| ![before graph-phone](https://github.com/user-attachments/assets/9e03a1f5-0cf8-4aeb-a89e-739fce65412f) | ![after graph-phone](https://github.com/user-attachments/assets/1fb3f121-b50a-443d-ab64-73c1b6cda664) |

DAG, phone, scrolled: before `4b79d1d`, after `f484a69` (same web files as the current head).

| Before | After |
| --- | --- |
| ![before dag-phone](https://github.com/user-attachments/assets/d6aed2f2-97ab-44a2-a997-5b321cbb3627) | ![after dag-phone](https://github.com/user-attachments/assets/5b2a1106-30e0-4623-a192-f2fc930dd74c) |

Graph, narrow window (900x700), scrolled: before `4b79d1d`, after `f484a69` (same web files as the current head).

| Before | After |
| --- | --- |
| ![before graph-narrow](https://github.com/user-attachments/assets/fff60b06-12f1-45a9-a155-66d8f34fe68d) | ![after graph-narrow](https://github.com/user-attachments/assets/055fcfa3-3ce0-4b4f-8d03-3e1910de1747) |

DAG, narrow window, scrolled: before `4b79d1d`, after `f484a69` (same web files as the current head).

| Before | After |
| --- | --- |
| ![before dag-narrow](https://github.com/user-attachments/assets/3c543df3-5409-41fe-bda8-f0625a692885) | ![after dag-narrow](https://github.com/user-attachments/assets/24948edf-a5b1-4536-b39e-16abacd4cb90) |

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
- **UNVERIFIED:** the narrow-width audit script did not run where the verification rules ask (file path too long for it there).
- At 900x400 the legend tooltip is taller than the window and its lower part is under the bottom bar; scrolling shows it.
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
- [x] Local gates at `c769efc`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `4b79d1d`, after at `c769efc` (carried from `f484a69`)
- [x] Review: approved at `c769efc`
- [x] Verified at `c769efc`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-710, batch-38.
