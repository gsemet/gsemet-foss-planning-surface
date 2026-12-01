# The reader's scroll made just after a height change is kept and reported

When the preview changes height, the page settles its layout at the next animation frame. A scroll
the reader makes in the frame between the layout and that settling pass is taken back to the earlier
place and is not reported to the host. After this change the reader's scroll wins: it stays, it
becomes the reading anchor, and the page reports it. A scroll that the layout change itself causes
still does not become the reading position.

## Base

`origin/main` at 0e7bcf5f (2026-12-01). Batch-11 (`02-answers.md`). No dependency on another CR;
the files touched are `src/page/features/scrollCore.ts` and page tests.

## The cause, by reading the code

`src/page/features/scrollCore.ts` at the base:

- A `scroll` event calls `scheduleScroll`, which asks for a frame that runs `postScroll` while
  `frame` is still set. `postScroll` drops a scroll that `programmaticScroll` announced
  (`expectedScroll`, 500 ms, 2 px); any other scroll is the reader's: it takes the anchor
  (`state.anchor`, owner `preview`) and posts `previewScroll` or `previewState`.
- `stabilizeLayout` (`@implements_req SwRS-MDOKFSTUDIO-LAYOUT-023`) runs one pass per frame, asked
  by the `ResizeObserver` on the content, window and visual viewport resizes, image loads
  (`contentPatch.ts`), tabs, the line marker (`lineMarker.ts`) and `keepReadingLine` (zoom, chip
  toggle, side by side, view controls, `runtime.ts`). Its first step: when a scroll frame is pending
  (`frame !== undefined`), it compares each mapped block's top and height with the last measure;
  if any moved, it cancels the pending scroll (`frame = undefined`) as layout-induced; if none moved,
  it runs `postScroll` first (the webview case of a viewport resize sent with each scroll). Then it
  measures and calls `applyAnchor`, which scrolls back to the stored anchor line.
- The case: the height change is laid out in frame N; the `ResizeObserver` asks for the pass in frame
  N+1. The reader scrolls before N+1. In N+1 the `scroll` event is dispatched before the animation
  frame callbacks, so a scroll frame is pending when the pass runs; the blocks did move (the height
  change), so the reader's scroll is cancelled, and `applyAnchor` returns to the old anchor. Nothing
  is posted. The pass cannot tell the reader's scroll from a layout-induced one: "the blocks moved"
  is true in both.
- This first step came with 0e1b8a32 (2026-10-26, "keep scrolling stable", the comment above the
  reading line closing); the single pass per frame (`layoutPending`) with 1bae10f4 (2026-10-27).
  Between 1fc9528 and the base, CR-516 changed only the selection text in this file. By reading,
  the case is older than CR-516; the run of step 1 proves it or not.
- The browser's own scroll anchoring is off (`overflow-anchor: none` on `html` and `body`,
  `src/core/preview/styles/editModeStyles.ts`), so a layout change alone scrolls the page only by
  clamping (the document became shorter than the scroll position). Other scrolls not made through
  `programmaticScroll` exist in the page: `scrollIntoView` (find bar, block selection, blank lines,
  structural navigation, edit mode, `pageInput.ts`), `window.scrollBy` (`labelRename.ts`), focus and
  caret scrolls (comment fields, find input).

## Step 1: the reproducing test, then the run on 1fc9528

First commit of the change, before any fix in `src/`:

- A Chromium test on the real preview, built the way `test/page/frameReadsInChromium.test.ts` builds
  its page (the rendered document, the page script, `playwright-core`, skipped with a message when
  no Chromium starts unless `STUDIO_REQUIRE_CHROMIUM=1`). A new file under `test/page/` (for example
  `readerScrollInChromium.test.ts`): `frameReadsInChromium.test.ts` is about the selection. Add it to
  the `test:breakout` script of `package.json`, so the `visual` CI job (`just ci-visual 1`) runs it
  with `STUDIO_REQUIRE_CHROMIUM=1`; it also runs (or skips) in `just check` with the page unit tests.
  A shared page builder may be moved to a helper used by both files; the 1 500-line limit holds.
- The case: a document long enough to scroll; the page settled and scrolled to 200; a paragraph
  above the reading line hidden; the frame that lays it out runs; the reader scrolls (to 300 in the
  probe) before the next frame. After the page is at rest (no fixed sleep as the only proof: wait
  for frames and for the posted messages, with a deadline), it asserts: the page is where the reader
  scrolled, and a scroll report (`previewScroll`, or `previewState` when the anchor mode is off) was
  posted with that position's line.
- The reader's scroll must be made the way step 2 recognizes a reader (see "Telling the reader's
  scroll apart"): real input from Playwright (a wheel, or a scrolling key), not `window.scrollTo`
  from the page script. The timing must put the input inside the one-frame window every run: for
  example the page holds its main thread for a bounded time just after the layout frame (a busy
  loop of a few hundred ms started from a zero-delay timer after the frame) while the test sends the
  wheel, so the input and its `scroll` event are handled in the frame of the settling pass. The test
  proves it hit the window: in the same run it checks that a settling pass was pending when the
  scroll arrived (for example by a counter the test reads, or by asserting the before-fix failure
  below); a run that misses the window must fail, not pass.
- The same test, second case: the same height change with no reader input and a layout-induced
  scroll (the clamp at the bottom of the page: hide a block while scrolled to the end) keeps the
  stored anchor, as today.
- Runs before the fix, recorded in `evidence/`: the new test 10 times on the base, the reader case
  failing 10 of 10 (page back at the old place, no report). Then the same test file on a detached
  worktree of 1fc9528 (`just dev` first there, then compile and run it), 10 times: the result says
  whether the case existed before CR-516. Either result is fine; it is reported, not fixed apart.

## Step 2: the fix

### Telling the reader's scroll apart

The page marks reader scroll input: `wheel`, a `keydown` of a scrolling key (arrows, Page Up, Page
Down, Home, End, Space) outside a text field, `touchstart`/`touchmove`, a pointer press on the page's
scroll bar, and the middle-button press that starts autoscroll. Passive listeners, on `window`,
installed with the other window listeners (`bindWindow`). The mark lasts for a bounded time after
the last such input, long enough for a smooth wheel or key scroll to end (a named constant, its value
explained in a comment and checked against Chromium's smooth scroll).

When the settling pass finds a pending scroll and the blocks moved:

- with a reader mark: the scroll is the reader's. The pass measures the new layout first, then the
  reader's scroll position takes the anchor (as `postScroll` does today, read on the new measure)
  and is reported, then `applyAnchor` finds nothing to move. With a block or field editor open, the
  edited element's viewport top follows the reader's scroll, as `postScroll` does today.
- without a reader mark: unchanged, the scroll is layout-induced, the stored anchor survives and is
  re-applied.

A scroll with no layout change keeps today's path (`postScroll` first). Programmatic scrolls stay
silent (`expectedScroll`).

If, while writing the test, the input signal proves unreliable in Chromium for one of the inputs
(for example the scroll bar press), keep the others, write the gap as a "Known issue" in the SwRS,
and say it in the report. If the input signal cannot be made to work at all, stop and report before
choosing another rule: the alternative ("every scroll not announced by the page is the reader's,
except a clamp") changes what happens to the page's own `scrollIntoView` and focus scrolls and needs
the Chief of Staff's decision.

### What the reader sees

| Situation | Before | After |
| --- | --- | --- |
| Reader scrolls in the frame between a height change and its settling pass | Taken back to the earlier place, no report | Stays where the reader scrolled, becomes the anchor, reported to the host |
| Reader scrolls with no layout change, or with a viewport resize sent with each scroll | Kept, reported | Same |
| A height change with no reader input (a comment above the reading line closes, an image loads), with or without a layout-induced scroll | The anchor line stays at the reading line | Same |
| A host-driven or page-driven scroll (`programmaticScroll`) | Silent | Same |

## Requirements

- SwRS-MDOKFSTUDIO-LIFE-119, scenario S4: the row "a pending scroll while blocks change position or
  height ..." becomes two rows: with no reader input the stored anchor survives (today's text); a
  reader's scroll (wheel, keys, touch, scroll bar) made between a layout change and its settling
  pass is kept, becomes the anchor and is reported. The verification notes name the new Chromium
  test and the unit test. `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` at the new branch of
  `stabilizeLayout` and at the input marking; `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` in the tests.
- SwRS-MDOKFSTUDIO-LIFE-108, scenario S1: a row saying that the report of such a scroll is posted,
  with the line read on the new layout; `@tests_req SwRS-MDOKFSTUDIO-LIFE-108#S1` on the Chromium
  test.
- SwRS-MDOKFSTUDIO-LAYOUT-023 is not changed (the pass still measures once per frame;
  `P-08: layout triggers within one frame measure the page once` still passes).
- No StRS changes (StRS-MDOKFSTUDIO-LIFE-010 already says the reading position survives updates).
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `docs/scroll-anchoring.md`, R6: add one sentence: a reader's scroll made before the settling pass
  is kept (R4 wins over R6).

## Tests

- The Chromium test of step 1 (two cases), failing before on the reader case, passing after.
- A simulated-host unit test in `test/page/runtimeScroll.test.ts` (fake page of
  `test/page/runtimeHarness.ts`): a `wheel` on the window, then blocks moved, a scroll and a
  `ResizeObserver` trigger before the frames run: the scroll position is kept and a report is
  posted. It fails on the base.
- Unchanged and passing: `a pending layout-induced scroll does not replace the reading anchor` (no
  input: layout-induced) and `a viewport resize fired before the scroll it accompanies does not pull
  the page back`. No existing assertion changes intent. If the harness needs a `wheel` dispatch, add
  it to the harness; `runtimeScroll.test.ts` is at 1 200 lines, keep it under 1 500 or put the new
  test in a new file.
- Stability: the new Chromium test 10 times alone and once under a parallel `just check`, all green
  after the fix, recorded in `evidence/`.

## Done when

- Step 1 evidence: before-fix failures on the base (10 of 10) and the result on 1fc9528, each with
  its command and output.
- The fix, the tests and the SwRS changes above; `just requirements-lint` clean.
- `just preflight` passes (on Windows its static stage; the `visual` CI job runs the Chromium test),
  and the pull request's CI is green. The real VS Code jobs are not needed: no real-window behaviour
  is asserted. A manual check in a real window (wheel just after toggling a properties table or a
  comment) is welcome, not required; when not run, say so.
- A CHANGELOG line (a fix the reader can notice). No visible change in screenshots: the pull request
  says "no visible change" and why.

## Out of scope

- The page's own non-programmatic scrolls (`scrollIntoView`, `scrollBy`, focus and caret scrolls)
  that coincide with a layout change: they stay layout-induced as today, even when that takes them
  back. Filed apart if the coder sees one taken back (open point 2).
- The scroll sync from the editor to the preview (SwRS-MDOKFSTUDIO-LIFE-100).
- Any change to when or how often the settling pass runs.

## Open points

1. The input marking is the chosen rule because "the blocks moved" cannot tell the two scrolls apart
   and the page has scrolls of its own; Chromium's handling of a press on the root scroll bar (does
   it dispatch `pointerdown`?) is not checked yet. A gap there becomes a Known issue, not a blocker.
2. A page-made scroll (find bar `scrollIntoView`, focus of a comment field) in the same frame as a
   layout change is taken back today too, by the same first step. Not asked; not fixed here. Worth a
   separate inbox item if the coder confirms it in Chromium.
3. The test `a viewport resize fired before the scroll it accompanies does not pull the page back`
   carries `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S8`, but its row is in S4 (S8 is "measures only its
   own visible mapped blocks"). The coder may correct the marker to `#S4` in this change, since S4 is
   edited; say so in the report.
4. Holding the page's main thread to place the input in the window is a test device; if the coder
   finds a cleaner deterministic way (for example CDP input sent while the frame is held), it is
   fine, as long as the before-fix run fails 10 of 10.
5. No real VS Code window run and no user report exist; the fix rests on the Chromium reproduction.
