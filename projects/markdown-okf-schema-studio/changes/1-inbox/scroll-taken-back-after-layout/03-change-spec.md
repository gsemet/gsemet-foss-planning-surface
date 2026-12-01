# The reader's scroll made just after a height change is kept and reported

When the preview changes height, the page settles its layout at the next animation frame. If the
reader scrolls in the frame between the layout and that settling pass, the scroll is taken back to
the earlier place and the host gets no report. After this change the reader's scroll wins: it is
not taken back, it sets the reading anchor, and the page reports it. A scroll that the layout change
itself causes still does not become the reading position.

## Base

`origin/main` at 0e7bcf5f (2026-12-01). Batch-11 (`02-answers.md`). No dependency on another CR.
The change touches `src/page/features/scrollCore.ts`, the page tests and the requirements.

## The cause, by reading the code

`src/page/features/scrollCore.ts` at the base:

- A `scroll` event calls `scheduleScroll`. It asks for a frame that runs `postScroll` while
  `frame` is still set. `postScroll` drops a scroll that `programmaticScroll` announced
  (`expectedScroll`, 500 ms, 2 px). Any other scroll is treated as the reader's: it takes the anchor
  (`state.anchor`, owner `preview`) and posts `previewScroll` or `previewState`.
- `stabilizeLayout` (`@implements_req SwRS-MDOKFSTUDIO-LAYOUT-023`) runs one pass per frame. These
  ask for it: the `ResizeObserver` on the content, resizes of the window and of the visual viewport,
  image loads (`contentPatch.ts`), tabs, the line marker (`lineMarker.ts`), and `keepReadingLine`
  (zoom, chip toggle, side by side, view controls, in `runtime.ts`). The pass starts by checking
  for a pending scroll frame (`frame !== undefined`). If there is one, it compares each mapped
  block's top and height with the last measure:
  - if any block moved, it cancels the pending scroll (`frame = undefined`) as caused by the layout;
  - if none moved, it runs `postScroll` first. This covers webviews that report a viewport resize
    with each scroll.
  
  The pass then measures and calls `applyAnchor`, which scrolls back to the stored anchor line.
- The bug case, frame by frame:
  1. Frame N lays out the height change, and the `ResizeObserver` asks for the pass in frame N+1.
  2. The reader scrolls before frame N+1.
  3. In frame N+1 the `scroll` event runs before the animation frame callbacks, so a scroll frame is
     pending when the pass runs.
  4. The blocks did move (the height change), so the pass cancels the reader's scroll, and
     `applyAnchor` goes back to the old anchor. Nothing is posted.

  The pass cannot tell the reader's scroll from one caused by the layout: in both cases the blocks
  moved.
- This first check came with 0e1b8a32 (2026-10-26, "keep scrolling stable", written for a comment
  above the reading line that closes). The one-pass-per-frame rule (`layoutPending`) came with
  1bae10f4 (2026-10-27). Between 1fc9528 and the base, CR-516 changed only the selection text in
  this file. Reading the code says the case is older than CR-516; the run in step 1 proves it or not.
- The browser's own scroll anchoring is off (`overflow-anchor: none` on `html` and `body`, in
  `src/core/preview/styles/editModeStyles.ts`). So a layout change scrolls the page by itself only
  by clamping, when the document becomes shorter than the scroll position. As a result, when a
  block above the reading line shrinks by `h`, frame N already shows the content `h` higher.
- The page also scrolls itself without going through `programmaticScroll`:
  - `scrollIntoView`: the find bar, block selection, blank lines, structural navigation, edit mode
    and `pageInput.ts`;
  - `window.scrollBy`: `labelRename.ts`;
  - focus and caret scrolls: comment fields, the find input.

## Step 1: the reproducing test, then the run on 1fc9528

The first commit of the change adds the test, before any fix in `src/`.

### The test

- **The page:** the test runs in Chromium on the real preview. It builds its page the way
  `test/page/frameReadsInChromium.test.ts` does: the rendered document, the page script and
  `playwright-core`. Without Chromium it is skipped with a message, unless
  `STUDIO_REQUIRE_CHROMIUM=1` is set.
- **Where it goes:** a new file under `test/page/`, for example `readerScrollInChromium.test.ts`,
  because `frameReadsInChromium.test.ts` is about the selection. `buildPage` may move to a helper
  that both files use. The 1 500-line limit holds.
- **How it runs:** add it to the `test:breakout` script of `package.json`. The `visual` CI job then
  runs it with `STUDIO_REQUIRE_CHROMIUM=1` (`just ci-visual 1`). It also runs, or is skipped, with
  the page unit tests in `just check`.

**Reader case.**

- **Setup:**
  1. The document is long enough to scroll, and the page has settled at 200.
  2. A paragraph above the reading line is hidden: a height change of `h`.
  3. The frame that lays out the change runs.
  4. The reader scrolls before the next frame.
- **The scroll is real input:** a Playwright wheel or scrolling key, not `window.scrollTo` from the
  page script, because the fix recognizes the reader by input (step 3).
- **Hitting the one-frame window every run:** the page may hold its main thread for a bounded time
  after the layout frame while the test sends the input. For example, a busy loop of a few hundred
  ms, started from a zero-delay timer after that frame (ruling 4). A cleaner way that is just as
  deterministic is welcome, as long as the run before the fix still fails 10 of 10.
- **Proof that the run hit the window:** the run checks, for example with counters that the page
  exposes to the test:
  - a settling pass was pending when the scroll arrived;
  - after the fix, the reader's input had been seen when the pass ran.

  In Chromium, wheel input is aligned on the frame and may be handled on the compositor thread, so
  the order of `wheel` and `scroll` on the main thread must be proven, not assumed. A run that
  misses the window fails, not passes.
- **Asserted, once the page is at rest:**
  - the outcome of the rule chosen in step 2: under (a), `scrollY` is the browser's position; under
    (b), the reader's line is at the reading line;
  - a scroll report (`previewScroll`, or `previewState` when the anchor mode is off) was posted
    with the line of that position.

  "At rest" is reached by waiting for frames and for the posted messages, with a deadline. A fixed
  sleep alone is not proof.

**Clamp case.**

- **Setup:** the same kind of height change with no reader input, made while the page is scrolled to
  its end, so the browser clamps the scroll.
- **Asserted:**
  - no `previewScroll` or `previewState` with a new line is posted after the change;
  - `scrollY` equals the scroll position of the stored anchor, clamped to the new maximum.

  This is today's behaviour, and it stays.

### Runs before the fix

Record each run's command and output in `evidence/`:

- the reader case 10 times on the base: it fails 10 of 10 (page back at the old place, no report);
- the same test file 10 times on a detached worktree of 1fc9528 (run `just dev` there first, then
  compile, then run it). The result says whether the case existed before CR-516. It is reported
  either way, not fixed separately.

## Step 2: choose where the reader lands (measured in Chromium)

The owner left this choice to a test ("Je ne sais pas, teste toi-même"). It is the first step of the
fix. When a block above the reading line changes height by `h` and the reader scrolls before the
pass, two rules are possible.

- **(a) Keep the browser's position.**
  - What happens: `scrollY` stays where the browser left it, and the reader's scroll position
    becomes the anchor.
  - The content moves by the reader's scroll plus `h`, and the `h` is never given back.
  - The page makes no scroll of its own, so a smooth wheel or key scroll runs to its end.
- **(b) Re-apply the stored anchor plus the reader's own movement.**
  - The target is the stored anchor line on the new measure, plus `scrollY` now minus `scrollY` at
    the last measure.
  - The content moves only by the reader's scroll.
  - But this is a scroll made by the page, and it may cut a smooth scroll that the browser is still
    running.

Try both in real Chromium with the reproducing test, plus a smooth wheel scroll that lasts across
the pass. For each rule, measure:

- the content shift the reader sees: the move, in px, of a block below the change between the frame
  before the input and the page at rest, minus the reader's scroll distance;
- whether a smooth wheel scroll is cut: the smooth scroll stops before its end, or its final
  `scrollY` falls short of the end the same input reaches with no height change.

**Which rule wins:**

- Keep the rule with the smaller visible jump that does not cut smooth scroll.
- If neither rule does both, keep (a).

**Recording the choice:** put the measurements and the reason in `evidence/` and in the pull
request. The code comment at the new branch names the rule and points to the measurements. The
test's assertion, the "What the reader sees" row and the LIFE-119 S4 row then state only the
chosen outcome.

## Step 3: the fix

### Telling the reader's scroll apart

**Inputs that mark a reader scroll:**

- `wheel`;
- `touchstart` and `touchmove`;
- a pointer press on the page's scroll bar;
- the middle-button press that starts autoscroll;
- a `keydown` of a scrolling key (arrows, Page Up, Page Down, Home, End, Space), except when the
  focus is in a text field, a `contenteditable`, a `select`, or on a button, a `summary` or a
  checkbox. Space or an arrow there toggles or moves something, which may change the height,
  instead of scrolling.

**How the mark works:**

- The listeners are passive, on `window`, and installed with the other window listeners
  (`bindWindow`).
- The mark lasts for a bounded time after the last such input. That time is long enough for a
  smooth wheel or key scroll to end. It is a named constant, and a comment explains its value,
  checked against Chromium's smooth scroll.
- The mark reads the page clock through `performance.now()`, so the harness's virtual clock
  (`virtualClock`, `advanceTimers`) can make it end in a unit test.

**When the settling pass finds a pending scroll and blocks moved:**

- **With a reader mark:** the scroll is the reader's.
  - The pass measures the new layout first.
  - It applies the rule chosen in step 2. The resulting position sets the anchor, as `postScroll`
    does today, read on the new measure.
  - It posts the report.
  - `applyAnchor` then has nothing to move.
  - With a block or field editor open, the edited element's viewport top follows the reader's
    scroll, as `postScroll` does today.
- **Without a reader mark:** nothing changes. The scroll counts as caused by the layout, and the
  stored anchor survives and is re-applied.

**Paths that do not change:**

- A scroll with no layout change keeps today's path (`postScroll` first).
- Programmatic scrolls stay silent (`expectedScroll`).

**If an input does not work:**

- If Chromium sends no `pointerdown` for a press on the scroll bar, or another input proves
  unreliable, keep the others. Write the gap as a "Known issue" of the SwRS and say it in the report.
  It does not block (ruling 1).
- If input marking cannot work at all, stop and report before choosing another rule. The
  alternative, "every scroll the page did not announce is the reader's, except a clamp", changes
  what happens to the page's own scrolls, and that needs the Chief of Staff's decision.

### What the reader sees

| Situation | Before | After |
| --- | --- | --- |
| The reader scrolls between a height change of `h` above the reading line and its settling pass | Taken back to the earlier place, no report | Not taken back, and reported to the host. Under (a), the content moves by the reader's scroll plus `h`, and a smooth scroll runs to its end. Under (b), the content moves by the reader's scroll only, and a smooth scroll may be cut. Step 2 chooses one, and this row then states only that one. |
| The reader scrolls with no layout change, or with a viewport resize sent with each scroll | Kept, reported | Same |
| A height change with no reader input (a comment above the reading line closes, an image loads), with or without a scroll caused by the layout (a clamp) | The anchor line stays at the reading line | Same |
| A scroll made through `programmaticScroll`, asked by the host or by the page | Silent | Same |

## Requirements

- **SwRS-MDOKFSTUDIO-LIFE-119, scenario S4:** the row "a pending scroll while blocks change
  position or height ..." becomes two rows:
  - with no reader input, the stored anchor survives (today's text);
  - a reader's scroll (wheel, keys, touch, scroll bar) made between a layout change and its
    settling pass is not taken back, sets the anchor and is reported. The row states the outcome of
    the rule chosen in step 2, (a) or (b), with the shift of `h` when (a) is chosen.

  Also:
  - the verification notes name the new Chromium test and the unit tests;
  - add `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` at the new branch of `stabilizeLayout` and at
    the input marking;
  - add `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S4` in the new tests;
  - any input that does not work goes under Known issues.
- **The marker fix (must, ruling 3):** in `test/page/runtimeScroll.test.ts`, l. 721, the marker
  `@tests_req SwRS-MDOKFSTUDIO-LIFE-119#S8` on `a viewport resize fired before the scroll it
  accompanies does not pull the page back` becomes `#S4`, where that case's row is. The other
  `LIFE-119#S8` marker, in `test/page/lifeReq.requirements.test.ts` l. 43, is correct and stays.
- **SwRS-MDOKFSTUDIO-LIFE-108, scenario S1:** add a row saying that the report of such a scroll is
  posted, with the line read on the new layout. Add `@tests_req SwRS-MDOKFSTUDIO-LIFE-108#S1` on the
  Chromium test.
- **SwRS-MDOKFSTUDIO-LAYOUT-023 is not changed.** The pass still measures once per frame, and
  `P-08: layout triggers within one frame measure the page once` still passes.
- **No StRS changes.** StRS-MDOKFSTUDIO-LIFE-010 already says the reading position survives
  updates.
- Run `just requirements-update`, and add a dated entry to `requirements/tiers/log.md`.
- **`docs/scroll-anchoring.md`, R6:** add one sentence saying that a reader's scroll made before
  the settling pass is not taken back (R4 wins over R6), with the outcome of the chosen rule.

## Tests

- **The Chromium test of step 1** (reader case and clamp case): the reader case fails before the
  fix and passes after it.
- **Simulated-host unit tests** in `test/page/runtimeScroll.test.ts`, using the fake page of
  `test/page/runtimeHarness.ts`, with `virtualClock`:
  - A `wheel` on the window, then blocks moved, a scroll and a `ResizeObserver` trigger before the
    frames run. Asserted: the outcome of the chosen rule, and a posted report. It fails on the base.
  - **The mark ends:** a `wheel`, then the harness clock moved past the mark's time
    (`advanceTimers`), then blocks moved plus a scroll. Asserted: the stored anchor is re-applied
    and no new line is reported, as today. Without this test, a mark that never ends would pass
    every other test.
  - A scrolling key with the focus on a button or `summary`, then a height change and a clamp.
    Asserted: no mark is set, so the clamp counts as caused by the layout.
- **Unchanged and passing:**
  - `a pending layout-induced scroll does not replace the reading anchor` (no input, so the scroll
    counts as caused by the layout);
  - `a viewport resize fired before the scroll it accompanies does not pull the page back` (only
    its marker changes, see Requirements).

  No existing assertion changes intent.
- **Harness and file size:** if the harness needs a way to dispatch `wheel`, add it to the harness.
  `runtimeScroll.test.ts` is at 1 200 lines: keep it under 1 500, or put the new tests in a new
  file.
- **Stability:** after the fix, the new Chromium test passes 10 times in a row alone and once under
  a parallel `just check`. Record the runs in `evidence/`.

## Done when

- **Step 1 evidence:** the failures before the fix on the base (10 of 10), and the result on
  1fc9528, each with its command and output.
- **Step 2 evidence:** for rules (a) and (b), the measured content shift and whether a smooth wheel
  scroll is cut, plus the chosen rule and the reason. These are in `evidence/` and in the pull
  request.
- **The page's own scrolls (ruling 2):**
  - one Chromium run, recorded in `evidence/`, of a scroll made by the page in the frame of a height
    change, for example the find bar's `scrollIntoView` or the focus of a comment field. It confirms
    whether such a scroll is taken back too, at the head of this change;
  - the pull request carries the text of an inbox item for it (title, what was seen, how to
    reproduce, the run's result). The Chief of Staff files it; the Coder does not.
- **Done in this change:** the fix, the tests, the SwRS changes and the marker fix described above.
  `just requirements-lint` is clean.
- **Checks:** `just preflight` passes (on Windows, its static stage; the `visual` CI job runs the
  Chromium test), and the pull request's CI is green.
  - The real VS Code jobs are not needed, because no real-window behaviour is asserted.
  - A manual check in a real window is welcome but not required: a wheel scroll just after toggling
    a properties table or a comment. If it is not run, say so.
- **Changelog and screenshots:** add a CHANGELOG line, since a reader can notice this fix. The
  screenshots show no change: the pull request says "no visible change" and why.

## Out of scope

- **The page's own scrolls that are not programmatic** (`scrollIntoView`, `scrollBy`, focus and
  caret scrolls) and happen in the same frame as a layout change. They are still treated as caused
  by the layout, as today, even when that takes them back. Done when only asks to confirm this by a
  run and to write the inbox item text (ruling 2).
  - When such a scroll happens while a reader mark is active (for example a key that both scrolls
    and moves focus), it counts as the reader's. This is accepted; read the result of the run with
    this in mind.
- The scroll sync from the editor to the preview (SwRS-MDOKFSTUDIO-LIFE-100).
- Any change to when or how often the settling pass runs.

## Settled (rulings of 2026-12-01, `02-answers.md`)

1. If Chromium sends no `pointerdown` for a press on the scroll bar, that input becomes a Known issue
   of the SwRS and does not block.
2. The page's own scrolls in the same frame as a height change stay out of scope. A run confirms
   them, and the Coder writes the inbox item text in the pull request; the Chief of Staff files it.
3. The Coder fixes the `LIFE-119#S8` marker at `test/page/runtimeScroll.test.ts` l. 721 to `#S4`.
4. Holding the main thread is accepted as the test's way to hit the frame. A cleaner deterministic
   way is welcome if the run before the fix still fails 10 of 10.
5. Where the reader lands (B1) is chosen by the measurements of step 2. If neither rule both gives
   the smaller jump and leaves smooth scroll uncut, keep (a).

## Open points

1. The bug has not been seen in a real VS Code window, and no user has reported it. The fix rests on
   the Chromium reproduction.
2. Rule (b), if chosen, makes a page-made scroll in the reader case. Check that this scroll's own
   `scroll` event is still dropped by `expectedScroll` (2 px), and that it does not start a new
   report.
