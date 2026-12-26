# Use case walks: the tables area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the eight table use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 12 paths has a "Tested by", and 8 have no "Accepted by".

One of the four acceptances already there does not walk its whole path. It is completed too.

The change also gives a test to each of the 70 table scenarios (SwRS) that no test marks today.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench and the script that runs the walks.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Cell editor**: the text box that opens inside a table cell. **Table bar**: the toolbar above the table while a cell is edited.
- **Raw text box**: the editor of a whole block, which shows its Markdown.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust` and of the series. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 12 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `tables` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | All 12 walks run on the walk bench. |
| Existing partial tests first, SwRS markers kept (Q3) | 7 of the 8 missing acceptances complete an existing test. One is new. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. |
| A walk may run over a simulated VS Code window (walks-workspace-Q2) | Not used: every step of these paths happens in the page. So this change does not wait for `strs-walks-workspace`. |
| The walks run by `test:walks`, in the job `visual-3` (Griller) | No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | Used once, in real VS Code: the undo in the text editor (TABLE-002 S1), made with a real key. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 8 live StRS, 12 paths. TABLE-001 is `approved`, the others `proposed`.
- 30 SwRS, all `proposed`, with 214 scenarios. 70 scenarios, on 23 SwRS, have no test marker.
- The e2e group `table-editing` exists in `test/shared/e2eGroups.ts`, with no acceptance file.

The four acceptances already there were read against their paths:

| Path | Test | Verdict |
| --- | --- | --- |
| TABLE-002 S2 | `scenarioColumnMoves` (`tableMoves.ts`) | Whole walk. It stays as it is. |
| TABLE-006 S1 | `scenarioTableMinimalDiff` (`realInput/blockKeys.ts`) | Whole walk. It stays as it is. |
| TABLE-008 S1 | `scenarioTableInsertFromSlash` (`realInput/tableInsertSlash.ts`) | Whole walk. It stays as it is. |
| TABLE-003 S1 | `scenarioTableTab` (`realInput/editorWidgets.ts`) | Not whole: it presses Tab only, never Shift+Tab or an arrow key. |

The coder counts again on the base of the pull request. A path or an unmarked scenario added there since is part of this change.

## What changes

### 1. The 12 paths

- **"Tested by"**: `test/walks/tables.test.ts`, one test per path.
- **"Accepted by"**: the place in the last column. A name is an existing test under `test/integration/`, completed as section 2 says.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- The walk acts with real clicks, keys and drags. A result is read in the page and in the document.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| TABLE-001 S1, edit one cell | Edit mode is on. Click a cell that shows a bold **y**: the "Markdown table cell editor" opens in the cell, with `**y**` as its text. Type and wait: the document holds the whole table with the new text, and the editor is still open. Press Enter: the editor is closed and the cell shows the text. Edit a second cell and press Done, then a third and leave it: each one is saved and closed too. | `scenarioTableCellEnter` |
| TABLE-001 S2, edit a cell of a quoted table | A table in a quote, one in a GitHub alert and one in a MyST admonition. Click a cell of each: the cell editor opens, not the raw text box. Type and press Enter: only that cell changes, and every line keeps its prefix. | `scenarioTableInContainer` |
| TABLE-002 S1, move a row | Each body row has a handle, and the header has none. Drag the first row's handle onto the last row: the row is there, the header rows are the same, and the document changed once. Press Alt+Up: the row is one place higher. | `scenarioRowMoves` |
| TABLE-002 S2, move a column | Each column has a handle above it. Drag the first onto the last: every line has its cells in the new order. Press Alt+Left: the column is one place to the left. | done |
| TABLE-003 S1, move with the keyboard | In a cell editor, Tab opens the next cell and Shift+Tab the previous one. ArrowRight at the end of the text opens the cell on the right. The text typed in a cell that was left is still there. | `scenarioTableTab` |
| TABLE-004 S1, add a row below | Click a cell of the first body row. A toolbar named "Table row and column actions" is directly above the table and says "Row 1 of 2 · column 1 of 2". Press Row below: an empty row follows the first one, in the document and in the page. | `tableStructureReal.ts` |
| TABLE-004 S2, delete a row | With the table bar shown on a row that holds text, press Row −: that row is gone, and the others are the same. | `tableStructureReal.ts` |
| TABLE-005 S1, convert to a list-table and back | The palette is in MyST mode. Open the raw text box of a pipe table and press List table: the document changes once and holds a `{list-table}`. Press Done: the page shows the same cells. Open its raw text box and press Pipe table, then Done: the document is the first one, byte for byte. | new, section 3 |
| TABLE-005 S2, convert the table being edited | Type in a cell and press List table in the table bar at once: one change turns the table into a `{list-table}` that holds the typed text. The page shows it, and no editor is open. | `scenarioConversionRoundTrip` |
| TABLE-006 S1, save a cell edit | Edit one cell of a padded table: one line of the document changes, and its padding is kept. The same in a compact table. | done |
| TABLE-007 S1, format a cell | Select the text of a cell and press Bold in the "Cell formatting" group of the table bar: the text is in two asterisks, and the editor is still open. Press Enter: the document holds the row with the bold text, and the cell shows it in bold. | `scenarioTableCellBold` |
| TABLE-008 S1, insert a table and shape it | In the raw text box of a paragraph, press Table in the palette and choose 3 x 2: a pipe table follows the paragraph, on its own lines. Press Column alignment, then Center: only the delimiter cell of the caret's column changes. Press Done: the page shows the table. | done, by the slash menu |

"Done" means that the acceptance exists and stays. The bench walk is still to write.

**The bench needs one thing more**: how many times the document changed, for "one edit" (TABLE-002 S1 and TABLE-005). If `bench.ts` does not say it yet, it is added as a reading, not as an act.

Notes for the coder:

- **Leaving a cell (TABLE-001 S1).** A loss of focus within 500 ms of a mouse press counts as part of the click. Wait longer than that, as `scenarioTableTab` does.
- **MyST mode on the bench (TABLE-005 S1).** A fresh workspace starts in GFM mode, where List table is not offered. The walk chooses MyST in the palette's own select, named "Palette buttons". The acceptance windows already start in MyST mode.
- **The raw text box of a table (TABLE-005 S1).** A click on a cell opens the cell editor. ArrowDown at the end of the paragraph above opens the raw text box, as `scenarioArrowNavigation` shows.
- **The conversion of S1** uses a table written in the canonical form (`| --- |`, single spaces, no alignment colons). Any other form comes back in the canonical one, by design.

### 2. The existing tests that are completed

Each keeps its SwRS markers, its assertions and its captures. The names in `test/shared/realInputNames.ts` do not change: every addition is inside a scenario that already runs.

| Test | What is added for the path |
| --- | --- |
| `scenarioTableCellEnter` (`realInput/blockKeys.ts`) | TABLE-001 S1: after its capture, a second round on a document of its own: the name and the raw text of the cell editor, the save seen before Enter, then Done, then leaving the cell. |
| `scenarioTableInContainer` (`realInput/tableInContainer.ts`) | TABLE-001 S2: only the marker. It makes every step already, in the three containers. |
| `scenarioRowMoves` (`tableMoves.ts`) | TABLE-002 S1: one handle for each body row and none for the header, the header rows compared after each move, and the count of document changes. At the end, one undo in the text editor, by a real key, takes back the last move; this also checks `SwRS-MDOKFSTUDIO-TABLE-002` S9. |
| `scenarioTableTab` (`realInput/editorWidgets.ts`) | TABLE-003 S1, which it already marks: Shift+Tab and ArrowRight. |
| `scenarioTableStructure` (`tableStructureReal.ts`) | TABLE-004 S1 and S2: two small functions of the same file, one per path, each with its marker, called by the scenario. The first reads the name, the place and the position text of the table bar. The second deletes a row that holds text; today only empty rows are deleted. |
| `scenarioConversionRoundTrip` (`tableMoves.ts`) | TABLE-005 S2: a text is typed in the cell just before the press on List table, and the count of document changes is read. The expected texts of the round trip then hold the typed text; no comparison is dropped. |
| `scenarioTableCellBold` (`realInput/blockKeys.ts`) | TABLE-007 S1: after its capture, a second round on the other cell, with a real click on the Bold button instead of the shortcut. |

`table-tab` is in the default stress plan. Its new steps must keep the margin that `test/build/hangWatchdog.test.ts` checks.

### 3. The new acceptance: TABLE-005 S1

No test in real VS Code converts a table from the raw text box, so this one is new: `test/integration/acceptance/table-editing.acceptance.ts`, a trusted window with the helpers of `support.ts`. The project guidelines put a new acceptance walk in that folder. Its fixture goes in `test/integration/fixtures/acceptance/table-editing/`, and the bench walk of the path uses the same file.

### 4. The 70 scenarios with no test marker

The table names the test to read first, from the notes of each SwRS. The coder reads it against the scenario, completes it if a row is missing, and adds the marker. "To write" means that the notes call the case untested, or that no test was found.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| TABLE-001 S2, S6, S7 | `test/page/runtimeTableCellEditor.test.ts`; S2 (edit mode off) is to write |
| TABLE-002 S9 | `scenarioRowMoves`, once completed (section 2), and `test/page/runtimeTableRowMove.test.ts` |
| TABLE-003 S2, S3 | `check_cell_editor_chrome` in `test/visual/capture_cell_editor_checks.py` (the notes name another file, to correct); S3 and the missing scrollbar of S2 are to write, on a page with a real layout |
| TABLE-004 S8, S9 | `test/page/runtimeTableRowMove.test.ts` for S8; `scenarioColumnDropZone` in `tableMoves.ts` for S9 |
| TABLE-005 S1, S3, S4, S5, S7, S8 | `test/page/runtimeTableCellEditor.test.ts`; S4 is to write |
| TABLE-006 S2, S6, S8 | `runtimeTableCellEditor.test.ts`, `runtimePaletteActions.test.ts` and `fmtableReqTable.requirements.test.ts` of `test/page/`; the keys Shift+Enter, Cmd+Enter and Ctrl+Enter of S2 and the file dialog of S6 are to write |
| TABLE-007 S11, S15, S16, S17 | `test/page/runtimeTableCellEditor.test.ts`; S17 is to write, in `runtimeTableCellTabRow.test.ts` |
| TABLE-008 S4 | `test/page/runtimeTableCellEditor.test.ts` |
| TABLE-009 S2, S3, S7 | `test/page/runtimeTableCellEditor.test.ts`; `check_cell_bar_formatting` in `test/visual/capture_edit_checks.py` for S7, whose 360 px row is to write |
| TABLE-010 S4, S5, S6, S12 | `test/page/runtimeTableCellEditor.test.ts`, `test/page/modules/markdownTable.test.ts`; the disabled Col − of S4 is to write |
| TABLE-011 S6, S8 | `test/page/runtimeTableCellEditor.test.ts` |
| TABLE-012 S7 | `test/page/runtimePaletteActions.test.ts`; the move to another cell is to write |
| TABLE-013 S1, S4 | `test/page/modules/markdownTablePreservation.test.ts`; `test/page/runtimePaletteActions.test.ts` for S4, most rows to write |
| TABLE-014 S3, S5, S6, S7, S15 | `test/page/modules/markdownTable.test.ts`, `markdownTablePreservation.test.ts` |
| TABLE-015 S1, S2, S3, S5 | `test/page/modules/editActions.test.ts` |
| TABLE-016 S1, S4, S6, S8 | `editActions.test.ts`; `tableRowTailActions.test.ts` for S6; `editPalette.test.ts` for S8 |
| TABLE-017 S3, S4 | `editActions.test.ts`; `tableInsertAfterTable.test.ts` for S4 |
| TABLE-018 S1, S3, S4, S5, S8 | `editActions.test.ts`, `markdownTable.test.ts`; S8 is to write |
| TABLE-020 S5 | `scenarioTableGridPaste` (`realInput/tableGridPaste.ts`), which makes the undo already |
| TABLE-022 S2, S3, S5, S6, S7, S11, S16, S20, S21, S22, S24 | `editActions.test.ts` for S2, S3, S5; `runtimeTableCellEditor.test.ts` for S6, S7; `runtimeTableInContainer.test.ts` for S11; `listTable.test.ts` for the others |
| TABLE-023 S5 | `test/page/runtimeTableCellEditor.test.ts` |
| TABLE-024 S3, S4 | `runtimeTableInContainer.test.ts` for S4; S3 is to write, since its notes contradict each other |
| TABLE-027 S6 | `test/page/runtimeTableHandlesKept.test.ts` |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.
- A test file has at most 1,500 lines. `runtimeTableCellEditor.test.ts` has 1,395 and `editActions.test.ts` 1,448, so new tests there go in a file beside them.

### 5. Marker repairs

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 30 table SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections. These were already seen:

- `listTable.test.ts`, line 178: the test of a table in another style is marked TABLE-022 S23, but it checks S24. S23 stays marked by the real-window round trip, and its simulated test is the lossless one of the same file, line 38.
- `editActions.test.ts`, lines 740 and 741: a conversion to HTML is marked TABLE-022 S17 and S18, which speak of other conversions.
- The same marker is written twice in one block in `editPalette.test.ts` (line 1034) and in `runtimeSaveEnds.test.ts` (lines 26 and 38).

### 6. CI wiring

- **The walks**: CR-697 makes `test:walks`, which runs every file of `test/walks/` in `visual-3`. This change only adds its file.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573). Past 9 minutes, the walk files are spread over the four visual jobs, each file in one job only. The limit is not raised.
- **The acceptance**: in `.github/workflows/ci.yml`, the matrix of `acceptance` gains `table-editing`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The `acceptance` job allows 5 minutes and its test step 3, set from the trust shard alone. If another change of the series has not set them again by then, the branch uses 30 and 20 for its first heavy run. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- No job and no trigger is added.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add `table-editing`. `test/site/howWeTest.test.ts` checks the second.
- SwRS notes that stop being true are corrected, such as "untested" where a test now exists. Seven notes (TABLE-006, 007, 009, 012, 014, 024 and 026) also name `test/integration/realInput/markers.ts`, a file that no longer exists.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the eight StRS does not change. TABLE-001 is approved, so a change to its wording would need the owner.

## Where each part runs

| Host | Bench walks | New acceptance file | Completed real-window tests |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group table-editing` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (table-editing)` | `integration`; `table-tab` also in `stress` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the new acceptance under Xvfb, and the time added to `visual-3`, `integration`, `stress` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths: the HTML table, the caption, a refused save and the paste of spreadsheet cells among them.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live table StRS gives 12 paths, 12 with a `@tests_req` outside `test/integration/` and 12 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 12 fewer than on the base of the pull request, and paths without "Accepted by" 8 fewer.
- **C2**: the built site shows, on each of the eight use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 12 table walks, none skipped, on Windows locally and in the job `visual-3`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in each of `tableCellEditor.ts` and `tableRowMove.ts` of `src/page/features/`, and `tableConversion.ts` and `tableEditActions.ts` of `src/page/modules/`.
- **C5**: no walk, in either column, posts a page message, sets a hook, or calls a controller or a session. The pull request gives the search that shows it.
- **C6**: both TABLE-005 S1 walks compare the document at the end with the first one, byte for byte. Both TABLE-002 S1 walks and both TABLE-005 S2 walks count one document change for the move and for the conversion.
- **C7**: a heavy run on the branch is green for `acceptance (table-editing)`, the three parts of `integration` and the two of `stress`. The logs name the scenarios that hold the 8 added acceptances and the completed one. The pull request gives the run's link, the measured times and the limits set from them.
- **C8**: the completed tests of section 2 still make all their earlier assertions, and the captures `table-editing/r01`, `r05` and `r08` are still produced. The pull request lists what was added to each.
- **C9**: every scenario of the 30 table SwRS has a test marker. The pull request has a table of the 70: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected, those of section 5 included.
- **C10**: no table SwRS names a test file that does not exist.
- **C11**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C12**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C13**: the difference with the base holds no file under `src/`, no text change in a StRS, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

None.
