# Use case walks: the frontmatter area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the seven frontmatter use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 11 paths has a "Tested by", and 10 have no "Accepted by".

The change also gives a test to each of the 63 frontmatter scenarios (SwRS) that no test marks today.

Two requirement rows that contradict the product are corrected (section 7).

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench and the script `test:walks`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Table**: the properties table that the preview shows for the frontmatter.
- **Schema**: the file `_schema/<type>.schema.yaml` (or `.yml`, `.json`, `.json5`) that describes the fields of a type.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust`, of the series and of this change. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 11 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `frontmatter` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | All 11 walks run on the walk bench. |
| Existing partial tests first, SwRS markers kept (Q3) | 6 of the 10 missing acceptances complete an existing test. 4 are new. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is planned. |
| A walk may run over a simulated VS Code window, built by `strs-walks-workspace` (walks-workspace-Q2) | Allowed, not needed. This change does not wait for `strs-walks-workspace`. |
| The walks run by `test:walks`, in the job `visual-3` (Griller) | Not in `test:breakout` of `visual`. No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | On the bench: an edit of the document in the text editor, and an edit of the schema file. The acceptances make them for real. |
| "No field is editable" leaves the Restricted Mode rows of FM-003 S2 and FM-006 S6 (walks-frontmatter-Q1, Griller) | Section 7 gives the new rows. The rest of each row stays. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 7 live StRS, 11 paths, all `proposed`.
- One path is accepted: FM-006 S2, by `scenarioAddFieldPositionAndEscape`. The test was read against its path. It makes every step, so it stays as it is.
- 37 SwRS, all `proposed`, with 245 scenarios. 63 scenarios, on 28 SwRS, have no test marker.
- The e2e groups `frontmatter-schema` and `frontmatter-editing` exist in `test/shared/e2eGroups.ts`, with no acceptance file.

The coder counts again on the base of the pull request. A path or an unmarked scenario added by then is part of this change.

## What changes

### 1. What the walk bench gains

Each is an option that the other walks do not see. If another change of the series has already added it, it is reused, not doubled.

| Addition | Why |
| --- | --- |
| **Schemas read as in VS Code.** The workspace is a real temporary folder, removed after the walk. The bench reads it with the product's own `createNodeFileSystem()`, `nodeHostPaths` and `nodeSchemaFiles` (`src/node-services/`). | Every walk with a schema |
| **Files that change.** A file written through the bench tells the session's watchers, as a disk does. | FM-002 S1 |
| **Documents opened.** What the host was asked to show, with the selected line, at the `Navigation` port. | FM-004 S1 |

**Why the schema port matters.** The memory host has no `SchemaFiles` port. The session then loads the schema folder itself, only when it renders (`preloadedSchemaFiles.ts`). The table is analysed once per version of the document, sometimes before that load, so an edited schema could be missed. VS Code does not work this way: it reads the schema at each analysis. Without this option, the FM-002 S1 walk would test the web host.

### 2. The 11 walks

- **"Tested by"**: `test/walks/frontmatter.test.ts`, one test per path. The file also holds the Restricted Mode test of section 7, which is not a walk.
- **"Accepted by"**: the place in the last column. "New" is `test/integration/acceptance/frontmatter-schema.acceptance.ts`, a trusted window with the helpers of `support.ts`. A name is an existing test, completed as section 3 says.
- The two walks of a path use the same document text where they can. New fixtures go in `test/integration/fixtures/acceptance/frontmatter-schema/`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page, in the document or at the edge of the host, as the user sees it.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| FM-001 S1, read and fold the properties | Open a document with frontmatter: the table is above the body, with its fields and values. Click the toggle next to the title: the table is hidden, and the title, the toggle and the body stay. | New |
| FM-001 S2, edit the frontmatter | Change a value in the text editor. The table shows the new value before the document is rendered again, and the page is not loaded again (see the notes). | New |
| FM-002 S1, a schema is found and loaded | A typed document has a schema folder beside it and another one higher up. The nearest is used, and a field that its schema takes from another file by `$ref` is in the table. Change a description in the schema and save it: the open table does not change. Edit the document: the table shows the new description. | New |
| FM-002 S2, no schema is looked up | A document has no `type`, and a schema folder is beside it. The table has two columns, Names and Values, with the keys in the order of the source. No row speaks of a schema. | New |
| FM-003 S1, fields and their problems | The table has the columns Name, Value and Description. The declared fields come in schema order, then the others. A wrong value is marked on its own row, with its reason. The badge gives the number of errors, then of warnings. Click it: the first row with a problem is in view, and its value has the focus. | `stepSchemaOrderAndBadge` |
| FM-004 S1, follow a link field | A field annotated with `x-okf-link` names an existing file that holds a marker line. Its link is shown pending, then resolved. Reach it with the keyboard: its tooltip names the file. Click it: the file opens at the marker line. | `stepLinksOpen` |
| FM-004 S2, link problems in the badge | A link field names a missing file. Its row says "File not found", and the badge counts one error. | `scenarioReadableLinkDiagnostics` |
| FM-005 S1, edit a field in place | Edit mode on, the page scrolled a little. Click the value of a text field: the editor opens in that cell. Type and press Enter: the document has the new value, the editor closes and the cell shows it. The top of the table is where it was when Enter was pressed, within 3 px. | `scenarioEnterCommitsTextField` |
| FM-006 S1, rename a key | The document has a comment above a key and one at the end of its line. Click the name of the key, type another one and press Enter. The table shows the new name. In the document, only the key text differs: both comments are there. | `scenarioFrontmatterStructuralMinimalPatch` |
| FM-006 S2, add a field | From an open field editor, press Add field and choose a missing schema field. One line is added to the document, where the table shows the new row. The editor of the new field opens by itself. | done |
| FM-007 S1, save a value without side effects | A CRLF document has comments, quoted values, a folded text and a list. Change one value and save it. The whole document is compared byte for byte: only that value differs. | `scenarioFieldBlurMinimalDiff` |

"Done" means that the acceptance exists and stays. The bench walk is still to write.

Notes for the coder:

- **Before the next render (FM-001 S2).** The table is analysed 300 ms after the last change, and the document has its own render. A small document renders first and brings the table with it, which hides the step under test. Use a document that renders slowly: the wait before a render is twice the time of the last one, up to 1 s. The walk records, in the page, the render identity (`data-sphinx-preview-request-id`) at the moment the new value appears. It must still be the one from before the edit.
- **Not loaded again (FM-001 S2).** A mark set on the window of the page before the edit is still there after it.
- **The open table does not change (FM-002 S1).** The walk waits longer than the 300 ms analysis and the 150 ms link check together before it says so.
- **The pending state (FM-004 S1).** It lasts about 150 ms, and `holdLinkEnrichmentForTests` is a hook that a walk may not use. Links that did not change keep their result, so an edit elsewhere in the document shows nothing. The walk starts a recorder on the table, then changes the value of another link of the document. All the links go pending, then are resolved, and the recorder keeps both states.
- **A list that opens natively (FM-006 S2).** The list of a `select` cannot be driven. The walk uses `selectOption`, as the accepted test does.

### 3. The existing tests that are completed

Each keeps its SwRS markers, its assertions and its captures.

| Test | What is added for the path |
| --- | --- |
| `stepSchemaOrderAndBadge` (`previewEditingSchemaSteps.ts`) | FM-003 S1: the three column titles, a key the schema does not declare placed after the declared ones, the mark and the reason read in the page, and the first problem row in view. `frontmatter.strictAdditionalProperties` is turned on for the step, so that the badge has warnings too, and put back at the end. |
| `stepLinksOpen` (`previewEditing.test.ts`) | FM-004 S1: the part on the implementation link becomes a function. It gains the recorder of the pending state, the focus by keyboard and the tooltip. |
| `scenarioReadableLinkDiagnostics` (`realInput/frontmatterFields.ts`) | FM-004 S2: the count shown by the badge. |
| `scenarioEnterCommitsTextField` (`realInput/textEditing.ts`) | FM-005 S1: a longer document of its own, scrolled, the value read in the cell, and the place of the table before and after. |
| `scenarioFrontmatterStructuralMinimalPatch` (same file) | FM-006 S1: a document of its own with the two comments, and the new name read in the table. The other scenarios keep `REQ_DOCUMENT` as it is. |
| `scenarioFieldBlurMinimalDiff` (`realInput/qa210Replays.ts`) | FM-007 S1: the whole text compared, the comment at the end of the title line included, and a second round on a CRLF copy. |

- `frontmatter-title` (FM-005 S1) and `frontmatter-rename` (FM-006 S1) are in the default stress plan. Their new steps must keep the margin that `test/build/hangWatchdog.test.ts` checks.
- `previewEditing.test.ts` has 1,376 lines and `runtimeFrontmatterEditor.test.ts` 1,409, for a limit of 1,500. What does not fit goes in a file beside them.

**These cannot become walks in place.** They stay, with their markers.

| Test | Why |
| --- | --- |
| `genericMarkdown.test.ts` | It posts the save message and reads the HTML the host sends. |
| `stepSchemaProblem` | It breaks the schema and uses the Refresh command. It does not look at the page. |
| `stepLinkRepair`, `stepFrontmatterSaves`, `stepFrontmatterRefusals` | They post page messages. |
| `stepStateAcrossDocuments`, `scenarioPropertiesTableWithoutReload` | They check an `Option` of the path, or a change of a linked file. |
| The tests of `test/core/`, `test/page/`, `test/session/` and `test/visual/` | They run the host or the page, never both. |

### 4. The 63 scenarios with no test marker

The coder reads the test against the scenario, completes it if a row is missing, and adds the marker. "To write" means that no test was found for that part.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| FM-001 S1 | `test/core/frontmatter/frontmatterFence.test.ts`, the fixture closed by three dots |
| FM-002 S1, S2 | `test/core/frontmatter/propertiesTable.test.ts` (line 45); visual scenario `frontmatter-schema/v22` |
| FM-004 S3, S4 | The visual scenarios `v01` and `v05` of the group (`test/visual/scenarioDefinitions1.ts`, `scenarioDefinitions2.ts`) |
| FM-005 S6, S7 | `test/core/state/boundedState.test.ts` (lines 67, 85 and 109) |
| FM-006 S1 | `test/core/frontmatter/okfFrontmatter.test.ts` (line 229) |
| FM-007 S3, S4 | To write, beside `test/core/frontmatter/schemaRefBoundary.test.ts` |
| FM-007 S9 | The visual scenario `frontmatter-schema/v10-schema-compile-error-light-460` |
| FM-008 S2, S4 | `test/core/frontmatter/schemaRegistry.test.ts` (lines 101 and 112); `test/host-memory/preloadedSchemas.test.ts` (line 151) |
| FM-009 S5, S7 | `propertiesTable.test.ts` (line 418), the "Allowed:" line is to write; `okfFrontmatter.test.ts` (line 1331) |
| FM-010 S4 | To write, beside the badge tests of `test/page/runtimeScroll.test.ts` |
| FM-011 S1, S2 | `test/page/runtimeFrontmatterFields.test.ts` (line 572); S2 is to write, beside `test/session/linkEnrichment.test.ts` |
| FM-012 S5, S7 | `test/core/frontmatter/fileLinks.holes.test.ts` (line 122) and `okfFrontmatter.test.ts` (line 614); the missing forms and the query are to write |
| FM-013 S1, S5, S7, S8 | `fileLinks.holes.test.ts` (lines 122 and 147), `diagReq.frontmatter.requirements.test.ts` (line 138), `linkRootConfinement.test.ts` (line 72), all in `test/core/frontmatter/` |
| FM-015 S4 | `propertiesTable.test.ts` (line 855) |
| FM-016 S5, S7 | `test/core/navigation/previewNavigation.test.ts` (line 28) and `fileLinks.test.ts` (line 29); `runtimeScroll.test.ts` (lines 446 and 483) |
| FM-017 S2 | `test/session/links.test.ts` (line 21), `test/session/frontmatterOnce.test.ts` (line 173) |
| FM-019 S2, S4 | `runtimeFrontmatterFields.test.ts` (line 677); `propertiesTable.test.ts` (line 981), the keys and the other column are to write |
| FM-020 S2 | `test/core/export/htmlExport.test.ts` (line 362); the export with the table turned off is to write |
| FM-023 S1, S4 | `test/page/runtimeFrontmatterEditor.test.ts` (line 1032); `runtimeFrontmatterFields.test.ts` (lines 26, 35 and 46) |
| FM-024 S5 | `test/page/fmtableReqFrontmatter.requirements.test.ts` (line 114) |
| FM-024 S6, S7 | `runtimeFrontmatterEditor.test.ts` (lines 168, 198, 220 and 234); a boolean without a schema is to write |
| FM-024 S8, S9 | The same file (lines 399 and 424) |
| FM-025 S2, S3, S4, S6, S7 | The same file (lines 921 to 978, 793 and 1064) |
| FM-026 S1, S4, S5, S6 | The same file (lines 257 and 307); `runtimeFrontmatterFields.test.ts` (lines 174 to 235) |
| FM-027 S2, S4, S7 | `test/core/edits/frontmatterEdit.test.ts` (lines 41, 61 and 144); a document of another revision is to write |
| FM-030 S4, S5 | `runtimeFrontmatterFields.test.ts` (line 385); the Add button that waits for a name is to write |
| FM-031 S3, S5 | `test/core/frontmatter/frontmatterPreservation.test.ts` (lines 241 and 450); `frontmatterEdit.test.ts` (line 133) |
| FM-033 S4 | `frontmatterPreservation.test.ts` (line 306) |
| FM-034 S2, S7, S8, S9 | `test/page/runtimeEditorFlush.test.ts` (lines 227 to 308, and 384) |
| FM-036 S1 | `test/core/protocol/pageStateMessages.test.ts` (line 229) |
| FM-037 S2, S3, S5 | `runtimeFrontmatterFields.test.ts` (lines 493 to 553); `okfFrontmatter.test.ts` (line 1311) and `runtimeFrontmatterEditor.test.ts` (line 1094) |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.

### 5. Marker repairs

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 37 frontmatter SwRS against its test, and moves a marker that names the wrong scenario. A scenario that loses its only test this way gets one. The pull request lists the corrections. These were already seen:

| Marker today | What the test checks |
| --- | --- |
| `frontmatterEdit.test.ts:59`, FM-029 S1 (a click opens the key editor) | A stale field and refused values: FM-027 S7 |
| `fileLinks.holes.test.ts:43`, FM-012 S3 (`oneOf`) | The folders a link may resolve in |
| `fileLinks.holes.test.ts:121`, FM-016 S6 (the target changes on disk) | Targets that start from their own root: FM-013 S1 |
| `frontmatterFence.test.ts:116`, FM-016 S6 | The fields read from a file with a byte order mark |
| `linkFiles.memory.test.ts:123` and `:124`, FM-015 S2 and S7 | Targets found from their root, and one missing: FM-013 S1 and S3 |
| `frontmatterPreservation.test.ts:224`, FM-029 S6 (a refused rename) | A rename that keeps its comment: FM-029 S3, already marked |
| `propertiesTable.test.ts:350`, `:632` and `:664`, FM-004 S5 (a narrow preview) | The length and the markup of a list. FM-004 S5 then has no test marker left: read the visual scenarios `v10`, `v17` and `v19` at 460 px. |
| `propertiesTable.test.ts:931`, FM-003 S3 (markup shown as text) | The tooltip of a long key |
| `okfFrontmatter.test.ts:704`, FM-018 S3 (a missing required field) | Links inside an object field |
| `okfFrontmatter.test.ts:1247`, FM-037 S1 (the editor opens by itself) | Where a new line is inserted: FM-032, already marked |
| `previewEditingSchemaSteps.ts:147` and `:149`, FM-006 S4 and FM-007 S7 | A schema that is found, then one that cannot be parsed: neither "no schema folder" nor "empty schema" |
| `qa210Replays.ts:352` and `:353`, FM-024 S1 and S2 (a list of allowed values) | A number typed as YAML, without a schema: FM-025 S6 |

### 6. CI wiring

- **The walks**: CR-697 makes `test:walks`, which runs every file of `test/walks/` in `visual-3`. This change only adds its file.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573). Past 9 minutes, the walk files are spread over the four visual jobs, each file in one job only. The limit is not raised.
- **The acceptance**: in `.github/workflows/ci.yml`, the matrix of `acceptance` gains `frontmatter-schema`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it. `frontmatter-editing` gets no shard: its paths are accepted in the integration run.
- The `acceptance` job allows 5 minutes and its test step 3, set from the trust shard alone. If another change of the series has not set them again by then, the branch uses 30 and 20 for its first heavy run. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- No job and no trigger is added.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add `frontmatter-schema`. `test/site/howWeTest.test.ts` checks the second.
- SwRS notes that are not true, or stop being true, are corrected. Known ones: FM-010, FM-011, FM-015 and FM-028 name `test/integration/realInput/markers.ts`, which no longer exists. FM-007 says that rows have no test. FM-003 says that no test asserts the info row in Restricted Mode.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the seven StRS does not change.

**The two Restricted Mode rows (walks-frontmatter-Q1).** Both say that no field is editable. The product does the opposite: `src/core/frontmatter/propertiesTable.ts` never looks at trust to decide whether a field can be edited. `StRS-MDOKFSTUDIO-FM-007` says the same: "Trust does not refuse a metadata edit". Both SwRS are `proposed`, so no approval is touched.

| Row | Outcome today | Outcome after |
| --- | --- | --- |
| `SwRS-MDOKFSTUDIO-FM-003` S2, a schema exists and the workspace is in Restricted Mode | The table is generic and no field is editable | The table is generic |
| `SwRS-MDOKFSTUDIO-FM-006` S6, the same with `type: Note` | No schema is looked up and no field is editable; the generic table shows the info row "Schema validation requires a trusted workspace; showing generic frontmatter." and an info badge | No schema is looked up; the generic table shows the info row "Schema validation requires a trusted workspace; showing generic frontmatter." and an info badge |

One test on the walk bench shows it. The workspace is untrusted and has a schema for the type of the document. The table is generic, with the info row and the info badge. With edit mode on, a click on the value of a text field opens its editor. The test is marked `@tests_req` for FM-003 S2, FM-006 S6 and `SwRS-MDOKFSTUDIO-TRUST-001` S2, which says that this click opens the field editor. Today `test/session/readOnlyFirstLoad.test.ts` checks only that the cells can be edited; it stays.

## Where each part runs

| Host | Bench walks | New acceptance file | Completed real-window tests |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group frontmatter-schema` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (frontmatter-schema)` | `integration`, `stress` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the new acceptance file under Xvfb, and the time added to `visual-3`, `integration`, `stress` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths: invalid YAML, the table turned off, refused values and Remove field among them.
- The notes of other scopes that name `realInput/markers.ts`.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live frontmatter StRS gives 11 paths, 11 with a `@tests_req` in `test/walks/` and 11 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 11 fewer than on the base of the pull request, and paths without "Accepted by" 10 fewer.
- **C2**: the built site shows, on each of the seven use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 11 frontmatter walks, none skipped, on Windows locally and in the job `visual-3` (or in the visual jobs that share the walks).
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in each of `src/session/features/frontmatter.ts`, `src/session/features/links.ts`, `src/core/edits/frontmatterEdit.ts` and `src/page/features/frontmatterEditor.ts`.
- **C5**: no walk, in either column, posts a page message, sets a hook, or calls a controller or a session. The pull request gives the search that shows it.
- **C6**: both FM-001 S2 walks print the render identity before the edit and at the moment the new value appears: they are equal. With the 300 ms analysis turned off in a temporary break, the bench walk fails.
- **C7**: both FM-002 S1 walks show the table unchanged after the schema is saved, then the new description after an edit of the document. The bench walk reads the schema through `nodeSchemaFiles`.
- **C8**: both FM-004 S1 walks record the states of the link in order, pending then valid, and name the file and the line that opened.
- **C9**: both FM-007 S1 walks compare the whole document byte for byte, on a CRLF text.
- **C10**: a heavy run on the branch is green for `acceptance (frontmatter-schema)`, the three parts of `integration` and the two of `stress`. The logs name the 4 new acceptances and the 6 completed ones. The pull request gives the run's link, the measured times and the limits set from them.
- **C11**: the completed tests of section 3 still make all their earlier assertions, and the captures `frontmatter-editing/r02` to `r05` and `r14` and those of `previewEditing.test.ts` are still produced. The pull request lists what was added to each.
- **C12**: every scenario of the 37 frontmatter SwRS has a test marker. The pull request has a table of the 63: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected, those of section 5 included.
- **C13**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C14**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C15**: the difference with the base holds no file under `src/`, no text change in a StRS, and no StRS with `acceptance_exemption: true`.
- **C16**: `SwRS-MDOKFSTUDIO-FM-003` S2 and `SwRS-MDOKFSTUDIO-FM-006` S6 have the rows of section 7, and no frontmatter SwRS says that fields cannot be edited in Restricted Mode. The bench test of section 7 passes: in an untrusted workspace, the generic table shows the info row and a field opens its editor.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a scenario of section 4, or a corrected row of section 7, says something the product does not do;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- no document makes the table of FM-001 S2 appear steadily before the next render;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

None. The question of the first version was answered on 2026-12-26 (walks-frontmatter-Q1, see "Decisions").
