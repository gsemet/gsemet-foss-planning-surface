# Use case walks: the diagrams area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the eight diagrams use cases shows a test under "Tested by" and a test under "Accepted by". Today none of the 18 paths has either.

The change also gives a test to each of the 31 diagram scenarios (SwRS) that no test marks today.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench `test/walks/` and turns the VSIX test window into a real install. Both are used here.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Engine**: the script that draws one kind of diagram in the page (`mermaidPreview.js`, `plantumlPreview.js`, `vegaPreview.js`, `excalidrawPreview.js`, `drawioPreview.js`).

## Decisions

The first ten are the owner's, from the grill of the parent item and of `strs-walks-trust`. The next two answer the questions of this specification's first version; the Griller settled them on 2026-12-25 and told the owner. The last three are rules of the whole series, of 2026-12-26: the first is the owner's, the other two the Griller's.

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 18 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `diagrams` scope is walked here. |
| "Tested by" comes from the real host logic in memory (Q2) | All 18 walks run on the walk bench. |
| Existing partial tests first, SwRS markers kept (Q3) | Sections 2 to 4 name the tests that are completed or only need a marker. New tests fill the gaps. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these eight use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. The coder stops if one seems to be. |
| The `acceptance (diagrams)` job takes PlantUML from the Ubuntu package `plantuml`, as `visual` does (walks-diagrams-Q1) | Section 5. No download and no exception in the constitution. The coder checks the path of the JAR on a runner. |
| Removing an engine's file to reach "the engine is missing" is within the strict marker rule (walks-diagrams-Q2) | DIAG-006 S3 and DIAG-008 S3. It sets the state the path names, on a throwaway copy. Every step after it goes through the product. |
| A walk may run over a simulated VS Code window, `test/walks/vscodeWindow.ts`, built by `strs-walks-workspace` (walks-workspace-Q2) | Allowed, not needed: the 18 walks run on the bench of CR-697, and this change does not wait for `strs-walks-workspace`. The acceptances run in real VS Code. |
| The walks of the series run by their own script, `test:walks`, in the job `visual-3`, not in `test:breakout` of `visual`. No job is added. Past three quarters of the job's limit, the walks are spread over the visual jobs | Section 5. |
| An act the writer makes outside the page, and a state set before the walk, are simulated inputs, within the strict marker rule. The acceptance makes them for real | On the bench: a changed file, a changed user setting, a missing engine (section 1). In VS Code: the file is changed on the disk, the setting in the user settings, and the engine's file is deleted from the installed copy. |

## State at `98d52a9f`

- 8 live StRS, 18 paths, no `@tests_req` and no `@accepts_req` on any of them.
- 48 SwRS, 208 scenarios, 31 of them with no test marker.
- The e2e group `diagrams` exists in `test/shared/e2eGroups.ts`, with no acceptance file.

## What changes

### 1. What the walk bench gains

These are additions to `test/walks/bench.ts`, each one an option that the other walks do not see. Another scope's change may have added one by then: it is reused, not doubled.

| Addition | Why |
| --- | --- |
| **Files that change.** A file written through the bench tells the session's watchers, as a disk does. | DIAG-004 S1, DIAG-007 S1 |
| **User settings that change.** The walk sets a setting as the writer does, and the session hears of it. | DIAG-003 S1 |
| **Programs that really run.** The process port is the product's own `createNodeProcessRunner()` (`src/node-services/processRunner.ts`), wrapped only to record what was started. | DIAG-003 S1 |
| **An engine that is not there.** The bench does not serve one named file of `out/bundle/`; the file itself stays on the disk (walks-diagrams-Q2). | DIAG-006 S3, DIAG-008 S3 |
| **Documents opened.** What the host was asked to open is recorded at the `Navigation` port. | DIAG-007 S3 |

For DIAG-003 S1 only, the workspace folder is a real temporary folder, because the program starts in it. Files outside that folder (the JAR, Java) are read from the disk.

### 2. The 18 walks

- **"Tested by"**: `test/walks/diagrams.test.ts`, split before it passes 1,500 lines.
- **"Accepted by"**: the file named in the last column, under `test/integration/acceptance/` except for the live chart.
- Both walks of a path use the same fixture, in `test/integration/fixtures/acceptance/diagrams/`. The texts start from those of `test/visual/fixtures/` where one fits.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A picture is "drawn" when its element has `data-render-state="rendered"` and the image is decoded (or, for a chart, a live `svg` is in the page). The walk also reads the picture's own text or shapes, so an empty picture does not pass.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| DIAG-001 S1, insert a Mermaid diagram and read it | Edit mode, GFM palette. Pick Mermaid: a starter flowchart fence is in the document, with "Start" selected. Close the editor: one picture, its source section not shown. Click the theme button: the picture is drawn again in other colours, with the same labels. | `diagrams.acceptance.ts` |
| DIAG-001 S2, break a Mermaid diagram | A fence with invalid syntax: one message, a closed "Show the parser error" section that holds the reason, and the source still in the page. | same |
| DIAG-002 S1, read a PlantUML diagram | A fence and a directive are drawn, centred, by the built-in engine. The picture is the light one on a light page and the dark one on a dark page. | same |
| DIAG-002 S2, learn why there is no picture | Four diagrams: a library include, a URL include, a source over 1 MiB that the test writes, and one the engine fails on. Each shows one message with its cause, no picture, and its source. | same |
| DIAG-003 S1, draw with an own JAR | Three diagrams drawn by the built-in engine. Set `plantuml.jarPath` and `plantuml.useJar` in the user settings, without reopening the preview. A real Java runs the real JAR once per diagram, at most two at once. Each diagram shows its own picture, in document order. | same |
| DIAG-004 S1, include a local file | A diagram includes a file beside the document: the picture holds the file's text. Change the file: the picture holds the new text. | same |
| DIAG-004 S2, keep a diagram in a PUML file | A `{uml}` directive and an image link name `.puml` files: both are drawn. | same |
| DIAG-005 S1, read a chart | A Vega-Lite and a Vega chart, by fence, directive and image link, one with a CSV file beside it. Each is a live `svg` in the page's colours. The pointer on a bar shows its fields. No policy violation. | `realInput/liveChart.ts` (see below) |
| DIAG-005 S2, read an SVG drawing | An `svg` fence and a raw `<svg>`, both holding a script and a remote image. Both are drawn inline without them, in the theme's colours. In edit mode, a click on the picture opens the editor of its block. | `diagrams.acceptance.ts` |
| DIAG-006 S1, an Excalidraw drawing in the document | A fence and a directive with the scene in its body. Two pictures that carry their fonts, no request, no worker. They are drawn again when the theme changes, and when the scene changes. | same |
| DIAG-006 S2, an Excalidraw drawing in its file | A directive and an image link to a `.excalidraw` file. Both are drawn in the theme's colours, inside a link to the file. | same |
| DIAG-006 S3, why a drawing is not drawn | Four scenes: not JSON, not a scene, empty, and one the engine refuses. Each shows its reason and its source. Then the engine is missing: the drawing says it is not available, with its source. | `diagrams.vsix.acceptance.ts` |
| DIAG-007 S1, show a diagram from a file | A directive and an image link to a file: drawn as figures. A third names a file that does not exist yet. Change the first file and create the third: both are drawn with the new text. | `diagrams.acceptance.ts` |
| DIAG-007 S2, change the look of the figure | Add `:alt:`, `:width:`, `:align:`, `:caption:` and `:label:` to a directive, and `:page:` to a draw.io one. The page shows each of them. The floating figure has the width asked for, and the picture fills it. | same |
| DIAG-007 S3, find the file again | In reading mode, a click on the diagram opens its file. In edit mode, a click opens the source editor of the block. | same |
| DIAG-008 S1, read a draw.io diagram | A fence, a directive with a body, a directive with a path, and an image link. All are drawn from the bundled shapes, with no request, no policy violation and nothing of the file run. They are drawn again when the theme changes, and when the text changes. | same |
| DIAG-008 S2, pick one page | A file of three pages: the first page with no option, one page by its name, one by its number. Each picture holds the text of its page only. | same |
| DIAG-008 S3, why a diagram is not drawn | A text that is not draw.io, a page that does not exist, an empty page, and a file that is not found: each shows its own reason, and the source panel for the first three. Then the viewer is missing: the diagram says it is not available, with its source. | `diagrams.vsix.acceptance.ts` |

Notes for the coder:

- **An engine failure for DIAG-002 S2.** The engine refuses the emoji script, and this ends in the generic message "The built-in PlantUML engine could not render this diagram" (a known issue of `SwRS-MDOKFSTUDIO-DIAG-008`). A syntax error does not fit: it gives the engine's own error picture, with no message.
- **A source over 1 MiB for DIAG-002 S2.** It can sit in a `.puml` file that the test writes: the limit and the message are the same, and the document stays small. It is not committed.
- **A scene the engine refuses for DIAG-006 S3.** `test/page/excalidrawPage.test.ts` has one (`elements: [null]`).

### 3. The acceptance files

**`test/integration/acceptance/diagrams.acceptance.ts`**, a trusted window: 15 paths, with the helpers of `support.ts`. It is split into a second file when its healthy time passes 7.5 minutes, half its launch deadline.

**`test/integration/realInput/liveChart.ts`**: `scenarioLiveChart` already draws a chart in the real window, changes the theme, hovers a bar and listens for policy violations. It is completed in place into the walk of DIAG-005 S1: the directive and image link forms, a Vega chart, the CSV file and the check of the colours. It takes `@accepts_req`, and keeps its two SwRS markers, its assertions and its capture `diagrams/r01-live-chart-hover`. It stays in the integration run, as the other accepted walks of `test/integration/realInput/` do.

**`test/integration/acceptance/diagrams.vsix.acceptance.ts`**, the window with the VSIX really installed (built by CR-697): DIAG-006 S3 and DIAG-008 S3. Their last step needs an engine that is not there. The test deletes `out/bundle/excalidrawPreview.js`, then `out/bundle/drawioPreview.js`, from the installed copy (`STUDIO_ACCEPTANCE_EXTENSION`), and opens the document again as a user does (walks-diagrams-Q2). That copy is in the launch's temporary folder and is removed with it. The checkout's own `out/bundle/` is never touched: before it deletes, the test checks that the file lies outside the checkout. Each acceptance file has its own launch and its own copy, so the missing engine cannot reach the checks of another file. Within this one, each walk deletes only its own engine, after its other steps. As in every VSIX file, neither `extensionApi.ts` nor `support.ts` is imported.

No other existing test can be completed into a walk. The page tests of a click, a broken source or a missing engine (`test/page/excalidraw*.test.ts`, `drawio*.test.ts`, `diagramFile*.test.ts`) have no host. They stay, with their markers.

**The real JAR (DIAG-003 S1).** Both walks run a real PlantUML JAR with a real Java. They take the JAR from the variable `STUDIO_PLANTUML_JAR`, else from the Ubuntu package (`/usr/share/plantuml/plantuml.jar`; the coder checks this path on a runner).

- With no JAR or no Java, the walk is skipped with a message on a developer's machine. It fails in CI.
- The job `visual-3`, where the bench walk runs, already installs the package, as the other three visual jobs do (`just dev-ci visual`). The diagrams shard of `acceptance` installs it too, see section 5.
- The settings are put back at the end of the acceptance walk.

### 4. The 31 scenarios with no test marker

All 31 belong to proposed SwRS. For 22 of them, a test that seems to check the scenario exists without its marker. The coder reads that test against the scenario, completes it if a row is missing, and adds the marker.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| DIAG-002 S5 | `test/visual/scenarioDefinitions1.ts`, the three `mermaid-map-*` scenarios |
| DIAG-007 S1, S2 | `test/core/configuration/plantUmlConfiguration.test.ts` |
| DIAG-008 S5, S6; DIAG-009 S1 | `test/page/modules/plantumlDiagram.test.ts` |
| DIAG-010 S2, S5 | `test/page/modules/plantumlFileRequests.test.ts` |
| DIAG-012 S2 | `test/session/diagReq.plantuml.requirements.test.ts` |
| DIAG-013 S1, S3, S4, S6 | `test/core/render/plantUmlIncludes.test.ts` |
| DIAG-015 S4, S5 | `test/core/render/plantUmlFile.test.ts` |
| DIAG-016 S4, S5, S6; DIAG-017 S1, S6 | `test/core/render/plantUmlRenderer.test.ts`, `test/node-services/processRunner.test.ts` |
| DIAG-018 S7 | `test/node-services/processRunner.test.ts` |
| DIAG-047 S1 | `test/core/render/plantUmlCache.test.ts` |

For the other 9, no test was found by its name, so a test is probably to write: DIAG-001 S6, DIAG-003 S5, DIAG-004 S4, DIAG-005 S2, DIAG-006 S2, DIAG-006 S5, DIAG-012 S5, DIAG-019 S5, DIAG-028 S3.

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- The limit of 3 requirement ids per marker block holds: a second block goes at the assertion it names.

**Marker repairs.** The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 48 diagram SwRS against its test, and moves a marker that names the wrong scenario. One to check first: `test/page/drawioPage.test.ts:187` marks an Excalidraw scenario (DIAG-032 S2) on a draw.io test. The pull request lists the corrections.

### 5. CI wiring

**The matrix and the time limits**

- `.github/workflows/ci.yml`: `diagrams` joins the matrix of `acceptance`, in the order of `e2eGroups.ts`. With no other new group, it becomes `[diagrams, trust-security]`; another walk change may have added its own group by then. `test/build/test_workflows.py` checks it.
- The job allows 5 minutes and its test step 3, set from the trust shard alone. The diagrams shard has 17 walks and two windows, so both limits are set again from the first heavy run, by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20 minutes, and never raised to make a red run pass.
- For that first run, the limits are set to 30 and 20 on the branch, then lowered before the pull request is ready.

**The script and the job of the "Tested by" walks**

- `package.json`: the script `test:walks` runs `"out/test/walks/*.test.js"` through `scripts/node-test.mjs`, as the suite `walks`. Its report is in `out/reports/walks/`, which `visual-3` already uploads with the rest of `out/reports/`.
- `justfile`, `ci-visual`: part 3 runs `test:walks` after its scenarios, with `STUDIO_REQUIRE_CHROMIUM=1`. A run with no part, as in `just preflight`, runs it once.
- `test:breakout` holds no file of `test/walks/`. No job and no trigger is added.
- CR-697's specification was written before this rule and puts its walks in `test:breakout`. If the base has no `test:walks` when this change starts, this change adds it and moves the walks already there (question 1). It then also updates `test/build/test_workflows.py` (the calls of parts 1 and 3, the list of `test:breakout`), `test/build/visualScope.test.ts` (it reads the files of `test:walks` too), and the texts that say where the Chromium tests run: the comment above `ci-visual`, `CONTRIBUTING.md` and `docs/how-we-test.md`. If the base has the script, nothing of this is redone.
- `visual-3` allows 12 minutes and took 275 s on `main` (run 51828128037, before any walk). Past 9 minutes, the walk files are shared out between the four visual jobs. The JAR walk can go to any of them, since all four install PlantUML.

**PlantUML in the diagrams shard (walks-diagrams-Q1)**

- `justfile`: `just dev-ci` gets a stage `plantuml`. It does what `just dev-ci` does, then installs the Ubuntu packages `plantuml` and `graphviz` with the code of the `visual` stage: from the cached archives first, from the mirror only when they are not enough. It installs no Playwright Chromium, which this job does not use (rule 4 of `ci.guidelines.md`). The code is shared, not copied, and the `visual` stage behaves as before.
- `ci.yml`, job `acceptance`: for `diagrams` only, the job names the runner image and restores the archives that `visual` saves (`apt-archives-visual-...`), then calls `just dev-ci plantuml`. It never saves that cache, as `visual` is its only writer. The other groups keep `just dev-ci` and install nothing more.
- Two tests ask today for the same set-up steps in several jobs: `test_the_acceptance_job_runs_one_window_job_per_group_within_its_own_budget` (`test/build/test_workflows.py`, against `integration`) and `test_the_perf_step_runs_ci_perf_under_xvfb_and_the_reports_are_uploaded_whatever_happens` (`test/build/test_perf_workflows.py`, `perf` against `acceptance`). They keep that intent: apart from the PlantUML set-up, the steps are still equal. A new assertion says that this set-up is for `diagrams` only. The pull request says why the two assertions change (constitution, section 3).
- The coder checks the path of the JAR on a runner with `dpkg -L plantuml`, in the first heavy run. If it is not `/usr/share/plantuml/plantuml.jar`, both walks take the path found.

### 6. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches": `diagrams` joins the groups with an acceptance file. The section also gives the rule on simulated inputs (see "Decisions"), with the missing engine file as its example (walks-diagrams-Q2), unless another change of the series has written it by then.
- `docs/how-we-test.md`: the line "Groups with acceptance files", what the VSIX window now accepts, and the real JAR. `test/site/howWeTest.test.ts` checks the line.
- `CONTRIBUTING.md`: `STUDIO_PLANTUML_JAR`, beside the other test variables.
- The stage `just dev-ci plantuml` is named where the stages are described: the comment above the recipe in the `justfile`, `AGENTS.md`, `.agents/guidelines/ci.guidelines.md` (rule 4, and the limits of rule 11 when they change) and the comment of `ci.yml` that lists the jobs installing Ubuntu packages.
- SwRS notes that stop being true are corrected. Two are known: `SwRS-MDOKFSTUDIO-DIAG-036` says that no test clicks in a real window, and `SwRS-MDOKFSTUDIO-DIAG-012` that the wait for an open editor has no session test.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the eight StRS does not change. DIAG-001 and DIAG-002 are approved, so a change to their wording would need the owner.

## Where each part runs

| Host | Walks (bench) | JAR walk (bench) | Acceptance |
| --- | --- | --- | --- |
| Windows, developer | run with Chromium | runs when `STUDIO_PLANTUML_JAR` and Java are there, else skipped | `npm run test:acceptance -- --group diagrams` |
| Linux, pull request in the visual scope | `visual-3` | `visual-3`, never skipped | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `visual-3`, never skipped | `acceptance (diagrams)`; the live chart in `integration` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded), a real display (Xvfb stands in) and PlantUML, which `visual-3` and the diagrams shard of `acceptance` install from the Ubuntu package.

**What is proved before the push**: the workflow tests (`test_workflows.py`, `test_perf_workflows.py`), and the JAR walk on a machine with a JAR and Java.

**What only CI can prove**: `just dev-ci plantuml` on a runner, with the archives `visual` cached; the path of the JAR and its drawings in both columns; the installed VSIX under Xvfb; and the time added to `visual-3`, `integration` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live diagrams StRS gives 18 paths, 18 with a `@tests_req` outside `test/integration/` and 18 with an `@accepts_req`. Over all scopes, each of the two gaps is 18 smaller than on the base of the pull request.
- **C2**: the built site shows, on each of the eight use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs every walk of `test/walks/diagrams.test.ts`, none skipped, in the job `visual-3` (or in the visual jobs that share the walks). On Windows locally, only the JAR walk may be skipped, with its message.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed.
- **C5**: a heavy run on the branch is green for `acceptance (diagrams)` and for the `integration` part that runs the live chart. The logs name the 18 walks. The pull request gives the run's link, the measured times and the limits set from them.
- **C6**: both DIAG-003 S1 walks show that the real JAR ran. The log gives the Java command, the path of the JAR, its version, one start per diagram and never more than two at once. The pictures are the JAR's, not those of the built-in engine.
- **C7**: in the VSIX window, the missing-engine step ran on the installed copy: the log gives the path of the deleted file, which is outside the checkout, and `out/bundle/` of the checkout is unchanged.
- **C8**: the DIAG-006 S1 and DIAG-008 S1 walks record no request of the page outside its own files and no policy violation, in both columns. Each recorder is shown to work on a request or a violation made on purpose.
- **C9**: every scenario of the 48 diagram SwRS has a test marker. The pull request has a table of the 31: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected.
- **C10**: `scenarioLiveChart` still makes all its earlier assertions, and the capture `diagrams/r01-live-chart-hover` is still produced.
- **C11**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C12**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. Every visual job stays under 9 of its 12 minutes.
- **C13**: the difference with the base holds no file under `src/`, and no StRS carries `acceptance_exemption: true`.
- **C14**: in the heavy run of C5, the log of `acceptance (diagrams)` shows `just dev-ci plantuml`, the version of the Ubuntu package and the path of its JAR, which is the one the DIAG-003 S1 walk ran. The log of `acceptance (trust-security)` shows no PlantUML install. The workflow tests fail when the PlantUML set-up is removed from the diagrams shard or given to every group. The difference with the base adds no download address and does not touch the constitution.
- **C15**: `test/build/test_workflows.py` and `test/build/visualScope.test.ts` read `package.json` and the `justfile` of the head, and fail when `test:walks` leaves `ci-visual`, when a walk file is in `test:breakout`, or when a file the walks import is missing from `scripts/visual-scope-paths.txt`. `ci.yml` has the same jobs and triggers as the base.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- the JAR of the Ubuntu package cannot draw the diagrams of DIAG-003 S1;
- a page keeps drawing after its engine file was deleted from the installed copy;
- a visual job still goes past three quarters of its limit (9 minutes) once the walks are spread over the four.

## Questions for the Chief of Staff

1. **Which change creates `test:walks`?** The rule of 2026-12-26 puts the walks of the series in `test:walks`, run by `visual-3`. CR-697 goes first, but its specification still puts them in `test:breakout`, run by `visual`.
   - **Recommended:** correct CR-697 before it starts. The 12 others then only add their walk files.
   - Otherwise, the first of the 12 to start makes the move, as section 5 says. Two of them running side by side could both make it and conflict.
   - This does not block the start: section 5 covers both cases.

The two questions of the first version were settled on 2026-12-25 (walks-diagrams-Q1 and Q2, see "Decisions").
