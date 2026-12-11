# Measure only the blocks near the viewport

## Goal

On a large document the preview measures the position of every block that has a source line, all at
once, each time the layout may have changed: at opening, after an edit, a comment, an image load or
a resize. The performance study `performance-analysis` (CR 592, accepted 2026-12-11, finding 4 of its
`04-study-report.md`, measured on `c0d08b2f`) found this measure at the head of the page's CPU
profiles of opening and editing a 2 MB document:

- open (renderer, 9.1 s sampled): `getBoundingClientRect` 1136 ms, `querySelectorAll` 647 ms,
  `parseMappings` 590 ms, `getClientRects` 399 ms, `normalizeSourcePath` 272 ms;
- edit toggle, block open, typing and commit (renderer, 6.1 s sampled): `getBoundingClientRect`
  1681 ms.

The user wants the preview to measure only the blocks near what they see, and the other blocks when
they scroll to them (request), so that opening and editing a large document cost less. Nothing else
changes for the user: the same scroll positions, the same scroll sync with the text editor, the same
anchor kept through updates, the same line marker and navigation; only speed (02-answers).

## Where the measure is today (at `170f3d3d`)

The seams below are named by behaviour; the web embedding change requests (CR 594 to CR 597) run
before this one and may move them. The coder finds them at the branch's base by these names.

- `src/page/features/scrollCore.ts`, `installScrollCore`: `parseMappings()` runs
  `document.querySelectorAll(MAPPINGS_SELECTOR)` over the whole page and, for each element, checks
  its mapping attributes (document id, `normalizeSourcePath` of its file against the active source
  file, a positive integer line), then reads `getBoundingClientRect`, `isVisible`
  (`getComputedStyle`, `getClientRects`) and `measureLineTops`. `measure()` stores the result as
  `layout` (`LayoutEntry[]`) and builds `anchorMap` with `anchorPolicy.buildAnchorMap`.
- `measureLineTops` (`src/page/modules/lineTops.ts`): for a paragraph of several source lines, one
  `Range` rectangle per source line break.
- `stabilizeLayout()` (one animation frame per burst of layout changes: `ResizeObserver` on
  `#sphinx-myst-preview-content`, window and visual viewport resize, image loads) reads
  `getBoundingClientRect` of every entry of `layout` to decide whether the blocks moved, then calls
  `measure()`.
- Other callers of `measure()`: `features/contentPatch.ts` (after a content patch),
  `features/hostHandlers.ts` (comment threads set), `features/frontmatterEditor.ts`,
  `features/pageInput.ts`, `features/lineMarker.ts` (after unfolding), `restoreState`,
  `revealElement`, `navigateToAnchor` and `followSourceScroll` in `scrollCore.ts` itself.
- Readers of the measured geometry: `lineAtScroll` and `scrollAtLine` (through `anchorMap`),
  `applyAnchor`, `followSourceScroll` (`sourceScroll`, SwRS-MDOKFSTUDIO-LIFE-100), `postScroll`
  (`previewScroll` / `previewState`, SwRS-MDOKFSTUDIO-LIFE-108), `restoreState` and `pinEntryFor`
  (the pin after a commit, SwRS-MDOKFSTUDIO-BLOCK-228, SwRS-MDOKFSTUDIO-LIFE-069),
  `navigateToAnchor` (SwRS-MDOKFSTUDIO-TOOLBAR-117), and the line marker (`features/lineMarker.ts`,
  `entry.top`, `entry.height`, `entry.lineTops`, after `layoutMeasured`). `entryForLine` and
  `markSourceLine` (SwRS-MDOKFSTUDIO-TOOLBAR-128) read only the line ranges.

The page runtime is shared by both hosts: VS Code (the webview) and, after CR 594 to CR 597, the web
host (`src/host-web/`, `createStudio`). The change is in the page runtime only, so it applies to
both.

## What changes

### 1. The mapped blocks are listed apart from their measure

- The list of this document's mapped blocks (the elements of `MAPPINGS_SELECTOR` whose document id,
  file and line pass today's checks, with their source line, end line and DOM order) reads only
  attributes, no layout. It is rebuilt when the content changes (a render, a content patch, a
  change of the shown content such as comment highlights or an unfolded section), not on every
  layout change. The active source file's normalized path is computed once per rebuild, not once
  per element.
- `entryForLine`, `markSourceLine` and every other reader of line ranges alone use this list, so
  they answer for every block of the document, measured or not, exactly as today.

### 2. Only the blocks of a band around the viewport are measured

- `measure()` reads the geometry (`getBoundingClientRect`, the visibility check of `isVisible`,
  `measureLineTops`) only of the mapped blocks that lie in a band: the viewport plus a margin above
  and below it, the margin a named constant of the page runtime (for example one viewport height on
  each side). A block is in the band when its box crosses it; the blocks just outside it on each
  side that are needed to read the line at the reading line (the nearest visible block above and
  below) are measured too.
- The blocks outside the band are not measured: no `getBoundingClientRect`, `getComputedStyle`,
  `getClientRects` or `Range` call on them during `measure()` and during `stabilizeLayout()`'s check
  of whether the blocks moved (that check reads only the measured entries).
- The anchor map (`anchorPolicy.buildAnchorMap`) is built from the measured blocks. The rules of the
  map (`src/core/scroll/anchorPolicy.ts`: a line inside a long paragraph, the top of the page being
  line 1, the fallback to the block bounds) do not change.
- A block that is hidden (display none, visibility hidden, no client rectangle: a closed disclosure,
  a folded section, an inactive tab) is still left out when it is measured, as today
  (SwRS-MDOKFSTUDIO-LIFE-119, S8).

### 3. The others are measured when the page goes to them

- **A reader's scroll** (wheel, touch, scroll bar, keys, autoscroll) that brings the reading line
  outside the measured band: the band around the new viewport is measured before the line at the
  reading line is read (`postScroll`), so the `previewScroll` or `previewState` message carries the
  same line as today.
- **A question about a line or a position outside the band** (the text editor scrolls to a far line,
  `sourceScroll`; a navigation to a fragment or a mapped line, `navigateAnchor`; a table of contents
  entry; the pin of a commit or a restored state; the line marker on a far line; a reveal of a far
  element): the band around that line or position is measured first, then the page scrolls or draws
  exactly as today. After the scroll the band around the new viewport is the measured one.
- **A layout change** (image load, resize, zoom, width mode, content patch, an editor opened or
  closed): the band around the current viewport is measured again and the stored anchor is
  re-applied as today (SwRS-MDOKFSTUDIO-LIFE-119, S4). A change of height above the band moves the
  measured blocks, so it is still seen.
- Scroll sync in both directions, the reader-scroll rule of `stabilizeLayout` (`READER_INPUT_MARK_MS`,
  SwRS-MDOKFSTUDIO-LIFE-119), the edit anchor (`state.editAnchor`), the palette and table toolbar
  re-checks in `applyAnchor` and the `layoutMeasured` event keep their behaviour.
- An implementation that reads positions through an `IntersectionObserver` instead of a forced
  layout is allowed, as long as the behaviour above holds and the line at the reading line is never
  read from a block that was not measured.

### 4. Code shape

- `src/page/features/scrollCore.ts` is 658 lines; the file-size ratchet caps `src/` files at 800
  lines (constitution, section 2). The list of mapped blocks and the band measure go in their own
  module under `src/page/features/` or `src/page/modules/` (for example
  `src/page/features/blockLayout.ts`), used by `installScrollCore`; `LayoutEntry` and the
  `ScrollCore` contract in `src/page/features/pageRuntimeFeatures.ts` change only as needed and stay
  documented there.
- No new dependency (constitution, section 5). No change in `src/core/`, the host layers or the
  protocol messages.

### 5. Requirements

- SwRS-MDOKFSTUDIO-LIFE-119 ("Both panes share one reading anchor that survives updates") gets a new
  scenario, after S8, "A long page measures the blocks near the viewport", with rows such as: a page
  longer than the band, only the blocks of the band are measured; the reader scrolls to a part not
  yet measured, the line at the reading line is the same as on a fully measured page; the text
  editor scrolls to, or a navigation goes to, a far line, the page lands where it lands today. The
  scenario is written with `okfreq` per the repository's
  `requirements/guidelines/requirements.guidelines.md` and
  `requirements/guidelines/project.guidelines.md` ("During a change"), never by hand-editing
  generated fields.
- `@implements_req SwRS-MDOKFSTUDIO-LIFE-119` at the band measure; `@tests_req` at its tests
  (evidence E1, E2). The markers already on the moved code (`LIFE-108`, `LIFE-119`, `LAYOUT-023`,
  `TOOLBAR-128` and the others of `scrollCore.ts` and `lineTops.ts`) move with it.
- `just requirements-update`; a dated entry in `requirements/tiers/log.md`.

### 6. Documentation

- `docs/scroll-anchoring.md`: the section on the line ↔ y map says the page measures the blocks of
  a band around the viewport and the others when it goes to them, and keeps the rest of its rules.
- `CHANGELOG.md`, "Unreleased": one performance line naming the CR and the PR, with the before and
  after figures of evidence E5 (opening a 2 MB document to the first readable content, block open,
  edit-mode toggle).
- The writing skill `skills/writing-for-markdown-okf-schema-studio/` is not touched: no rendered
  syntax changes.

## Decisions of the grill

1. The owner approved this item in the performance rework group (with the three P1 performance
   items and `edit-mode-restyle-after-a-live-update`, which touch the same code) and left the
   finalizing and planning to the Chief of Staff. The whole CR.
2. Source of facts and figures: the accepted study report of CR 592. "Goal", "Where the measure is
   today", evidence E5.
3. No visible behaviour change other than speed: same scroll positions, sync, anchor, marker and
   navigation. Sections 2 and 3, evidence E1 to E4. A change of what the user sees or can do is a
   question, not a default: none is made here.
4. Target: the study's threshold for the journeys this item touches; where this item alone cannot
   reach it, the figure to improve and how it is measured before and after, with `just
   perf-campaign` (CR 593); no new blocking threshold in CI. Evidence E5.
5. It runs after the web embedding change requests (CR 594 to CR 597): the specification names
   behaviour and seams, not line numbers, and covers the web host as well as VS Code. "Where the
   measure is today", evidence E3.

## Out of scope

- The restyle of edit mode (`edit-mode-restyle-after-a-live-update`) and the rest of finding 7
  (block open and edit-mode toggle under 100 ms): their own change request. This CR only removes
  the measure's part of those journeys.
- Drawing diagrams when they come near the viewport (finding 6), a page patch cost that follows the
  change (finding 5), the host's parsing on a keystroke (finding 2), a comment save without a full
  render (finding 3), the full reload after a commit (finding 1), the slow edit-mode exit after
  commits (finding 8): each its own change request.
- The sticky heading band, the table of contents column and `markWideTables`: they measure headings
  and tables, not the mapped blocks, and are unchanged.
- Any new CI job, KPI or maximum (`test/shared/perfKpi.ts`, `ci-perf`, `perf-kpi`).
- Any change of the host, of `src/core/` or of the protocol.

## Evidence

- E1, unit tests (fail on the previous code, constitution section 3), in `test/page/` beside
  `runtimeScroll.test.ts`, with the fake page it uses: on a page of several hundred mapped blocks
  taller than the band, `measure()` reads the geometry only of the blocks of the band (the fake
  counts `getBoundingClientRect`, `getComputedStyle`, `getClientRects` and `createRange` per
  element); a `stabilizeLayout` pass reads only measured entries; the list of mapped blocks is not
  rebuilt by a layout change and is rebuilt by a content change; with the band covering the whole
  page, every existing assertion of `runtimeScroll.test.ts` and `scrollSelection.test.ts` holds
  unchanged. A `sourceScroll` to a far line, a `navigateAnchor` to a far mapped line, a pin on a far
  line and the line marker on a far line give the scroll position and the marker box the fake
  geometry predicts, the same as a fully measured page.
- E2, Chromium tests (real layout), a new `test/page/*InChromium.test.ts` on the
  `test/page/chromiumPage.ts` pattern, run by the `visual` job with `STUDIO_REQUIRE_CHROMIUM=1`: a
  long document (several thousand blocks, soft-wrapped multi-line paragraphs, a closed disclosure
  and a folded section between them):
  - after opening, the number of mapped blocks whose geometry was read (an init script that counts
    `getBoundingClientRect` on mapped elements) is bounded by the band, not by the document;
  - the reader scrolls to the end with keys and with the scroll bar: the `previewScroll` line equals
    the line of the block at the reading line, read in the page from its own rectangle;
  - a `sourceScroll` to a line near the end puts that line at the reading line within the
    tolerance the existing scroll tests use; a `navigateAnchor` to a far fragment does the same;
  - an image above the viewport loads late: the anchor line stays at the reading line
    (SwRS-MDOKFSTUDIO-LIFE-119, S4).
  The existing `readerScrollInChromium.test.ts` and the other Chromium page tests stay green.
- E3, web host: the reading and navigation part of E2 (open a long document, reader scroll to the
  end, navigation to a far heading or fragment, late image above the viewport) also runs through
  the web host, in its Chromium tests (`test/host-web/*InChromium.test.ts`, or `test/embed/` if the
  embedding CRs put the page scenarios there), with the same assertions.
- E4, real VS Code: the acceptance and integration groups that cover scroll sync and anchors
  (`lifecycle-sync` among the e2e groups of `test/shared/e2eGroups.ts`) pass on the branch through
  `gh workflow run ci.yml --ref <branch> -f heavy=true`; the run is linked in the PR body.
- E5, figures before and after, with `just perf-campaign` (CR 593), on the same Windows machine,
  under the study's load rule (each launch waits for a load under 20 %), at the branch's base and at
  its head, on the 500 kB and 2 MB mixed documents, for these journeys: open to the first readable
  content (threshold 2000 ms; study: 1149 ms and 2003 ms), block open (100 ms; study: 230 ms and
  1281 ms), edit-mode toggle (100 ms; 176 ms and 695 ms), block commit to re-rendered (500 ms;
  867 ms and 5102 ms), and scroll wheel to frame (100 ms; 20 ms and 23 ms). The PR body gives the
  medians, p95 and sample counts of both runs and says, per journey, whether its threshold is
  reached:
  - open to the first readable content on the 2 MB mix is the journey this item can bring under its
    threshold (2000 ms) on its own;
  - block open, edit-mode toggle and commit stay over their thresholds after this item (restyle,
    patch cost, host parsing): the figure to improve is their median, and the study's CPU profile
    figures of the measure (`parseMappings`, `getBoundingClientRect`, `getClientRects`,
    `querySelectorAll` and `normalizeSourcePath` self time) taken before and after with the
    campaign's CPU profile option if it has one, else with the study's profile procedure;
  - scroll wheel to frame stays under 100 ms.
  No figure is enforced by CI.
- E6, gates: `just check` and `just preflight` pass (on Windows, its static and security stages; CI
  runs the others), `just requirements-update` leaves no diff, the file-size ratchet and the import
  boundaries hold.

## Questions for the Chief of Staff

1. Open to the first readable content on the 2 MB mix (2003 ms in the study, threshold 2000 ms): is
   reaching the threshold a condition for the PR to be ready, or a target whose before and after
   figures the PR reports either way? This specification treats it as a target reported either way
   until you say otherwise.
2. Finding 7's change request (`open-a-block-and-toggle-edit-mode-under-`) names "the same causes as
   4" and will measure the same journeys: should it be ordered after this one, so its before figures
   start from this item's after figures?
