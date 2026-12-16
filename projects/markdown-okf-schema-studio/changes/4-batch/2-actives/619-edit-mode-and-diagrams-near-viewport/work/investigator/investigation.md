# Investigation CR-619 (read at origin/main bc94f6d0, part A merged)

Part A is on main: `editModeLeave` and `--profile-commits` exist in `test/integration/perfCampaign*.ts`, `editEqualityInChromium` tests exist in `test/page/` and `test/host-web/`. Spec section 3 table still holds as far as read.

## Files and entry points
- `src/page/features/editMode.ts`: `applyEditMode` (l.76-113) ends with four page-wide calls: `tableRowMove.refresh` (l.103), `listItemMove.refresh` (104), `insertPoints.refreshInsertPoints` (105), `blankLines.refresh` (106). `openMappedEditor` (l.155) ends in `blockEditor.openBlockEditor`.
- `tableRowMove.refresh` (l.617): `querySelectorAll("#...content table")`, builds handles for every table; already reuses unchanged records (`kept`).
- `listItemMove.refresh` (l.398): drops the whole layer and rebuilds every list's handles each call (no reuse), then `schedulePosition`.
- `insertPoints.refreshInsertPoints` (l.98) -> `rebuildInsertPoints` (l.114): `topLevelMappedBlocks()` then a bar per block (reuses by `reusablePoint`), then `insertHover.refresh`.
- `blankLines.refresh` (l.162): `topLevelMappedBlocks()` and places runs for the whole page (stays page-wide by spec).
- Other callers of the same refreshes (must stay correct): `contentPatch.ts:177` (blankLines), `frontmatterEditor.ts:73-74`, `threadChange.ts:336-337`. Page-wide `tableRowMove`/`listItemMove` `refresh` are called only from `applyEditMode`; their `reposition` from `runtime.ts:350-351`; `receiveSource` from `blockSourceEditor.ts:79-80`.
- Measured zone to reuse: `src/page/features/blockLayout.ts` (`createBlockLayout`: `measure`, `ensure`, `entries`, `list`, `moved`; `onContentChange` option). It is the zone source for "near the viewport".

## Cause candidates for `blockOpen` (to name by profile or by citing code, before any change)
`openBlockEditor` calls no refresh, but does page-wide DOM work:
- `blockEditor.ts:354-357`: `rt.blocks.topLevelMappedBlocks()` (up to 2 calls) and `rt.blocks.propertiesSection()` (`mappedBlocks.ts:88`, again `topLevelMappedBlocks`). `topLevelMappedBlocks` (`mappedBlocks.ts:34`) = query all mapped blocks + parent-chain walk per element + sort: O(N) to O(N*depth) per call.
- `editMode.ts:218` `queue = [...topLevelMappedBlocks()]` (check which path: likely a navigation helper, not the open).
- `rt.scroll.beginEditAnchor`, `setEditHover`, and the host round trip `previewEditOpen` -> `receiveBlockEditSource` (not measured here). Not confirmed: the profile on `2m` (`just perf-campaign --document 2m --journey type --launches 1 --profile`) must name it. Do not fix on the guess; the spec requires the cause named first.

## Smallest change (step 7.2)
1. `applyEditMode`: keep attribute writes; replace the table/list/insert-point page-wide refresh by "build handles for blocks in the zone of blockLayout, extend when blocks come near" (hook the scroll/`onContentChange`/`ensure` path). Handles stay until the block changes (tableRowMove's `kept` map already has that shape; listItemMove needs per-list records instead of one layer rebuilt; insertPoints needs per-block bars built on demand). Handles hidden by CSS when mode off (attribute `data-sphinx-preview-edit-mode` is already written).
2. Keep `blankLines.refresh` page-wide.
3. Keyboard: Tab order must equal today's. Handles for blocks outside the zone need to exist when focus reaches them: simplest is to extend the zone on `focusin`/Tab target is impossible for not-yet-built elements, so check what is focusable today (handles may be buttons with tabindex): if focusable, build the next block's handles in the zone margin plus on `keydown Tab` pre-build. Needs a recorded Tab list from the current code first (spec section 5).
4. `openBlockEditor`: replace the `topLevelMappedBlocks()[0]` test by a cheaper first-block test (first mapped block via one `querySelector`, or the `blockLayout.list()` first entry) once the profile confirms.
5. Step 6 (diagrams) only after `buttonToBox`/`firstContent` figures; `diagramQueue.ts` (217 lines) pause on pointer/keyboard only if the `comment` profile names it.

## Risks
- Size: `tableRowMove.ts` 739 and `blockEditor.ts` 693 of 800 lines max; `blockEditor` edits must be net-negative; new zone logic goes to a new file.
- Values derived/measured: handle counts per toggle (counter test 250 vs 1000 blocks within 10 %; blank-line blocks excluded); `data-okf-row-handles` table attribute, `data-okf-list-shift`, `data-okf-list-handle-layer` (single layer today; per-block change breaks selectors/tests that look for the layer); search the old strings in `test/` and `src/page/features/*.css`-like styles before changing. Existing tests: `runtimeEditToggleRace.test.ts`, table/list move tests, `editEqualityInChromium` x2 (handles must equal a full render once blocks are brought near).
- Export/print with edit mode off: no handle visible, focusable or exported (new Chromium test, evidence 4).
- Requirements: every `@implements_req` in the six files (e.g. EDIT-002/033/045/049/070, TABLE-027, FM-028), LIFE-119, DIAG-009 if step 6; markers move with code.
- CR-101 / rewrite-requirement-texts must not run in parallel (check ids before editing requirements).
- Load noise: measures need an idle owner machine; the figures cannot come from CI.

## Questions only the user can answer
None for the code. Machine time (baseline 9 launches, etc.) goes through the Chief of Staff, as the spec says.

## Evidence plan (kind: performance change, partly behaviour-preserving)
- Before/after: `just perf-campaign --document 500k,2m,diagrams` reports (`summary.md`, `report.json`, `launches/`) at baseline and after each code step; stop rule computed from `launches/*.json`; `loadBefore` < 20 %. Step 7.1 uses `editModeLeave` (3 launches on 2m, then 5 with `--journey type`) and, if over 1000 ms, `--profile --profile-commits 3`.
- Tests with red output kept in `evidence/`: counter test (Chromium, 250 vs 1000 blocks), Tab-order test (recorded before), edit-off no-handle test, equality tests green with a deliberate defect red each step, `diagramQueue.test.ts` if step 6 runs. Technique: the project's Chromium/Vitest test environment; no screenshot needed (no visual change; no reference image may change).
- Final: `just check`, `requirements-lint`, `security-scan`, `preflight` (Windows: static and security stages only); `gh workflow run ci.yml --ref <branch> -f heavy=true` for the real VS Code jobs.
- Cannot be shown here: campaign figures (owner machine only), web host timing, JAR PlantUML engine.
