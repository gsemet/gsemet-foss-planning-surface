# Use case walks: the workspace area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the ten workspace use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 21 paths has a "Tested by", and 19 have no "Accepted by".

The change also gives a test to each of the 63 workspace scenarios (SwRS) that no test marks today.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench `test/walks/`.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic drives the built page in Chromium.
- **Side preview**: the preview opened beside the text editor. **Studio tab**: a file opened in Studio with Open With.
- **Pair**: the text of a file on one side and its Studio tab on the other, made by splitting a Studio tab.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust` and of this change. All are the owner's, except the two marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 21 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `workspace` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | 20 walks run on the walk bench, with the addition of section 1. The last one, WORK-007 S1, is the exception below. |
| A walk may run over a simulated VS Code window (walks-workspace-Q2) | This change builds it for the whole series, as `test/walks/vscodeWindow.ts` (section 1). Only VS Code is simulated, around the Studio's real host code. The acceptance walks the path in real VS Code. |
| WORK-007 S1 is "Tested by" a test that reads the manifest of the packaged VSIX (walks-workspace-Q1) | An exception to the strict marker rule, limited to this path (section 3). The acceptance walks the real settings editor. |
| The walks run by their own script, `test:walks`, in the job `visual-3` (walks-workspace-Q3, Griller) | Section 6. Not in `test:breakout` of `visual`. No job is added. Past three quarters of the job's limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (series rule, Griller) | An act the writer makes outside the page, such as typing or an undo in the text editor, and a state set before the walk are within the strict marker rule. The acceptance makes them for real. |
| Existing partial tests first, SwRS markers kept (Q3) | 8 of the 19 missing acceptances complete an existing test. New tests fill the gaps. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | WORK-007 S1 is the only one here, and the owner agreed to it. |

## State at `c1884361`

- 10 live StRS, 21 paths, all `proposed`.
- Two paths are accepted already and stay as they are: WORK-001 S2 (`stockCoexistence.test.ts`) and WORK-005 S1 (`scroll-sync-suite.ts`).
- 62 SwRS, 270 scenarios, 63 of them with no test marker.
- The e2e group `lifecycle-sync` exists in `test/shared/e2eGroups.ts`, with no acceptance file.

## What changes

### 1. The walk bench gains a VS Code window in memory

**Why.** The bench of CR-697 starts at the ports of `src/host-api/`. Much of this area lives above them, in `src/host-vscode/`: the commands, Open With, the group lock, the restore after a reload, the jumps, Open as Text and the pair. That code talks to the `vscode` module.

**What.** A new file, `test/walks/vscodeWindow.ts`. It runs the real activation (`StudioActivation`) over an in-memory `vscode` module, and joins each preview panel to a Chromium page with the bench's own page server.

- **Real**: `src/extension.ts`, `src/host-vscode/`, `src/session/`, the render and the built page.
- **In memory**: the `vscode` module only. It is `createFakeVscode` of `test/host/fakeVscode.ts`, extended in place, not copied. The tests of `test/host/` keep passing unchanged.
- The workspace is a temporary folder on the disk, because that module reads the disk. Time runs normally: no mocked clock.
- The page's saved state (`setState`) is kept with its panel, so that a reload can give it back.

**What the window does for a walk**, as a user would ask VS Code:

| Action | What VS Code does then |
| --- | --- |
| Open a file, from the Explorer or by a search result | It opens in the active group, or in another one when that group is locked. It opens in the editor that `workbench.editorAssociations` names. A search result also selects its line, with the kind VS Code gives to a jump. |
| Open With, split, close a tab or a group | The tabs and groups change, and the events fire. |
| Type, move the cursor, scroll in a text editor | The document, the selection or the visible lines change. |
| Run a command of the palette | The registered command runs. |
| Change a setting, change a file, add or remove a folder | The settings, the file watchers and the folders report it. |
| Reload the window | The extension stops, then starts again with the same stored state. The tabs come back, and each panel is given to the serializer with its saved state. |

**Rules.**

- The walk acts only on the window and on the page. It never calls the activation, the manager or a session.
- Each behaviour of the table names, in a comment, the real-window test that shows VS Code doing the same.
- A `vscode` member that the module lacks fails the walk, as `missingMembers` does today.

All 20 bench walks of this change use this window, because opening a file or running a command is the first step of nearly every path.

**Wiring.** The walks run by `test:walks` (section 6). `scripts/visual-scope-paths.txt` gains `src/extension.ts`, `src/host-vscode/` and `test/host/`, which the walks now load, and its comment that excludes them is corrected. `test/build/visualScope.test.ts` checks the list.

### 2. The 21 walks

- **"Tested by"**: `test/walks/workspace.test.ts`, split before it passes 1,500 lines, for every path except WORK-007 S1 (section 3).
- **"Accepted by"**: the file named in the last column. "New" is `test/integration/acceptance/lifecycle-sync.acceptance.ts`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page or in the window, as the user sees it. A walk may also read the host's state, as the trust acceptance does, but never changes it through a hook.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| WORK-001 S1, open a side preview | A Markdown file is active. Run Open Preview to Side: the preview opens beside it. With the focus in the preview, open another file: it opens in the group of the text, and the preview stays visible. | `realInput/previewWindow.ts` |
| WORK-001 S2, open as a tab | Open With, Studio: the file shows rendered in a tab titled with its name. Another Markdown file becomes active: the tab still shows the first one. | already accepted |
| WORK-002 S1, follow the active file | The side preview shows a file. Activate another one: the title and the page change to it, "Preview pending" first, then "Preview ready". | New |
| WORK-002 S2, refresh on demand | The document has unsaved text. Press the Refresh button of the page, then run Refresh Preview: each time a new render shows the unsaved text, and the file on the disk is unchanged. | New |
| WORK-003 S1, typing updates the preview | Type in the text editor. The page shows the new text without loading again: a mark set on its window before the typing is still there. The file is not saved. | New |
| WORK-003 S2, a dependency changes | The document includes a file. Change that file, then a Studio setting: the page shows each change. | New |
| WORK-004 S1, wait for a render | Open the preview of a slow document: "Preview pending", then "Preview ready". Keep typing for more than 1.5 s: the pending notice shows, then goes, and the status is "Preview ready". | New |
| WORK-004 S2, the source is gone | Delete the previewed file: "Preview source missing", with the reason. Create it again: the preview shows it with no command. | New |
| WORK-005 S1, scroll one pane, the other follows | Scroll the text editor: the preview shows the same line. Scroll the preview: the text editor shows the same line. | already accepted |
| WORK-005 S2, the reading line survives an update | Scroll the preview to a line. Add lines above it in the text: the same source line stays at the same place of the page. | New |
| WORK-006 S1, a reload brings the preview back | Scroll the preview and open a folded section. Reload the window: the preview is back on the same file, at the same place, with the section open. | `reload-suite.ts` |
| WORK-006 S2, a view choice is remembered | Change the zoom. Close the preview and open it again: the page opens with that zoom. | `reload-suite.ts` |
| WORK-007 S1, find a Studio setting | Open the settings editor on the Studio settings. The groups are Preview, Editing, Frontmatter, Comments and PlantUML, in that order. Each of the 21 settings shows its description and its default. | New ("Tested by": section 3) |
| WORK-008 S1, close a preview | A preview has an entry in Problems. Close it while it renders: no Studio preview is left, the entry goes away, and a later change of the file brings nothing back. On the bench, every file watcher of that preview is also disposed. | New |
| WORK-008 S2, remove the folder of a preview | Remove the folder from the workspace: the same tab shows the file with restricted reads. Add the folder back: full reads again, in the same tab. | New |
| WORK-009 S1, open Studio at a line | With the cursor on line 42, run Open in Studio at This Line: a Studio tab opens with the line marked, and the text tab stays. Also click a link to a heading in a Studio tab: its target opens at the heading. | `openAtLineStudio.test.ts` |
| WORK-009 S2, keep the raw text one command away | A Studio tab is scrolled to a line. Run Open as Text: the text editor takes its place in the same group, at that line, and stays. Type in it. | `openAtLine.test.ts` |
| WORK-009 S3, jump while the side preview is open | Click a search result in another file, on a line inside a folded section. The preview shows that file, unfolds the section, scrolls to the line and marks it with the arrow and the band. The mark stays after a scroll and goes after an edit. | New |
| WORK-009 S4, get the association back | The old setting is on in the user and workspace settings. Start the extension: both hold the `*.md` association, the old settings are gone, and no message is shown. The next Markdown file opens in Studio. | `reverse-migration-suite.ts` |
| WORK-010 S1, split a Studio tab | Split: text on one side, Studio on the other. Open another Markdown file in a pane: both show it, each in its role. Reload the window: the pair is back. | `reloadPair.ts` |
| WORK-010 S2, unlink, relink and end the pair | Turn the Anchor button off: scrolling and following stop. Turn it on: the text pane shows the Studio pane's document, and scrolling works again. Close a pane: opening a file now changes the other pane only. | `reloadPair.ts` |

Notes for the coder:

- **The pending notice (WORK-004 S1)** needs no hook. The notice shows when a render has been pending for 1.5 s, and the wait before a render starts again at each key. That wait grows to twice the last render time, up to 1 s, so a document that renders slowly makes it steady.
- **Removing a folder (WORK-008 S2)**: the fixtures sit in the second folder of the trusted window. Removing that one does not restart the extension host; removing the first one can. The bench has two folders too.
- **The settings editor (WORK-007 S1)** draws only the rows on screen: the acceptance scrolls through the groups. It compares what it reads with the `package.json` of the head under test.

### 3. The "Tested by" of WORK-007 S1: the manifest of the packaged VSIX

The whole path happens in the settings editor of VS Code, from what the extension's manifest declares. No Studio code runs, so the bench has nothing to walk (walks-workspace-Q1).

One test in `test/security/`, marked `@tests_req StRS-MDOKFSTUDIO-WORK-007#S1`, beside the test CR-697 writes for TRUST-005 S2. It reads the same VSIX in the same way: the one written at the head under test by CR-697's package test (TRUST-006 S1), never the checkout's `package.json`. No second package is built.

It reads `contributes.configuration` in the order the settings editor uses: the groups by their `order`, then the settings of a group by theirs. It checks that:

- the groups are Preview, Editing, Frontmatter, Comments and PlantUML, in that order;
- the 21 settings are there, each in the group its key names, and no two have the same `order`;
- each setting declares a default, of the type it declares, and a description that is not empty.

The list of the 21 settings is shared with `test/security/package-contract.test.ts`, not copied. The tests of that file stay, with their markers and assertions: they read the source manifest and check more details.

The test runs with the rest of `just security`, so in `static` and `static-windows`, on every pull request.

### 4. The existing tests that are completed

Each keeps its SwRS markers, its assertions and its captures.

| Test | What is added for the path |
| --- | --- |
| `scenarioPreviewGroupLock` (`realInput/previewWindow.ts`) | WORK-001 S1: it makes every step already, so it needs only the marker. |
| `runReloadCampaign` (`reload-suite.ts`) | WORK-006 S1: a longer document of its own, scrolled and with a section opened by a click, before a reload. The present document and captures `r16` to `r18` do not change. WORK-006 S2: only the marker, since the zoom already survives a close and a reopening. |
| First case of `openAtLineStudio.test.ts` | WORK-009 S1: the case of the command becomes a function with the marker, and a real click on the link is added. The present link cases post a page message, so they do not count as a walk. |
| "Open as Text from a scrolled Studio tab" (`openAtLine.test.ts`) | WORK-009 S2: it becomes a function with the marker; typing in the text editor is added. |
| `checkReverseMigration` (`reverse-migration-suite.ts`) | WORK-009 S4: a check that the window shows no message. The launch gets a debugging port for it (`runReverseMigrationScenario` in `run-tests.ts`). |
| `runPairSteps` (`reloadPair.ts`) | WORK-010 S1: one more reload after the pair followed the second file, while linked. WORK-010 S2: a scroll check with the button off, a real click to turn it on again, the document and the scroll after it, and a file opened just after the pane is closed. `pair-b.md` gets long enough to scroll. |

The reload campaign has a deadline of 3 minutes. The coder measures the new time, and raises the deadline only by its own rule (healthy time measured, never to make a red run pass).

`sourceStudioPair.test.ts`, `lifecycle.test.ts`, `dirtySnapshots.test.ts`, `serializer.test.ts`, `sidePreviewJump.test.ts` and `workspaceDisposal.test.ts` cannot become walks in place. They post page messages, use render hooks, or read only the host and not the page. They stay, with their markers. The same holds for `test/host/`, where a script plays the page.

### 5. The 63 scenarios with no test marker

For 61 of them, a test that seems to check the scenario exists without its marker. The coder reads that test against the scenario, completes it if a row is missing, and adds the marker.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| WORK-003 S6, S13, S16; WORK-005 S2, S3, S6; WORK-006 S4; WORK-007 S9; WORK-008 S4, S6; WORK-009 S2; WORK-011 S5; WORK-014 S3; WORK-021 S1, S2; WORK-022 S3; WORK-023 S4, S6 | `test/host/lifeReq.requirements.test.ts` |
| WORK-001 S3; WORK-003 S1; WORK-005 S1; WORK-026 S3 | `test/security/package-contract.test.ts` |
| WORK-003 S5, S14; WORK-007 S2; WORK-012 S2 | `test/integration/lifecycle.test.ts` |
| WORK-014 S2 | `test/integration/serializer.test.ts` |
| WORK-024 S1, S4 | `test/integration/stockCoexistence.test.ts` |
| WORK-017 S1, S6 | `test/integration/updateGlow.test.ts`, `test/core/preview/updatedRanges.test.ts`, `test/page/modules/motion.test.ts` |
| WORK-002 S2 | `test/host-memory/memoryHost.test.ts` |
| WORK-007 S6 | `test/core/preview/flushWait.test.ts` |
| WORK-012 S6, S8 | `test/page/lifeReq.requirements.test.ts` |
| WORK-013 S1 to S4 | `test/core/preview/previewStatus.test.ts`, `test/page/pageMessages.test.ts` |
| WORK-015 S1; WORK-016 S3, S4 | `test/page/contentPatchInChromium.test.ts`, `test/core/preview/contentPatch.test.ts` |
| WORK-018 S6; WORK-019 S4 | `test/page/runtimeScroll.test.ts` |
| WORK-019 S5, S7 | `test/host/diffPreview.requirements.test.ts`, `test/session/lifeReq.requirements.test.ts` |
| WORK-020 S2, S5, S6 | `test/core/scroll/anchorPolicy.test.ts`, `test/page/longPageInChromium.test.ts`, `test/page/runtimeBlockLayout.test.ts` |
| WORK-022 S6 | `test/core/state/previewState.test.ts` |
| WORK-025 S3, S5 | `test/host-vscode/groupFocus.test.ts` |
| WORK-026 S4 | `test/core/configuration/settingsRegistry.test.ts` |
| WORK-027 S7; WORK-028 S1 | `test/session/diagReq.viewState.requirements.test.ts`, `test/page/runtimePageControls.test.ts` |
| WORK-035 S1; WORK-040 S2 | `test/page/runtimeLineMarker.test.ts`, `test/session/toolbarReq.requirements.test.ts` |
| WORK-038 S2; WORK-041 S1 | `test/host/editorJumps.test.ts`, `test/core/navigation/jumpSignal.test.ts` |
| WORK-044 S2 | `test/page/runtimeLineMarkerPlacement.test.ts` |
| WORK-056 S2 | `test/security/trustReq.requirements.test.ts` |

For the other 2, no test was found by its name, so a test is probably to write: WORK-003 S12 (another custom editor is active) and WORK-058 S2 (a single restored panel).

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- The limit of 3 requirement ids per marker block holds: a second block goes at the assertion it names.

**Marker repairs.** The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 62 workspace SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections, or says there were none.

### 6. CI wiring

**The walks: `test:walks` in `visual-3`.** The specification of CR-697 puts the walks in `test:breakout`, in the job `visual`. The rule of the series, set after it, gives them a script of their own. When this change starts:

- if a change already merged has made the script, this change uses it and adds nothing here;
- if not, this change makes it and moves every walk file there, those of the other scopes included.

What the script needs:

- `package.json`: `test:walks` runs `node scripts/node-test.mjs walks "out/test/walks/*.test.js"`. The pattern leaves `test:breakout`. The report goes to `out/reports/walks/`, which the job already uploads with `out/reports/`. Run alone, the script needs `npm run compile` and `npm run bundle` first.
- `justfile`, `ci-visual`: part 3 runs `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` after its `test:visual`, which has compiled the tests and built the page. A red step does not stop the next one, as today. With no part, the walks run once. The comment of the recipe says so. `ci.yml` does not change for this: `visual-3` already calls `just ci-visual 3`.
- `test/build/test_workflows.py`: the calls of part 3 (`PART_3_CALLS`), and the walks absent from `test:breakout`.
- `test/build/visualScope.test.ts`: it reads the files of `test:walks` too, so that their imports stay covered by the scope list.

**Time.** On `main` (run 51828128037), before any walk, `visual-3` took 275 s and `visual` 440 s, each with a limit of 12 minutes. The mark for `visual-3` is three quarters of its limit, 540 s. When the walks take it past that mark, the change that does so spreads the walk files over the visual jobs, each file in one job only. The limit is not raised.

**The acceptance shard.**

- `.github/workflows/ci.yml`: the matrix of `acceptance` gains `lifecycle-sync`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The job allows 5 minutes and its test step 3, set from the trust shard alone (another change of the series may have changed them by then). They are set again from the first heavy run, by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20 minutes, and never raised to make a red run pass. For that first run the branch uses 30 and 20.

No job and no trigger is added.

**One effect to know**: with the new entries of `visual-scope-paths.txt`, a pull request that changes only `src/host-vscode/`, `src/extension.ts` or `test/host/` now runs the visual and equality jobs. It skips them today.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches": the VS Code window in memory and its rules, what counts as a simulated input, `lifecycle-sync` among the groups with an acceptance file, and the exception for WORK-007 S1, limited to that path.
- `docs/how-we-test.md`: the line "Groups with acceptance files", the window in memory, and WORK-007 S1 among the StRS paths the security tests carry. `test/site/howWeTest.test.ts` checks the line.
- `.agents/glossary/common.md`: the window in memory, under "Walk bench".
- Where this change makes `test:walks`: `SwRS-MDOKFSTUDIO-DELIV-035` S5 (the row on the visual stage), `docs/how-we-test.md` and `CONTRIBUTING.md` say that part 3 runs the walks.
- `AGENTS.md`, only if its list of jobs stops being true.
- SwRS notes that stop being true are corrected, for example a note that says "checked by reading" where a test now exists.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the ten StRS does not change.

## Where each part runs

| Host | Walks (bench) | WORK-007 S1, packaged manifest | New acceptance file | Completed real-window tests |
| --- | --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `just security` | `npm run test:acceptance -- --group lifecycle-sync` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | `static` | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | `static-windows` | not run | not run |
| Linux, push to `main` | `visual-3` | `static` | `acceptance (lifecycle-sync)` | `integration` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the search view, the settings editor and the reloads under Xvfb, and the time added to `visual-3`, `integration` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.
- Moving the tests of `test/host/` to the new window.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live workspace StRS gives 21 paths, 21 with a `@tests_req` outside `test/integration/` and 21 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 21 fewer than on the base of the pull request, and paths without "Accepted by" 19 fewer.
- **C2**: the built site shows, on each of the ten use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 20 workspace walks, none skipped, on Windows locally and in the job `visual-3`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in each of `activation.ts`, `groupLock.ts`, `editorJumps.ts`, `studioAsText.ts` and `sourceStudioPair.ts` of `src/host-vscode/`.
- **C5**: the pull request has a table of the behaviours of the window in memory, each with the real-window test that shows VS Code doing the same.
- **C6**: no walk, in either column, posts a page message, sets a render hook or calls the activation, the manager or a session. The pull request gives the search that shows it.
- **C7**: a heavy run on the branch is green for `acceptance (lifecycle-sync)` and the three parts of `integration`. The logs name the 19 new acceptances. The pull request gives the run's link, the measured times and the limits set from them.
- **C8**: a screenshot of the settings editor from that run shows the Studio groups. It shows no user name and no home folder.
- **C9**: the completed tests of section 4 still make all their earlier assertions, and the captures `r04` and `r16` to `r18` are still produced.
- **C10**: every scenario of the 62 workspace SwRS has a test marker. The pull request has a table of the 63: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected.
- **C11**: `just check` passes, `check-markers`, `requirements-lint` and the unchanged tests of `test/host/` included, with no growth of a baseline.
- **C12**: the pull request CI is green at the final head. The pull request gives the times of `visual-3`, `static` and `static-windows` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C13**: the difference with the base holds no file under `src/`, and no StRS carries `acceptance_exemption: true`.
- **C14**: the "Tested by" test of WORK-007 S1 passes in `static` and `static-windows`. It reads the VSIX written at the head under test and prints its path, the groups in order and the number of settings. It fails on a manifest whose groups are in another order, and on one with a setting that has no default or no description. Those broken manifests are prepared copies, as the shipped package does not hold such a case.
- **C15**: every file of `test/walks/` runs in one visual job and one only, none by `test:breakout`. The logs of the CI jobs show it, and `test/build/test_workflows.py` checks the wiring.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- the window in memory would have to do something that no real-window test shows VS Code doing;
- a bench walk passes and the acceptance of the same path fails, or the reverse: the window in memory is then wrong;
- the walks, once spread over the four visual jobs, still take one of them past three quarters of its limit (540 s);
- the package test of CR-697 does not leave a VSIX that the test of WORK-007 S1 can read.

## Questions for the Chief of Staff

None. The three questions of the first version were answered on 2026-12-26 (walks-workspace-Q1 to Q3, see "Decisions").
