## Summary

A mouse drag was reported to still fail to pan the batch Gantt sideways, in a case nobody had reproduced. The Gantt was tried in a real Chromium browser across window widths, the file panel, zoom levels, drag starts, a running and a closed batch, and drags held across a repaint. No drag that started on the chart, with something to scroll that way, failed to follow the pointer (clickable CR rows, PR links and the open file panel keep their press), so behaviour is unchanged. One missing test case is added.

**The case is still needed.** If you see the drag fail, please tell us: window size, file panel open or closed, zoom level, the gesture (where it starts, which way), what happens, and whether the batch is running or closed.

## Deliverables

- A test case for a drag that starts on the pill at an arrow's origin, a start the existing drag test did not cover.
- The reproduction matrix (in the details below).

No visible change, so no screenshot.

## Blast radius

- **1**: test files only; a plain `git revert` restores the previous state.

Grade: 1

## Autonomous decisions

- With nothing failing, no code is changed; a test is added only for the pill at an arrow's origin.
- The Gantt is not made wider than its box at zoom 1, and a drag still does not start on a CR row: both are open questions below.

## Known gaps

- **The reported case is not reproduced.** Only Chromium was tried, with no real touch gesture and no other browser.
- **At zoom 1 most wide windows have nothing to pan sideways** (in a running batch 800px tall, only windows of 1280 to 1350px still have a little). There the chart is as wide as its box, so a horizontal drag cannot move anything. This is a likely source of the report. Should the Gantt be made wider than its box so that it always pans?
- **A drag from a CR row does not pan in a running batch.** Where the box overflows, such a drag can even scroll it against the pointer, because the browser selects text and scrolls by itself. Should a drag also start on a CR row, as it does on a Timeline lane head?

<details>
<summary>Details</summary>

## Changes

`tests/web_pan_drag.mjs` gains a `pill` case and `tests/test_web_pan_drag.py` expects it to pan.

## Test plan

- [x] No behaviour change (the new `pill` case also passes on the previous code)
- [x] Local gates at `73b3a98`: None: the PR's CI is the pre-push gate
- [x] Evidence: reproduction matrix run at `1c95153`; no after run, since no behaviour changed
- [x] Review: approved at `73b3a98`
- [x] Verified at `73b3a98`
- [x] CI green at `73b3a98`

<details>
<summary>Reproduction matrix</summary>


Demo planning surface (a copy): shop-api running, mobile-app closed (no arrows,
so no pills). Window height 800. One drag of 100px towards the side with the most room (`left` = the
pointer moves left). sw = scrollWidth, cw = clientWidth, before/after = scrollLeft of the Gantt box.
Element = what got the press; `span.nw` is the inner span of the pill (`.gt-pill`).

**Result: no combination fails.** Matrix and repaint lines: 86 moved, 103 press taken by another element, 18 no arrow in a closed batch, 54 no panel can be opened, 39 nothing to scroll; "failed" lines, extras included: 0.

Notes:
- At zoom 1 the chart is never narrower than its CR column plus 400px, so it overflows sideways only in a
  box narrower than that: 420px window (492 vs 394), 1280px window (640 vs 556, further cases below), CR
  column unfolded at 600px (620 vs 564). At 600, 900, 1100, 1400 and 1920px there is nothing to scroll
  sideways, so a drag cannot move anything.
- CR row (running batch): the row is not background, so the pan does not act. Where the box overflows,
  scrollLeft can still change under such a drag: the pan does not prevent that press, and the browser
  selects text and scrolls by itself (a 200px drag from a row left 577 characters selected).
- File panel open: the panel or its backdrop takes the press; scrollLeft is unchanged (kept as it is).
  In a closed batch nothing on the page opens a folder, hence "no panel can be opened".

## Matrix

| batch | width | panel | zoom | start | sw | cw | before | after | element | pointer | result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| running | 420 | closed | 1 | background | 492 | 394 | 49 | 98 | div.gt-area | left | moved |
| running | 420 | closed | 1 | bar | 492 | 394 | 0 | 98 | rect.seg.l1 | left | moved |
| running | 420 | closed | 1 | arrow | 492 | 394 | 0 | 98 | div.gt-area | left | moved |
| running | 420 | closed | 1 | pill | 492 | 394 | 0 | 98 | span.nw | left | moved |
| running | 420 | closed | 1 | row | 492 | 394 | 49 | 0 | span.tag.cr | left | press taken by another element (row [data-open]) |
| running | 420 | closed | 2 | background | 892 | 394 | 249 | 349 | div.gt-area | left | moved |
| running | 420 | closed | 2 | bar | 892 | 394 | 72 | 172 | rect.seg.l1 | left | moved |
| running | 420 | closed | 2 | arrow | 892 | 394 | 0 | 100 | div.gt-area | left | moved |
| running | 420 | closed | 2 | pill | 892 | 394 | 0 | 100 | span.nw | left | moved |
| running | 420 | closed | 2 | row | 892 | 394 | 249 | 0 | span.tag.cr | left | press taken by another element (row [data-open]) |
| running | 420 | closed | 4 | background | 1692 | 394 | 649 | 749 | div.gt-area | left | moved |
| running | 420 | closed | 4 | bar | 1692 | 394 | 296 | 396 | rect.seg.l1 | left | moved |
| running | 420 | closed | 4 | arrow | 1692 | 394 | 106 | 206 | div.gt-area | left | moved |
| running | 420 | closed | 4 | pill | 1692 | 394 | 106 | 206 | span.nw | left | moved |
| running | 420 | closed | 4 | row | 1692 | 394 | 649 | 391 | span.tag.cr | left | press taken by another element (row [data-open]) |
| running | 420 | open | 1 | background | 492 | 394 | 49 | 49 | p | left | press taken by another element |
| running | 420 | open | 1 | bar | 492 | 394 | 98 | 98 | div.doc | right | press taken by another element |
| running | 420 | open | 1 | arrow | 492 | 394 | 0 | 0 | p | left | press taken by another element |
| running | 420 | open | 1 | pill | 492 | 394 | 0 | 0 | p | left | press taken by another element |
| running | 420 | open | 1 | row | 492 | 394 | 49 | 49 | p | left | press taken by another element |
| running | 420 | open | 2 | background | 892 | 394 | 249 | 249 | div.doc | left | press taken by another element |
| running | 420 | open | 2 | bar | 892 | 394 | 498 | 498 | div.doc | right | press taken by another element |
| running | 420 | open | 2 | arrow | 892 | 394 | 0 | 0 | p | left | press taken by another element |
| running | 420 | open | 2 | pill | 892 | 394 | 0 | 0 | p | left | press taken by another element |
| running | 420 | open | 2 | row | 892 | 394 | 249 | 249 | div.doc | left | press taken by another element |
| running | 420 | open | 4 | background | 1692 | 394 | 649 | 649 | p | left | press taken by another element |
| running | 420 | open | 4 | bar | 1692 | 394 | 1298 | 1298 | div.doc | right | press taken by another element |
| running | 420 | open | 4 | arrow | 1692 | 394 | 106 | 106 | p | left | press taken by another element |
| running | 420 | open | 4 | pill | 1692 | 394 | 106 | 106 | p | left | press taken by another element |
| running | 420 | open | 4 | row | 1692 | 394 | 649 | 649 | p | left | press taken by another element |
| closed | 420 | closed | 1 | background | 492 | 394 | 49 | 98 | div.gt-area | left | moved |
| closed | 420 | closed | 1 | bar | 492 | 394 | 49 | 98 | rect.seg.l1 | left | moved |
| closed | 420 | closed | 1 | arrow | 492 | 394 | - | - | - | - | no arrow in a closed batch |
| closed | 420 | closed | 2 | background | 892 | 394 | 249 | 349 | div.gt-area | left | moved |
| closed | 420 | closed | 2 | bar | 892 | 394 | 249 | 349 | rect.seg.l1 | left | moved |
| closed | 420 | closed | 2 | arrow | 892 | 394 | - | - | - | - | no arrow in a closed batch |
| closed | 420 | closed | 4 | background | 1692 | 394 | 649 | 749 | div.gt-area | left | moved |
| closed | 420 | closed | 4 | bar | 1692 | 394 | 649 | 749 | rect.seg.l1 | left | moved |
| closed | 420 | closed | 4 | arrow | 1692 | 394 | - | - | - | - | no arrow in a closed batch |
| closed | 420 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 420 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |
| running | 600 | closed | 1 | background | 574 | 574 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 600 | closed | 1 | bar | 574 | 574 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| running | 600 | closed | 1 | arrow | 574 | 574 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 600 | closed | 1 | pill | 574 | 574 | 0 | 0 | span.nw | left | nothing to scroll |
| running | 600 | closed | 1 | row | 574 | 574 | 0 | 0 | span.tag.cr | left | nothing to scroll |
| running | 600 | closed | 2 | background | 1056 | 574 | 241 | 341 | div.gt-area | left | moved |
| running | 600 | closed | 2 | bar | 1056 | 574 | 27 | 127 | rect.seg.l1 | left | moved |
| running | 600 | closed | 2 | arrow | 1056 | 574 | 0 | 100 | div.gt-area | left | moved |
| running | 600 | closed | 2 | pill | 1056 | 574 | 0 | 100 | span.nw | left | moved |
| running | 600 | closed | 2 | row | 1056 | 574 | 241 | 0 | span.tag.cr | left | press taken by another element (row [data-open]) |
| running | 600 | closed | 4 | background | 2020 | 574 | 723 | 823 | div.gt-area | left | moved |
| running | 600 | closed | 4 | bar | 2020 | 574 | 297 | 397 | rect.seg.l1 | left | moved |
| running | 600 | closed | 4 | arrow | 2020 | 574 | 68 | 168 | div.gt-area | left | moved |
| running | 600 | closed | 4 | pill | 2020 | 574 | 68 | 168 | span.nw | left | moved |
| running | 600 | closed | 4 | row | 2020 | 574 | 723 | 465 | span.tag.cr | left | press taken by another element (row [data-open]) |
| running | 600 | open | 1 | background | 574 | 574 | 0 | 0 | p | left | press taken by another element |
| running | 600 | open | 1 | bar | 574 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 1 | arrow | 574 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 1 | pill | 574 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 1 | row | 574 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 2 | background | 1056 | 574 | 241 | 241 | p | left | press taken by another element |
| running | 600 | open | 2 | bar | 1056 | 574 | 482 | 482 | div.doc | right | press taken by another element |
| running | 600 | open | 2 | arrow | 1056 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 2 | pill | 1056 | 574 | 0 | 0 | div.doc | left | press taken by another element |
| running | 600 | open | 2 | row | 1056 | 574 | 241 | 241 | div.doc | left | press taken by another element |
| running | 600 | open | 4 | background | 2020 | 574 | 723 | 723 | p | left | press taken by another element |
| running | 600 | open | 4 | bar | 2020 | 574 | 1446 | 1446 | div.doc | right | press taken by another element |
| running | 600 | open | 4 | arrow | 2020 | 574 | 68 | 68 | div.doc | left | press taken by another element |
| running | 600 | open | 4 | pill | 2020 | 574 | 68 | 68 | div.doc | left | press taken by another element |
| running | 600 | open | 4 | row | 2020 | 574 | 723 | 723 | div.doc | left | press taken by another element |
| closed | 600 | closed | 1 | background | 574 | 574 | 0 | 0 | div.gt-area | left | nothing to scroll |
| closed | 600 | closed | 1 | bar | 574 | 574 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| closed | 600 | closed | 1 | arrow | 574 | 574 | - | - | - | - | no arrow in a closed batch |
| closed | 600 | closed | 2 | background | 1056 | 574 | 241 | 341 | div.gt-area | left | moved |
| closed | 600 | closed | 2 | bar | 1056 | 574 | 241 | 341 | rect.seg.l1 | left | moved |
| closed | 600 | closed | 2 | arrow | 1056 | 574 | - | - | - | - | no arrow in a closed batch |
| closed | 600 | closed | 4 | background | 2020 | 574 | 723 | 823 | div.gt-area | left | moved |
| closed | 600 | closed | 4 | bar | 2020 | 574 | 723 | 823 | rect.seg.l1 | left | moved |
| closed | 600 | closed | 4 | arrow | 2020 | 574 | - | - | - | - | no arrow in a closed batch |
| closed | 600 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 600 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |
| running | 900 | closed | 1 | background | 824 | 824 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 900 | closed | 1 | bar | 824 | 824 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| running | 900 | closed | 1 | arrow | 824 | 824 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 900 | closed | 1 | pill | 824 | 824 | 0 | 0 | span.nw | left | nothing to scroll |
| running | 900 | closed | 1 | row | 824 | 824 | 0 | 0 | div.gt-row | left | nothing to scroll |
| running | 900 | closed | 2 | background | 1408 | 824 | 292 | 392 | div.gt-area | left | moved |
| running | 900 | closed | 2 | bar | 1408 | 824 | 34 | 134 | rect.seg.l1 | left | moved |
| running | 900 | closed | 2 | arrow | 1408 | 824 | 0 | 100 | div.gt-area | left | moved |
| running | 900 | closed | 2 | pill | 1408 | 824 | 0 | 100 | span.nw | left | moved |
| running | 900 | closed | 2 | row | 1408 | 824 | 292 | 0 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 900 | closed | 4 | background | 2576 | 824 | 876 | 976 | div.gt-area | left | moved |
| running | 900 | closed | 4 | bar | 2576 | 824 | 361 | 461 | rect.seg.l1 | left | moved |
| running | 900 | closed | 4 | arrow | 2576 | 824 | 83 | 183 | div.gt-area | left | moved |
| running | 900 | closed | 4 | pill | 2576 | 824 | 83 | 183 | span.nw | left | moved |
| running | 900 | closed | 4 | row | 2576 | 824 | 876 | 633 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 900 | open | 1 | background | 824 | 824 | 0 | 0 | div.doc | left | press taken by another element |
| running | 900 | open | 1 | bar | 824 | 824 | 0 | 0 | div.doc | left | press taken by another element |
| running | 900 | open | 1 | arrow | 824 | 824 | 0 | 0 | nav.tree | left | press taken by another element |
| running | 900 | open | 1 | pill | 824 | 824 | 0 | 0 | nav.tree | left | press taken by another element |
| running | 900 | open | 1 | row | 824 | 824 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 900 | open | 2 | background | 1408 | 824 | 292 | 292 | div.doc | left | press taken by another element |
| running | 900 | open | 2 | bar | 1408 | 824 | 584 | 584 | div.doc | right | press taken by another element |
| running | 900 | open | 2 | arrow | 1408 | 824 | 0 | 0 | div.doc | left | press taken by another element |
| running | 900 | open | 2 | pill | 1408 | 824 | 0 | 0 | div.doc | left | press taken by another element |
| running | 900 | open | 2 | row | 1408 | 824 | 292 | 292 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 900 | open | 4 | background | 2576 | 824 | 876 | 876 | div.doc | left | press taken by another element |
| running | 900 | open | 4 | bar | 2576 | 824 | 1752 | 1752 | div.doc | right | press taken by another element |
| running | 900 | open | 4 | arrow | 2576 | 824 | 83 | 83 | div.doc | left | press taken by another element |
| running | 900 | open | 4 | pill | 2576 | 824 | 82 | 82 | div.doc | left | press taken by another element |
| running | 900 | open | 4 | row | 2576 | 824 | 876 | 876 | div#backdrop.backdrop.open | left | press taken by another element |
| closed | 900 | closed | 1 | background | 834 | 834 | 0 | 0 | div.gt-area | left | nothing to scroll |
| closed | 900 | closed | 1 | bar | 834 | 834 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| closed | 900 | closed | 1 | arrow | 834 | 834 | - | - | - | - | no arrow in a closed batch |
| closed | 900 | closed | 2 | background | 1428 | 834 | 297 | 397 | div.gt-area | left | moved |
| closed | 900 | closed | 2 | bar | 1428 | 834 | 297 | 397 | rect.seg.l1 | left | moved |
| closed | 900 | closed | 2 | arrow | 1428 | 834 | - | - | - | - | no arrow in a closed batch |
| closed | 900 | closed | 4 | background | 2616 | 834 | 891 | 991 | div.gt-area | left | moved |
| closed | 900 | closed | 4 | bar | 2616 | 834 | 891 | 991 | rect.seg.l1 | left | moved |
| closed | 900 | closed | 4 | arrow | 2616 | 834 | - | - | - | - | no arrow in a closed batch |
| closed | 900 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 900 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |
| running | 1100 | closed | 1 | background | 776 | 776 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1100 | closed | 1 | bar | 776 | 776 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| running | 1100 | closed | 1 | arrow | 776 | 776 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1100 | closed | 1 | pill | 776 | 776 | 0 | 0 | span.nw | left | nothing to scroll |
| running | 1100 | closed | 1 | row | 776 | 776 | 0 | 0 | div.gt-row | left | nothing to scroll |
| running | 1100 | closed | 2 | background | 1312 | 776 | 268 | 368 | div.gt-area | left | moved |
| running | 1100 | closed | 2 | bar | 1312 | 776 | 31 | 131 | rect.seg.l1 | left | moved |
| running | 1100 | closed | 2 | arrow | 1312 | 776 | 0 | 100 | div.gt-area | left | moved |
| running | 1100 | closed | 2 | pill | 1312 | 776 | 0 | 100 | span.nw | left | moved |
| running | 1100 | closed | 2 | row | 1312 | 776 | 268 | 0 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1100 | closed | 4 | background | 2384 | 776 | 804 | 904 | div.gt-area | left | moved |
| running | 1100 | closed | 4 | bar | 2384 | 776 | 331 | 431 | rect.seg.l1 | left | moved |
| running | 1100 | closed | 4 | arrow | 2384 | 776 | 76 | 176 | div.gt-area | left | moved |
| running | 1100 | closed | 4 | pill | 2384 | 776 | 76 | 176 | span.nw | left | moved |
| running | 1100 | closed | 4 | row | 2384 | 776 | 804 | 539 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1100 | open | 1 | background | 776 | 776 | 0 | 0 | div.doc | left | press taken by another element |
| running | 1100 | open | 1 | bar | 776 | 776 | 0 | 0 | div.doc | left | press taken by another element |
| running | 1100 | open | 1 | arrow | 776 | 776 | 0 | 0 | nav.tree | left | press taken by another element |
| running | 1100 | open | 1 | pill | 776 | 776 | 0 | 0 | div.doc | left | press taken by another element |
| running | 1100 | open | 1 | row | 776 | 776 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1100 | open | 2 | background | 1312 | 776 | 268 | 268 | div.doc | left | press taken by another element |
| running | 1100 | open | 2 | bar | 1312 | 776 | 536 | 536 | div.doc | right | press taken by another element |
| running | 1100 | open | 2 | arrow | 1312 | 776 | 0 | 0 | div.doc | left | press taken by another element |
| running | 1100 | open | 2 | pill | 1312 | 776 | 0 | 0 | div.doc | left | press taken by another element |
| running | 1100 | open | 2 | row | 1312 | 776 | 268 | 268 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1100 | open | 4 | background | 2384 | 776 | 804 | 804 | div.doc | left | press taken by another element |
| running | 1100 | open | 4 | bar | 2384 | 776 | 1608 | 1608 | div.doc | right | press taken by another element |
| running | 1100 | open | 4 | arrow | 2384 | 776 | 76 | 76 | div.doc | left | press taken by another element |
| running | 1100 | open | 4 | pill | 2384 | 776 | 76 | 76 | div.doc | left | press taken by another element |
| running | 1100 | open | 4 | row | 2384 | 776 | 804 | 804 | div#backdrop.backdrop.open | left | press taken by another element |
| closed | 1100 | closed | 1 | background | 786 | 786 | 0 | 0 | div.gt-area | left | nothing to scroll |
| closed | 1100 | closed | 1 | bar | 786 | 786 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| closed | 1100 | closed | 1 | arrow | 786 | 786 | - | - | - | - | no arrow in a closed batch |
| closed | 1100 | closed | 2 | background | 1332 | 786 | 273 | 373 | div.gt-area | left | moved |
| closed | 1100 | closed | 2 | bar | 1332 | 786 | 273 | 373 | rect.seg.l1 | left | moved |
| closed | 1100 | closed | 2 | arrow | 1332 | 786 | - | - | - | - | no arrow in a closed batch |
| closed | 1100 | closed | 4 | background | 2424 | 786 | 819 | 919 | div.gt-area | left | moved |
| closed | 1100 | closed | 4 | bar | 2424 | 786 | 819 | 919 | rect.seg.l1 | left | moved |
| closed | 1100 | closed | 4 | arrow | 2424 | 786 | - | - | - | - | no arrow in a closed batch |
| closed | 1100 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1100 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |
| running | 1400 | closed | 1 | background | 676 | 676 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1400 | closed | 1 | bar | 676 | 676 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| running | 1400 | closed | 1 | arrow | 676 | 676 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1400 | closed | 1 | pill | 676 | 676 | 0 | 0 | span.nw | left | nothing to scroll |
| running | 1400 | closed | 1 | row | 676 | 676 | 0 | 0 | div.gt-row | left | nothing to scroll |
| running | 1400 | closed | 2 | background | 1112 | 676 | 218 | 318 | div.gt-area | left | moved |
| running | 1400 | closed | 2 | bar | 1112 | 676 | 25 | 125 | rect.seg.l1 | left | moved |
| running | 1400 | closed | 2 | arrow | 1112 | 676 | 0 | 100 | div.gt-area | left | moved |
| running | 1400 | closed | 2 | pill | 1112 | 676 | 0 | 100 | span.nw | left | moved |
| running | 1400 | closed | 2 | row | 1112 | 676 | 218 | 0 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1400 | closed | 4 | background | 1984 | 676 | 654 | 754 | div.gt-area | left | moved |
| running | 1400 | closed | 4 | bar | 1984 | 676 | 269 | 369 | rect.seg.l1 | left | moved |
| running | 1400 | closed | 4 | arrow | 1984 | 676 | 62 | 162 | div.gt-area | left | moved |
| running | 1400 | closed | 4 | pill | 1984 | 676 | 62 | 162 | span.nw | left | moved |
| running | 1400 | closed | 4 | row | 1984 | 676 | 654 | 355 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1400 | open | 1 | background | 676 | 676 | 0 | 0 | nav.tree | left | press taken by another element |
| running | 1400 | open | 1 | bar | 676 | 676 | 0 | 0 | nav.tree | left | press taken by another element |
| running | 1400 | open | 1 | arrow | 676 | 676 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 1 | pill | 676 | 676 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 1 | row | 676 | 676 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 2 | background | 1112 | 676 | 218 | 218 | nav.tree | left | press taken by another element |
| running | 1400 | open | 2 | bar | 1112 | 676 | 436 | 436 | nav.tree | right | press taken by another element |
| running | 1400 | open | 2 | arrow | 1112 | 676 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 2 | pill | 1112 | 676 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 2 | row | 1112 | 676 | 218 | 218 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1400 | open | 4 | background | 1984 | 676 | 654 | 654 | nav.tree | left | press taken by another element |
| running | 1400 | open | 4 | bar | 1984 | 676 | 1308 | 1308 | nav.tree | right | press taken by another element |
| running | 1400 | open | 4 | arrow | 1984 | 676 | 62 | 62 | nav.tree | left | press taken by another element |
| running | 1400 | open | 4 | pill | 1984 | 676 | 62 | 62 | nav.tree | left | press taken by another element |
| running | 1400 | open | 4 | row | 1984 | 676 | 654 | 654 | div#backdrop.backdrop.open | left | press taken by another element |
| closed | 1400 | closed | 1 | background | 1086 | 1086 | 0 | 0 | div.gt-area | left | nothing to scroll |
| closed | 1400 | closed | 1 | bar | 1086 | 1086 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| closed | 1400 | closed | 1 | arrow | 1086 | 1086 | - | - | - | - | no arrow in a closed batch |
| closed | 1400 | closed | 2 | background | 1932 | 1086 | 423 | 523 | div.gt-area | left | moved |
| closed | 1400 | closed | 2 | bar | 1932 | 1086 | 423 | 523 | rect.seg.l1 | left | moved |
| closed | 1400 | closed | 2 | arrow | 1932 | 1086 | - | - | - | - | no arrow in a closed batch |
| closed | 1400 | closed | 4 | background | 3624 | 1086 | 1269 | 1369 | div.gt-area | left | moved |
| closed | 1400 | closed | 4 | bar | 3624 | 1086 | 1269 | 1369 | rect.seg.l1 | left | moved |
| closed | 1400 | closed | 4 | arrow | 3624 | 1086 | - | - | - | - | no arrow in a closed batch |
| closed | 1400 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1400 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |
| running | 1920 | closed | 1 | background | 1196 | 1196 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1920 | closed | 1 | bar | 1196 | 1196 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| running | 1920 | closed | 1 | arrow | 1196 | 1196 | 0 | 0 | div.gt-area | left | nothing to scroll |
| running | 1920 | closed | 1 | pill | 1196 | 1196 | 0 | 0 | span.nw | left | nothing to scroll |
| running | 1920 | closed | 1 | row | 1196 | 1196 | 0 | 0 | div.gt-row | left | nothing to scroll |
| running | 1920 | closed | 2 | background | 2152 | 1196 | 478 | 578 | div.gt-area | left | moved |
| running | 1920 | closed | 2 | bar | 2152 | 1196 | 56 | 156 | rect.seg.l1 | left | moved |
| running | 1920 | closed | 2 | arrow | 2152 | 1196 | 0 | 100 | div.gt-area | left | moved |
| running | 1920 | closed | 2 | pill | 2152 | 1196 | 0 | 100 | span.nw | left | moved |
| running | 1920 | closed | 2 | row | 2152 | 1196 | 478 | 176 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1920 | closed | 4 | background | 4064 | 1196 | 1434 | 1534 | div.gt-area | left | moved |
| running | 1920 | closed | 4 | bar | 4064 | 1196 | 591 | 691 | rect.seg.l1 | left | moved |
| running | 1920 | closed | 4 | arrow | 4064 | 1196 | 135 | 235 | div.gt-area | left | moved |
| running | 1920 | closed | 4 | pill | 4064 | 1196 | 135 | 235 | span.nw | left | moved |
| running | 1920 | closed | 4 | row | 4064 | 1196 | 1434 | 1169 | div.gt-row | left | press taken by another element (row [data-open]) |
| running | 1920 | open | 1 | background | 1196 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 1 | bar | 1196 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 1 | arrow | 1196 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 1 | pill | 1196 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 1 | row | 1196 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 2 | background | 2152 | 1196 | 478 | 478 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 2 | bar | 2152 | 1196 | 956 | 956 | div#backdrop.backdrop.open | right | press taken by another element |
| running | 1920 | open | 2 | arrow | 2152 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 2 | pill | 2152 | 1196 | 0 | 0 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 2 | row | 2152 | 1196 | 478 | 478 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 4 | background | 4064 | 1196 | 1434 | 1434 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 4 | bar | 4064 | 1196 | 2868 | 2868 | div#backdrop.backdrop.open | right | press taken by another element |
| running | 1920 | open | 4 | arrow | 4064 | 1196 | 135 | 135 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 4 | pill | 4064 | 1196 | 135 | 135 | div#backdrop.backdrop.open | left | press taken by another element |
| running | 1920 | open | 4 | row | 4064 | 1196 | 1434 | 1434 | div#backdrop.backdrop.open | left | press taken by another element |
| closed | 1920 | closed | 1 | background | 1606 | 1606 | 0 | 0 | div.gt-area | left | nothing to scroll |
| closed | 1920 | closed | 1 | bar | 1606 | 1606 | 0 | 0 | rect.seg.l1 | left | nothing to scroll |
| closed | 1920 | closed | 1 | arrow | 1606 | 1606 | - | - | - | - | no arrow in a closed batch |
| closed | 1920 | closed | 2 | background | 2972 | 1606 | 683 | 783 | div.gt-area | left | moved |
| closed | 1920 | closed | 2 | bar | 2972 | 1606 | 683 | 783 | rect.seg.l1 | left | moved |
| closed | 1920 | closed | 2 | arrow | 2972 | 1606 | - | - | - | - | no arrow in a closed batch |
| closed | 1920 | closed | 4 | background | 5704 | 1606 | 2049 | 2149 | div.gt-area | left | moved |
| closed | 1920 | closed | 4 | bar | 5704 | 1606 | 2049 | 2149 | rect.seg.l1 | left | moved |
| closed | 1920 | closed | 4 | arrow | 5704 | 1606 | - | - | - | - | no arrow in a closed batch |
| closed | 1920 | open | 1 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 1 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 1 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 2 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 2 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 2 | arrow | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 4 | background | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 4 | bar | - | - | - | - | - | - | no panel can be opened |
| closed | 1920 | open | 4 | arrow | - | - | - | - | - | - | no panel can be opened |

## Drag held across a repaint of the running batch

Half the drag, a CR's title changes on disk, the page redraws the box (mouse still down), then the rest
of the drag. Columns: scrollLeft before, at half, after the repaint, at the end of the move, after release.

| width | zoom | start | sw | cw | before | half | repainted | end | released | element | box replaced | result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 600 | 1 | background | 574 | 574 | 0 | 0 | 0 | 0 | 0 | div.gt-area | yes | nothing to scroll |
| 600 | 1 | bar | 574 | 574 | 0 | 0 | 0 | 0 | 0 | rect.seg.l1 | yes | nothing to scroll |
| 600 | 1 | arrow | 574 | 574 | 0 | 0 | 0 | 0 | 0 | div.gt-area | yes | nothing to scroll |
| 600 | 1 | pill | 574 | 574 | 0 | 0 | 0 | 0 | 0 | span.nw | yes | nothing to scroll |
| 900 | 2 | background | 1408 | 824 | 292 | 332 | 332 | 392 | 392 | div.gt-area | yes | moved |
| 900 | 2 | bar | 1408 | 824 | 34 | 74 | 74 | 134 | 134 | rect.seg.l1 | yes | moved |
| 900 | 2 | arrow | 1408 | 824 | 0 | 40 | 40 | 100 | 100 | div.gt-area | yes | moved |
| 900 | 2 | pill | 1408 | 824 | 0 | 40 | 40 | 100 | 100 | span.nw | yes | moved |
| 1400 | 4 | background | 1984 | 676 | 654 | 694 | 694 | 754 | 754 | div.gt-area | yes | moved |
| 1400 | 4 | bar | 1984 | 676 | 269 | 309 | 309 | 369 | 369 | rect.seg.l1 | yes | moved |
| 1400 | 4 | arrow | 1984 | 676 | 62 | 102 | 102 | 162 | 162 | div.gt-area | yes | moved |
| 1400 | 4 | pill | 1984 | 676 | 62 | 102 | 102 | 162 | 162 | span.nw | yes | moved |

## Further cases tried

Running batch, 1100x800 and zoom 2 unless the case says otherwise. From the window resize case to the
browser full screen case the window is 900x700; the device scale and touch cases are 1280px wide.

| case | sw | cw | before | after | element | result |
|---|---|---|---|---|---|---|
| running: from time axis label | 1312 | 776 | 0 | 100 | div.gt-area | moved |
| running: from now/closed label | 1312 | 776 | 536 | 436 | div.gt-area | moved |
| running: from open (hatched) segment | 1312 | 776 | 536 | 436 | rect.seg.l2.open | moved |
| running: from end mark | 1312 | 776 | 430 | 330 | circle.mark.merged | moved |
| running: from not-started cross | 1312 | 776 | 536 | 436 | line | moved |
| running: from record dot | - | - | - | - | - | not run: no such part on screen |
| running: from labels column axis | 1312 | 776 | 0 | 100 | div.gt-axis | moved |
| running: from row title | 1312 | 776 | 0 | 0 | div.gt-name | press taken by another element (CR row) |
| running: from PR link | 1312 | 776 | 99 | 99 | a.gt-pr | press taken by another element (PR link) |
| closed: from time axis label | 1332 | 786 | 0 | 100 | div.gt-area | moved |
| closed: from now/closed label | 1332 | 786 | 546 | 446 | div.gt-area | moved |
| closed: from open (hatched) segment | - | - | - | - | - | not run: no such part on screen |
| closed: from end mark | 1332 | 786 | 546 | 446 | circle.mark.queued | moved |
| closed: from not-started cross | - | - | - | - | - | not run: no such part on screen |
| closed: from record dot | - | - | - | - | - | not run: no such part on screen |
| closed: from labels column axis | 1332 | 786 | 0 | 100 | div.gt-axis | moved |
| closed: from row title | 1332 | 786 | 0 | 100 | div.gt-name | moved |
| closed: from PR link | 1332 | 786 | 103 | 103 | a.gt-pr | press taken by another element (PR link) |
| after a row drag (577 chars selected): background | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| then (577 chars selected): bar | 1312 | 776 | 151 | 251 | rect.seg.l1 | moved |
| after select all (1388 chars selected): background | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| after select all (1345 chars selected): bar | 1312 | 776 | 151 | 251 | rect.seg.l1 | moved |
| after select all (1388 chars selected): axis label | 1312 | 776 | 0 | 100 | div.gt-area | moved |
| after select all (1345 chars selected): pill | 1312 | 776 | 508 | 408 | span.nw | moved |
| after a double click on an axis label (1345 chars): same label | 1312 | 776 | 0 | 100 | div.gt-area | moved |
| one single move (fast flick) | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| slow, 100 moves | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| first under 5px, then on | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| out of the box and back | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| leaves the window, released at the target | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| diagonal | 1312 | 776 | 268 | 368 | div.gt-area | moved sideways; moved down/up |
| first of two drags | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| second drag right after | 1312 | 776 | 268 | 368 | div.gt-area | moved |
| from a bar with its tooltip open | 1312 | 776 | 151 | 251 | rect.seg.l1 | moved |
| after the + button | 1044 | 776 | 134 | 234 | div.gt-area | moved |
| after Ctrl + wheel zoom | 1272 | 776 | 248 | 348 | div.gt-area | moved |
| after a window resize | 1365 | 824 | 271 | 171 | div.gt-area | moved |
| after Timeline then Gantt tab | 1365 | 824 | 271 | 171 | div.gt-area | moved |
| after Kanban then Gantt tab | 1365 | 824 | 271 | 171 | div.gt-area | moved |
| after Home then Back | 1365 | 824 | 271 | 171 | div.gt-area | moved |
| full page | 1477 | 882 | 298 | 198 | div.gt-area | moved |
| after the > button | 1477 | 882 | 298 | 198 | div.gt-area | moved |
| browser full screen | 1477 | 882 | 298 | 198 | div.gt-area | moved |
| 600px, zoom 1, CR column button first press | 620 | 564 | 28 | 56 | div.gt-area | moved |
| 600px, zoom 1, CR column button second press | 574 | 574 | 0 | 0 | div.gt-area | nothing to scroll |
| 1100px, zoom 1, CR column button first press | 786 | 786 | 0 | 0 | div.gt-area | nothing to scroll |
| 1100px, zoom 1, CR column button second press | 776 | 776 | 0 | 0 | div.gt-area | nothing to scroll |
| device scale 1.25, zoom 1 | 640 | 556 | 42 | 84 | div.gt-area | moved |
| device scale 1.25, zoom 2 | 1040 | 556 | 242 | 342 | div.gt-area | moved |
| device scale 1.25, zoom 4 | 1840 | 556 | 642 | 742 | div.gt-area | moved |
| device scale 1.5, zoom 1 | 640 | 556 | 42 | 84 | div.gt-area | moved |
| device scale 1.5, zoom 2 | 1040 | 556 | 242 | 342 | div.gt-area | moved |
| device scale 1.5, zoom 4 | 1840 | 556 | 642 | 742 | div.gt-area | moved |
| low window 1400x420, zoom 1 | 656 | 656 | 0 | 0 | div.gt-area | nothing to scroll sideways; moved down/up |
| low window 1400x420, zoom 2 | 1072 | 656 | 208 | 308 | div.gt-area | moved sideways; moved down/up |
| low window 2560x420, zoom 1 | 1816 | 1816 | 0 | 0 | div.gt-area | nothing to scroll sideways; moved down/up |
| low window 2560x420, zoom 2 | 3392 | 1816 | 788 | 888 | div.gt-area | moved sideways; moved down/up |
| low window 1400x360, zoom 1 | - | - | - | - | - | not run: no such part on screen |
| low window 1400x360, zoom 2 | - | - | - | - | - | not run: no such part on screen |
| touch-capable screen, mouse drag | 1040 | 556 | 242 | 342 | div.gt-area | moved |

</details>

</details>

## Internal references

CR-658.
