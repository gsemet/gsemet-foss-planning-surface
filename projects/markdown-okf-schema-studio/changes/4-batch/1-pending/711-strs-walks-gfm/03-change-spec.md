# Use case walks: the gfm area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the three GitHub Flavored Markdown use cases shows a test under "Tested by" and a test under "Accepted by". Today, of the 5 paths, 4 have no "Tested by" and none has an "Accepted by".

The one "Tested by" already there does not run the Studio's host. A walk that does replaces it.

The change also gives a test to each of the 25 GFM scenarios (SwRS) that no test marks today, and corrects markers that name the wrong scenario.

The product does not change: nothing under `src/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench, the script that runs the walks, and one walk that this change completes.

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust` and of the series. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 5 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver, shown under both columns | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `gfm` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | All 5 walks run on the walk bench. |
| Existing partial tests are completed or merged first, SwRS markers kept (Q3) | The copy path completes two trust walks (section 2). New walks fill the gaps only. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used: the product of these use cases is the editor. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | None is needed. |
| A walk may run over a simulated VS Code window, `test/walks/vscodeWindow.ts` (walks-workspace-Q2) | Allowed, not needed. This change does not wait for `strs-walks-workspace`. |
| The walks run by `test:walks`, in the job `visual-3`, not in `test:breakout` of `visual` (Griller) | No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | None is needed: each walk opens a document and acts in the page. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 3 live StRS, 5 paths. GFM-003 is approved, the other two are `proposed`.
- 18 live SwRS, all `proposed`, with 103 scenarios. 25 scenarios, on 13 SwRS, have no test marker.
- The e2e groups `code-blocks` and `gfm` exist in `test/shared/e2eGroups.ts`, with no acceptance file.

Two existing tests matter for the paths:

| Test | Verdict |
| --- | --- |
| Visual scenarios `gfm/v02` to `v04` (`test/visual/scenarioDefinitions2.ts`), marked "Tested by" for GFM-003 S1 | Not a walk. They show the result, on a page that the test builds itself. The host never runs. |
| `sendsAPageMessageToItsHandler` (`test/integration/acceptance/trust-security.acceptance.ts`), accepted for TRUST-004 S1 | Nearly the whole path GFM-002 S1: the pointer over a code block, the button, the click, the clipboard and "Copied". |

The coder counts again on the base of the pull request. A path or an unmarked scenario added there since is part of this change.

## What changes

### 1. The 5 walks

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Tested by, in `test/walks/` | Accepted by, in `test/integration/acceptance/` |
| --- | --- | --- | --- |
| GFM-001 S1, read highlighted code | A `python` fence of several lines has a keyword, a string, a number and a comment. In the page, the four have four different colours, and none has the colour of plain code. The lines are numbered from 1, and the text of the block is the source text, with no number in it. | `gfm.test.ts` | `code-blocks.acceptance.ts` |
| GFM-001 S2, review a diff | A `diff` fence has a `+` line, a `-` line and a context line. The first is marked as an addition, the second as a deletion, each with its own tint and edge; the third is not marked. The `+` and `-` are still in the text. The panel is as wide as the column, with square corners and no border. | `gfm.test.ts` | `code-blocks.acceptance.ts` |
| GFM-002 S1, copy a code sample | See section 2. | `trust.test.ts`, completed | `trust-security.acceptance.ts`, completed |
| GFM-003 S1, paste a link and a table | Prose holds a bare `https://` address and a Markdown link to the same address. Both are links with the same target and the same attributes. The prose also has `~~struck~~` text, a footnote, and a pipe table with a left, a centred and a right column. The text is struck through, the footnote reference leads to the footnote text, and each column has its alignment. | `gfm.test.ts` | `gfm.acceptance.ts` |
| GFM-003 S2, alerts and raw HTML tables | A quote starts with `[!NOTE]`. It is a panel titled "Note", with its body, and no plain quote is left. A raw HTML table has a cell over two columns, a cell over two rows, and a cell with a text and a background colour. The cells cover what the source says, and the colours are those of the source. | `gfm.test.ts` | `gfm.acceptance.ts` |

Rules for both columns:

- A result is read in the page, as the reader sees it: text, position, size, computed style. A class name alone is not enough.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- Both walks of a path use the same fixture, in `test/integration/fixtures/acceptance/code-blocks/` or `gfm/`. The texts start from those of `test/visual/fixtures/` (`37-gfm-gallery.md`, `06-syntax-highlighting.md`) where they fit.
- The acceptance files are new. They run in a trusted window, with the helpers of `support.ts`.

Notes for the coder:

- **Two acceptance files.** The files are named after the e2e groups, and `code-blocks` and `gfm` are the groups CR-505 gave these use cases.
- **Line numbers.** They are generated content (`::before`), so the walk reads the computed style of that pseudo-element.
- **The bare address (GFM-003 S1).** On the bench, the walk also clicks the link and reads the address the host was asked to open. In VS Code it does not click, since that would open the browser of the machine; the comparison with the written link is the check there.

The bench of CR-697 already offers what these walks need: an opened document, the page, the clipboard and the links opened. If something is missing, it is added to `test/walks/bench.ts` as an option that the other walks do not see.

### 2. The copy path completes two trust walks

The walk of TRUST-004 S1 already makes the user's acts of GFM-002 S1, on the bench and in VS Code. Both tests are completed in place, and take the marker of GFM-002 S1 beside their own. They keep their assertions.

Each one gains:

- before the click, the button is in the top-right corner of the block and reads "Copy code";
- the text on the clipboard is the code of the fence and nothing else, line numbers excluded;
- the second way the step names, the keyboard. The pointer leaves the block and the button goes away. Tab moves the focus to the block: the button is shown again. The clipboard is emptied, then one more Tab and Enter: the code is on the clipboard and the button reads "Copied".

The fixture stays `trust-security/copy-code.md`: a two-line block, so it is numbered.

If the base has no TRUST-004 S1 walk on the bench, this change writes the GFM-002 S1 walk in `gfm.test.ts`.

### 3. The marker of the GFM gallery

The marker `StRS-MDOKFSTUDIO-GFM-003#S1` leaves the visual scenarios `gfm/v02` to `v04`. The scenarios stay, with their assertions and captures. Each assertion of `GFM_GALLERY_ASSERTIONS` (`test/visual/scenarioAssertions.ts`) takes the SwRS scenario it checks, when it checks one: the alert titles, the struck text, the footnotes, the aligned table and the autolink.

### 4. The 25 scenarios with no test marker

The coder reads the test against the scenario, completes it if a row is missing, and adds the marker. "To write" means that no test was found for that part.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| GFM-001 S1 | `test/core/preview/previewStyles.test.ts` (line 16) for the variables; the size at 120 percent and the table cell are to write |
| GFM-002 S3 | To write. The notes name the test "K1", which does not check it. |
| GFM-003 S3 | `test/security/html-policy.test.ts` (line 513) |
| GFM-005 S3 | Visual scenario `rendering-core/v20-huge-document-bottom-dark-900` |
| GFM-007 S6 | `test/core/render/renderReq.codeBlocks.requirements.test.ts` (line 104) |
| GFM-007 S8 | `test/core/render/highlight.test.ts` (line 112); the exact texts of the scenario are to write |
| GFM-007 S9 | To write, in the same file. The notes say that it is there; it is not. |
| GFM-008 S1, S2 | `previewStyles.test.ts` (line 1102) |
| GFM-009 S2 | `highlight.test.ts` (line 71); the `diff --git` line is to write |
| GFM-009 S5, S6 | `previewStyles.test.ts` (line 395); the system colours of S5 are to write |
| GFM-010 S4 | `test/page/modules/codeCopy.test.ts` (line 297) for the band; `check_code_copy` in `test/visual/capture_comment_checks.py` for the toolbar |
| GFM-010 S7 | `test/page/modules/renderReq.codeCopy.requirements.test.ts` (line 167) |
| GFM-011 S2 | `codeCopy.test.ts`, the "diff" entry of `SHAPES` |
| GFM-011 S4 | `codeCopy.test.ts` (line 457) |
| GFM-013 S5 | `test/core/render/bareUrlAutolink.test.ts` (line 110); a link the sanitizer refuses is to write |
| GFM-013 S6 | `bareUrlAutolink.test.ts` (line 127) |
| GFM-016 S2 | `test/core/render/checkboxMarkers.test.ts` (line 12), `checkboxRendering.test.ts` (line 68); the astral character is to write |
| GFM-016 S4 | `checkboxRendering.test.ts` (line 74), `checkboxMarkers.test.ts` (line 35) |
| GFM-016 S6 | `checkboxRendering.test.ts` (line 108) |
| GFM-017 S2, S6 | To write, in `test/core/render/`. The notes name `mystFeatures.test.ts`, which does not check them. |
| GFM-018 S5 | `test/session/renderReq.codeCopy.requirements.test.ts` (lines 51 and 65) |
| GFM-018 S6 | The same file (lines 51 and 80) |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.
- A test file has at most 1,500 lines. `mystFeatures.test.ts` has 1,497, so new tests go in a file beside it.

A scenario that needs a real page (a measured size or width) is checked where CI starts Chromium: an assertion of a visual scenario, or a test that `test:breakout` runs. A test that CI would skip does not count.

### 5. Marker repairs

The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 18 live GFM SwRS against its test, and moves a marker that names the wrong scenario. A scenario that loses its only test this way gets one. The pull request lists the corrections. These were already seen:

| Marker today | What the test checks |
| --- | --- |
| `previewStyles.test.ts:15`, GFM-001 S5 | The font variables of the body text: S1 |
| `previewStyles.test.ts:953`, GFM-001 S5 | The tint of a block quote: S4 only |
| `previewStyles.test.ts:1100` and `:1101`, GFM-008 S3 and S4 | One box and one font scale, nested blocks included: S1 and S2 |
| `highlight.test.ts:70`, GFM-009 S4 | The mark of each line: S1 and S2 |
| `scenarioDefinitions1.ts:726`, GFM-009 S4 | A diff block that is not nested: S1 |
| `renderReq.codeCopy.requirements.test.ts:146` (page), GFM-010 S3 | A resize: S5 only |
| `codeCopy.test.ts:499`, GFM-010 S6 | Several scroll events in one frame: S5 |
| `bareUrlAutolink.test.ts:23`, GFM-013 S4 | Trailing punctuation: S2 |
| `bareUrlAutolink.test.ts:103`, GFM-013 S3 | Other schemes: S4 only |
| `alertLazyContinuation.test.ts`, GFM-015 S1, S2, S3 and S10 | Where the alert ends: S8, in every test of the file. The CRLF test keeps S11 too. |
| `alertSourceLines.test.ts:72`, `:73`, `:82`, `:130`, `:151` and `:165`, GFM-015 S2, S3, S7 and S10 | The lines of the blocks: S9. The test of line 150 keeps S7 too. |
| `alertTitle.test.ts:105`, `:106` and `:113`, GFM-015 S1, S2 and S10 | A heading in the body: S6 |
| `mystFeatures.test.ts:465` and `mystPaletteRendering.test.ts:34`, GFM-015 S2 | A known type: S1 only |
| `qa210Replays.ts:132`, GFM-015 S10 | A lazy line: S8 |
| `checkboxMarkers.test.ts:33`, GFM-016 S1 | Text that is not a checkbox: S4 |
| `pageToHost.test.ts:46`, GFM-018 S1 | The shape of the message: S3 only. The write of 1,000,000 characters is in the session test, line 65. |
| `mystFeatures.test.ts:1479`, GFM-019 S1 | A reference with no definition: S2 only |
| `mystPaletteRendering.test.ts:112`, GFM-019 S2 | A footnote with its definition: S1 only |

Two scenarios lose every test with these repairs, and get one:

- **GFM-015 S2**, an alert of an unknown type stays a plain quote. No test of the repository uses an unknown type.
- **GFM-009 S4**, a diff block nested in a list or an admonition.

### 6. CI wiring

- **The walks**: CR-697 makes `test:walks`, which runs every file of `test/walks/` in `visual-3`. This change only adds its file.
- `visual-3` allows 12 minutes. On `main`, before any walk, it took 282 s (run 51917245573). Past 9 minutes, the walk files are spread over the four visual jobs, each file in one job only. The limit is not raised.
- **The acceptance**: in `.github/workflows/ci.yml`, the matrix of `acceptance` gains `code-blocks` and `gfm`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it. If another change of the series has already added one of them, the walks join its file.
- The `acceptance` job allows 5 minutes and its test step 3, set from the trust shard alone. If another change of the series has not set them again by then, the branch uses 30 and 20 for its first heavy run. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- No job and no trigger is added to the workflow. The matrix makes two more shards on each push to `main`.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches", and `docs/how-we-test.md`, "Groups with acceptance files": add `code-blocks` and `gfm`. `test/site/howWeTest.test.ts` checks the second.
- `SwRS-MDOKFSTUDIO-GFM-013`: the frontmatter title of S4 says "Only http, https and www hosts are autolinked", its heading "Only web, mail and xmpp addresses are autolinked". The frontmatter takes the text of the heading, as the project guidelines ask.
- SwRS notes that stop being true, or are not true today, are corrected. Known ones: GFM-002 (the test "K1"), GFM-007 (the unknown named reference) and GFM-017 (span limits, unknown tag and comment).
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the three StRS does not change. GFM-003 is approved, so a change to its wording would need the owner.

## Where each part runs

| Host | Bench walks | Acceptance |
| --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `npm run test:acceptance -- --group code-blocks`, then `gfm`, then `trust-security` |
| Linux, pull request | `visual-3`, in the visual scope | on demand (`-f heavy=true`) |
| Windows, pull request | not run | not run |
| Linux, push to `main` | `visual-3` | `acceptance (code-blocks)`, `acceptance (gfm)`, `acceptance (trust-security)` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded) and a real display (Xvfb stands in).

**What only CI can prove**: the new acceptance files and the keyboard copy under Xvfb, and the time added to `visual-3` and `acceptance`.

## Out of scope

- Any change under `src/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths: an unknown language, a refused copy, an address left as text, an unknown alert type and unsafe HTML among them. Their SwRS tests cover them.
- The SwRS of the `preview` scope that these use cases cite (PREVIEW-012, 015 and 077): they belong to `strs-walks-preview`.
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live GFM StRS gives 5 paths, 5 with a `@tests_req` in `test/walks/` and 5 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 4 fewer than on the base of the pull request, and paths without "Accepted by" 5 fewer.
- **C2**: the built site shows, on each of the three use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the walks of the 5 paths, none skipped, on Windows locally and in the job `visual-3`.
- **C4**: each bench walk fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in each of `highlight.ts`, `bareAddresses.ts`, `mystGithubAlerts.ts` and `mystTables.ts` of `src/core/render/`, and in `src/page/modules/codeCopy.ts`.
- **C5**: no walk, in either column, posts a page message, uses a test hook that acts in place of the user, or calls a controller or a session. The pull request gives the search that shows it.
- **C6**: a heavy run on the branch is green for `acceptance (code-blocks)`, `acceptance (gfm)` and `acceptance (trust-security)`. The logs name the walks of the 5 paths. The pull request gives the run's link, the measured times and the limits set from them.
- **C7**: the two completed trust walks still make all their earlier assertions and keep the marker of TRUST-004 S1. The pull request lists what was added to each.
- **C8**: the visual scenarios `gfm/v02` to `v04` still run with all their assertions and captures, and carry no StRS marker.
- **C9**: every scenario of the 18 live GFM SwRS has a test marker. The pull request has a table of the 25: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected, those of section 5 included, and the tests written for GFM-015 S2 and GFM-009 S4.
- **C10**: no test written for a scenario is skipped in the CI job that runs it.
- **C11**: no GFM SwRS note names a test that does not check what the note says, among those of section 7.
- **C12**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C13**: the pull request CI is green at the final head. The pull request gives the time of `visual-3` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C14**: the difference with the base holds no file under `src/`, no text change in a StRS, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- the base has no `test/walks/bench.ts` or no `test:walks` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

None.
