# Use case walks: the markdown-extensions area, Tested by and Accepted by

## Goal

On the published requirements site, both use cases of the markdown-extensions area show a test under "Tested by" and a test under "Accepted by". They are the Studio's own additions to Markdown: bold alert markers and coloured spans (MDEXT-001), and radio choices (MDEXT-002).

Today neither of the 2 paths has a "Tested by", and MDEXT-001 has no "Accepted by".

The change also gives a test to the 5 scenarios (SwRS) of the area that no test marks, corrects markers that name the wrong scenario, and writes the missing steps of MDEXT-001 S1.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench and the script that runs the walks.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Bold alert marker**: a block quote whose first line is only `**Note**`, `**Important**` or `**Warning**`.
- **Radio choice**: consecutive list items that start with `( )` or `(x)`.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust`, of the series and of this change. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 2 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver, shown under both columns | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `markdown-extensions` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | Both walks run on the walk bench. |
| Existing partial tests are completed or merged first, SwRS markers kept (Q3) | The radio acceptance is already whole and stays. No existing test can be completed for the other three walks (section 2). |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. |
| A walk may run over a simulated VS Code window, built by `strs-walks-workspace` (walks-workspace-Q2) | Allowed, not needed. This change does not wait for `strs-walks-workspace`. |
| The walks run by `test:walks`, in the job `visual-3` (Griller) | No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | Neither bench walk needs one. The undo in the text editor is made for real by the radio acceptance. |
| The steps of MDEXT-001 S1 are written in this change, from what its SwRS already say (Griller) | Section 5 gives the text. This StRS is approved, so the text waits for the owner's agreement (question 1). |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

| Path (`StRS-MDOKFSTUDIO-...`) | StRS | Tested by | Accepted by |
| --- | --- | --- | --- |
| MDEXT-001 S1, legacy bold alert markers and coloured spans | approved | to write | to write |
| MDEXT-002 S1, choose a radio option | proposed | to write | `test/integration/radioChoice.test.ts` |

- MDEXT-001 declares its path S1, but its "Main paths" section is empty. The path has no step to walk until section 5 writes them.
- The radio acceptance was read against its path. It makes every step with a real mouse, checks that two source lines change, and undoes the choice with one real undo. It is a whole walk.
- 6 SwRS, all `proposed`, with 22 scenarios. 5 have no test marker: MDEXT-002 S2 to S5, and MDEXT-004 S3.
- The e2e group `gfm` of `test/shared/e2eGroups.ts` covers alerts and colour spans. It has no acceptance file.

The coder counts again on the base of the pull request. A path or an unmarked scenario added there since is part of this change.

## What changes

### 1. The walks

- **"Tested by"**: `test/walks/markdown-extensions.test.ts`, one test per path.
- **"Accepted by"** for MDEXT-001 S1: `test/integration/acceptance/gfm.acceptance.ts`, a trusted window, with the helpers of `support.ts`. `strs-walks-gfm` works in the same e2e group: if the file exists when this change starts, the walk is added to it.
- Both walks of MDEXT-001 S1 use the same new fixture, `test/integration/fixtures/acceptance/gfm/bold-alerts-and-colours.md`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page as the reader sees it: text, computed style, position. A class name or a data attribute alone is not enough.

#### MDEXT-001 S1, legacy bold alert markers and coloured spans (bench and real VS Code)

The fixture holds:

- three block quotes, one per marker, `> **Note**`, `> **Important**` and `> **Warning**`, each with a line of text under it;
- a span with a safe text colour and a safe background;
- a span with a safe text colour and unsafe declarations beside it: a `background` that loads a `url()` of `example.invalid`, and `position: fixed`.

The walk opens the document and checks that:

1. each quote is a panel with the title of its type (Note, Important, Warning) and its line of text as body. The three panels have three different accent colours, and the marker is not repeated in the body;
2. the first span has exactly the colour and the background written, in computed style;
3. the second span has its safe colour and its text, no background image, and a normal position in the text;
4. the page requested nothing from `example.invalid`. The recorder is shown to work on a request made on purpose.

#### MDEXT-002 S1, choose a radio option (bench)

The document is the plan of `radioChoice.test.ts`: a paragraph, then three options, the first one selected. The walk:

1. opens the document. The page shows one group of three round controls, the first one selected, and no `( )` or `(x)` in the text of the options;
2. clicks the third control with the mouse;
3. checks the document in memory: `( )` on the first option, `(x)` on the third, every other character the same. The host made one edit, asked as an undo step of its own;
4. waits for the page to show the render of the new text: the third option is the only one selected, it has the focus, and no block editor is open.

The memory host has no undo history. The bench walk therefore checks the single edit, and the acceptance keeps the real undo.

### 2. The existing tests

`test/integration/radioChoice.test.ts` keeps its `@accepts_req` and all its assertions. Only SwRS markers are added (section 4).

These cannot become walks in place. They stay, with their markers as corrected in section 4.

| Test | Why |
| --- | --- |
| `test/page/runtimeRadioGroups.test.ts` | A script plays the page and the host's answers. |
| `test/session/radioChoice.test.ts`, `test/host-vscode/documents.test.ts` | They run the host without a page. |
| `test/core/`, `test/security/`, `test/page/modules/spanColors.test.ts` | They read the rendered HTML, or one function. |
| Visual scenarios `gfm/v07`, `v08`, `v10` to `v13` | The page is built by the test: the host never runs. |

No real-window test uses a bold alert marker or a coloured span today, so the acceptance of MDEXT-001 S1 is new.

### 3. The scenarios with no test marker

The coder reads the test against the scenario, completes it if a row is missing, and adds the marker. "To write" means that no test was found for that part.

| Scenario (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| MDEXT-002 S2, line and column counting | `test/core/render/checkboxRendering.test.ts`, "CRLF documents keep exact columns"; `test/core/render/checkboxMarkers.test.ts`, the first test, for mixed line endings. The row on a character of two UTF-16 units is to write. |
| MDEXT-002 S3, markers that stay literal | `checkboxMarkers.test.ts:35` and `checkboxRendering.test.ts`, "markers stay literal in code, math..." The row on directive arguments is to write. |
| MDEXT-002 S4, a defined `[x]` label | `checkboxMarkers.test.ts`, "a defined [x] reference label..." It reads the prepared source only: the rendered link and checkbox are to write. |
| MDEXT-002 S5, the sanitized page keeps the boxes | `checkboxRendering.test.ts`, "the webview sanitizer keeps checkbox inputs..." The unchecked box is to write. |
| MDEXT-004 S3, the diagnostic | `test/security/html-policy.test.ts:463`, which checks both rows, and the end of `test/core/render/mystFeatures.test.ts:963` |

One scenario has a marker but no test for a part of it: MDEXT-001 S1 says that the marker works "in any case". A test with `**note**` and `**WARNING**` is written in `test/core/render/alertTitle.test.ts`.

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.
- A test file has at most 1,500 lines. `mystFeatures.test.ts` has 1,497: it takes markers only.

### 4. Marker repairs

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 6 SwRS against its test, and moves a marker that names the wrong scenario. A scenario that loses its only test this way gets one. The pull request lists the corrections. These were already seen:

| Marker today | What the test checks |
| --- | --- |
| `checkboxMarkers.test.ts:34`, MDEXT-002 S1 | Markers that stay literal: S3. S1 then goes to the first test of `checkboxRendering.test.ts` (lists, table cells, frontmatter). |
| `documents.test.ts:74`, MDEXT-003 S1 | Edits of plain text, with no checkbox and no table. S1 goes to the table cell step of `test/integration/checkboxToggle.test.ts`, which clicks the box in edit mode and checks that no editor opens. |
| `documents.test.ts:75`, MDEXT-006 S3 | One undo step: S1 |
| `mystFeatures.test.ts:961`, MDEXT-004 S1 and S4 | Kept colours, a removed one and its diagnostic: S1, S2 and S3 |
| `mystPaletteRendering.test.ts:423`, MDEXT-004 S4 and S5 | Kept and removed colours: S1 and S2 |
| `html-policy.test.ts:462`, MDEXT-004 S1 only | Also the removed values and the diagnostic: S2 and S3 |
| `test/core/security/spanColors.test.ts:20`, `:33` and `:47`, MDEXT-004 S4 | The colour grammar, which runs no page: S1 for the accepted values, S2 for the refused ones and the space form |
| `test/page/modules/spanColors.test.ts:16`, MDEXT-004 S2 | The page applies valid colours: S4. S5 stays. |
| `radioGroups.test.ts:66`, `:76`, `:89`, `:101`, `:117`, `:126` and `:138`, MDEXT-005 S1 | Which items form a group: S2 |
| `radioGroups.test.ts:102` and `:118`, MDEXT-005 S3 | Nothing is sanitized there: the marker goes. |
| `html-policy.test.ts:329`, MDEXT-005 S1 | A block that keeps its `tabindex`: S3, already marked |
| `runtimeRadioGroups.test.ts:229`, MDEXT-005 S1 | The focus after a choice: MDEXT-006 S2, already marked |
| `radioSelect.test.ts:30`, MDEXT-006 S2 | A choice that moves the `x`: S1, already marked |
| `radioSelect.test.ts:48` and `runtimeRadioGroups.test.ts:90`, MDEXT-006 S1 | Two selected options: S2 |
| `runtimeRadioGroups.test.ts:80`, MDEXT-006 S1 | A click on the selected option: S2, already marked |
| `runtimeRadioGroups.test.ts:272`, MDEXT-006 S2 | An open editor: S3, already marked |
| `test/session/radioChoice.test.ts:76`, MDEXT-006 S3 | A choice applied as one undo step: S1 |
| `test/session/radioChoice.test.ts:88` and `:89`, MDEXT-006 S1 and S3 | The selected option writes nothing: S2 |

Two tests check a scenario and have no marker:

- "a content patch while no option has the focus" (`runtimeRadioGroups.test.ts`): MDEXT-006 S2;
- "a radio marker starts a list item..." (`radioSelect.test.ts`): MDEXT-005 S2.

In `test/integration/radioChoice.test.ts`, `choices` gets MDEXT-006 S1 and S2, which it checks. The S3 marker stays on `run`.

The marker of `radioGroups.test.ts:35` (MDEXT-005 S1) does not move: the home page of the requirements site shows this requirement as its example (`report_example` in `requirements/config.yml`).

### 5. Requirements and documentation

**`StRS-MDOKFSTUDIO-MDEXT-001`, "Main paths".** The empty section gets this text, before the generated Links block. Its `scenarios:` already declares S1 with this title. Nothing else of this StRS is written by hand, except the approval below.

```markdown
#### Path S1: Legacy bold alert markers and coloured spans

1. A document holds a block quote that starts with a bold Note, Important or Warning marker alone on its line, and a coloured span
   - SwRS-MDOKFSTUDIO-MDEXT-001: the page shows the block quote as an admonition of the marker's type, with the quoted lines as its body
   - Option SwRS-MDOKFSTUDIO-MDEXT-001 (refusal): a marker followed by more text on its line stays in a plain block quote
2. The block quote is shown as an admonition
   - SwRS-MDOKFSTUDIO-MDEXT-004: the page gives the span its safe colours and nothing else of its style
   - Option SwRS-MDOKFSTUDIO-MDEXT-004 (refusal): a span with no safe colour keeps its text, uncoloured
3. The coloured text is shown in its safe colours only
```

**The approval.** This StRS is approved, and its paths are its scenarios. The project's rule asks for the owner's agreement before they change ("Approved requirements" in `requirements/guidelines/project.guidelines.md`). It was applied to one option line of `StRS-MDOKFSTUDIO-GFM-003` on 2026-12-18. Once the owner agrees (question 1):

- `approved_by` stays the owner's address, and `approved_at` takes the date and time of the change, with its UTC offset;
- the pull request lists the StRS under "Approved requirements changed", with the text before and after, and asks for the owner's review;
- the log entry names the agreement.

**Other texts.**

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add `gfm`, if `strs-walks-gfm` has not. `test/site/howWeTest.test.ts` checks the second.
- SwRS notes that are not true, or stop being true, are corrected. Known ones: MDEXT-003 (it names `documents.test.ts` for the toggle, and not `checkboxToggle.test.ts`) and MDEXT-004 (the title it quotes for the test of `html-policy.test.ts`).
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of `StRS-MDOKFSTUDIO-MDEXT-002` does not change.

### 6. CI wiring

- **The walks**: CR-697 makes `test:walks`, which runs every file of `test/walks/` in `visual-3`. This change only adds its file.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573). Past 9 minutes, the walk files are spread over the four visual jobs, each file in one job only. The limit is not raised.
- **The acceptance**: in `.github/workflows/ci.yml`, the matrix of `acceptance` gains `gfm`, in the order of `e2eGroups.ts`, if `strs-walks-gfm` has not added it. `test/build/test_workflows.py` checks it.
- The `acceptance` job allows 5 minutes and its test step 3, set from the trust shard alone. If another change of the series has not set them again by then, they are checked against the first heavy run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- No job and no trigger is added.

## Where each part runs

| Host | Bench walks | MDEXT-001 acceptance | Radio acceptance, checkbox test |
| --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group gfm` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (gfm)` | `integration` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the new acceptance under Xvfb, and the time added to `visual-3` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths. The use case on ticking a checkbox (`StRS-MDOKFSTUDIO-EDIT-001`) belongs to `strs-walks-editing`; only the markers of MDEXT-002 and MDEXT-003 are handled here.
- `scripts/check_main_paths.py`, which accepts an empty "Main paths" section: filed as `check-main-paths-accepts-an-empty-section`.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live markdown-extensions StRS gives 2 paths, 2 with a `@tests_req` in `test/walks/` and 2 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 2 fewer than on the base of the pull request, and paths without "Accepted by" 1 fewer.
- **C2**: the built site shows, on both use case pages, at least one file under "Tested by" and one under "Accepted by" for the path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs both walks, none skipped, on Windows locally and in the job `visual-3` (or in the visual job that has the file).
- **C4**: each bench walk fails when its path is broken. For each break the pull request names the temporary change in `src/` and the assertion that failed; the breaks are not committed. There is at least one in each of `src/core/render/mystGithubAlerts.ts`, `src/core/security/html-sanitizer.ts` (an unsafe declaration kept), `src/page/modules/spanColors.ts`, `src/page/features/checkboxes.ts` and `src/session/features/sourceEdits.ts`.
- **C5**: no walk, in either column, posts a page message, sets a hook, or calls a controller or a session. The pull request gives the search that shows it.
- **C6**: both MDEXT-001 S1 walks print the computed colours of the two spans, and record no request to `example.invalid`. Each recorder is shown to work on a request made on purpose.
- **C7**: the MDEXT-002 S1 bench walk compares the whole document before and after: two characters differ, on two lines, in one edit.
- **C8**: a heavy run on the branch is green for `acceptance (gfm)` and for the three parts of `integration`. The logs name the MDEXT-001 acceptance and the radio choice steps. The pull request gives the run's link and the measured times.
- **C9**: a screenshot of the preview from that run shows the three panels and the two coloured spans. It shows no user name and no home folder.
- **C10**: `radioChoice.test.ts` and `checkboxToggle.test.ts` change by their markers only, and the captures `gfm/r01` to `r04` are still produced.
- **C11**: every scenario of the 6 SwRS has a test marker. The pull request has a table of the 5 of section 3: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected, those of section 4 included.
- **C12**: a test shows `**note**` and `**WARNING**` rendered as panels of their type.
- **C13**: the "Main paths" of MDEXT-001 holds the text the owner agreed to. Its use case page shows the three steps. `just requirements-lint` passes, and its `main paths:` line counts the 4 citations this text adds.
- **C14**: the owner's agreement is recorded in `02-answers.md`, with its date. The pull request lists MDEXT-001 under "Approved requirements changed", and `approved_at` is the time of the change.
- **C15**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C16**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C17**: the difference with the base holds no file under `src/`, no text change in a StRS other than MDEXT-001, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a scenario of section 3 says something the product does not do;
- the bench walk of MDEXT-001 S1 passes and its acceptance fails, or the reverse;
- `02-answers.md` holds no agreement of the owner to the text of section 5 when the StRS is to be edited;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

1. **Does the owner agree to the steps of section 5 being added to `StRS-MDOKFSTUDIO-MDEXT-001`, which is approved?** The answers ask for this text. They take the case from `strs-walks-myst`, where the Griller could say yes alone because that StRS is only `proposed`. This one was approved by the owner on 2026-12-16, and a change to its paths needs their agreement.
   - **Recommended:** yes. The steps repeat what its two SwRS already say. The statement, the user need and the rationale do not change, and the approval takes the date of the change.
   - Otherwise: the section stays empty and the two walks of MDEXT-001 S1 wait, as the path has no agreed step to follow. The goal is then met for MDEXT-002 only.
   - Everything else in this specification can start without the answer.
