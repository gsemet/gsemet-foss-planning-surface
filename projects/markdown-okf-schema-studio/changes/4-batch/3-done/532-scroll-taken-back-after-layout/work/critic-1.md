# Spec critic, round 1: `scroll-back`

Checked: `03-change-spec.md` against `01-intent.md`, `02-answers.md` (rulings of 2026-12-01) and
`origin/main` at 0e7bcf5f (fetched 2026-12-01).

Verdict: **not ready, 2 blocking findings** (both are small edits to the spec, no new research).

## Checked and correct

- Base 0e7bcf5f is `origin/main`. The cause matches the code: `stabilizeLayout` (scrollCore.ts
  l. 414-438) clears `frame` when a block moved and then `applyAnchor` scrolls back through
  `programmaticScroll`, so nothing is posted. `postScroll` (l. 343) and `scheduleScroll` (l. 380)
  are as described. `bindWindow` (l. 575) is the right place for the input listeners.
- Frame order: the `ResizeObserver` callback of frame N asks for the pass in N+1. The `scroll`
  event of N+1 runs before the animation frame callbacks, so `frame` is pending when the pass runs.
  This is correct per the HTML event loop.
- History: 0e1b8a32 and 1bae10f4 are the cited commits. Between 1fc95289 and the base, the only
  change to scrollCore.ts is the selection text (`selectionText`, `keptSelection`,
  `watchShownContent`), as the spec says.
- Test wiring: `test:breakout` exists (package.json l. 480). `just ci-visual 1` runs it with
  `STUDIO_REQUIRE_CHROMIUM=1` (justfile l. 344). `frameReadsInChromium.test.ts` is 360 lines and
  its `buildPage` can be shared. `runtimeScroll.test.ts` is 1 200 lines. The two existing tests
  the spec names are at l. 702 and l. 722.
- Requirements: LIFE-119 S4 l. 89 is the row to split. S8 is "measures only its own visible mapped
  blocks". `Known issues` is a section used in the SwRS and named in requirements.guidelines.md.
  The LAYOUT-023 and StRS rulings hold.

## Blocking

### B1. Where the reader lands when the height change is above the reading line is not stated

`overflow-anchor: none` is set. So when a block above the reading line shrinks by `h` (the spec's
own test case, and the case 0e1b8a32 was written for: "a comment above the reading line closing"),
frame N paints the content `h` higher. With the fix, the reader's scroll position is kept as is
(`scrollY` 300 on the new layout). The reader then sees the content moved by their scroll plus
`h`, and the `h` is never given back. Today the reader loses the scroll but the content stays still.

The same applies during a smooth wheel or key scroll: an image that loads above, inside the mark
window, now moves the content by its height and it stays there. Today the pass corrects it, even
though it cuts the reader's scroll.

The spec chooses this outcome without saying so. The test asserts "the page is where the reader
scrolled" (300), and the "What the reader sees" table says only "Stays where the reader
scrolled", which hides the shift. There are two possible rules:

- (a) Keep `scrollY` as the browser left it, and accept the shift of `h`. This is simple, and the
  browser's smooth scroll animation runs to its end without being cut.
- (b) Keep the stored anchor and add the reader's movement on top: the anchor's line on the new
  measure, plus `scrollY` now minus `scrollY` at the last measure. The content then moves only by
  the reader's scroll. But this is a page-made scroll, which may cut a smooth scroll the browser
  is still running (to be checked in Chromium).

Wanted: the spec names the rule and why. I suggest (a), because of the smooth scroll. It adds the
shift of `h` to the first row of the table and to the S4 row of LIFE-119. The Chromium test's
assertion then matches the chosen rule. If (b) is chosen, the test asserts the reader's line, not
300, and also covers a smooth wheel.

### B2. Ruling 2 of `02-answers.md` is not carried into the spec

The ruling says: confirm the page's own scrolls in the same frame as a height change by a run,
then file an inbox item. The spec still says "Worth a separate inbox item if the coder confirms
it" (open point 2, Out of scope), and "Done when" has neither the run nor the item.

Wanted: in "Done when", add one Chromium run, in `evidence/`, of a page-made scroll in the frame
of a height change: for example the find bar's `scrollIntoView`, or the focus of a comment field.
Add an inbox item filed with its result.

## Non-blocking

1. Fold the other rulings into the open points so the Coder reads one source:
   - Ruling 3 says the Coder fixes the marker. The spec says "may".
   - Name the exact marker: `test/page/runtimeScroll.test.ts` l. 721. The other
     `LIFE-119#S8` marker, `test/page/lifeReq.requirements.test.ts` l. 43, is correct and stays.
   - Rulings 1 and 4 match the spec. Mark them as settled.
2. Proof that the test hit the window: besides "a settling pass was pending when the scroll
   arrived", the reader case should also show that the input mark was set when the pass ran. In
   Chromium, wheel input is dispatched aligned on the frame and can be handled by the compositor
   thread, so the `wheel` event and the `scroll` event may not reach the main thread in the
   expected order. A test that hits the window but runs before the mark is set would fail for the
   wrong reason after the fix.
3. Second Chromium case (the clamp): name what is asserted. For example: no `previewScroll` or
   `previewState` with a new line after the change, and `scrollY` equals the target of the stored
   anchor, clamped.
4. The end of the mark: add a unit assertion that a pending scroll is treated as layout-induced
   again once the mark has ended: a wheel, the mark's time passed (with the harness clock), then
   blocks moved plus a scroll gives the old behaviour. Without it, a mark that never ends would
   pass every test.
5. Keys: "outside a text field" should also leave out `contenteditable`, `select`, and Space or
   arrows on a focused button, `summary` or checkbox. There, Space toggles a disclosure (a height
   change) instead of scrolling. A mark set then makes a clamp in that frame count as the reader's.
   The harm is small (a clamp only), but the rule is cheap to state.
6. Ruling 2's scrolls (`scrollIntoView`, `scrollBy`, focus) can coincide with a reader mark, for
   example a key that both scrolls and moves focus. They then count as the reader's. This is
   acceptable, but say it in Out of scope so the result of the run is read correctly.
