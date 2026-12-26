# Use case walks: the review area, Tested by and Accepted by

## Goal

On the published requirements site, every path of the eight review use cases shows a test under "Tested by" and a test under "Accepted by". Today, of the 15 paths, 14 have no "Tested by" and 11 have no "Accepted by".

Three of the five marks already there sit on a test that does not walk its whole path. They are completed too.

The change also gives a test to each of the 69 review scenarios (SwRS) that no test marks today.

The product does not change: nothing under `src/` or `skills/` is edited.

This change comes after `strs-walks-trust` (CR-697), which builds the walk bench, and after `strs-walks-workspace`, which builds the simulated VS Code window (question 1).

## Words

- **Path**: one declared way through a use case, `S1`, `S2`..., in the `scenarios:` of a StRS.
- **Walk**: a test that goes through every step of a path, in order, and checks its final result.
- **Tested by**: a walk marked `@tests_req <StRS-ID>#S<n>`, outside `test/integration/`.
- **Accepted by**: a walk marked `@accepts_req <StRS-ID>#S<n>`, in real VS Code.
- **Walk bench**: `test/walks/bench.ts` of CR-697. The Studio's real host logic, over files in memory, drives the built page in Chromium.
- **Simulated VS Code window**: `test/walks/vscodeWindow.ts` of `strs-walks-workspace`. An in-memory `vscode` module around all the Studio's real host code, over a temporary folder on the disk.
- **Comments file**: `<document>.comments.json`, the older place of review threads, next to the document.

## Decisions

They come from the grill of the parent item, of `strs-walks-trust` and of the series. All are the owner's, except those marked "Griller".

| Decision | What it means here |
| --- | --- |
| Every declared path, both columns | The 15 paths each get a "Tested by" and an "Accepted by". |
| A use case that cannot be tested takes a waiver | None is planned. The owner agrees to each one, one by one; being slow or expensive is no reason. |
| One change per product scope (strs-acceptance-Q1) | Only the `review` scope is walked here. |
| A path that goes through the host is "Tested by" the bench running the real host logic in memory (Q2) | 14 paths. REVIEW-008 S1 goes through no host: its product is the review skill (section 3, question 2). |
| Existing partial tests first, SwRS markers kept (Q3) | 6 of the 11 missing acceptances complete an existing test. New tests fill the gaps. |
| CI unchanged (Q4) | Acceptance and integration run on pushes to `main` and on demand. |
| Strict marker rule unchanged (2026-11-26) | A walk makes every step through the product: no page message posted by the test, no test hook, no faked answer of the host. |
| One test may carry both markers when the product is the built package (walks-trust-Q2) | Not used. |
| The waiver shows at the final coverage-mode switch (walks-trust-Q1) | Nothing about the waiver is built here. |
| Any other exception to the strict marker rule goes to the owner | See question 2. |
| A walk may run over a simulated VS Code window (walks-workspace-Q2) | 4 walks do: a rename, and the three comparisons with Git (section 1). |
| The walks run by `test:walks`, in the job `visual-3` (Griller) | No job is added. Past three quarters of its limit, the walks are spread over the visual jobs. |
| Acts outside the page and states set before the walk are simulated inputs (Griller) | On the bench: typing, saving and undoing in the text editor, renaming a file, and the last commit of a document. The acceptance makes the acts for real. |
| Running batch: batch-16. Spec critic: no | |

## State at `98d52a9f`

- 8 live StRS, 15 paths. REVIEW-001, 002, 004 and 005 are `approved`, the others `proposed`.
- 85 SwRS, all `proposed`, with 503 scenarios. 69 scenarios, on 29 SwRS, have no test marker.
- The e2e group `review-annotations` exists in `test/shared/e2eGroups.ts`, with no acceptance file.

The five marks already there were read against their paths:

| Mark | Verdict |
| --- | --- |
| REVIEW-004 S2, accepted by `scenarioTodoToggle` | Whole walk. It stays as it is. |
| REVIEW-007 S1, accepted by `sideBySideSteps` | Whole walk. It stays as it is. |
| REVIEW-003 S1, accepted by `commentAnchors.test.ts` | Not whole: no thread of the document, and the page is never looked at. |
| REVIEW-007 S2, accepted by `sideBySideNavigationSteps` | Not whole: its last step, turning the diff off in the new document, is missing. |
| REVIEW-008 S1, tested by `reviewSkillReply.test.ts` | Not whole: it checks the reply only, not the wait before it or after it. |

CR-689, CR-696 and `pick-an-element-of-a-flowchart` (CR-698) also change review requirements or the skill. The coder counts again on the base of the pull request. A path or an unmarked scenario they add is part of this change.

## What changes

### 1. What the bench and the window gain

Each is an option that the other walks do not see. If another change of the series has already added it, it is reused, not doubled.

| Where | Addition | Why |
| --- | --- | --- |
| Walk bench | **Undo in the document.** The document keeps a history, and the change is announced with the reason `undo`. `strs-walks-editing` plans the same. | REVIEW-001 S2 |
| Simulated window | **Rename a file**, as in the Explorer. The file moves on the disk and `onDidRenameFiles` fires. The real-window test that shows VS Code doing the same is the rename of `commentAnchors.test.ts`. | REVIEW-003 S2 |
| Simulated window | **The built-in Git extension** (`vscode.git`, API version 1), which `createFakeVscode` answers as missing today. The walk makes a real Git repository in its temporary folder and commits the document. The extension gives the commit and the text of `git show`, so no answer is invented. The real-window test is `scenarioIncomingChanges`. | REVIEW-006, REVIEW-007 |

The rename and Git reach the Studio through `src/host-vscode/` (`activation.ts`, `headBaseline.ts`), above the ports of the bench. This is why these four walks use the window: the real code that reads Git then runs.

The rules of CR-697 and of `strs-walks-workspace` hold: a walk acts only on the page, the document or the window. It never posts a message or calls a controller, the activation, the manager or a session.

### 2. The 15 paths

- **"Tested by"**: `test/walks/review.test.ts`, split before it passes 1,500 lines. "Window" marks the four walks over the simulated window. REVIEW-008 S1 is in section 3.
- **"Accepted by"**: the place in the last column. "New" is `test/integration/acceptance/review-annotations.acceptance.ts`, a trusted window with the helpers of `support.ts`. A name is an existing test, completed as section 4 says.
- The two walks of a path use the same document text where they can. New fixtures go in `test/integration/fixtures/acceptance/review-annotations/`.
- A walk covers the steps of its path, with every state a step names. It does not cover the `Option` lines: the SwRS tests do.
- A result is read in the page, the document or the file, as the user sees it. A walk may also read the host's state, but never changes it through a hook.

| Path (`StRS-MDOKFSTUDIO-...`) | The walk | Accepted in |
| --- | --- | --- |
| REVIEW-001 S1, open a thread from its highlight | A document holds a thread between its two markers. The passage is highlighted, and only it. Click the highlight: the popover lists each comment with its author, date and text. | New |
| REVIEW-001 S2, a thread comes back after an undo | Remove the table row that holds the passage: the thread is in the Orphaned comments box, with its reason. Undo in the text editor: the passage is highlighted again, and the box is gone. | `scenarioUndoRestoresCommentMark` |
| REVIEW-002 S1, add a comment on selected text | Select a word with the mouse: the Comment button appears near it. Click it: the box opens next to the word, inside the window. Type and save. The document holds the two markers around that word, and the comment under the author's name. | `scenarioReviewThreads` |
| REVIEW-002 S2, reply to a thread and resolve it | The popover of a thread is open. Type a reply and send it: it is in the block of that thread only, and in the popover. Press Resolve: the block says resolved, and the popover offers Reopen. | `scenarioReviewThreads` |
| REVIEW-003 S1, keep a thread on its text | A document has a thread of its own and one in a comments file. Type lines above both: each highlight is still on its passage. Save: the comments file is the same, byte for byte. | `commentAnchors.test.ts` |
| REVIEW-003 S2, rename a document (window) | Rename the document. Its comments file has the new name and names the new document, and the old file is gone. Open the renamed document: the thread is on its passage. | `commentAnchors.test.ts` |
| REVIEW-004 S1, open a comment chip | A document holds an HTML comment. A gray chip labelled "comment" stands at its place. Click it: a box shows the text of the comment. | `commentTitleWindow.ts` |
| REVIEW-004 S2, mark a line as TODO | Open a block of two lines and press TODO in the palette: each line is in a TODO comment. Press it again: both are unwrapped. Press it once more and save: the document holds the two TODO comments. | done |
| REVIEW-005 S1, reply to an inline thread | A document holds a `THREAD` comment. Its green chip names the first author. Open it: one entry for each message. Type a reply and press Reply: it is in the thread comment, under the author, above the closing marker. The other lines are unchanged. | New |
| REVIEW-005 S2, delete an inline thread | Open the chip and press Delete thread. No question is asked. The lines of the thread and one blank line are gone, and the rest is unchanged. | New |
| REVIEW-005 S3, start a discussion from a block editor | Open a paragraph in edit mode and press Thread: the text box holds the markers and a thread block with the author. Type the message and press Done. The document reads back as one thread: the paragraph is highlighted, and its popover shows the message. | New |
| REVIEW-006 S1, see what changed since the last commit (window) | A committed document has one paragraph edited and one added, not saved. Both carry a green bar, the others none, and no text has moved. Press the Diff button: no bar is visible, and the button says "Show changes since last commit". | `scenarioIncomingChanges` |
| REVIEW-007 S1, compare a changed block (window) | Press Side-by-side. Each changed block is a card, last commit left and current right, with the removed and the added words marked. An unchanged block has no card. Press again: the original blocks are back. | done |
| REVIEW-007 S2, keep the comparison between documents (window) | Two committed documents, both changed. Turn Side-by-side on in the first and follow a link to the second: its own cards show at once. Turn it off there and go Back: the first document shows no card. | `sideBySideNavigationSteps` |
| REVIEW-008 S1, the agent answers a comment and waits again | Section 3. | New |

"Done" means that the acceptance exists and stays. The bench walk is still to write.

### 3. The review with an agent (REVIEW-008 S1)

The path has four steps, and none of them needs the Studio: the skill, its watcher and its comment command do them all. The use case itself says that the extension only shows the replies.

**The test plays the agent.** No agent program runs. The test reads the shipped `skills/review/SKILL.md`, takes the commands for the wait and the reply from it, fills in the file and the thread, and runs them. A command that the skill no longer gives fails the walk. The test adds only a shorter `--delay`, a `--timeout` and a `--state-dir` of its own.

**"Tested by"**: the first test of `test/core/comments/reviewSkillReply.test.ts`, which holds the marker today, becomes the walk. It uses the one-shot wait:

1. start the watcher on a document;
2. save a comment in the document, in the form the Studio writes: the watcher ends and prints that comment as a diff;
3. list the threads and reply with the command. The Studio's own reader finds one open thread, with the reply as its last message. This check exists already;
4. start the watcher again. It first reports the agent's own reply, which the skill says to ignore. Started once more, it waits, and reports the writer's next save.

It runs with the unit tests, on Linux and Windows, as today. The other tests of the file stay.

**"Accepted by"**: a new walk in real VS Code, with the stream wait:

1. open a document in the preview and start the watcher on its file;
2. comment a word in the page, as in REVIEW-002 S1, and save the document with the keyboard: the watcher prints the comment;
3. list and reply with the command. VS Code reloads the file, and the popover of the thread shows the reply under the agent's name, with the thread still open;
4. press Resolve and save: the same watcher prints that change, so it was still waiting.

The test stops the watcher it started, by its own process. The `--timeout` ends it if the test cannot.

### 4. The existing tests that are completed

Each keeps its SwRS markers, its assertions and its captures.

| Test | What is added for the path |
| --- | --- |
| `scenarioUndoRestoresCommentMark` (`realInput/tableCommentUndo.ts`) | REVIEW-001 S2: only the marker. It makes every step already. |
| `scenarioReviewThreads` (`realWindowGaps.ts`) | It is split in two functions, one per path. REVIEW-002 S1: the box is next to the selected word and inside the window. REVIEW-002 S2: only the marker. |
| First part of `commentAnchors.test.ts` | REVIEW-003 S1: it becomes a function. The document gets a thread of its own, the text is typed with real keys, and the two highlights are read in the page. |
| The rename in `commentAnchors.test.ts` | REVIEW-003 S2: it becomes a function. The rename is made in the Explorer, with real keys, in place of a workspace edit. The renamed document is then opened, and its highlight checked. |
| `scenarioCommentTitle` (`commentTitleWindow.ts`) | REVIEW-004 S1: a first function, in reading mode, before edit mode is turned on. It reads the label of the plain comment's chip, clicks it and reads the text of the box. |
| `scenarioIncomingChanges` (`realWindowGaps.ts`) | REVIEW-006 S1: the part on the bars becomes a function. It ends with a click on the Diff button and the bars hidden, then a second click, since the choice is stored for the workspace. |
| `sideBySideNavigationSteps` (`realWindowGaps.ts`) | REVIEW-007 S2: at the end, the diff is turned off in the second document, and Back shows the first one with no card. |

- `commentAnchors.test.ts` has five requirements in one marker block today, two over the limit, and an entry in `scripts/marker-baseline.json`. The split puts each marker at its own function. The entry is lowered or removed, never raised.
- `incoming-changes` and `review-threads` are in the default stress plan. Their new steps must keep the margin that `test/build/hangWatchdog.test.ts` checks.

**These cannot become walks in place.** `commentWrite`, `inlineThread`, `consecutiveComments` and `reviewComments` (`.test.ts`) post page messages. The page tests and the scenarios of `test/visual/` have no real host. `scenarioReviewComments` shows a thread of a comments file, which is an `Option` of its path. They stay, with their markers.

### 5. The 69 scenarios with no test marker

The table names the tests to read first, from the notes of each SwRS. The coder reads each test against the scenario, completes it if a row is missing, and adds the marker. Where no test checks the scenario, the coder writes one.

| Scenarios (`SwRS-MDOKFSTUDIO-...`) | Test to read first |
| --- | --- |
| REVIEW-001 S3, S5 | `test/core/comments/commentModel.test.ts` |
| REVIEW-002 S1; REVIEW-003 S2 | `test/core/preview/commentContrast.test.ts`; `test/integration/commentTitleWindow.ts` |
| REVIEW-004 S5 | none: to write, beside `test/session/documentComments.requirements.test.ts` |
| REVIEW-008 S2, S11 | `test/integration/commentAnchors.test.ts`; `test/page/modules/commentThreads.test.ts` |
| REVIEW-009 S8, S11 | `test/page/modules/commentThreads.test.ts`, `commentThreadsLongDocument.test.ts` |
| REVIEW-010 S5, S6 | `test/page/modules/reviewReq.requirements.test.ts`; `commentThreads.test.ts` |
| REVIEW-011 S3, S6 | `test/page/modules/commentThreads.test.ts` |
| REVIEW-012 S3, S5, S6 | `test/page/modules/commentCompose.test.ts` |
| REVIEW-013 S1, S2, S4, S5, S6, S8 | `test/page/modules/commentCompose.test.ts` |
| REVIEW-013 S9 | `test/core/comments/commentEditing.test.ts` for the length rule; the host's answer is to write |
| REVIEW-013 S13, S14, S15 | `test/page/modules/commentThreads.test.ts` |
| REVIEW-016 S1, S2, S3 | `test/core/comments/commentEditing.test.ts` |
| REVIEW-017 S8; REVIEW-032 S5 | `test/core/protocol/pageToHost.test.ts` |
| REVIEW-019 S7; REVIEW-039 S2 | `test/session/reviewReqComments.requirements.test.ts`, `test/integration/commentAnchors.test.ts` |
| REVIEW-020 S2; REVIEW-021 S6, S7, S8 | `test/core/comments/anchoring.test.ts`; 021 S8 is to write |
| REVIEW-023 S1, S2, S5, S6 | `test/integration/commentAnchors.test.ts`, `test/session/reviewReqComments.requirements.test.ts`; S2 and S5 are to write |
| REVIEW-024 S5; REVIEW-025 S2, S3, S5 | `test/core/render/commentMarkers.test.ts`; 025 S5 is to write |
| REVIEW-026 S2, S3, S7, S8 | `test/page/modules/chipToggle.test.ts`; for S8 `test/core/preview/previewStylesGutter.test.ts`; S7 needs a page with a real layout |
| REVIEW-027 S4, S10 | `test/session/reviewReqIncoming.requirements.test.ts`; `test/page/runtimePageControls.test.ts` |
| REVIEW-028 S1 to S5, S8 | `test/page/modules/editActions.test.ts` |
| REVIEW-030 S1, S6 | `test/page/modules/inlineThread.test.ts` |
| REVIEW-031 S2, S3; REVIEW-032 S2 | `test/core/comments/inlineThread.test.ts`, `test/core/edits/sourceEdits.test.ts` |
| REVIEW-033 S2, S8 | `test/session/reviewReqIncoming.requirements.test.ts`; `test/host-vscode/headBaseline.test.ts` |
| REVIEW-034 S3, S8 | `test/page/modules/incomingChanges.test.ts` |
| REVIEW-035 S1, S5 | `test/page/runtimePageControls.test.ts` |
| REVIEW-043 S2 | `test/page/commentRestyle.test.ts` |

The rules are those of CR-505:

- A missing test goes beside the tests of the same SwRS, or on the cheapest bench that can see the behaviour.
- A scenario is removed only when another one says the same thing, or when it cannot be observed. Each removal is listed in the pull request with its reason, and logged.
- A marker block names at most 3 requirement ids: a second block goes at the assertion it names.

**Marker repairs.** The scopes were renumbered on 2026-12-16. The coder reads each `@tests_req` of the 85 review SwRS against its test, and moves a marker that names the wrong scenario. The pull request lists the corrections, or says there were none.

### 6. CI wiring

- `.github/workflows/ci.yml`: the matrix of `acceptance` gains `review-annotations`, in the order of `e2eGroups.ts`. `test/build/test_workflows.py` checks it.
- The job allows 5 minutes and its test step 3, set from the trust shard alone (another change of the series may have changed them by then). For the first heavy run the branch uses 30 and 20. They are then set from that run by the existing rule: about twice the slowest shard's healthy time, never above 30 and 20, and never raised to make a red run pass.
- The bench walks run by `test:walks`, in `visual-3`. `strs-walks-workspace` adds the script if it is not there yet, so this change adds only its test file. On `main`, before any walk, `visual-3` took 295 s of its 12 minutes (run 51848920697). Past 9 minutes, the walk files are spread over the visual jobs, each file in one job only.
- No job and no trigger is added.

### 7. Requirements and documentation

- `requirements/guidelines/project.guidelines.md`, "Benches": `review-annotations` among the groups with an acceptance file; the Git extension and the rename of the simulated window; for REVIEW-008, that the test plays the agent with the commands of the shipped skill, and that its "Tested by" sits with the unit tests.
- `docs/how-we-test.md`: the line "Groups with acceptance files", which `test/site/howWeTest.test.ts` checks, and the unit level, which now walks one StRS path.
- SwRS notes that stop being true are corrected, such as "untested" where a test now exists.
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

The text of the eight StRS does not change.

## Where each part runs

| Host | Bench walks | REVIEW-008, "Tested by" | New acceptance file | Completed real-window tests |
| --- | --- | --- | --- | --- |
| Windows, developer | `npm run test:walks`, with Chromium | `just unit` | `npm run test:acceptance -- --group review-annotations` | `npm run test:integration` |
| Linux, pull request | `visual-3`, in the visual scope | `static-unit` | on demand (`-f heavy=true`) | on demand (`-f heavy=true`) |
| Windows, pull request | not run | `static-windows-unit` | not run | not run |
| Linux, push to `main` | `visual-3` | `static-unit` | `acceptance (review-annotations)` | `integration`, `stress` |

**What a runner lacks** compared with a developer's machine: an installed VS Code (it is downloaded), a real display (Xvfb stands in) and a Git identity (the walk sets one in its own repository).

**What only CI can prove**: the rename in the Explorer and the watcher beside VS Code under Xvfb, and the time added to `visual-3`, `static-unit`, `static-windows-unit`, `integration`, `stress` and `acceptance`.

## Out of scope

- Any change under `src/` or `skills/`. A bug found on the way is reported, not fixed here.
- The other 12 scopes, and the `Option` lines of the paths: comments on code, on pictures and on diagrams among them.
- A run with a real agent program, and the Copilot canvas (its own use cases are in `delivery`).
- The switch of the coverage mode, the check that refuses a path with no "Tested by", and the waiver display: they are the last change of the series.
- A waiver on any StRS.
- A new CI job or trigger.

## Evidence

Every check reads the files of the head under test.

- **C1**: a count over the declared paths of the live review StRS gives 15 paths, 15 with a `@tests_req` outside `test/integration/` and 15 with an `@accepts_req`. Over all scopes, paths without "Tested by" are 14 fewer than on the base of the pull request, and paths without "Accepted by" 11 fewer.
- **C2**: the built site shows, on each of the eight use case pages, at least one file under "Tested by" and one under "Accepted by" for every path.
- **C3**: `STUDIO_REQUIRE_CHROMIUM=1` with `npm run test:walks` runs the 14 review walks, none skipped, on Windows locally and in the job `visual-3`.
- **C4**: each of the 14 bench walks fails when its path is broken. For each one the pull request names the temporary break in `src/` and the assertion that failed; the breaks are not committed. At least one break is in `src/host-vscode/headBaseline.ts` and one in the rename handling of `src/host-vscode/activation.ts`.
- **C5**: no walk, in either column, posts a page message, sets a hook or calls a controller, the activation, the manager or a session. The pull request gives the search that shows it.
- **C6**: the text the simulated Git extension gives is the output of `git show` in the walk's own repository, and the pull request names, for the rename and for Git, the real-window test that shows VS Code doing the same.
- **C7**: both REVIEW-008 walks print the commands they took from `skills/review/SKILL.md`. With a prepared copy of the skill that lacks the wait command, the walk fails. In each walk, the watcher reports a save made after the reply.
- **C8**: both REVIEW-003 walks compare the comments file byte for byte: unchanged after the save in S1; in S2 the same threads, under the new name.
- **C9**: a heavy run on the branch is green for `acceptance (review-annotations)`, the three parts of `integration` and the two of `stress`. The logs name the 11 added acceptances and the 2 completed ones. The pull request gives the run's link, the measured times and the limits set from them.
- **C10**: a screenshot of the popover with the agent's reply, from the REVIEW-008 acceptance. It shows no user name and no home folder.
- **C11**: the completed tests of section 4 still make all their earlier assertions, and the captures `review-annotations/r03` to `r07` are still produced. The pull request lists what was added to each.
- **C12**: every scenario of the 85 review SwRS has a test marker. The pull request has a table of the 69: the test marked, completed or written, or the removal with its reason. It also lists the markers corrected.
- **C13**: `just check` passes, `check-markers` and `requirements-lint` included, with no growth of a baseline.
- **C14**: the pull request CI is green at the final head. The pull request gives the times of `visual-3`, `static-unit` and `static-windows-unit` before and after, and the time of each walk. `visual-3` stays under 540 s, or the walks are spread and each visual job stays under it.
- **C15**: the difference with the base holds no file under `src/` or `skills/`, no text change in a StRS, and no StRS with `acceptance_exemption: true`.

## The coder stops and reports when

- a path cannot be walked because the product does not do what the path says;
- a path seems impossible to test: a waiver is the owner's decision, never the coder's;
- a walk would need a message posted by the test, a test hook or a faked answer to pass;
- a bench walk passes and the acceptance of the same path fails, or the reverse;
- a command of the skill needs the network on a runner;
- the base has no `test/walks/vscodeWindow.ts` when the change starts;
- `visual-3` goes past three quarters of its limit and the walks cannot be spread.

## Questions for the Chief of Staff

1. **Does this change also wait for `strs-walks-workspace`?** `depends.json` names `strs-walks-trust` only. Four walks (REVIEW-003 S2, REVIEW-006 S1, REVIEW-007 S1 and S2) use the simulated VS Code window that `strs-walks-workspace` builds.
   - **Recommended:** yes, add `strs-walks-workspace` to `depends.json`. This specification is written that way.
   - Otherwise, the walk bench gets the rename, Git and the follow of the active editor by itself. The Studio's own code that reads Git would then not run in these walks, unless the bench calls it directly.
   - The other 11 paths do not depend on the answer.
2. **In REVIEW-008 S1, may the test play the agent?** No agent program runs in CI. The test runs the commands that the shipped skill gives, as an agent would, and the skill's own scripts do the rest. CR-505 already treats what an agent does as a simulated input, for the writing skill. The owner's answer walks-delivery-Q3 covers the `delivery` use cases only, so this one is asked.
   - **Recommended:** yes, limited to this path, with its "Tested by" in the unit tests and its acceptance in real VS Code (section 3).
   - Otherwise, this use case needs a waiver, although both walks can be written.
   - The other 14 paths do not depend on the answer.
