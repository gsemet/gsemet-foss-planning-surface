# CR-706 investigation (base 3c4322ff)
Smallest change: `test/walks/tables.test.ts` (12 walks), a document-change reading in `bench.ts`, `table-editing.acceptance.ts` + fixture, additions to 7 real-window tests, the 70 scenario tests/markers, marker repairs, matrix, docs. No `src/`.
Recount: 12 paths, 0 "Tested by", 4 accepted; 30 SwRS, 214 scenarios, 70 unmarked on 23 (same list as the spec). No stop condition met.
open: none for the user.
Risk "Alert cell is not typed": TABLE-001 S2's acceptance is not whole, against the spec's "only the marker".
Risk "400 ms autosave": "one document change" for TABLE-005 S2 can flake on a slow runner.
Risk "Undo after a move with an editor open": S9's undo is cleanest after an editor-less move.
Risk "PR 844 overlap": same ci.yml, docs and bench.ts files; it is CONFLICTING with main today.

## Files and entry points

### Walk bench (`test/walks/bench.ts`, model `trust.test.ts`)
- `openWalk(t, { files, open, trusted? })` returns `Walk | undefined` (return early when undefined). `fixtures("table-editing", ...)`, `until`, `TIMEOUT_MS`.
- `walk.page` is the preview itself (no frame), viewport 1000x700; real `mouse`, `keyboard`, `selectOption`. `documentText()`, `textOf()`, `host.writes`, `host.errors` (a host error fails the walk).
- Edit mode: `hintOver(walk.page)`, then click `[data-sphinx-preview-edit-toggle]` if `data-edit-mode` is not `on` (trust.test.ts:36-39).
- MyST: the `select` with aria-label "Palette buttons" (`src/page/modules/editPalette.ts:87`), in the block and the cell editor.
- Missing: only the count of document changes. Add a counter in the existing `store.onDidChange` subscription (`const changes = ...`, about line 452) and a reader on `Walk`, e.g. `documentChanges()`. The memory store fires once per `applyEdits`. PR 844 does not touch those two hunks.
- Undo is not needed on the bench. `tables.test.ts` is picked up by the `test:walks` glob (`out/test/walks/*.test.js`).

### Existing tests of section 2
- `realInput/blockKeys.ts`: `scenarioTableCellEnter` (576), `scenarioTableCellBold` (610, Cmd+B; add a second round with the Bold button after its capture).
- `tableMoves.ts`: `scenarioConversionRoundTrip` (196; it types nothing today, the H2 editor is open; every expected `PIPE` and cell list must take the typed text), `scenarioRowMoves` (260, runs for pipe and list-table), `scenarioColumnMoves` (306, S2 already accepted). All run from `scenarioTableMoves` (558).
- `tableStructureReal.ts`: `scenarioTableStructure`; its fixture's `cell(0,1,0)` is "Row 1 of 2 . column 1 of 2". Each new per-path function must hold its whole walk (S1 includes Row below and the empty row in page and document).
- `realInput/editorWidgets.ts`: `scenarioTableTab` (856). `realInput/tableInContainer.ts`: `scenarioTableInContainer` (61).
- Real-window change count: `vscode.workspace.onDidChangeTextDocument`, filtered on `contentChanges.length > 0`.

### New acceptance
- `test/integration/acceptance/table-editing.acceptance.ts`: one line `export const windowKind: WindowKind = "trusted";`, `export async function run()`, `prepareWorkbench` (pins MyST), `withFixturePreview("table-editing", [file], ...)`, `step()`. Model: `rendering-core.acceptance.ts`. Discovery is by file name.
- Fixture: LF by `.gitattributes`. It needs a paragraph above the table: the raw text box opens with ArrowDown from it, for the list-table too (a click on a plain list-table cell opens the cell editor).

### CI and docs
- `.github/workflows/ci.yml`, job `acceptance` (about line 748): matrix in `e2eGroups.ts` order, `[rendering-core, table-editing, lifecycle-sync (after 844), trust-security]`; limits 5/3 on main, 30/20 until measured. `test_workflows.py:936,958` checks both.
- `visual-3`: limit 12 min; 294 s on main (run 52118579560), 306 s on PR 844. No split needed for 12 walks. `test/walks/` and the fixtures folder are already in `visual-scope-paths.txt`.
- "Groups with acceptance files" in `docs/how-we-test.md:273` (checked by `test/site/howWeTest.test.ts`); group list in `requirements/guidelines/project.guidelines.md:439`; `requirements/tiers/log.md`.

### Scenario tests and markers
- `work/scratch/recount.py <worktree> [titles]` (run with `python -I`) lists the unmarked scenarios; re-run it on the PR head for C9.
- `scripts/check-marker-companions.mjs` reads one ID per marker line: write one per line, with `#S<n>`, at most 3 IDs per block.
- Sizes: `runtimeTableCellEditor.test.ts` 1395, `editActions.test.ts` 1448 (limit 1500): new tests go beside them.
- Repairs confirmed: `listTable.test.ts:178` S23 to S24 (add S23 at the lossless test, about line 38); `editActions.test.ts:740-741` S17/S18. S17 ("Text that is no table") has no other marker: move it to the refusal test of `listTable.test.ts` that asserts the paragraph case, or S17 becomes unmarked. Duplicates: `editPalette.test.ts:1034`, `runtimeSaveEnds.test.ts:26-27,38-41` (S12 and S13).
- Seven SwRS notes naming the absent `test/integration/realInput/markers.ts`: TABLE-006, 007, 009, 012, 014, 024, 026.

## Risks

### Alert cell is not typed
`scenarioTableInContainer` types and presses Enter in the quote and the admonition, but in the GitHub alert it only presses Tab (adds a row). The path says "Click a cell of each ... Type and press Enter: only that cell changes". Recommended: add a type + Enter round on an alert cell before the Tab step (assertions kept), and say so in the PR; the bench walk does all three.

### 400 ms autosave
`AUTOSAVE_DELAY_MS = 400` (`src/page/pageSettings.ts:20`). If the press on List table comes later than that after the last key, the autosave is a first document change and C6's "one change" fails. Locate the button and its box before typing, type one character, click at once by coordinates. Never widen the assertion to two.

### Undo after a move with an editor open
In the pipe run of `scenarioRowMoves`, the last move happens with a cell editor open and a typed `X`; the edit session may make `X` and the move one undo step or two. Put the S9 undo right after an editor-less move (or in the list-table run), and assert what the window does; a difference from S9 is a bug to report.

### PR 844 overlap
PR 844 (CR-703, head a8bb574c, open, CONFLICTING with main) changes `bench.ts` (server moved to `test/walks/pageServer.ts`), `ci.yml` (acceptance matrix, limits 30/20), `docs/how-we-test.md`, `project.guidelines.md`, `log.md`, `visual-scope-paths.txt`. No table file. Whichever merges second rebases: keep both matrix entries and both doc list entries.

### Stress margin
The `hangWatchdog.test.ts` margin is a formula (3,960 ms per scenario on average), not a measure: it stays green whatever `table-tab` gains. Read the measured stress time in C7.

## Evidence plan
- Kind: tests, requirements metadata, CI wiring; no product change.
- Before/after: count of path markers (0/12 and 4/12, then 12/12 and 12/12) and `recount.py` (70, then 0); `npm run test:walks` log with the 12 walks and times; C4 temporary breaks with the failed assertion; C5 search; captures `table-editing/r01`, `r05`, `r08` still produced; `just check` log.
- Visible part (C2): the built requirements site (`just site-assemble`), one screenshot of a table use case page before and after showing "Tested by" and "Accepted by", browser only, no user path in the image; the other seven by a text check of the built pages.
- Only CI can show: the new acceptance under Xvfb and the added time (heavy run `-f heavy=true`, `visual-3` of the PR).
- Cannot be shown: macOS; a Windows runner for walks and acceptances (developer machine only).
