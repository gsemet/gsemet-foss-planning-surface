# CR-532 investigation

Read only. Base `origin/main` 0e7bcf5f. Nothing run: the worktree has no `node_modules` and no `out/`,
so `just dev` comes first (AGENTS.md "Setup"). Everything below is from reading the code.

## Files and entry points

| File | What it holds for this CR |
| --- | --- |
| `src/page/features/scrollCore.ts` (587 lines) | The whole fix. `stabilizeLayout` (l. 414-439) is the branch: `if (frame !== undefined)` then `changed ? frame = undefined : postScroll()`. `postScroll` (l. 343), `scheduleScroll` (l. 380), `applyAnchor` (l. 188), `programmaticScroll` (l. 182, uses `Date.now()`, 500 ms, 2 px in `postScroll`). `bindWindow` (l. 575-579) installs `scroll`, `resize`, `visualViewport resize` and is called once at `src/page/runtime.ts` l. 480. |
| `src/page/features/pageRuntime.ts` | `ScrollCore` interface (`bindWindow`, `stabilizeLayout`, ...). A new export is needed only if another module must read the mark; the smallest change keeps the mark private to `installScrollCore`. |
| `test/page/runtimeHarness.ts` (1241 lines) | Fake page. `window.addEventListener` stores in `windowListeners` (options ignored), `dispatchWindow(type, event)` dispatches, `virtualClock: true` gives `window.performance.now()` = `clock`, `advanceTimers(ms)` moves it, `triggerResizeObserver()`, `flushFrames()`, `mappings[i].top` editable, `windowState.scrollY`. So `wheel` and `keydown` need no harness change: `dispatchWindow("wheel")`. A `keydown` event needs a `target` with `tagName`, `closest`, `isContentEditable`. |
| `test/page/runtimeScroll.test.ts` (1200 lines) | Existing cases l. 702 (`a pending layout-induced scroll does not replace the reading anchor`, no input, must stay green) and l. 722 (`a viewport resize fired before the scroll ...`, marker `#S8` to `#S4`, l. 721). Room for ~300 lines under the 1 500 limit; the three new unit tests (about 80 lines) fit, or go in a new `runtimeReaderScroll.test.ts`. |
| `test/page/frameReadsInChromium.test.ts` (360 lines) | `buildPage` (l. 53-76), `launch` (l. 79-90), `openPage` (l. 93-110, `__posted` collector via `acquireVsCodeApi`), `drawn` (two rAF). `MARKDOWN` and `PROPERTIES` are file-local. The new test needs its own long document (it has 80 filler paragraphs, 600 px viewport: scrolls) and `buildPage` taking the markdown. Smallest: export `buildPage(markdown)`, `launch`, `openPage`, `drawn` from a new helper `test/page/chromiumPage.ts` and make both files import it (the 1 500 limit holds; the helper is not a `*.test.ts`, so `node-test.mjs` does not run it). `buildPage` also registers `roots` and an `after` cleanup: the helper must own that. |
| `package.json` l. 480 | `test:breakout`: add `out/test/page/readerScrollInChromium.test.js` at the end of the list. `just ci-visual 1` runs it with `STUDIO_REQUIRE_CHROMIUM=1`. |
| `requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-119.md` | S4 table: the last row ("a pending scroll while blocks change ...") becomes two rows; verification notes; `tested_in_files` gains the new test file (`implemented_in_files` gains `src/page/features/scrollCore.ts`, which LIFE-119 does not list today though LIFE-108 does). Update scenario S4 title if needed. |
| `requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-108.md` | S1 gets a row; `tested_in_files` already lists `frameReadsInChromium.test.ts`, add the new file. |
| `docs/scroll-anchoring.md` | R6 (l. 59-63) gets one sentence; R4 wins over R6. |
| `CHANGELOG.md` `## Unreleased` | One line in the existing style `(CR-532 slug, PR #N)`. |
| `requirements/tiers/log.md` | New dated entry under `## 2026-12-01` (same date, as the CR-526 and CR-521 entries) or a new heading if the date moves. |
| `test/page/lifeReq.requirements.test.ts` l. 43 | `#S8` marker is right; do not touch. |

Other keydown handlers already on `document` call `event.preventDefault()` (`pageInput.ts` Enter/Space, `blockSelectionView.ts` arrows, find bar, edit mode). A window listener in the bubble phase runs after them, so the mark can skip a key whose `defaultPrevented` is true: those keys do not scroll. That is not in the spec; propose it as part of "a scrolling key" and test it.

## The smallest change

All in `scrollCore.ts`, three pieces and no other `src/` file:

1. `readerInputAt: number | undefined` and a named constant for the mark's lifetime (ms), read through `window.performance.now()`. `readerIsScrolling()` = `readerInputAt !== undefined && now - readerInputAt <= READER_MARK_MS`.
2. In `bindWindow`, passive `wheel`, `touchstart`, `touchmove`, `pointerdown` (scroll bar press: the target is `html` and the point is beyond `documentElement.clientWidth`; to be checked in Chromium), `mousedown` button 1 (autoscroll), and `keydown` (scrolling keys; skip text fields, `contenteditable`, `select`, `button`, `summary`, checkbox, and `defaultPrevented`). Each sets the mark.
3. In the `stabilizeLayout` frame, the `changed` branch becomes: `if (changed && !readerIsScrolling()) frame = undefined; else if (changed) { measure(); postScroll(); (rule (b) would add its own scroll here) } else postScroll();`. Then the existing sequence runs (`measure()` a second time must not happen: P-08 `layout triggers within one frame measure the page once`; so either make the reader branch set a flag that skips the later `measure()`, or move `postScroll()` after the one `measure()` and before `applyAnchor()` for that branch only). `applyAnchor` then finds `current == state.anchor.line` and returns.

Rule (a) is exactly this. Rule (b) adds a `programmaticScroll(target + scrollY - scrollYAtLastMeasure)` before the report: needs the `scrollY` at the last measure (store it in `measure()`), and `expectedScroll` would drop the page's own scroll event, but then the report must be posted by hand, not by `postScroll`, since `postScroll` would see the expected scroll and return. This is the open point 2 of the spec, and it is the larger change; the default is (a).

## Risks

- **`window.performance` is absent in the harness unless `virtualClock: true`** (`runtimeHarness.ts` l. 946). Reading it in the new `wheel`/`keydown` listeners would throw in every existing test that dispatches a key or wheel without the flag. No fallback is allowed (floor rule 3), so check which existing tests dispatch `keydown`/`wheel`/`touch*` on the window and either set `virtualClock` there or make the harness always provide `performance.now` (harness change, same clock). `programmaticScroll` uses `Date.now()`, the mark must use `performance.now()` per the spec: two clocks, and `advanceTimers` moves only the second.
- **Mark too long**: a comment closing right after a wheel (inside the mark) makes the clamp or layout scroll count as the reader's, and the stored anchor is lost (a jump the owner did not ask for). The spec accepts it; the constant must be as short as a smooth wheel scroll allows, measured, not guessed.
- **Smooth scroll in headless Chromium**: Playwright's Chromium may run with smooth scrolling off or `--hide-scrollbars`. Step 2's "is a smooth scroll cut" is vacuous unless the run first proves the scroll is animated (sample `scrollY` per frame during a `page.mouse.wheel`; more than one intermediate value). A scroll bar press cannot be tested if the scroll bar is hidden: needs `ignoreDefaultArgs: ["--hide-scrollbars"]` or a headed launch; if not possible, the Known issue path of ruling 1 applies. `page.mouse.wheel` goes through `Input.dispatchMouseEvent`: the spec requires proving that `wheel` arrives before `scroll` on the main thread.
- **Derived values**: the change does not alter a size or a measured value. Searched for the old numbers: `0.5` (change tolerance in `stabilizeLayout`) and `500`/`2` (`expectedScroll`) are untouched. `layoutPending` stays one pass per frame; `P-08` and LAYOUT-023 unaffected as long as `measure()` is called once.
- **`state.editAnchor` open**: `postScroll` already refreshes `editAnchor.viewportTop`; calling it after the new `measure()` and before `applyAnchor()` keeps the edited element where the reader put it. Test it once.
- **`expectedScroll` stale**: the reader branch calls `postScroll` which returns early if a programmatic scroll was expected within 500 ms and 2 px: a reader's scroll that lands within 2 px of a very recent programmatic one is still dropped (today's behaviour).
- **Clamp case** must keep today's result: no input, so no mark, so `frame = undefined`. The test sets the scroll to the end and hides a block with no input at all (no `page.mouse` call during the run).
- **Step 1 on 1fc9528**: a detached worktree at `repro-547` exists (5f0746d7, someone else's); create a new one for 1fc9528 and run `just dev` in it. The Coder must create it (the Investigator may not). The test file and the shared helper would have to be copied there because it does not exist at that commit; `frameReadsInChromium.test.ts` (from CR-516/#547 era) may not exist either, so the helper cannot be imported there: copy a self-contained version.
- **Hitting the one-frame window**: the main thread hold (busy loop of a few hundred ms from a zero-delay timer after the layout frame) needs the wheel input to be queued during it. With a compositor-handled wheel the scroll can happen on the compositor thread during the hold and the `scroll` event fire after: the counters the spec asks for (a pass pending when the scroll event arrived; the wheel seen when the pass ran) are the proof. Expose them through a `window.__probe` installed by `addInitScript`, which wraps `requestAnimationFrame` and listens to `wheel` and `scroll` in the capture phase on `window`, recording `performance.now()` and a rAF count; this does not touch the page's code.
- **File size**: `scrollCore.ts` is at 587 lines; the fix adds about 50. Under the 1 500 limit, but check the project's per-function and cognitive-load rules in `just check` (the `stabilizeLayout` callback grows).
- **StRS/approved requirements**: LIFE-119, LIFE-108 are `proposed`; no StRS change, so no re-approval.

## Questions only the user can answer

None. The spec's open points are measured by the run (step 2) or settled by the rulings.

One item for the Chief of Staff, not the user: if input marking cannot be made to work in Chromium for `wheel` itself, the spec says stop and report (the page-owned alternative needs CoS).

## Evidence plan

Kind of change: a page behaviour fix with no visible layout change (the screenshots show nothing new; the PR says "No visual change" and why: the only difference is where the page rests after a scroll made in one frame, a few ms wide, which a still picture cannot show). The evidence is therefore command output and logs, in `evidence/`, plus a table in the PR.

| What | Before | After | Technique |
| --- | --- | --- | --- |
| The reader case | 10 runs on the base, each failing (page back at the old place, no `previewScroll`): the 10 `node --test` outputs and the probe log of each (pass pending at scroll, wheel seen: yes/no) | 10 runs passing, same log lines; and once under parallel `just check` | The new Chromium test, `just compile` then `node scripts/node-test.mjs breakout out/test/page/readerScrollInChromium.test.js` in a loop of 10, output saved to `evidence/`. With `STUDIO_REQUIRE_CHROMIUM=1`. |
| Did the case exist before CR-516 | 10 runs on a detached worktree of 1fc9528 (after `just dev` there) | not applicable | Same file copied in. Reported either way. |
| Step 2, rule (a) and rule (b) | not applicable | A table: content shift in px for each rule, and for a smooth wheel scroll whether it is cut (final `scrollY` against the same input with no height change), including the proof that the scroll was animated | A throwaway Chromium script (a variant of the test with the rule switched by a flag set in the page), run in the worktree, outputs in `evidence/`; the chosen rule and the reason in the PR and in the code comment. |
| Clamp case | passing before and after | passing | Same Chromium file. |
| Mark ends, button and `summary` keys, wheel + moved blocks | the wheel test fails on the base; the others pass | all pass | `runtimeScroll.test.ts` (or the new file) through `just check`, test names and counts in `evidence/`. |
| Page's own scrolls (ruling 2) | one Chromium run at the head of the change: find bar `scrollIntoView` or a comment-field focus in the frame of a height change | the same run: is it taken back? | Chromium script in the same probe style; its output and the inbox item text (title, what was seen, how to reproduce, result) in `evidence/` and in the PR. |
| Scroll bar press | `pointerdown` seen or not | | Chromium run with scroll bars shown; if no `pointerdown`, the Known issue. |
| Requirements | `just requirements-lint` clean | | Command output in `evidence/`. |
| Gate | `just preflight` (Windows: the static stage) | | Output in `evidence/`; the gate log's first line names the PR head SHA. |

Cannot be shown:
- The bug in a real VS Code window: it has not been seen there and no user reported it; the fix rests on the Chromium reproduction (open point 1). A manual wheel scroll just after toggling a properties table or a comment is welcome; if not run, say so.
- The real VS Code jobs (integration, acceptance) assert nothing here and are not needed.
- A picture of the fix: the effect is a few ms wide and the rest position differs only by a few px.
- The compositor-thread order of `wheel` and `scroll` on a machine other than the one run: the probe proves it per run, not in general.
