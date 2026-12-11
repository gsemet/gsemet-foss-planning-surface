# Keep edit-mode restyle small on a live update of a large document

## Goal

With edit mode on, every live update of a large document (a comment saved, a block committed, a
keystroke in the source editor) makes the page recompute the style of thousands of elements that
did not change. On the generated review document (`test/probe/perf547Document.ts`, Chromium,
2026-12-03) one comment save restyles about 3,200 elements with edit mode on, against 74 with it
off. The performance study (CR-592, `04-study-report.md`, "Backlog re-check" and finding 7) found
the same causes still in the code and measured, in the editing profile of the 2 MB mix, 1.7 s of
style recalculation for 304,383 elements restyled.

Two causes, both older than the in-file comments change:

1. the style rules that show the block actions bar (the insert point's plus, move and delete
   buttons) from the `:hover` of the block before it, through a sibling combinator: about 1,500
   elements per save;
2. the table row and column handles, which every content patch removes, builds again and places
   again, for every table of the page: most of the remaining 1,700.

After this change, a live update in edit mode restyles only what it changed, as it already does
with edit mode off. The user sees nothing new: same bar, same handles, same gestures; only faster
(02-answers: no visible change other than speed).

## What changes

The change is in the page runtime and in the stylesheet the core builds; both are shared by the
VS Code webview and the web host of the embedding change requests (CR-594 to CR-597: one
`preview.js` and one stylesheet serve both). It is written against behaviour and seams, not line
numbers, because those change requests move the same code first (02-answers).

### 1. The block actions bar follows the pointer without a sibling hover rule

Today, in `src/core/preview/styles/editModeStyles.ts`:

- `INSERT_POINT_CSS`: `[data-sphinx-source-file]:hover + .sphinx-preview-insert-point button`
  (opacity 1);
- `MOVE_BUTTONS_CSS`: `html[data-sphinx-preview-actions-owner="keyboard"] [data-sphinx-source-file]:hover
  + .sphinx-preview-insert-point:not([data-sphinx-actions-shown="true"]) button:not(:hover):not(:focus-visible)`
  (opacity 0), and
  `[data-sphinx-source-file]:hover + .sphinx-preview-insert-point button.sphinx-preview-move:disabled`
  (opacity 0.5).

A `:hover` followed by a sibling combinator makes Chromium re-check the siblings of every mapped
block when the content changes, so a patch anywhere restyles the bars of the whole page.

The change:

- The page marks the hovered bar itself: an attribute on the insert point (for example
  `data-sphinx-insert-hover="true"`; the name is the coder's, given in the PR body and added to
  `.agents/glossary/common.md` if it is a new UI term), set on the bar whose previous element
  sibling is a mapped block (`[data-sphinx-source-file]`) under the pointer (the pointer over it or
  over any of its descendants), and removed from the bar it was on before. At most one bar carries
  it.
- The seam is the pointer tracking of edit mode (`bindHover` in `src/page/features/editMode.ts`:
  `mouseover`, `mouseout`, a pointer that leaves the window), or a small module beside
  `src/page/features/insertPoints.ts` that it calls. It runs only while edit mode is on; turning
  edit mode off removes the attribute.
- The three rules above select that attribute instead of `[data-sphinx-source-file]:hover +`, with
  the same declarations. `.sphinx-preview-insert-point button:hover` and `:focus-visible` stay as
  they are (no sibling combinator).
- The set of bars that show is exactly today's: a bar shows when the block right before it is
  hovered, and only then (a bar placed after a `pre` whose mapped element is inside it keeps
  today's behaviour, whatever that is: the coder checks it on the current code and keeps it).
  The keyboard owner rules (`data-sphinx-preview-actions-owner`, `data-sphinx-actions-shown`), the
  dimmed disabled arrow (opacity 0.5) and the bars hidden while a block editor is open behave as
  today.
- After a content patch, a render or an insert point rebuilt (`refreshInsertPoints`), the bar of the
  block under a pointer that did not move is shown again without waiting for the next pointer move,
  as `:hover` does today: the page looks up the element under the last known pointer position
  (one hit test, for example `document.elementFromPoint`) and marks its bar. No pointer known (it
  left the window, or never entered): no bar is marked.
- No other style rule of the preview selects through a `:hover` followed by `+` or `~` (checked by a
  test, section "Evidence", E2). Today only these three do.

### 2. A content patch keeps the handles of the tables it kept

Today `refresh` in `src/page/features/tableRowMove.ts` (called by `applyEditMode`, which
`initializeContent` in `src/page/features/contentPatch.ts` runs after every content patch) removes
the handle layer, empties its entries, builds a new handle for every body row and every column of
every movable table, appends a new layer to the body, and `position` writes `display`, `left` and
`top` on every handle.

The change, with edit mode staying on across the patch:

- A table that is the same element before and after the patch (the content patch keeps an
  unchanged block in place, SwRS-MDOKFSTUDIO-LIFE-069), with the same row elements and the same
  header cells in the same order and the same movability (rows, columns), keeps its handles: the
  same `button` elements, in the same layer element, with the same listeners. Only the attributes
  that changed are written (for example `data-okf-row-table` and `data-okf-col-table` when the
  table's source line moved; `data-okf-row-handles`, `data-okf-col-handles`, `data-okf-row-shift`
  only when their value changes).
- A table that is new, or whose rows, header cells or movability changed, gets new handles; the
  handles of a table no longer in the page, or no longer movable, are removed. The order of the
  handles in the layer follows the order of the tables in the page, as today (keyboard tab order).
- The layer element is kept while at least one handle exists; it is removed when none is left, and
  when edit mode turns off (today's behaviour on the toggle).
- `position` writes a handle's `display`, `left` or `top` only when the new value differs from the
  one it holds. It still reads every box before it writes (issue 420) and still runs in the next
  frame (issue 423).
- Unchanged behaviour: a drag or Alt+arrow on a kept handle moves the row or column of the table as
  it is after the patch (the keydown handler already reads `rowIndex` and `cellIndex` at the time of
  the key); the focus goes back to the handle of the moved row or column after the render of a
  move (`focusAfterRender`); the settle timer of a move is cleared at the refresh; the drop targets
  stay bound once (`bound`); a table hidden for raw Markdown editing shows no handle.
- Toggling edit mode on still builds every handle (the toggle is not this change; finding 7's other
  causes are another item).

### 3. Requirements

- New SwRS (okfreq new, scope `block-editing`, derived from the StRS that SwRS-MDOKFSTUDIO-BLOCK-087
  derives from, `StRS-MDOKFSTUDIO-BLOCK-011`), title within 72 characters, for example "The block
  actions bar follows the pointer without a sibling hover rule": while edit mode is on, the page
  SHALL show the bar of the block under the pointer by marking that bar, and no style rule of the
  preview SHALL select through a `:hover` followed by a sibling combinator. Scenarios:
  - S1 (nominal): pointer over a block, over its descendant, then over the next block: only the bar
    of the hovered block is marked and its buttons are opaque;
  - S2 (boundary): a content patch, a render or a rebuild of the bars under a still pointer: the
    bar of the block under it is marked again, no other;
  - S3 (boundary): the pointer leaves the window, or edit mode turns off: no bar is marked;
  - S4 (refusal): the built stylesheet holds no selector with `:hover` followed by `+` or `~`.
  `@implements_req` at the marking code and at the rules, `@tests_req` at each test (E1, E2).
- New SwRS (scope `table-editing`, derived from `StRS-MDOKFSTUDIO-TABLE-002`, as TABLE-002 and
  TABLE-007), for example "A content patch keeps the move handles of the tables it kept": while
  edit mode is on, when a content patch keeps a table in place with the same rows and header cells,
  the page SHALL keep that table's row and column handles as the same elements and write only what
  changed. Scenarios: S1 (nominal) one table kept and one changed: the handles of the kept table are
  the same elements, the changed one has new handles; S2 (boundary) a table removed: its handles go;
  the last one removed: the layer goes; S3 (boundary) a line added above a kept table: its handles
  are the same elements with the new source line in their attribute, and a move from such a handle
  saves the right row; S4 (boundary) a kept handle whose place did not change gets no style write.
  `@implements_req` at `refresh` and `position`, `@tests_req` at each test (E3, E4).
- SwRS-MDOKFSTUDIO-BLOCK-087 (S4) and SwRS-MDOKFSTUDIO-BLOCK-109 (S3, S9): normative text and
  scenarios unchanged (the user sees the same); their verification notes name the new selectors and
  the tests that now carry them. Markers move with the code.
- SwRS-MDOKFSTUDIO-TABLE-002 and SwRS-MDOKFSTUDIO-TABLE-007: unchanged; their markers stay at the
  code that keeps carrying them.
- SwRS-MDOKFSTUDIO-REVIEW-223: its third known issue ("With edit mode on the limit does not
  hold...") is rewritten with the figures measured by E4 at the PR head (count with edit mode on,
  before and after), and names what is left if the count is still over 100. Its normative text and
  limit are unchanged (see the questions).
- `just requirements-update` run and its files committed; a dated entry in
  `requirements/tiers/log.md`.

### 4. Changelog

- `CHANGELOG.md`, "Unreleased": one line in the file's wording, naming the CR and the PR, with the
  figures of E4 and E5 (elements restyled per comment save with edit mode on, before and after; the
  campaign's block commit and edit-mode toggle medians before and after at 500 kB and 2 MB). A
  performance fix carries its figures.

## Decisions (02-answers.md)

1. The owner approved the item in the performance rework group and let the Chief of Staff finalize
   and plan it. The whole CR.
2. Source of facts and figures: the accepted study report of CR-592. "Goal", E5.
3. No visible change other than speed (and no unwanted reload; this item causes none and removes
   none). Sections 1 and 2 keep every shown state and gesture; E6 proves it. The request's other
   idea, "handles made only for the hovered table", would change what the user sees (the handles
   show on every table in edit mode today), so it is not taken; it is listed in the questions.
4. Target: the study's thresholds for the journeys this item touches (block commit 500 ms,
   edit-mode toggle and block open 100 ms, comment save 500 ms). This item alone cannot reach them
   (the study puts the restyle at 1.7 s of 6.1 s sampled in the editing profile; finding 4's
   measuring and finding 5's patch size are the rest). So the figures to improve are stated and
   measured before and after (E4 in Chromium, E5 with `just perf-campaign` of CR-593). No new
   blocking threshold in CI: no test fails on a count or a time.
5. It runs after CR-594 to CR-597: seams and behaviour, not lines, and the web host is covered (E7).

## Out of scope

- The list item handles (`src/page/features/listItemMove.ts`, `refresh`), which follow the same
  remove-and-rebuild pattern: not in the request (see the questions).
- Handles made only for the hovered or focused table, or any change of when handles or bars show.
- Measuring only the blocks near the viewport (`parseMappings`, finding 4), a patch whose cost
  follows the change (finding 5), the cost of the edit-mode toggle beyond these two causes
  (finding 7's other part), the slow exit of edit mode after several commits (finding 8): each is
  its own item.
- Any change of the limit or scenario of SwRS-MDOKFSTUDIO-REVIEW-223, of the CI KPIs
  (`test/shared/perfKpi.ts`), of `ci-perf`, `perf-kpi` or the CI workflows.
- The insert points themselves: `refreshInsertPoints` already keeps the bar of an unchanged block.

## Evidence

Every test below runs the code at the head under test; each new test fails on the base commit
(constitution, section 3), except E6, which proves nothing changed.

- E1, the bar follows the pointer (new SwRS S1 to S3; BLOCK-087 S4, BLOCK-109 S3 and S9): a test of
  the real preview in Chromium (render pipeline, built stylesheet, page runtime, as
  `test/page/commentRestyle.test.ts` builds it), edit mode on, real mouse moves through Playwright:
  over a block, its bar's plus button has computed opacity 1 and the next block's bar 0; over a
  descendant of the block, the same; over the next block, the opacities swap; over the plus button
  itself, 1; a disabled arrow of the hovered block, 0.5; with the keyboard owning the actions, the
  hovered block's bar 0 and the selected one 1; the pointer out of the page, every bar 0. Then a
  content patch that changes another block, the pointer still: the bar of the block under it is
  opaque again before the next pointer move. Skipped where no Chromium can start, run in the
  `visual` CI job with `STUDIO_REQUIRE_CHROMIUM=1`, as `commentRestyle.test.ts`.
- E2, no sibling hover rule (new SwRS S4): `test/core/preview/blockReq.requirements.test.ts` (or
  `previewStylesRestyle.test.ts`, which already checks rules that make the whole document restyle)
  reads the built stylesheet and asserts that no selector has `:hover` followed by `+` or `~`; the
  BLOCK-087 S4 and BLOCK-109 S3/S9 tests there name the new selectors with the same declarations.
- E3, handles kept (new table SwRS S1 to S4): unit tests beside `test/page/runtimeTableRowMove.test.ts`
  (in a new file if that one would pass its size limit): a page with two tables in edit mode; a
  content patch keeps the first and changes a row of the second; the first table's handles and the
  layer are the same objects, the second's are new; with a line added above, the kept handles carry
  the new line and a drag from one of them saves the moved row at the right lines; the last table
  removed takes the layer away; a second `position` with nothing moved writes no `left`, `top` or
  `display`. The existing TABLE-002 and TABLE-007 tests stay green unchanged, the focus-after-move
  one included.
- E4, the figure in Chromium (diagnostic, not a gate): `test/page/commentRestyle.test.ts` gains a
  case "with edit mode on": the same save on `perf547Document`, edit mode turned on before the
  trace. It asserts that the bars and the table handles of the blocks the patch kept are the same
  elements after the save as before, and prints the restyled element count with
  `t.diagnostic`; it asserts no limit on that count. The coder runs it on the base commit and at
  the PR head and gives both counts in the PR body (about 3,200 before, per the request) and in
  REVIEW-223's known issue.
- E5, the journeys (manual, information): `just perf-campaign` (CR-593) on the same Windows machine,
  idle, at the base commit and at the PR head, on the 500 kB and 2 MB mixed documents, for the
  journeys edit-mode toggle, block open, block commit to re-rendered and keystroke in the source
  editor to preview; the PR body gives median, p95 and samples of both runs side by side, with the
  study's thresholds. If the command has its CPU profile option, the block commit's style
  recalculation time and elements restyled, before and after, are given too. A figure that did not
  improve is said so, with the reason if known; nothing fails on it.
- E6, nothing visible changed: the visual scenarios of the bar and the handles (block-editing/v08
  for the hover, the table move scenarios of `test/visual/scenarioDefinitions3.ts` and
  `breakoutHandleScenarios.ts`) pass with no screenshot change in `just ci-visual`; the real-input
  scenarios of `test/integration/realInput/renderPatching.ts` and `test/integration/tableMoves.ts`
  pass in the heavy run on the branch (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- E7, the web host: the change is in the page bundle and the stylesheet that the web host loads too
  (CR-595); E1 and E4 run the page with no host at all. The web host's own Chromium tests of the
  sample application (CR-597), in `readwrite` mode, stay green at the PR head.
- E8, gates: `just check` and `just preflight` pass (on Windows its static and security stages; CI
  runs the rest); `just requirements-update` leaves no diff; okfreq validate with `--check-links`
  passes; the PR body's Tests section lists the new and changed requirement IDs with their source
  and test files.

## Questions for the Chief of Staff

1. The list item handles (`listItemMove.ts` `refresh`) remove and rebuild every handle on every
   content patch, like the table handles. Fold them into this CR (same fix, a third SwRS in
   `block-editing`), or leave them out as written? The request names only the tables; on
   `perf547Document` their share is not measured.
2. SwRS-MDOKFSTUDIO-REVIEW-223 counts only edit mode off. Once E4 gives the figure with edit mode
   on, should it gain an edit-mode-on scenario with a limit (a test that fails in the `visual` job,
   hence a new blocking count in CI, which 02-answers rules out for this item), or stay a known issue
   with the new figure, as written?
3. "Handles made only for the hovered table" (from the request) is left out because it changes what
   the user sees. Drop it, or file it as its own item for the owner to decide?
