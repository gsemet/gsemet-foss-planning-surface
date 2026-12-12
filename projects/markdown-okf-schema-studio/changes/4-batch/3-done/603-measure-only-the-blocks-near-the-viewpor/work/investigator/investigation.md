# CR-603 investigation: measure only the blocks near the viewport

Read at the base `cef236c7` (branch of CR-602). Nothing was run; this is a read of the code.

## 1. Where the code is (base `cef236c7`, not `170f3d3d`)

- `src/page/features/scrollCore.ts` (677 lines, cap 800): `parseMappings` (l.122), `measure` (l.358),
  `buildAnchorMap` (l.348), `stabilizeLayout` (l.489, the `layout.some(getBoundingClientRect)` check at
  l.496), `entryForLine` (l.166), `markSourceLine` (l.179), `pinEntryFor` (l.302), `restoreState`
  (l.312), `applyAnchor` (l.206), `postScroll` (l.379), `remapLines` (l.366), `revealElement` (l.569),
  `followSourceScroll` (l.596), `navigateToAnchor` (l.620, uses `layout.find` l.637).
- `src/page/modules/lineTops.ts` (`measureLineTops`: one `Range` rect per soft line, walks every character
  of the paragraph).
- `src/page/features/mappedBlocks.ts` already exists (`createMappedBlocks`, `normalizeSourcePath`): it is
  the home of attribute-only readers, but its `validMappedBlocks()` does a `querySelectorAll` per call
  and keeps no state. The new module should not be named `mappedBlocks`; spec suggests
  `src/page/features/blockLayout.ts`.
- `LayoutEntry` and `ScrollCore` are in `src/page/features/pageRuntimeFeatures.ts` (l.28, l.72-118);
  `domOrder` of `LayoutEntry` is set by `parseMappings` and read by nobody (only `lineMarker.frontmatterEntry`
  writes `0`).
- Consumers of `rt.scroll.*` outside scrollCore (67 call sites). The geometry-dependent ones:
  `lineMarker.ts` (`entryForLine`, then `entry.top/height/lineTops` in `lineBox`; `place` re-runs on every
  `layoutMeasured`), `editorChrome.ts` and `blockEditor.ts` (`lineAtScroll(target)` after a
  `programmaticScroll(target)`), `contentPatch.ts` l.162 (`measure`), l.178/184 (`lineAtScroll(scrollY)`),
  `pageInput.ts` l.57/82/182/205/217, `frontmatterEditor.ts` l.75, `hostHandlers.ts` l.63,
  `threadChange.ts` l.296, many `applyAnchor()`.
- The page is the same in the web host: `src/host-web/webPanel.ts` shows the standalone page as `srcdoc` in
  an iframe; the page runtime is the same bundle (`embed-page-assets`). E3 condition holds if the iframe
  has a fixed height (test pages in `test/host-web/hostPage.ts`, `studioInChromium.test.ts`). To check at
  coding time, not a question.
- A content-change signal exists: `src/page/modules/shownContent.ts` `watchShownContent` (a
  `MutationObserver` on the content, attributes filtered to `hidden/open/class/style/...`). It does NOT
  list `data-sphinx-source-*` or `data-sphinx-preview-document`, so it cannot invalidate the list of mapped
  blocks as is. Bus event `contentReplaced` (contentPatch l.119) exists.

## 2. The hard part: a partial anchor map

`anchorPolicy.buildAnchorMap` makes a map `[{0,1}, ...points]` and `lineAtY` / `yAtLine` interpolate
between points. With only the zone measured, the points of the zone are joined to `{0,1}` by a straight
segment: any y or line asked inside the zone is right, anything outside is a wrong guess. So the design
must guarantee that every `lineAtY` / `yAtLine` call has its two neighbouring points measured. Do not
change `anchorPolicy.ts` (spec: out of scope).

Smallest design that meets the spec, in one new module `src/page/features/blockLayout.ts`:

1. **List of mapped blocks** (attribute only): `[{element, sourceLine, endLine, domOrder}]` of the
   elements that pass today's checks (document id, normalized file computed once, `^[1-9]\d*$` line, safe
   integer, endLine rule), in DOM order. Rebuilt lazily when a `dirty` flag is set: by a new
   `MutationObserver` (childList + subtree + attributeFilter `data-sphinx-source-file/line/end-line`,
   `data-sphinx-preview-document`) and by `contentReplaced`; not by layout changes. Where there is no
   `MutationObserver` (the fake page of `runtimeHarness.ts`), rebuild at each explicit `measure()` so
   that the existing tests that change an attribute then `triggerResizeObserver()` (`lifeReq` S8 test
   `reportedLine`) keep working; E1's "not rebuilt by a layout change" needs a counter on
   `querySelectorAll(MAPPINGS_SELECTOR)` and a harness switch (see risks).
2. **Zone** = document y range `[scrollY - M, scrollY + innerHeight + M]`, `M = innerHeight` (a named
   constant, a factor, overridable by the harness: E1 needs "zone covers the whole page" for the old
   assertions; the harness `innerHeight` default is 100 and pages are 1000+ px, so without an override
   existing tests fail).
3. **Finding the zone's blocks in a bounded number of reads**: binary search over the list in DOM order
   on `element.getBoundingClientRect().top + scrollY` (about `2 log2 n` reads: about 24 for 5000
   blocks), then walk forward from the first block with `top >= zoneTop` while `top <= zoneBottom`, plus
   the block just before (nearest above) with its mapped ancestors (a container such as a blockquote or a
   list that crosses the zone top: it starts before the first in-zone block and is the only way a block
   outside the run crosses the zone in normal flow), plus the first block after the run (nearest below).
   Reuse `isVisible` and `measureLineTops` for each of them, unchanged.
   - Hidden blocks break the monotone search (a `display:none` rect is `0` so its document y is
     `scrollY`). When a probe is hidden (`getClientRects().length === 0` or height 0), walk up to its
     outermost hidden ancestor and skip with `contains` to the first list block outside it (a second
     binary search on the DOM-ordered list): reads grow with hidden nesting depth, not with the run. This
     is the cost open question 3 flags; a long hidden run is then bounded, not zero.
   - The search assumes tops are non-decreasing in DOM order. True for flow, floats (CSS: a float never
     sits above an earlier block), flex-wrap rows and grid rows. Not true for multi-column, `order`, or
     positioned elements. If the coder finds a mapped block in such a layout (cards grid in
     `cardGridDirectives.ts`, tab sets, `alignedFloat.ts`), the search can land wrong. Safeguard: after
     the walk, if the first block with `top >= zoneTop` is preceded by one whose bottom is greater than
     `zoneTop` and which is not an ancestor, widen by one step; and E2 must include a card grid and a
     float in the long document.
4. **Measured entries** are kept as a cache (`layout` stays a `LayoutEntry[]`, sorted as today by top then
   sourceLine) since the last invalidation; `measure()` clears it and measures the zone around the
   current viewport (`rt.parts.stickyBand.refreshReadingOffset()` stays). `ensureZone(y)` adds the zone
   around an arbitrary document y (used before reading a far position); `buildAnchorMap` is rebuilt from
   the cache. The stabilize check reads only cache entries that intersect the current viewport zone (a
   JS filter on stored `top`/`height`, no read), so the bound holds even after a long scroll.
5. **Readers**:
   - `lineAtScroll(top)` / `scrollAtLine(line)`: first `ensure` coverage. For `lineAtScroll(top)`: if the
     reading y of `top` is not inside the covered extent, `ensureZone(top + readingOffset-ish)`. For
     `scrollAtLine(line)`: find the line's block in the list (nearest visible one, see below), read its
     rect once to get its y, `ensureZone(y)`, then use the map. This replaces today's `applyAnchor`
     assumption that the map holds the target line.
   - `applyAnchor` (l.251-254): `current = lineAtScroll(scrollY)` needs the viewport zone, `target =
     scrollAtLine(anchor.line)` needs the target zone: keep both in the cache (union, the two zones do not
     interpolate across each other because no reading y falls between them); evict outside the viewport
     zone at the next scroll or `measure()`.
   - `postScroll` l.390: call `ensure` for the reading y before `lineAtScroll`; skip when the viewport
     lies inside the extent already covered (margin of one viewport means one re-measure per viewport
     scrolled, not per frame).
   - `entryForLine`, `markSourceLine`, `pinEntryFor`, `navigateToAnchor` (`layout.find`): answer from the
     list, then measure only the chosen element on demand. They must keep today's answer, which is over
     VISIBLE blocks only (today's `layout` has no hidden block), so iterate candidates in the same order
     as today and take the first one that passes `isVisible`:
     - `entryForLine`: minimal `distance`, tie to the larger `sourceLine`; today's reduce goes in top
       order and keeps the first on equal `(gap, sourceLine)`; use DOM order as the proxy for top order.
     - `navigateToAnchor`: first entry in (top, sourceLine) order whose range contains the line: the
       outermost container (DOM order: parent first). Same proxy.
     - `pinEntryFor`: exact sourceLine match first, else the last of the greatest `sourceLine <= line`.
     - Behaviour gap in the spec: it says these "answer for every block ... measured or not, exactly as
       today" and the list "reads only attributes, no layout". Today's visible-only filter needs a read
       per candidate. Not a question for the user; a line inside a hidden block must give today's answer
       (spec section 2), so the visibility test is done lazily on the candidates only (O(1) when the
       best candidate is visible, which is the usual case). `markSourceLine` today also marks a visible
       neighbour, never a hidden block.
     - `entryForLine` returns a `LayoutEntry` (top, height, lineTops): measure the block, do not store
       it as zone data.
   - `stabilizeLayout` (l.496): `changed` = a zone entry moved or resized, OR a content-height read
     changed (`#sphinx-myst-preview-content` rect height, fallback `documentElement.scrollHeight`, one
     read, stored by `measure()`). Without the second term a change below the zone would stop being
     "changed", and the S4 rows (reader input within 400 ms keeps the reader's scroll) would differ from
     today, which spec section 3 says must not happen (open question 4 default).
   - `remapLines` (l.366): maps `layout` entries only; with a list, the list's lines must be remapped too
     (it keeps `sourceLine/endLine` in the list) or the list marked dirty. REVIEW-257.
   - `restoreState` l.337: `lineAtScroll(initial.scrollTop)` at page start works through `ensure`.
     `pinEntryFor` + `pinEntry.top - pin.viewportTop`: measure the pinned block (on demand), then
     `programmaticScroll`.
   - `revealElement` / `navigateToAnchor` use `target.getBoundingClientRect()` directly (not through the
     map) and then `revealAt(targetTop)`, `lineAtScroll(targetTop)`: `ensure` inside `lineAtScroll`
     covers the new place.
6. `lineMarker.place()` runs on each `layoutMeasured` for a far line: `entryForLine` then measures that
   block on demand (1 to 3 reads). Fine; the marker needs no zone.

## 3. Smallest change

- New `src/page/features/blockLayout.ts` (list + zone search + cache + measure of an element, taking
  `document, window, context, isVisible`-equivalent), about 200 lines. `isVisible` and the `measureLineTops`
  call move there (their `@implements_req LIFE-119` marker moves with them).
- `scrollCore.ts`: `parseMappings` removed; `measure`, `entryForLine`, `pinEntryFor`, `navigateToAnchor`,
  `lineAtScroll`, `scrollAtLine`, `stabilizeLayout`, `remapLines` use it. The file shrinks, so the 800
  line cap is not at risk. `LayoutEntry.domOrder` stays; `ScrollCore` unchanged apart from doc comments
  (no new public method needed; `lineAtScroll` is already public and `entryForLine` returns on demand).
- Harness: `test/page/runtimeHarness.ts` needs a way to set the zone margin (E1 "zone covers the whole
  page") and to count `getBoundingClientRect` per element (`RuntimeElement.rectReadCount` exists),
  `getClientRects` and `getComputedStyle` per element (not counted today: `getComputedStyle` is a plain
  closure and the element has no `getClientRects`, so `isVisible` skips it; add counters there), and
  `querySelectorAll(MAPPINGS_SELECTOR)` calls for the "list not rebuilt" test.
- Docs and requirements as the spec lists (LIFE-119 new scenario after S8 via `okfreq`, S8 retitled,
  Verification notes at requirements/tiers/swrs/lifecycle-sync/SwRS-MDOKFSTUDIO-LIFE-119.md l.142-144
  that name `parseMappings`; `docs/scroll-anchoring.md` R3 l.22-26; glossary **Measured zone**;
  CHANGELOG; `requirements/tiers/log.md`). `test/page/lifeReq.requirements.test.ts` S8 test names
  `parseMappings` in its comment.

## 4. Risks

- Old values to search when the coder changes sizes: `parseMappings` (scrollCore, requirements
  LIFE-119 notes, lifeReq test, docs), `MAPPINGS_SELECTOR` users (`scrollCore` l.75, 123, 157, 342),
  `layout.length` guard in `markSourceLine`, `layout` readers listed above. The sticky band and TOC
  (`stickyHeadings`, `tocColumn.remeasure`, `markWideTables`) measure headings and tables, unchanged.
- Existing tests rely on a full measure: `runtimeScroll.test.ts` (1407 lines), `scrollSelection.test.ts`,
  `runtimeLineMarker*.test.ts`, `lifeReq.requirements.test.ts` S8; they pass only with the harness margin
  override. The P-08 test (l.1394, "layout triggers within one frame measure the page once") counts
  rect reads: check its expectation.
- Monotone-top assumption of the binary search (multi-column, positioned blocks, `order`): wrong zone, not
  a crash; covered by E2 with a card grid and a float. Fallback if the safeguard is not enough: a
  linear scan of `getBoundingClientRect` is what the CR removes, so none; a mis-search shows as a wrong
  line at the reading line in E2.
- A single paragraph with thousands of soft lines inside the zone is measured whole by `measureLineTops`
  (one `Range` rect per line): bounded by the zone, not by the document, but the bound is per paragraph.
  Not changed here.
- Edit mode: `getBoundingClientRect` of an element with `data-sphinx-preview-editing` is mocked to 0
  height in the fake, so it counts as hidden: unchanged. A block editor frame replacing an element is a
  child-list change and sets `dirty`.
- `watchShownContent`'s observer already pays per mutation; a second `MutationObserver` with `childList +
  subtree` doubles that cost on a 2 MB document patch. Prefer extending the one observer
  (`shownContent.ts` takes a callback; add the four attributes to its filter and a second callback) over
  adding another: the same module serves both. Needs a look at its other user.
- Web host: the page there scrolls inside the iframe only when its container has a fixed height; the
  host page of tests must set it (E3).
- Layout epoch: a cache that is never invalidated between scrolls would hold stale rects after a layout
  change that `ResizeObserver` missed (an image load inside a hidden tab). Same exposure as today
  (`layout` is never refreshed between measures), so no new risk, but the cache must be dropped at every
  `measure()`.

## 5. Questions only the user can answer

None new. Spec open questions 1 and 2 (threshold as target; order of finding 7's CR) are for the Chief of
Staff and have defaults; 3 and 4 have defaults that this plan keeps (visible-only answers; content-height
read keeps today's "pending scroll" behaviour).
One thing for the Chief of Staff, not the user: `README`-level claim "the same scroll positions" holds
only to today's DOM-order proxy for the (top, sourceLine) ordering in `navigateToAnchor`/`entryForLine`;
if a layout puts a later-DOM block above an earlier one, the answer differs. Judged acceptable.

## 6. Evidence plan

Kind: performance change with no visible change.
- No screenshot: nothing to see. The PR "Impacts" line is "No visual change" (pull-request guideline,
  "Impacts"), plus the figures.
- E1: `node` unit tests in `test/page/` (counters on the fake page), fail on the base commit, pass on
  the head; the output of `npm test` for those files is the proof.
- E2/E3: Chromium tests (`STUDIO_REQUIRE_CHROMIUM=1`, `test:breakout` list, both new files added there);
  show with the test output. Local run possible after `just dev` (Playwright Chromium).
- E4: `gh workflow run ci.yml --ref <branch> -f heavy=true`; link in the PR body. Cannot be shown before
  the push.
- E5: `just perf-campaign` (real VS Code windows, Windows, about 1 h, screen must be unlocked, load under
  20 % rule) at the base commit and at the head; medians, p95 and counts in the PR body. A CPU profile
  of the measure (`getBoundingClientRect`, `getClientRects`, `querySelectorAll`, `normalizeSourcePath`
  self time) before and after, by the campaign's option if it has one, else the study's procedure
  (CR 592 `04-study-report.md`). Cannot be shown by a unit test; needs the owner's machine unlocked
  (the Verifier cannot run it on a locked or loaded machine). Whether the 2 MB open reaches 2000 ms is
  not known before the run.
- E6: `just check` then `just preflight` (Windows: static and security stages only), `just
  requirements-update` with no diff.
