# Round 1, part E: splits, markers, log, gates

## Checklist
- [x] Section 3: every split candidate decided (4 splits, 14 one-behaviour): done.
- [x] Splits done per spec section 3 steps 1-6 (`okfreq new`, scenarios moved, relates_to pair, markers, citations): done for EDIT-005, 031, 045, 105.
- [x] SwRS-EDIT-011: no Rationale section; the decision text is the last bullet of "Rationale and constraints" of StRS-EDIT-004 (owner decision 2026-10-29, cites SwRS-EDIT-011); the Verification notes of SwRS-EDIT-011 (Intended behaviour line) cite StRS-EDIT-004: verified.
- [x] Log entry `### Rewrite of the requirement texts, part 3: editing` under `## 2026-12-16` (first entry): done, `requirements_log.py --check` passes.
- [x] `just requirements-update`: run twice (before and after the last citation edit): done.
- [x] `just requirements-lint` (all of it): pass.
- [x] `just check-markers`: pass; `scripts/marker-baseline.json` untouched.
- [x] Evidence 1, 2, 3, 4: done, below.
- [x] `pr-lists.md`: done.
- Open: the visual and e2e tests that carry moved markers were not run (comment lines only); `just check` and `just preflight` were not run (not asked for part E).

## Decisions (split or one behaviour)
Rule: two distinct observable behaviours make two SwRS; a refusal, a boundary or a failure of the same behaviour is a scenario.

| SwRS | Decision | Reason |
| --- | --- | --- |
| EDIT-004 | one behaviour | restoring the selection when the window comes back is a boundary of keyboard selection (S3) |
| EDIT-005 | SPLIT -> EDIT-134 | the hit area of a horizontal rule is CSS only and observable alone (a click 12 px from the line); opening a mapped block editor is another behaviour |
| EDIT-015 | one behaviour | keys of one text box, one rule of "what a key does in the editor" |
| EDIT-019 | one behaviour | S5 (first-block frame mark) is a layout detail of the same editor; left in place, possible `preview` scope |
| EDIT-024 | one behaviour | the same chord, on a block or in its text box |
| EDIT-027 | one behaviour | page request and host swap are two sides of one move |
| EDIT-031 | SPLIT -> EDIT-135 | the host lock lifecycle (first save to final save) is one behaviour; ending the edit when the document changes outside the preview (offset shift, conflict error, keep the text) is another, with its own trigger and result. The detached final save (S10) stays: it is the lock's last stage |
| EDIT-045 | SPLIT -> EDIT-136 | moving an item (drag, Alt+Up/Down, one source edit) versus showing a handle beside each item (a display behaviour) |
| EDIT-068, 070 | one behaviour | one balancing rule over three element kinds; S4 of 070 a refusal |
| EDIT-072 | one behaviour | the mode decides the sets and the start mode |
| EDIT-077 | one behaviour | caret and scroll padding follow from the sticky palette |
| EDIT-079 | one behaviour | one focus rule |
| EDIT-088 | one behaviour | weak: shortcut and its tooltip are one shortcut |
| EDIT-096, 116, 129, 130 | one behaviour | one toggle or one list, clauses are scenarios |
| EDIT-104 | one behaviour | the form opened with the caret in a figure is the same button |
| EDIT-105 | SPLIT -> EDIT-137 | the Edit figure button over a hovered figure (S1-S3, visual v29) versus the form itself (S4-S10) |

## Split details
### SwRS-EDIT-005 -> new SwRS-MDOKFSTUDIO-EDIT-134 "A click near a horizontal rule opens its editor"
- derives_from StRS-EDIT-003; relates_to EDIT-005 (both ways).
- Scenarios moved: old S10 -> 134 S1 (nominal, click above or below the line), S11 -> 134 S2 (boundary, spacing unchanged). The original keeps S1-S9 and drops the hr Method and Criteria lines.
- Markers: `@implements_req` on the hr hit-area rule in `src/core/preview/styles/contentBlockStyles.ts` EDIT-005 -> EDIT-134 (EDIT-005 keeps its markers elsewhere, see the trace table); `@tests_req` S10 and S11 in `test/core/preview/previewStyles.test.ts` -> EDIT-134#S1 and #S2.
- Stale fragments retargeted (they named EDIT-005#S10, which describes the hr, but the tests do something else): `test/page/blockReq.requirements.test.ts` (2 lines) and `test/page/runtimeContentPatch.test.ts` -> EDIT-005#S3; `test/page/linkEditModeClick.test.ts` -> #S4; `test/session/listItemEditOpen.test.ts` one marker deleted (duplicate of the next), the other -> #S3; `test/integration/realInput/editorWidgets.ts` -> #S1. I read each test to choose the scenario.
- Added: StRS-EDIT-003 Main path option cites EDIT-134.

### SwRS-EDIT-031 -> new SwRS-MDOKFSTUDIO-EDIT-135 "A change to an open block outside the preview ends its edit"
- derives_from StRS-EDIT-004; depends_on EDIT-009; relates_to EDIT-031 (both ways).
- Scenarios moved: old S7 -> 135 S1 (boundary), S8 -> S2 (refusal), S9 -> S3 (boundary), S11 -> S4 (refusal). The original keeps S1-S6 and S10, with a new title "The host holds an open block edit until its final save or close" and a new description (lock lifetime only).
- Markers: `test/core/state/blockRange.test.ts` -> EDIT-135#S1, #S2; `test/integration/previewEditing.test.ts` -> #S1; `test/host/previewTiming.test.ts` -> #S3; `test/session/detachedSave.test.ts` (3 lines) -> #S4; `src/core/state/blockRange.ts` implements -> EDIT-135; `src/session/features/blockEdits.ts`: new `@implements_req EDIT-135` before `trackOutsideChange` and `keepTextOnOutsideChange`, and the block of `releaseCellEditorOnOutsideChange` reads TABLE-019 + EDIT-135 (EDIT-031 kept on handleEditSave). No block holds more than 3 ids.
- Citations: Related requirements of TABLE-019 and its text (line of the prose editor conflict) now name EDIT-135; StRS-EDIT-004 Main path S1 option cites EDIT-135.

### SwRS-EDIT-045 -> new SwRS-MDOKFSTUDIO-EDIT-136 "Edit mode shows a move handle beside each list item"
- derives_from StRS-EDIT-007; relates_to EDIT-045 (both ways).
- Scenario moved: old S3 -> 136 S1 (nominal). The original keeps S1, S2, S4-S7; the placement notes and the handle-rectangle criterion went to 136; the TABLE-002 related bullet went to 136.
- Markers: every `@tests_req EDIT-045#S3` -> `EDIT-136#S1`, except the four source-move markers of `test/page/modules/listItemMove.test.ts` (stale: they test the source move) -> EDIT-045#S4. `src/page/features/listItemMove.ts` (frameOf, position, refresh, reposition) and `src/page/features/editMode.ts` -> EDIT-136; `src/core/preview/styles/editModeStyles.ts` carries both EDIT-045 and EDIT-136 (2 ids).
- Added: StRS-EDIT-007 Main path S3 option cites EDIT-136.

### SwRS-EDIT-105 -> new SwRS-MDOKFSTUDIO-EDIT-137 "The Edit figure button opens the form of a hovered figure"
- derives_from StRS-EDIT-013; depends_on EDIT-009; relates_to EDIT-105 (both ways).
- Scenarios moved: old S1-S3 -> 137 S1-S3 (nominal, boundary, boundary), numbers unchanged. The original keeps S4-S10 (gaps S1-S3).
- Markers: `@tests_req 105#S1/S2/S3` -> 137 in `test/integration/realInput/editorWidgets.ts`, `test/page/figureEditButtonClearance.test.ts`, `test/page/runtimePaletteActions.test.ts`, `test/visual/capture_figure_button.py`, `test/visual/scenarioDefinitions1.ts`; `@implements_req` of `openFigureEditor` (`src/page/features/editorChrome.ts`) and `installFigureEditButton` (`src/page/modules/figurePanel.ts`) -> EDIT-137. `figureDirective.ts` and the 105 S5/S7/S10 markers stay. `docs/demo-video/clips/figure-editor/clip.md` cites EDIT-105 for `openFigurePanel` (the form): left.
- No Main path of StRS-EDIT-013 names EDIT-105, so none was added (its derived_by lists 137).

## Citation sweep (Evidence 2, part 1)
`grep -rnE "EDIT-(005|031|045|105)\b" requirements docs .agents skills test/site README.md CONTRIBUTING.md` (history, id-mapping files, indexes and Links blocks are generated or history, left untouched). Result checked line by line:
- StRS Main paths: EDIT-003, 004, 007 gained the option lines above; EDIT-013 has no path line for 105.
- SwRS citing EDIT-005 (EDIT-006, 008, 038, 039, 043, TABLE-001, PREVIEW-053, GFM-015): they cite the opening of an editor, not the hr; unchanged.
- SwRS citing EDIT-031 (EDIT-009, 011, 032, 053, TABLE-019): EDIT-009, 011, 032, 053 cite the lock or the edit that ends; unchanged. TABLE-019 cited the conflict: now EDIT-135.
- SwRS citing EDIT-045 (EDIT-007 StRS only), EDIT-105 (EDIT-104, 106: the form): unchanged.
- `test/site/requirementsViewer/metroShapes.ts` keeps synthetic fixtures (`EXAMPLE_SWRS_ID`); unchanged, not a live citation.
- `docs/security-evidence.md`, `.agents/glossary/common.md`, `docs/VISION.md`, skills: no citation of the four ids.

## Evidence 1: wording script, `check_requirement_wording.py requirements`
| rule | `editing` base | `editing` head | whole bundle base | whole bundle head |
| --- | --- | --- | --- | --- |
| description-length | 70 | 0 | 145 | 75 |
| implementation-detail | 8 | 0 | 19 | 11 |
| one-shall | 20 | 0 | 112 | 92 |
| title-imperative | 0 | 0 | 5 | 5 |
| title-length | 43 | 0 | 128 | 85 |
| total | 141 | 0 | 409 | 268 |
Requirements checked: 697 at base, 701 at head. The other scopes are unchanged (409 - 141 = 268). Base counts from `baseline-wording.txt`; head output in `scratch/head-wording.txt`.

## Evidence 2: searches (python over the 137 SwRS and 19 StRS of `editing`, run inline, nothing kept)
| check | result |
| --- | --- |
| description holds "Markdown OKF Studio SHALL", "the page SHALL" or "the host SHALL" | 156 of 156 |
| description holds "the Studio SHALL", "the extension SHALL" or "the preview SHALL" | 0 |
| `markdownOkfSchemaStudio.` or `preview[A-Z]` in a title or description | 0 (a first run flagged StRS-EDIT-001 and 006: my script joined title and description without a space, "previewWhen"; not real) |
| StRS `user_need` third person, form "A writer needs ..." | 19 of 19 (a first run flagged EDIT-018 and 019: subject "A writer of GitHub-style documents", form fine); no first-person word |
| scenario heading without a kind | 0 |
| `### Use case diagram` or `### Rationale` in a SwRS | 0 |
| section order: scenarios, Verification notes, Known issues, Related requirements | 137 of 137 |
| `title` equals the `##` heading | 156 of 156 |
| `description` equals the Normative text (SwRS) | 137 of 137 |

## Evidence 3: `okfreq trace requirements --json`
Base = `git archive HEAD` (06ceb671, the merge base with origin/main) of requirements, src, test, scripts, docs, sphinx into `scratch/base-tree` (no worktree), traced with the worktree's `okfreq.exe`; head = the worktree.
- Counts: implemented 586 -> 595, tested 590 -> 594, accepted 22 -> 22, validation_tests 7 -> 7, duplicates, non_leaf, missing_ids, warnings: empty at head. 4698 scenario markers at head.
- Non-split requirements: every implemented, tested, accepted and validation entry equal, except five `implemented` entries (SwRS-DELIV-002, DELIV-003, REVIEW-052, 053, 054) that appear only at head because my archive did not include `skills/`; their files are untouched by this change. No other difference.
- Dangling fragment: none (every `#S<n>` names a scenario of its requirement).
- Scenarios with no marker: 209 at base, 211 at head: +2 = SwRS-EDIT-051 S7 and SwRS-EDIT-052 S5 (scenarios added by part B, see pr-lists). The four moved scenarios keep their coverage.

### Table per split (implemented / tested files)
| SwRS | implemented base -> head | tested base -> head |
| --- | --- | --- |
| EDIT-005 | 11 -> 10 (contentBlockStyles.ts left for 134) | 17 -> 16 (previewStyles.test.ts left for 134) |
| EDIT-134 | none -> contentBlockStyles.ts | none -> previewStyles.test.ts |
| EDIT-031 | 5 -> 4 (blockRange.ts left for 135) | 7 -> 6 (blockRange.test.ts left for 135) |
| EDIT-135 | none -> blockRange.ts, blockEdits.ts | none -> previewTiming, previewEditing, detachedSave, blockRange tests |
| EDIT-045 | 6 -> 5 (editMode.ts left for 136) | 7 -> 7 (same files) |
| EDIT-136 | none -> editModeStyles.ts, editMode.ts, listItemMove.ts | none -> runtimeListItemMove.test.ts, capture_list_item_handles.py, listItemHandleScenarios.ts, listItemHandleStyles.test.ts |
| EDIT-105 | 3 -> 1 (figureDirective.ts) | 8 -> 4 (realWindowGaps, paletteReq, runtimePaletteActions, figureDirective tests) |
| EDIT-137 | none -> editorChrome.ts, figurePanel.ts | none -> figureEditButtonClearance, runtimePaletteActions, capture_figure_button.py, scenarioDefinitions1, editorWidgets |
Note: `src/page/features/editorChrome.ts` still carries EDIT-009 for `openFigureEditor`'s other marker; it is under EDIT-137 now only for the figure button.

## Evidence 4: diff check
- `git diff --name-only` outside `requirements/`: 8 files in `src` and 18 in `test` (comment lines only), none in docs, scripts or elsewhere. In `requirements/` the files outside `editing` are generated Links blocks (new titles of cited editing requirements) from `just requirements-update`, plus the log and TABLE-019.
- `git diff -U0 -- src test docs scripts`, every changed line filtered for something other than `@implements_req`, `@tests_req` or `@accepts_req` comment lines: none left.
- No test title changed (no test title cited a moved id).
- `scripts/marker-baseline.json`: untouched.

## Gates run
- `just requirements-lint`: exit 0. `okfreq validate requirements --check-links`: 701 requirements, 0 errors, 34 warnings (W2 broken cross-links from link syntax written as text in scenarios, 68 lines; same kind at base, none of the 34 on a line I added on purpose). `requirements-log: passed`. Main paths: 104 StRS checked, 723 SwRS citations, all valid. Wording: 268 warnings (0 in `editing`). Use case diagrams: 104 StRS parse.
- `just check-markers`: pass (15 companion files, 595 in-force SwRS marked, 12 files on the baseline).
- `scripts/requirements_log.py --check requirements/tiers/log.md`: pass.
- Not run: `just check`, `just preflight`, the tests that carry moved markers (only comment lines changed).
