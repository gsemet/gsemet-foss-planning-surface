# Use case walks: the myst area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the ten MyST use cases shows a test under "Tested by" and a test under "Accepted by". Today, of the 16 paths, 13 have no "Tested by" and 15 have no "Accepted by".

The three "Tested by" already there do not run the Studio's host. They are replaced by walks that do.

The change also gives a test to each of the 32 MyST scenarios (SwRS) that no test marks today, corrects markers that name the wrong scenario, and writes the missing steps of one path, MYST-001 S1.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench and the script that runs the walks.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Status region**: the list of warnings and errors that the Studio puts in the preview page.
- **Banner**: the one-line message about `conf.py` warnings at the top of the page.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust`, of the series and of this change. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 16 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver, shown under both columns | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `myst` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | All 16 walks run on the walk bench, since the host renders every one of these documents. |
| Existing partial tests are completed or merged first, SwRS markers kept (Q3) | One real-window test is completed (section 3). New tests fill the gaps. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. |
| A walk may run over a simulated VS Code window, `test/walks/vscodeWindow.ts` (walks-workspace-Q2) | Useful for one path, MYST-004 S1, but not required (section 1). This change does not wait for `strs-walks-workspace`. |
| The walks run by `test:walks`, in the job `visual-3` (Griller) | No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | On the bench, the change of `conf.py` (MYST-004 S1). In real VS Code, that file is changed on the disk, and the undo of MYST-005 S2 is a real key in the text editor. |
| The steps of MYST-001 S1 are written in this change (walks-myst-Q1, Griller) | Section 7 gives the text. It repeats what `SwRS-MDOKFSTUDIO-MYST-001` and `-002` say, and the StRS is `proposed`, not approved. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 10 live StRS, 16 paths, all `proposed`.
- 30 SwRS, all `proposed`, with 160 scenarios. 32 scenarios, on 16 SwRS, have no test marker.
- The e2e group `myst` exists in `test/shared/e2eGroups.ts`, with no acceptance file.
- MYST-001 declares the path S1, "Read a captioned listing", but its "Main paths" section is empty. The path has no step to walk until section 7 writes them.

The tests that already name a path were read against it:

| Path | Test | Verdict |
| --- | --- | --- |
| MYST-008 S2, accepted | `scenarioMystBlocks` (`test/integration/mystBlocksWindow.ts`) | Whole walk. It stays as it is. |
| MYST-002 S2, tested | visual scenarios `myst/v37` to `v40` | Not a walk: each one shows a part of the path, and none reads the warning. |
| MYST-006 S1, tested | visual scenarios `myst/v25` and `v26` | Not a walk: no link is opened. |
| MYST-010 S1, tested | visual scenarios `myst/v20` and `v21` | It shows the result, on a page that the test builds itself. The host never runs. |

The StRS markers of the last three move to bench walks. Their visual scenarios stay, with their assertions and captures. The gallery (`v20`, `v21`) and the toctree (`v25`, `v26`) then have no marker: they take those of the MYST-006 and MYST-014 scenarios they check.

The coder counts again on the base of the pull request. A path or an unmarked scenario added there since is part of this change.

## What changes

### 1. What the walk bench needs

Most walks open a document and read or click the page, which the bench of CR-697 does already. Five things more are needed. Another change of the series may have added one by then: it is reused, not doubled.

| Need | Why |
| --- | --- |
| **A file that changes.** A file written through the bench reaches the session as a change on the disk does. | MYST-004 S1 |
| **The Problems list.** What the Studio publishes at the `Diagnostics` port, by document. | MYST-004 S1 |
| **Documents opened.** What the host was asked to show, at the `Navigation` port. | MYST-006 S1 |
| **The number of document changes**, as a reading. | MYST-005 S2 |
| **The size of the page**, set through Playwright. | MYST-008 S1 |

**The change of `conf.py`.** The watch on `**/conf.py` is made in `src/host-vscode/activation.ts`, above the ports. If the simulated VS Code window is merged when this change starts, the MYST-004 S1 walk uses it and the bench gets nothing for this. If not, the bench forwards the file event to the session as `activation.ts` does. It holds no rule of its own about which preview a `conf.py` governs: that stays in `src/session/`.

### 2. The 16 paths

- **"Tested by"**: `test/walks/myst.test.ts`, one test per path.
- **"Accepted by"**: the file in the last column. "New" is `test/integration/acceptance/myst.acceptance.ts`, a trusted window with the helpers of `support.ts`.
- Both walks of a path use the same fixture, in `test/integration/fixtures/acceptance/myst/`. The texts start from those of `test/visual/fixtures/` where one fits.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page, as the reader sees it: text, position, size, computed style. A class name alone is not enough.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| MYST-001 S1, read a captioned listing | A `{code-block}` has a file name, a caption, a start line of 10 and one emphasized line. The file name is above the code. The caption is a bar joined to the top of the block. The lines are numbered from 10, the right one is emphasized, and the code reads as written. | New |
| MYST-002 S1, a construct only a build resolves | An unknown directive has arguments and a body, with text after it. A muted placeholder shows its name, its arguments and its body. The status region lists the warning with its line, the render is a success, and the text after it is shown. | New |
| MYST-002 S2, a fence the parser cannot build | A `{table}` has no body, and a `{list-table}` is left open before a heading. The first shows its own lines as a code block. The second shows only its opening line, and the status region lists a warning on that line. The heading and the text after it are shown. | New |
| MYST-003 S1, a formula | `$...$`, `$$...$$`, a `{math}` role and a `{math}` directive. Each is typeset, the KaTeX fonts of the bundle are loaded, and the page requests nothing outside its own files. | New |
| MYST-004 S1, missing extensions are reported | A document uses `:::` twice, and its `conf.py` does not enable `colon_fence`. The status region lists one warning, at the first use. The Problems list has it, as a warning on that whole line. Enable the extension in `conf.py`: the preview renders again and the warning is gone from both. Take it out again: it is back in both. | `mystDiagnostics.test.ts` |
| MYST-004 S2, the banner | A document uses two extensions that its `conf.py` does not enable. The render is a success. One banner says "2 MyST syntax warnings from conf.py", on one line, with an Open Problems button and a Close button. | New |
| MYST-005 S1, reference a label | A label is before a paragraph, with a `{ref}` to it further down. A faint anchor icon is in the left margin, and the paragraph starts where an unlabelled one does. The reference is a link with its text. Click it: the labelled paragraph is in view. | New |
| MYST-005 S2, rename a label | In edit mode, click the anchor icon: "Rename label" opens with the name selected. Type a new name and press Enter. Only the text of the label's line changes, in one document change, and the field says that the references still use the old name. In VS Code, one undo in the text editor brings the old name back. | New |
| MYST-006 S1, a table of contents | A `{toctree}` names three documents: one with a title given, one with a heading, one with neither. The links show the title, the heading and the file name. Click one: that document opens. In VS Code, the preview then shows it. | New |
| MYST-007 S1, an admonition | A note holds a tip. The note is a panel with its title, colour, badge and body, the bold text of the body in bold. The tip is a panel inside it, with its own title and another colour. | New |
| MYST-007 S2, a pasted context tag | `<context>` and `</context>` are alone on their lines, around Markdown. One panel, titled with the tag, holds the text, its bold and its list rendered. | New |
| MYST-008 S1, a grid of cards | `{grid} 1 1 2 2` has cards with a header, a title, a body and a footer. In a wide pane the cards are in two columns, in a narrow one in one column, with no sideways scroll. Each card shows its four parts, in that order. | New |
| MYST-008 S2, tabs | Three tabs, the second one selected. The bar shows the three titles, and only the second panel is shown. Click the third tab: it is selected, and only its panel is shown. | Already accepted |
| MYST-009 S1, a figure | A `{figure}` with an alternative text, a name, a caption, `:width: 50%` and `:align: center`. The image is decoded, half as wide as the column and centred. It has its alternative text, its caption and its id. | New |
| MYST-009 S2, a table | A `{list-table}`, a `{csv-table}`, a `{table}` and a raw HTML table with a cell over two rows. All four are tables with the same borders and header style, with the cells of the source, and the merged cell covers two rows. | New |
| MYST-010 S1, text constructs | A definition list and the roles `sub`, `sup`, `abbr` and `kbd`. The definition is set under its term. The subscript is lower and the superscript higher than the line. The abbreviation has its expansion as a tooltip, and the key looks like one. | New |

Notes for the coder:

- **`conf.py` beside the document (MYST-004).** `withFixturePreview` copies the fixtures into a disposable folder, so a `conf.py` copied with the document governs it. No `conf.py` of the repository changes.
- **The pane width (MYST-008 S1).** The columns follow the width of the preview, with steps at 480, 640 and 800 px. In VS Code, the walk maximises the preview for the wide pane, as `scenarioMystBlocks` does, and puts it back at the end. The walk reads the width of the pane before it counts the columns.
- **No request (MYST-003 S1).** In VS Code, the only addresses allowed are the local ones of the webview, which VS Code serves from the disk. Each recorder is shown to work on a request made on purpose.
- **An unknown directive (MYST-002 S1).** The name must be one that no plug-in of the Studio takes, such as an `autoclass`.

### 3. The existing tests

**One is completed into a walk.** `run` of `test/integration/mystDiagnostics.test.ts`: its part from the first render to the return of the entry becomes a function with the marker of MYST-004 S1. That function also reads the status region of the page. A second `:::` block goes in `test/integration/fixtures/mystconf/doc.md`, so that "one warning per extension" is really checked. The test keeps its SwRS markers and its assertions. Its end closes the preview by a test hook: that part stays outside the marked function.

**These cannot become walks in place.** They stay, with their markers.

| Test | Why |
| --- | --- |
| `test/integration/labelRename.test.ts` | It posts the rename message itself. |
| `scenarioLabelRenameAboveTable` (`test/integration/realInput/labelRenameAboveTable.ts`) | It checks the place of the field over a table and, on purpose, renames nothing. |
| `test/integration/projectFeatures.test.ts`, `trusted-suite.ts` | They read the HTML the host sends, not the page. |
| `test/integration/gridCardEditorBlur.test.ts` | It checks how a card's editor closes, not the layout. |
| The tests of `test/core/`, `test/page/`, `test/session/` and `test/visual/` | They run the host or the page, never both. |

### 4. The 32 scenarios with no test marker

The coder reads the test against the scenario, completes it if a row is missing, and adds the marker. "To write" means that no test was found for that part.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| MYST-001 S2, S4 | To write, beside `test/core/render/codeCaptionInlineOption.test.ts`. The notes name `mystFeatures.test.ts`, which does not check them. |
| MYST-002 S3 | To write, in the same place, for the same reason |
| MYST-003 S2 | `test/core/directives/registry.test.ts` for the name; the rendered panel is to write |
| MYST-003 S7 | `mystFeatures.test.ts` (line 647), `test/core/preview/previewStyles.test.ts` (line 354) |
| MYST-004 S1 | `mystFeatures.test.ts` (line 376); the warning around a note is to write |
| MYST-005 S5 | `mystFeatures.test.ts` (line 1263); the upper-case and dotted tags are to write |
| MYST-005 S7 | `test/core/render/contextTagSplit.test.ts`, "a GitHub alert inside"; the rendered alert is to write |
| MYST-006 S4 | `test/core/render/renderReq.myst.requirements.test.ts` (line 101) |
| MYST-009 S2 | `mystFeatures.test.ts` (lines 90 and 1365); a figure with no body is to write |
| MYST-009 S4, S5 | `test/core/render/mystPaletteRendering.test.ts` (lines 182 to 200), `test/security/html-policy.test.ts` (line 417) |
| MYST-009 S6 | Visual scenarios `figure-anchors-*`; the width after a content update is to write |
| MYST-010 S3, S4 | `mystPaletteRendering.test.ts` (lines 212, 258 and 362) |
| MYST-011 S4 | `test/page/modules/labelRename.test.ts` (lines 155 and 172) |
| MYST-011 S9, S10 | The same file (lines 198 and 208), and `renderReq.labelRename.requirements.test.ts` beside it (lines 93 and 112) |
| MYST-012 S5 | `test/session/renderReq.labelRename.requirements.test.ts`; the answer to a successful rename is to write |
| MYST-012 S6 | `test/core/protocol/pageToHost.test.ts` (line 147) |
| MYST-015 S1 | `mystFeatures.test.ts` (line 785), visual scenarios `myst/v27` and `v28` |
| MYST-015 S6, S7 | `mystFeatures.test.ts` (lines 711 and 993); a raw HTML table written in the directive, and a `{csv-table}` with no header, are to write |
| MYST-016 S6 | `test/core/myst/confParser.test.ts` (line 45); the CRLF and `u` prefix rows are to write |
| MYST-017 S2 | `test/core/render/mystSyntaxDetect.test.ts` (line 41) |
| MYST-017 S4 | `test/core/render/renderPipeline.test.ts` (line 99), `test/page/modules/warningBanner.test.ts` (line 49) |
| MYST-018 S1, S4 | `test/integration/mystDiagnostics.test.ts` |
| MYST-018 S2 | To write, in `test/session/`, for the `DiagnosticsController`. The notes say that the integration test checks it; it does not. |
| MYST-019 S3 | `test/core/preview/previewStylesGutter.test.ts` (line 105), visual scenarios `myst/v29` to `v33` |
| MYST-019 S5 | `pageToHost.test.ts` (line 584), `test/session/trustReq.requirements.test.ts` (line 254) |
| MYST-024 S4 | `test/core/render/cardsTabs.test.ts` (line 101); the empty card and the limit of 8 names are to write |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.
- A test file has at most 1,500 lines. `mystFeatures.test.ts` has 1,497, so new tests go in a file beside it.

### 5. Marker repairs

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 30 MyST SwRS against its test, and moves a marker that names the wrong scenario. A scenario that loses its only test this way gets one. The pull request lists the corrections. These were already seen:

| Marker today | What the test checks |
| --- | --- |
| `confParser.test.ts:44`, MYST-016 S3 | The forms of a list: S6 |
| `renderReq.myst.requirements.test.ts:43` and `:53`, MYST-014 S1 and S2 | The 500 entries and the reversed order: S3 |
| `renderReq.labelRename.requirements.test.ts:91` (page), MYST-011 S1 and S3 | A host that does not answer: S10 |
| `labelRename.test.ts:239`, MYST-011 S1 | The room above the icon: S2 |
| `mystFeatures.test.ts:1261`, MYST-005 S1 and S6 | Tags that are never grouped: S5 |
| `warningBanner.test.ts:47`, MYST-017 S3 and S5 | The wording and code of the list: S4 |
| `previewStylesGutter.test.ts:102`, MYST-019 S1 and S7 | The room the banner leaves: S3 |
| `pageToHost.test.ts:582`, MYST-019 S7 | The accepted messages: S5 |
| `mystBlocksWindow.ts`, MYST-024 S2 (a grid card) | A card on its own: S1 |

### 6. CI wiring

- **The walks**: CR-697 makes `test:walks`, which runs every file of `test/walks/` in `visual-3`. This change only adds its file.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573). Past 9 minutes, the walk files are spread over the four visual jobs, each file in one job only. The limit is not raised.
- **The acceptance**: in `.github/workflows/ci.yml`, the matrix of `acceptance` gains `myst`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The `acceptance` job allows 5 minutes and its test step 3, set from the trust shard alone. If another change of the series has not set them again by then, the branch uses 30 and 20 for its first heavy run. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- No job and no trigger is added.

### 7. Requirements and documentation

- `StRS-MDOKFSTUDIO-MYST-001`: its empty "Main paths" section gets the text below, before the generated Links block (walks-myst-Q1). Nothing else of this StRS changes by hand: its `scenarios:` already declares S1 with this title. The text of the other nine StRS does not change.

  ```markdown
  #### Path S1: Read a captioned listing

  1. A document holds a MyST code directive with a file name, a caption, a start line and emphasized lines
     - SwRS-MDOKFSTUDIO-MYST-001: the page shows the file name above the code and the caption as a title bar joined to the block
     - Option SwRS-MDOKFSTUDIO-MYST-001 (refusal): without a file name option, no file name line is shown
  2. The listing shows its file name and its caption
     - SwRS-MDOKFSTUDIO-MYST-002: the page numbers the lines from the start value and emphasizes the listed lines
     - Option SwRS-MDOKFSTUDIO-MYST-002 (refusal): an invalid option value falls back
  3. The code is shown literally, numbered and emphasized
  ```

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add `myst`. `test/site/howWeTest.test.ts` checks the second.
- SwRS notes that stop being true, or are not true today, are corrected. Known ones: MYST-001 and MYST-002 (tests that do not exist), MYST-016 ("untested" rows), MYST-018 (the clamped line, and "no unit test").
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

## Where each part runs

| Host | Bench walks | New acceptance file | Completed `mystDiagnostics` test |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group myst` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (myst)` | `integration` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the new acceptance file under Xvfb, and the time added to `visual-3`, `integration` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths: citations, dropdowns, formulas that fail, missing documents, tab keys and Restricted Mode among them.
- `scripts/check_main_paths.py`, which accepts an empty "Main paths" section. `StRS-MDOKFSTUDIO-MDEXT-001` has the same gap; it belongs to `strs-walks-markdown-extensions`.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live MyST StRS gives 16 paths, 16 with a `@tests_req` in `test/walks/` and 16 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 13 fewer than on the base of the pull request, and paths without "Accepted by" 15 fewer.
- **C2**: the built site shows, on each of the ten use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 16 MyST walks, none skipped, on Windows locally and in the job `visual-3`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in each of `src/core/myst/confLocator.ts`, `src/session/features/diagnostics.ts`, and `labelRename.ts`, `tabs.ts` and `warningBanner.ts` of `src/page/modules/`.
- **C5**: no walk, in either column, posts a page message, sets a hook, or calls a controller or a session. The pull request gives the search that shows it.
- **C6**: both MYST-003 S1 walks record no request of the page outside its own files, and name the KaTeX fonts that were loaded. Each recorder is shown to work on a request made on purpose.
- **C7**: both MYST-004 S1 walks show the warning leave and come back after a change of `conf.py`, with no command and no reopening. `git status` shows no change in `test/integration/fixtures/mystconf/` after the run.
- **C8**: both MYST-005 S2 walks compare the whole document before and after: only the label's line differs. The bench walk counts one document change. The acceptance gets the first text back with one undo.
- **C9**: a heavy run on the branch is green for `acceptance (myst)` and the three parts of `integration`. The logs name the 14 new acceptances of the new file and the completed test. The pull request gives the run's link, the measured times and the limits set from them.
- **C10**: `mystDiagnostics.test.ts` still makes all its earlier assertions. `scenarioMystBlocks` changes by its MYST-024 marker only. The captures `myst/v20`, `v21`, `v25`, `v26` and `v37` to `v40` are still produced.
- **C11**: every scenario of the 30 MyST SwRS has a test marker. The pull request has a table of the 32: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected, those of section 5 included.
- **C12**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C13**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C14**: the difference with the base holds no file under `src/`, no text change in a StRS other than MYST-001, and no StRS with `acceptance_exemption: true`.
- **C15**: the "Main paths" of MYST-001 holds the text of section 7, with one `#### Path S1` under the declared title. Its use case page shows the three steps. `just requirements-lint` passes, and its `main paths:` line counts the 4 citations this text adds.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a scenario of section 4 says something the product does not do;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

None. The one question of the first version is answered (walks-myst-Q1, see "Decisions").
